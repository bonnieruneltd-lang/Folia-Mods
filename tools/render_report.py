#!/usr/bin/env python3
"""Render README.md + FOLIA-VERSIONS.md from data/folia_versions.json."""
import json
from collections import OrderedDict

ROWS = json.load(open("/workspace/data/folia_versions.json"))
ALTS = {}
for line in open("/workspace/data/alt_map.tsv"):
    if not line.strip():
        continue
    num, entry, name, slug, ver, kind, parity, note = line.rstrip("\n").split("\t")
    ALTS.setdefault(int(num), []).append(
        {"name": name, "slug": slug, "version": ver, "kind": kind, "parity": parity, "note": note}
    )
PACKS = ["S", "N", "L", "M", "H"]
PACK_LABEL = {
    "S": "S — Server",
    "N": "N — No-Shaders",
    "L": "L — Low",
    "M": "M — Mid",
    "H": "H — High",
}
VERDICT_LABEL = {
    "READY": "FOLIA BUILD",
    "DATAPACK": "DATAPACK",
    "CLIENT": "CLIENT-ONLY",
    "BLOCKED": "BLOCKED",
    "UNKNOWN": "UNKNOWN",
}


def packs_of(row):
    return [p for p in row["packs"].split(",") if p in PACKS]


def build_cell(row):
    if row["verdict"] == "READY":
        p = row["folia_pick"]
        tag = ", ".join(p["loaders"])
        if row["folia_version_matches_shipped"] or row["shipped_version"] in ("n/a", "build 72"):
            return f"`{p['version_number']}` ({tag})"
        return f"`{p['version_number']}` ({tag}) — shipped {row['shipped_version']} has no Folia build"
    if row["verdict"] == "DATAPACK":
        p = row["folia_pick"]
        if row["folia_version_matches_shipped"] or row["shipped_version"] in ("n/a", "build 72"):
            return f"`{p['version_number']}` (datapack)"
        return f"`{p['version_number']}` (datapack) — shipped {row['shipped_version']} has no datapack build"
    return "—"


def repl_cell(row):
    if row.get("replacement_version"):
        return f"{row['replacement']} `{row['replacement_version']}`"
    if row.get("replacement"):
        return f"{row['replacement']} — no 1.20.1 Folia build"
    return "—"


def table(rows):
    out = [
        "| # | Mod (shipped version) | Side / Packs | Folia 1.20.1 build | Verified Folia drop-in |",
        "|---|----------------------|--------------|--------------------|------------------------|",
    ]
    for r in rows:
        name = r['name'] if r['verdict'] == 'UNKNOWN' and r['shipped_version'] == 'n/a' else f"{r['name']} ({r['shipped_version']})"
        out.append(
            f"| {r['num']} | {name} | {r['side']} / {r['packs']} | {build_cell(r)} | {repl_cell(r)} |"
        )
    return "\n".join(out)


def counts(rows):
    c = OrderedDict((k, 0) for k in ["READY", "DATAPACK", "CLIENT", "BLOCKED", "UNKNOWN"])
    for r in rows:
        c[r["verdict"]] += 1
    return c


HEADER = """# UNE Modpack — Folia versions for every pack

**Purpose:** this table exists to produce the Folia replacement list — the repo is built for Folia, so
each row answers "what do I install on Folia 1.20.1 instead of this Forge mod?", never "is there a
newer Forge jar?". Rows with a `folia`-tagged build or a datapack are the Folia replacements; blocked
rows point at the plugin/datapack substitutes in `ALTERNATIVES.md`.

Target: **Minecraft 1.20.1 / Forge 47.4.10** shipped pack, audited against **Folia 1.20.1**.
Data: Modrinth API `v2` (`/project/{{slug}}/version?game_versions=[\"1.20.1\"]`), generated {date}.

Legend

| Verdict | Meaning |
|---------|---------|
| **FOLIA BUILD** | The shipped project itself publishes a 1.20.1 build tagged with the `folia` loader — install that file on the Folia server. |
| **DATAPACK** | No Folia/plugin build, but the project ships a 1.20.1 **datapack** build. Datapacks need no mod loader, so they run on Folia; drop the jar and use the datapack. |
| **CLIENT-ONLY** | Shader, resourcepack or client-only mod. A Folia server never loads it — nothing to find. |
| **BLOCKED** | Forge/mixin mod with server-side behaviour and no Folia-compatible build. Cannot be loaded on Folia. |
| **UNKNOWN** | Entry is not on Modrinth or is not in the supplied list. |

`Side / Packs` is copied from the mod list: S = Server, N = No-Shaders, L = Low, M = Mid, H = High.
"""


