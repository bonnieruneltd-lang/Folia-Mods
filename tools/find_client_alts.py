#!/usr/bin/env python3
"""Fabric/vanilla-side equivalents for the client entries + extra server searches."""
import json, sys, time, urllib.parse, urllib.request

API = "https://api.modrinth.com/v2"
UA = {"User-Agent": "une-folia-audit/1.0 (github.com/bonnieruneltd-lang/Folia-Mods)"}

CLIENT_MAP = [
    ("Anti Cords Leaker", "anti-cords-leaker"),
    ("BSL Shaders", "bsl-shaders"),
    ("Complementary Reimagined", "complementary-reimagined"),
    ("Sildur's Vibrant Shaders", "sildurs-vibrant-shaders"),
    ("Cull Leaves", "cull-leaves"),
    ("Dynamic FPS", "dynamic-fps"),
    ("Embeddium", "sodium"),
    ("Entity Culling", "entityculling"),
    ("ImmediatelyFast", "immediatelyfast"),
    ("Kerria", "kerria-opt"),
    ("Optimized Block Entities", "obe"),
    ("Oculus", "iris"),
    ("Remove Reloading Screen", "rrls"),
    ("Embeddium Extra", "sodium-extra"),
    ("BadOptimizations", "badoptimizations"),
    ("AppleSkin", "appleskin"),
    ("Jade", "jade"),
    ("Just Enough Items", "jei"),
    ("Cloth Config", "cloth-config"),
    ("Architectury", "architectury-api"),
    ("Balm", "balm"),
    ("MidnightLib", "midnightlib"),
    ("MezzConfig", "mezzconfig"),
    ("Resourceful Config", "resourceful-config"),
    ("Packet Fixer", "packet-fixer"),
    ("ModernFix", "modernfix"),
    ("FerriteCore", "ferrite-core"),
    ("Memory Leak Fix", "memoryleakfix"),
    ("Starlight", "starlight"),
    ("ImmediatelyFast", "immediatelyfast"),
]

EXTRA_SEARCH = [
    ("Waystones", ["homes", "warp", "teleport"]),
    ("Walking Horses", ["speed horses", "horse"]),
    ("Clumps", ["stacker", "item merge"]),
    ("Epic Knights", ["nexo", "custom items", "itemsadder"]),
    ("Spark", ["profiler"]),
    ("Structure Layout Optimizer", ["chunk optimization", "region"]),
    ("Async Locator", ["seed locate", "chunk load"]),
    ("Ksyxis", ["performance"]),
]


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode())


def versions(slug, loader=None):
    params = {"game_versions": json.dumps(["1.20.1"])}
    if loader:
        params["loaders"] = json.dumps([loader])
    q = urllib.parse.urlencode(params)
    return get(f"{API}/project/{slug}/version?{q}")


def main():
    client = {}
    for name, slug in CLIENT_MAP:
        try:
            vs = versions(slug, "fabric")
        except Exception as exc:  # noqa: BLE001
            client[name] = {"slug": slug, "error": str(exc)}
            print(f"{name:<24} {slug:<22} ERR {exc}")
            continue
        if vs:
            client[name] = {"slug": slug, "version": vs[0]["version_number"], "date": vs[0]["date_published"][:10],
                            "url": f"https://modrinth.com/mod/{slug}"}
            print(f"{name:<24} {slug:<22} fabric {vs[0]['version_number']:<24} {vs[0]['date_published'][:10]}")
        else:
            client[name] = {"slug": slug, "version": None}
            print(f"{name:<24} {slug:<22} no fabric 1.20.1 build")
        time.sleep(0.1)
    json.dump(client, open("/workspace/data/client_alts.json", "w"), indent=2)

    extra = {}
    for entry, queries in EXTRA_SEARCH:
        seen = {}
        for qq in queries:
            facets = json.dumps([["categories:folia"], ["versions:1.20.1"]])
            q = urllib.parse.urlencode({"query": qq, "limit": 5, "facets": facets})
            for hit in get(f"{API}/search?{q}")["hits"]:
                seen.setdefault(hit["slug"], hit)
            time.sleep(0.1)
        print(f"== {entry}")
        hits = []
        for slug, hit in seen.items():
            try:
                fv = [v for v in versions(slug) if "folia" in v["loaders"]]
            except Exception:  # noqa: BLE001
                fv = []
            time.sleep(0.08)
            if fv:
                hits.append((hit["downloads"], slug, hit["title"], fv[0]["version_number"], fv[0]["date_published"][:10]))
        hits.sort(reverse=True)
        extra[entry] = hits
        for h in hits[:6]:
            print(f"   {h[1]:<30} {h[2][:32]:<33} dl={h[0]:<9} {h[3]:<20} {h[4]}")
        if not hits:
            print("   (none)")
        sys.stdout.flush()
    json.dump(extra, open("/workspace/data/alternatives_extra.json", "w"), indent=2)


if __name__ == "__main__":
    sys.exit(main())
