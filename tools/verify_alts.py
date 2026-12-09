#!/usr/bin/env python3
"""Verify each curated Folia alternative exists for 1.20.1 with a folia-tagged build."""
import json, sys, time, urllib.parse, urllib.request

API = "https://api.modrinth.com/v2"
UA = {"User-Agent": "une-folia-audit/1.0 (github.com/bonnieruneltd-lang/Folia-Mods)"}
CURATED = {
    "Banners (Talhanations)": "flagsh",
    "ChainVein": "veinminer",
    "Waystones": "huskhomes",
    "TPA Teleport": "huskhomes",
    "TPA Teleport (alt)": "tpa.66666",
    "Just Player Heads": "simple-player-heads",
    "Timber Strike (plugin)": "treechopperultra",
    "AntiXray": "orebfuscator",
    "AntiXray (alt)": "antyxray",
    "Combatlog": "eternalcombat",
    "Combatlog (alt)": "thesimplecombatlog",
    "Shinoyuki-BetterAutoSave": "autosaveall",
    "Beautified Chat [Server]": "lpc-chat",
    "Beautified Chat (alt)": "carbon",
    "Clumps": "zitemstacker",
    "Walking Horses": "roadspeedmounts",
    "AI Improvements": "smart-optimizer",
    "Epic Knights": "rp-engine",
    "Siege Weapons": "executableitems",
    "Canary": "perfobooster",
    "FerriteCore": "masteroptimizer",
    "Krypton Reno": "modernnetworking",
    "Mobtimizations": "smart-optimizer",
    "ModernFix": "lagfixer",
    "Packet Fixer (lib)": "packetevents",
    "Saturn": "nolag-ultimate",
    "Async Locator": "chunkmanager",
    "Get It Together, Drops!": "starstacker",
    "Radium": "tickflow",
    "ServerCore": "optimizationforlb",
    "Simple Voice Chat": "simple-voice-chat",
    "Fast Leaf Decay": "fast-leaf-decay",
    "Chunky": "chunky",
    "Steadfast Rechargeable Tools": "steadfast-rechargeable-tools",
    "JobsPlus": "jobs-plus",
    "SmartSpawner": "smartspawner",
    "MCrosAutoMiner": "mcrosautominer",
    "Networks": "networks",
}


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode())


def main():
    out = {}
    for entry, slug in CURATED.items():
        rec = {"slug": slug}
        try:
            proj = get(f"{API}/project/{slug}")
            rec.update(title=proj["title"], type=proj["project_type"], dl=proj["downloads"],
                       desc=proj["description"].strip().replace("\n", " ")[:160],
                       url=f"https://modrinth.com/{proj['project_type']}/{slug}")
        except Exception as exc:  # noqa: BLE001
            rec["error"] = str(exc)
        try:
            q = urllib.parse.urlencode({"game_versions": json.dumps(["1.20.1"])})
            vs = [v for v in get(f"{API}/project/{slug}/version?{q}") if "folia" in v["loaders"]]
            if vs:
                v = vs[0]
                rec.update(version=v["version_number"], loaders=v["loaders"], date=v["date_published"][:10],
                           file=v["files"][0]["filename"], file_url=v["files"][0]["url"])
        except Exception as exc:  # noqa: BLE001
            rec["error"] = rec.get("error", "") + f" / versions: {exc}"
        out[entry] = rec
        print(f"== {entry} -> {slug}")
        print(f"   {rec.get('title')} [{rec.get('type')}] dl={rec.get('dl')} | {rec.get('desc')}")
        print(f"   1.20.1 folia: {rec.get('version')} {rec.get('loaders')} {rec.get('date')} file={rec.get('file')}")
        sys.stdout.flush()
        time.sleep(0.12)
    json.dump(out, open("/workspace/data/alts_verified.json", "w"), indent=2)


if __name__ == "__main__":
    sys.exit(main())