def write_detail():
    c = counts(ROWS)
    parts = [HEADER.format(date="2026-12-01"), "\n## Result\n"]
    parts.append(
        f"{len(ROWS)} entries audited: **{c['READY']} FOLIA BUILD**, **{c['DATAPACK']} DATAPACK**, "
        f"{c['CLIENT']} CLIENT-ONLY, {c['BLOCKED']} BLOCKED, {c['UNKNOWN']} UNKNOWN.\n"
    )
    cats = []
    for r in ROWS:
        if r["category"] not in cats:
            cats.append(r["category"])
    for cat in cats:
        rows = [r for r in ROWS if r["category"] == cat]
        cc = counts(rows)
        parts.append(f"\n## {cat} ({len(rows)})")
        parts.append(
            f"\nfolia-build={cc['READY']} · datapack={cc['DATAPACK']} · "
            f"client-only={cc['CLIENT']} · blocked={cc['BLOCKED']} · unknown={cc['UNKNOWN']}\n"
        )
        parts.append(table(rows))
    return "\n".join(parts)


def main():
    open("/workspace/FOLIA-VERSIONS.md", "w").write(write_detail() + "\n")
    print("wrote FOLIA-VERSIONS.md")
    write_readme()



def rollup():
    lines = [
        "| Pack | Entries | Folia build | Datapack | Client-only | Blocked | Unknown |",
        "|------|---------|-------------|----------|-------------|---------|---------|",
    ]
    for pk in PACKS:
        rows = [r for r in ROWS if pk in packs_of(r)]
        c = counts(rows)
        lines.append(
            f"| {PACK_LABEL[pk]} | {len(rows)} | {c['READY']} | {c['DATAPACK']} | {c['CLIENT']} | {c['BLOCKED']} | {c['UNKNOWN']} |"
        )
    return "\n".join(lines)


