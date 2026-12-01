#!/usr/bin/env python3
"""Search Modrinth for Folia-compatible (1.20.1) alternatives for each UNE entry."""
import json
import sys
import time
import urllib.parse
import urllib.request

API = "https://api.modrinth.com/v2"
UA = {"User-Agent": "une-folia-audit/1.0 (github.com/bonnieruneltd-lang/Folia-Mods)"}
QUERIES = [
    ("Banners (Talhanations)", ["banner"]),
    ("ChainVein", ["vein miner", "veinminer"]),
    ("Epic Knights: Armor and Weapons", ["knights armor", "medieval armor"]),
    ("Siege Weapons", ["siege weapons", "catapult"]),
    ("Walking Horses", ["walking horses", "horse travel"]),
    ("Waystones", ["waystone", "waypoints teleport"]),
    ("Darceno's Minecarts", ["minecart"]),
    ("Lithostitched", ["worldgen library"]),
    ("Tectonic", ["tectonic", "terrain generation"]),
    ("AppleSkin", ["hunger hud", "food info"]),
    ("Jade", ["block info", "waila"]),
    ("Just Enough Items (JEI)", ["recipe viewer"]),
    ("Canary", ["canary", "chunk ticking"]),
    ("Clumps", ["clumps", "item stacking"]),
    ("FerriteCore", ["memory usage"]),
    ("Krypton Reno", ["network optimization"]),
    ("Memory Leak Fix", ["memory leak"]),
    ("Mobtimizations", ["mob optimization", "entity ai"]),
    ("ModernFix", ["modernfix"]),
    ("Not Enough Recipe Book [NERB]", ["recipe book"]),
    ("Packet Fixer", ["packet"]),
    ("Saturn", ["saturn", "garbage collector"]),
    ("Spark", ["spark profiler"]),
    ("Starlight (Forge)", ["lighting engine", "starlight"]),
    ("AI Improvements", ["mob ai"]),
    ("Async Locator", ["locator bar", "explorer map"]),
    ("Get It Together, Drops!", ["item drops merge"]),
    ("Ksyxis", ["spawn chunks"]),
    ("Noisium", ["worldgen noise"]),
    ("Radium", ["radium"]),
    ("ServerCore", ["servercore"]),
    ("Shinoyuki-BetterAutoSave", ["autosave"]),
    ("Structure Layout Optimizer", ["structure layout"]),
    ("Beautified Chat [Server]", ["chat format"]),
    ("Combatlog", ["combat log", "anti logout"]),
    ("TPA Teleport", ["tpa"]),
    ("AntiXray", ["anti xray", "ore obfuscator"]),
    ("UltimateAntiSeedCracker", ["seed"]),
    ("BadOptimizations", ["badoptimizations"]),
]


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode())


def search(query):
    facets = json.dumps([["categories:folia"], ["versions:1.20.1"]])
    q = urllib.parse.urlencode({"query": query, "limit": 6, "facets": facets})
    return get(f"{API}/search?{q}")["hits"]


def folia_versions(slug):
    q = urllib.parse.urlencode({"game_versions": json.dumps(["1.20.1"])})
    vs = get(f"{API}/project/{slug}/version?{q}")
    return [v for v in vs if "folia" in v["loaders"]]


def main():
    out = {}
    for entry, queries in QUERIES:
        seen = {}
        for query in queries:
            for hit in search(query):
                seen.setdefault(hit["slug"], hit)
            time.sleep(0.1)
        cands = []
        for slug, hit in seen.items():
            try:
                fv = folia_versions(slug)
            except Exception:  # noqa: BLE001
                fv = []
            time.sleep(0.08)
            if not fv:
                continue
            cands.append({
                "slug": slug,
                "title": hit["title"],
                "downloads": hit["downloads"],
                "type": hit["project_type"],
                "folia_version": fv[0]["version_number"],
                "date": fv[0]["date_published"][:10],
                "loaders": fv[0]["loaders"],
                "url": f"https://modrinth.com/{hit['project_type']}/{slug}",
            })
        cands.sort(key=lambda c: -c["downloads"])
        out[entry] = cands
        print(f"== {entry}")
        for c in cands[:5]:
            print(f"   {c['slug']:<28} {c['title'][:34]:<35} dl={c['downloads']:<9} {c['folia_version']:<18} {c['date']}")
        if not cands:
            print("   (no folia-tagged 1.20.1 project found)")
        sys.stdout.flush()
    json.dump(out, open("/workspace/data/alternatives_raw.json", "w"), indent=2)


if __name__ == "__main__":
    sys.exit(main())
