#!/usr/bin/env python3
"""UNE Modpack -> Folia 1.20.1 audit (data source: Modrinth API v2).

Reads data/entries.tsv (one row per shipped record) and writes
 data/folia_versions.json  full evidence per entry
 data/folia_versions.csv   flat table

Verdicts
--------
READY     the shipped project itself publishes a Folia build for 1.20.1
DATAPACK  no Folia build, but a 1.20.1 datapack build exists (runs on Folia)
CLIENT    client-side artefact (shader / resourcepack / client-only mod)
BLOCKED   server-side Forge/mixin mod with no Folia-compatible build
"""
import csv
import json
import re
import sys
import time
import urllib.parse
import urllib.request

API = "https://api.modrinth.com/v2"
UA = {"User-Agent": "une-folia-audit/1.0 (github.com/bonnieruneltd-lang/Folia-Mods)"}
PLUGIN_LOADERS = {"paper", "purpur", "bukkit", "spigot"}
TSV = "/workspace/data/entries.tsv"


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode())


def versions_1201(slug):
    q = urllib.parse.urlencode({"game_versions": json.dumps(["1.20.1"])})
    return get(f"{API}/project/{slug}/version?{q}")


def norm(v):
    return "".join(ch for ch in v.lower() if ch.isalnum())


def dotted(v):
    return re.findall(r"\d+(?:\.\d+)+", v)


def describes(version_number, shipped):
    """True when a Modrinth version_number is the same release as the shipped string."""
    if not shipped or shipped == "n/a":
        return False
    a, b = norm(version_number), norm(shipped)
    if a == b:
        return True
    dv, ds = dotted(version_number), dotted(shipped)
    if dv and ds and dv[-1] == ds[-1]:
        return True
    if dv and ds and a.endswith(norm(ds[-1])):
        return True
    if ds and a == norm(ds[-1]):
        return True
    return False


def load_entries():
    rows = []
    with open(TSV) as fh:
        for line in fh:
            if not line.strip():
                continue
            cat, name, shipped, side, packs, kind, slug, rslug, rnote = line.rstrip("\n").split("\t")
            rows.append({
                "category": cat, "name": name, "shipped_version": shipped, "side": side,
                "packs": packs, "kind": kind, "slug": slug or None,
                "replacement": rslug or None, "replacement_note": rnote or None,
            })
    return rows


def audit_entry(num, ent):
    row = dict(ent, num=num, folia_builds=[], plugin_builds=[], datapack_builds=[], versions_all=[],
               shipped_builds=[], folia_version=None, folia_pick=None,
               folia_version_matches_shipped=False, replacement_version=None,
               replacement_folia=False, note="")
    slug, shipped, kind, side = ent["slug"], ent["shipped_version"], ent["kind"], ent["side"]
    if not slug:
        row["verdict"] = "UNKNOWN"
        row["note"] = "not on Modrinth / not present in the supplied list"
    else:
        try:
            proj = get(f"{API}/project/{slug}")
            row["modrinth_title"] = proj["title"]
            row["project_type"] = proj["project_type"]
            row["project_loaders"] = proj["loaders"]
            row["project_downloads"] = proj["downloads"]
        except Exception as exc:  # noqa: BLE001
            row["note"] = f"project lookup failed: {exc}"
        try:
            vs = versions_1201(slug)
        except Exception as exc:  # noqa: BLE001
            vs = []
            row["note"] = (row["note"] + " / " if row["note"] else "") + f"version lookup failed: {exc}"
        for v in vs:
            rec = {
                "version_number": v["version_number"],
                "name": v["name"],
                "loaders": v["loaders"],
                "type": v["version_type"],
                "date": v["date_published"][:10],
                "matches_shipped": describes(v["version_number"], shipped),
            }
            row["versions_all"].append(rec)
            if "folia" in v["loaders"]:
                row["folia_builds"].append(rec)
            if PLUGIN_LOADERS & set(v["loaders"]):
                row["plugin_builds"].append(rec)
            if "datapack" in v["loaders"]:
                row["datapack_builds"].append(rec)
        if row["folia_builds"]:
            exact = [b for b in row["folia_builds"] if b["matches_shipped"]]
            pick = exact[-1] if exact else row["folia_builds"][0]
            row["verdict"] = "READY"
            row["folia_version"] = pick["version_number"]
            row["folia_pick"] = pick
            row["folia_version_matches_shipped"] = bool(exact)
            if not exact and shipped != "n/a":
                row["note"] = (row["note"] + " / " if row["note"] else "") + (
                    f"shipped build {shipped} has no Folia loader tag; Folia support starts at {pick['version_number']}"
                )
        elif kind in {"shader", "resourcepack"} or side == "CLIENT":
            row["verdict"] = "CLIENT"
        elif row["datapack_builds"]:
            exact = [b for b in row["datapack_builds"] if b["matches_shipped"]]
            pick = exact[-1] if exact else row["datapack_builds"][0]
            row["verdict"] = "DATAPACK"
            row["folia_version"] = pick["version_number"]
            row["folia_pick"] = pick
            row["folia_version_matches_shipped"] = bool(exact)
            if not exact and shipped != "n/a":
                row["note"] = (row["note"] + " / " if row["note"] else "") + (
                    f"shipped {shipped} has no datapack build; newest 1.20.1 datapack build is {pick['version_number']} ({pick['date']})"
                )
        else:
            row["verdict"] = "BLOCKED"
    if ent["replacement"]:
        try:
            rv = [v for v in versions_1201(ent["replacement"]) if "folia" in v["loaders"]]
            if rv:
                row["replacement_version"] = f"{rv[0]['version_number']} ({rv[0]['date_published'][:10]})"
                row["replacement_folia"] = True
        except Exception:  # noqa: BLE001
            pass
    return row


def main():
    entries = load_entries()
    rows = []
    for num, ent in enumerate(entries, start=1):
        row = audit_entry(num, ent)
        rows.append(row)
        print(f"{num:>3} {ent['name'][:34]:<35} {ent['shipped_version'][:24]:<25} {row['verdict']:<9} "
              f"folia={row['folia_version'] or '-':<24} repl={row['replacement_version'] or '-'}")
        sys.stdout.flush()
        time.sleep(0.1)
    with open("/workspace/data/folia_versions.json", "w") as fh:
        json.dump(rows, fh, indent=2)
    with open("/workspace/data/folia_versions.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["num", "category", "name", "shipped_version", "side", "packs", "kind",
                    "modrinth_slug", "verdict", "folia_version", "folia_version_matches_shipped",
                    "replacement_slug", "replacement_version", "note"])
        for r in rows:
            w.writerow([r["num"], r["category"], r["name"], r["shipped_version"], r["side"],
                        r["packs"], r["kind"], r["slug"] or "", r["verdict"],
                        r["folia_version"] or "", r["folia_version_matches_shipped"],
                        r["replacement"] or "", r["replacement_version"] or "", r["note"]])
    counts = {}
    for r in rows:
        counts[r["verdict"]] = counts.get(r["verdict"], 0) + 1
    print("\nverdicts:", counts, "entries:", len(rows))


if __name__ == "__main__":
    sys.exit(main())