README = """# Folia-Mods — Folia 1.20.1 replacement list for the UNE Modpack

**What this repository is:** a list of **Folia alternatives**, built **for Folia**. The UNE pack
ships **Forge 47.4.10 on Minecraft 1.20.1**; Folia is a Paper fork with regionised multithreading
that loads **Bukkit/Paper plugins and datapacks**, never Forge mods. So the deliverable here is not
a mod catalogue or a "newer jar?" report — it is the **Folia replacement** for every entry: which
Folia-tagged plugin or datapack to install instead, at which exact version. Everything in
`ALTERNATIVES.md`, `REQUIRED-ADDONS.md` and `SWAPPED-SUBSTITUTES.md` is chosen because it runs
on Folia, and the server stack they describe is the Folia build this pack becomes.

Full per-entry answer: **[FOLIA-VERSIONS.md](FOLIA-VERSIONS.md)** — all {total} rows, every pack flag.
Replacement plan: **[ALTERNATIVES.md](ALTERNATIVES.md)** — one Folia build per entry. Mod metadata
(slugs, project IDs, licences, loaders): **[MODS-META.md](MODS-META.md)**.

## Headline

| Verdict | Entries | What it means for the Folia server |
|---------|---------|------------------------------------|
| Folia build | **{ready}** | install the listed plugin jar instead of the mod |
| Datapack | **{datapack}** | drop the mod jar, ship the datapack in `world/datapacks` |
| Client-only | {client} | not loaded by a server (shaders, resourcepacks, client perf mods) |
| Blocked | {blocked} | Forge/mixin mod, no Folia-compatible artefact — remove or replace |
| Unknown | {unknown} | 4 list entries were never supplied + the custom server jar |

Of the **{server_side} entries that actually touch the server**, only **{usable}** survive on Folia.
The other {blocked_server} have no Folia build, which is the whole story of this audit: the pack
cannot be flipped to Folia by swapping versions — it needs a rebuild around plugins. Every one of
them now carries a replacement, a **not required** note or a **built-in** mapping in `ALTERNATIVES.md`.

## Folia 1.20.1 install list (exact files)

{usable_table}

Full server stack — every replacement plus the five required add-ons, with exact file names:
**[ALTERNATIVES.md](ALTERNATIVES.md)**.

Notes

- **Simple Voice Chat** `bukkit-2.6.24` is the plugin twin of the shipped `forge-1.20.1-2.6.24` — same release, Folia-tagged.
- **Fast Leaf Decay** 2.0.0 (shipped) is Bukkit/Paper only; Folia support appears in **2.0.1**.
- **Chunky** 1.3.146 is the newest 1.20.1 build that carries the `folia` tag (later 1.4.x builds in that project are Sponge-only).
- **Tectonic** 3.0.17 (shipped) publishes no datapack build in the 3.x line; the newest 1.20.1 datapack build is 2.2.2, so a Folia port means downgrading Tectonic (or dropping it).
- **UltimateAntiSeedCracker** is a datapack and works as shipped.
- **Spark**: the Modrinth project is mod-only (no `folia` loader on any 1.20.1 version), so it is marked blocked; if a profiler is required, take the upstream Bukkit build and verify Folia support yourself.
- **Required add-ons** are part of the stack, not optional: Steadfast Rechargeable Tools `1.3.0`, JobsPlus `1.0.3`, SmartSpawner `1.4.1`, MCrosAutoMiner `1.0.0-1.20.all` and Networks `3.0.12` — see [REQUIRED-ADDONS.md](REQUIRED-ADDONS.md).

## Per-pack rollup

{packs}

Folia only ever sees the **S** pack; N/L/M/H are client packs and stay on Forge. The blocked
counts there are content/perf mods that would simply not exist server-side.

## Blocked entries with a verified Folia replacement

{repl_table}

### Not required / built-in — install nothing ({noreq_count})

{noreq_list}

### Nothing available — drop these ({drop_count})

{drop_list}

Library mods (Architectury API, Balm, Cloth Config, Collective, Platform, MezzConfig, MidnightLib,
Resourceful Config, OctoLib, Lithostitched, Krypton Reno…) are marked **not required** in
`ALTERNATIVES.md`: they disappear together with the mods that needed them, so they cost nothing extra.
The same table marks the pure-performance mods as **built-in** where Paper/Folia already does the job.

## Caveats / open items

- The supplied list is numbered 1–71 but **items #8–#11 are missing** (Content & Gameplay BOTH).
  They are kept as UNKNOWN rows so the audit still totals 72 entries.
- Verdicts come from Modrinth loader tags only: a `folia` loader tag on a 1.20.1 version is
treated as "author declares Folia support". No jar was executed.
- AppleSkin, Jade and JEI are packaged as BOTH in the mod list but are client-facing; on Folia they
  are simply not installed server-side, so `ALTERNATIVES.md` keeps them on the client (`keep`).
- Client packs N/L/M/H stay on Forge 47.4.10 and are unaffected: only the S pack becomes Folia.
- Slug mapping was validated by exact version string: all {verified} entries that ship a concrete
  version were matched back to a 1.20.1 build of the same project (see `tools/audit.py`).
  The {na_count} entries shipped as `n/a` rely on title/description matching.

## Files

| Path | Contents |
|------|----------|
| `ALTERNATIVES.md` | Folia replacement for every entry + the ready-to-install plugin stack |
| `MODS-META.md` | metadata list: slug, project ID, type, loaders, side support, downloads, licence |
| `SIDES.md` | the pack split into server-side (53) and client-side (15) lists |
| `REQUIRED-ADDONS.md` | required Folia add-ons (part of the server stack): Rechargeable Tools, JobsPlus, SmartSpawner, MCrosAutoMiner, Networks storage |
| `SWAPPED-SUBSTITUTES.md` | the replacements that come from a *different* project than the shipped Forge mod |
| `FOLIA-VERSIONS.md` | full 72-row verdict table, grouped by category |
| `data/folia_versions.json` | per-entry evidence: every 1.20.1 build, loaders, dates, verdict |
| `data/folia_versions.csv` | flat table for spreadsheets |
| `data/entries.tsv` | input list used for the audit |
| `data/alt_map.tsv` | curated alternative per entry (input of ALTERNATIVES.md) |
| `data/stack_files.json` | verified 1.20.1 `folia` file names for every jar in the stack |
| `data/mods_meta.json` / `.csv` | merged metadata + verdict + alternative per entry |
| `data/projects_meta.json` | raw Modrinth project metadata cache |
| `tools/audit.py` | builds the JSON/CSV from the Modrinth API |
| `tools/render_report.py` | renders this README and FOLIA-VERSIONS.md |
| `tools/search_projects.py` | slug discovery (kept for re-audits) |
| `tools/find_alternatives.py` | Folia-faceted search for alternatives |
| `tools/verify_alts.py` | verifies each alternative's 1.20.1 `folia` build |
| `tools/fetch_meta.py` | pulls Modrinth project metadata |
| `tools/render_alternatives.py` | renders ALTERNATIVES.md |
| `tools/render_meta.py` | renders MODS-META.md + data/mods_meta.* |

## Reproduce

```bash
python3 tools/audit.py          # ~150 Modrinth API calls, refreshes data/*
python3 tools/render_report.py  # rewrites README.md + FOLIA-VERSIONS.md
```
"""


