#!/usr/bin/env python3
"""Find Folia-compatible (1.20.1) resource-harvesting plugins/mods on Modrinth."""
import json, sys, time, urllib.parse, urllib.request

API = "https://api.modrinth.com/v2"
UA = {"User-Agent": "une-folia-audit/1.0 (github.com/bonnieruneltd-lang/Folia-Mods)"}
QUERIES = [
    "vein miner", "timber tree feller", "tree chopper", "right click harvest",
    "auto farm harvester", "harvest crops", "sickle", "excavation",
    "ore generator", "cobblestone generator", "quarry", "mining drill",
    "fishing auto", "fish trap", "lumberjack", "custom enchant",
    "mcmmo", "jobs", "double drops", "auto smelt",
    "resource generator", "mob farm", "sugarcane farm", "crop hopper",
]


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode())


def search(q):
    facets = json.dumps([["categories:folia"], ["versions:1.20.1"]])
    return get(f"{API}/search?" + urllib.parse.urlencode({"query": q, "limit": 6, "facets": facets}))["hits"]


def folia(slug):
    q = urllib.parse.urlencode({"game_versions": json.dumps(["1.20.1"])})
    return [v for v in get(f"{API}/project/{slug}/version?{q}") if "folia" in v["loaders"]]


def main():
    seen = {}
    for q in QUERIES:
        try:
            hits = search(q)
        except Exception as exc:  # noqa: BLE001
            print(f"ERR {q}: {exc}")
            continue
        for h in hits:
            seen.setdefault(h["slug"], {"hit": h, "queries": set()})["queries"].add(q)
        time.sleep(0.12)
    out = []
    for slug, rec in seen.items():
        try:
            fv = folia(slug)
        except Exception:  # noqa: BLE001
            fv = []
        time.sleep(0.08)
        if not fv:
            continue
        h = rec["hit"]
        try:
            proj = get(f"{API}/project/{slug}")
            desc = proj["description"].strip().replace("\n", " ")
            cats = proj["categories"]
        except Exception:  # noqa: BLE001
            desc, cats = "", []
        time.sleep(0.08)
        out.append({"slug": slug, "title": h["title"], "type": h["project_type"],
                    "downloads": h["downloads"], "desc": desc,
                    "version": fv[0]["version_number"], "date": fv[0]["date_published"][:10],
                    "loaders": fv[0]["loaders"], "file": fv[0]["files"][0]["filename"],
                    "categories": cats, "queries": sorted(rec["queries"]),
                    "url": f"https://modrinth.com/{h['project_type']}/{slug}"})
    out.sort(key=lambda c: -c["downloads"])
    json.dump(out, open("/workspace/data/harvest_candidates.json", "w"), indent=2)
    for c in out:
        print(f"{c['slug']:<30} {c['title'][:32]:<33} dl={c['downloads']:<9} {c['version']:<20} {c['date']}  {c['desc'][:95]}")
    print(f"\n{len(out)} candidates with a 1.20.1 folia build")


if __name__ == "__main__":
    sys.exit(main())
