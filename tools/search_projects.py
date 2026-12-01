#!/usr/bin/env python3
"""Search Modrinth for each entry of the UNE modpack list and print candidate projects."""
import json
import sys
import time
import urllib.parse
import urllib.request

API = "https://api.modrinth.com/v2"
UA = {"User-Agent": "une-folia-audit/1.0 (github.com/bonnieruneltd-lang/Folia-Mods)"}

ENTRIES = [
    ("Talhanations Banners", "mod"),
    ("ChainVein", "mod"),
    ("Epic Knights: Armor and Weapons", "mod"),
    ("Siege Weapons", "mod"),
    ("Simple Voice Chat", "mod"),
    ("Walking Horses", "mod"),
    ("Waystones", "mod"),
    ("Darceno's Minecarts", "mod"),
    ("Just Player Heads", "mod"),
    ("Timber Strike", "mod"),
    ("Lithostitched", "mod"),
    ("Tectonic", "mod"),
    ("AppleSkin", "mod"),
    ("Architectury API", "mod"),
    ("Balm", "mod"),
    ("Cloth Config API", "mod"),
    ("Collective", "mod"),
    ("Jade", "mod"),
    ("Just Enough Items", "mod"),
    ("MezzConfig", "mod"),
    ("Platform", "mod"),
    ("Fast Leaf Decay", "mod"),
    ("Canary", "mod"),
    ("Clumps", "mod"),
    ("FerriteCore", "mod"),
    ("Krypton Reno", "mod"),
    ("Memory Leak Fix", "mod"),
    ("MidnightLib", "mod"),
    ("Mobtimizations", "mod"),
    ("ModernFix", "mod"),
    ("Not Enough Recipe Book", "mod"),
    ("Packet Fixer", "mod"),
    ("Resourceful Config", "mod"),
    ("Saturn", "mod"),
    ("OctoLib", "mod"),
    ("Spark", "mod"),
    ("Starlight", "mod"),
    ("AI Improvements", "mod"),
    ("Async Locator", "mod"),
    ("Get It Together, Drops!", "mod"),
    ("Ksyxis", "mod"),
    ("Noisium", "mod"),
    ("Radium", "mod"),
    ("ServerCore", "mod"),
    ("BetterAutoSave", "mod"),
    ("Structure Layout Optimizer", "mod"),
    ("Anti Cords Leaker", "resourcepack"),
    ("BadOptimizations", "mod"),
    ("BSL Shaders", "shader"),
    ("Complementary Reimagined", "shader"),
    ("Cull Leaves", "mod"),
    ("Dynamic FPS", "mod"),
    ("Embeddium", "mod"),
    ("Entity Culling", "mod"),
    ("ImmediatelyFast", "mod"),
    ("Kerria", "mod"),
    ("Optimized Block Entities", "mod"),
    ("Oculus", "mod"),
    ("Remove Reloading Screen", "mod"),
    ("Embeddium Extra", "mod"),
    ("Sildur's Vibrant Shaders", "shader"),
    ("Chunky", "mod"),
    ("AntiXray", "mod"),
    ("Beautified Chat Server", "mod"),
    ("Combatlog", "mod"),
    ("TPA Teleport", "mod"),
    ("UltimateAntiSeedCracker", "datapack"),
]


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=45) as resp:
        return json.loads(resp.read().decode())


def search(query, limit=6):
    params = {"query": query, "limit": limit}
    url = f"{API}/search?" + urllib.parse.urlencode(params)
    return get(url)["hits"]


def main():
    out = {}
    for name, ptype in ENTRIES:
        hits = search(name)
        out[name] = [
            {
                "slug": h["slug"],
                "title": h["title"],
                "type": h["project_type"],
                "downloads": h["downloads"],
                "loaders": sorted(h.get("categories", [])),
            }
            for h in hits
        ]
        print(f"== {name} [{ptype}]")
        for h in out[name][:6]:
            print(f"   {h['slug']:<40} {h['title'][:40]:<42} {h['type']:<12} dl={h['downloads']:<9} {h['loaders']}")
        time.sleep(0.15)
    with open("/workspace/data/candidates.json", "w") as fh:
        json.dump(out, fh, indent=2)


if __name__ == "__main__":
    sys.exit(main())