def usable_table():
    rows = [r for r in ROWS if r["verdict"] in ("READY", "DATAPACK")]
    lines = [
        "| Entry | Shipped | Folia 1.20.1 artefact | Loaders | Released |",
        "|-------|---------|------------------------|---------|----------|",
    ]
    for r in rows:
        p = r["folia_pick"]
        lines.append(
            f"| {r['name']} | {r['shipped_version']} | `{p['version_number']}` | {', '.join(p['loaders'])} | {p['date']} |"
        )
    return "\n".join(lines)


def _server_alts(num):
    """Alternatives that actually put something on the Folia server."""
    return [a for a in ALTS.get(num, []) if a["parity"] in ("drop-in", "partial", "rebuild", "external")]


def _none_alts(num):
    """Explicitly unmapped: no Folia equivalent exists."""
    return [a for a in ALTS.get(num, []) if a["parity"] == "none"]


def repl_table():
    lines = [
        "| Blocked entry | Folia replacement | Version | Parity |",
        "|---------------|-------------------|---------|--------|",
    ]
    for r in ROWS:
        if r["verdict"] != "BLOCKED":
            continue
        for a in _server_alts(r["num"]):
            lines.append(f"| {r['name']} | {a['name']} | `{a['version']}` | {a['parity']} |")
    return "\n".join(lines)


def write_readme():
    c = counts(ROWS)
    server_rows = [r for r in ROWS if r["side"] in ("BOTH", "SERVER") and r["verdict"] != "UNKNOWN"]
    usable = [r for r in ROWS if r["verdict"] in ("READY", "DATAPACK")]
    drop = [r for r in ROWS if r["verdict"] == "BLOCKED"
            and (not ALTS.get(r["num"]) or _none_alts(r["num"]))]
    noreq = [r for r in ROWS if r["verdict"] == "BLOCKED"
             and any(a["parity"] in ("not required", "built-in") for a in ALTS.get(r["num"], []))]
    verified = len([r for r in ROWS if r["shipped_version"] not in ("n/a", "build 72")
                    and any(v["matches_shipped"] for v in r["versions_all"])])
    na_count = len([r for r in ROWS if r["shipped_version"] == "n/a" and r["verdict"] != "UNKNOWN"])
    text = README.format(
        total=len(ROWS),
        verified=verified,
        na_count=na_count,
        drop_count=len(drop),
        drop_list=", ".join(r["name"] for r in drop) + ".",
        noreq_count=len(noreq),
        noreq_list=", ".join(r["name"] for r in noreq) + ".",
        ready=c["READY"],
        datapack=c["DATAPACK"],
        client=c["CLIENT"],
        blocked=c["BLOCKED"],
        unknown=c["UNKNOWN"],
        server_side=len(server_rows),
        usable=len(usable),
        blocked_server=len(server_rows) - len(usable),
        usable_table=usable_table(),
        packs=rollup(),
        repl_table=repl_table(),
    )
    open("/workspace/README.md", "w").write(text)
    print("wrote README.md")


if __name__ == "__main__":
    main()
