#!/usr/bin/env python3
"""Fetch Modrinth project metadata for every shipped mod and every alternative."""
import json, sys, time, urllib.request

API = "https://api.modrinth.com/v2"
UA = {"User-Agent": "une-folia-audit/1.0 (github.com/bonnieruneltd-lang/Folia-Mods)"}
FIELDS = ("id slug title description project_type loaders client_side server_side downloads "
          "followers license source_url wiki_url issues_url game_versions categories published updated").split()


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode())


def slugs():
    out = []
    for r in json.load(open("/workspace/data/folia_versions.json")):
        if r["slug"]:
            out.append(r["slug"])
    for line in open("/workspace/data/alt_map.tsv"):
        parts = line.rstrip("\n").split("\t")
        if len(parts) >= 4 and parts[3]:
            out.append(parts[3])
    seen, uniq = set(), []
    for s in out:
        if s not in seen:
            seen.add(s)
            uniq.append(s)
    return uniq


def main():
    meta = {}
    try:
        meta = json.load(open("/workspace/data/projects_meta.json"))
    except FileNotFoundError:
        pass
    todo = [s for s in slugs() if s not in meta]
    print(f"{len(todo)} slugs to fetch")
    for slug in todo:
        try:
            p = get(f"{API}/project/{slug}")
        except Exception as exc:  # noqa: BLE001
            print(f"  ERR {slug}: {exc}")
            continue
        rec = {k: p.get(k) for k in FIELDS}
        rec["license"] = (p.get("license") or {}).get("id")
        rec["game_versions_count"] = len(p.get("game_versions") or [])
        rec["game_versions"] = (p.get("game_versions") or [])[:6]
        meta[slug] = rec
        print(f"  {slug:<28} {rec['title'][:30]:<31} {rec['project_type']:<12} "
              f"dl={rec['downloads']:<10} {rec['license']}")
        sys.stdout.flush()
        time.sleep(0.12)
    json.dump(meta, open("/workspace/data/projects_meta.json", "w"), indent=2)
    print(f"total {len(meta)} projects")


if __name__ == "__main__":
    sys.exit(main())
