#!/usr/bin/env python3
"""Render ALTERNATIVES.md: one Folia-compatible replacement per UNE entry."""
import json

ROWS = json.load(open("/workspace/data/folia_versions.json"))
ALTS = []
for line in open("/workspace/data/alt_map.tsv"):
    if not line.strip():
        continue
    num, entry, name, slug, ver, kind, parity, note = line.rstrip("\n").split("\t")
    ALTS.append({"num": int(num), "entry": entry, "name": name, "slug": slug, "version": ver,
                 "kind": kind, "parity": parity, "note": note})

BY_NUM = {}
for a in ALTS:
    BY_NUM.setdefault(a["num"], []).append(a)

KIND = {
    "plugin": "Bukkit plugin (folia)",
    "datapack": "Datapack",
    "content-engine": "Plugin framework",
    "library": "\u2014",
    "client": "Client mod",
    "optimizer": "\u2014",
    "content": "\u2014",
    "server": "Server jar",
    "external": "Upstream plugin",
}


def alt_cell(alts):
    parts = []
    for a in alts:
        if a["name"] == "none":
            parts.append("\u2014")
            continue
        ver = f" `{a['version']}`" if a["version"] else ""
        if a["slug"] and a["kind"] != "server":
            kind = "datapack" if a["kind"] == "datapack" else "mod"
            parts.append(f"[{a['name']}](https://modrinth.com/{kind}/{a['slug']}){ver}")
        else:
            parts.append(f"{a['name']}{ver}")
    return "<br>".join(parts)


def table_rows():
    out = []
    for r in ROWS:
        alts = BY_NUM.get(r["num"], [])
        if not alts:
            if r["verdict"] == "UNKNOWN":
                out.append(f"| {r['num']} | {r['name']} | \u2014 | \u2014 | \u2014 | entry missing from the supplied list |")
            continue
        parities = sorted({a["parity"] for a in alts})
        kinds = sorted({KIND.get(a["kind"], "\u2014") for a in alts})
        notes = " ".join(a["note"] for a in alts)
        out.append(
            f"| {r['num']} | {r['name']} ({r['shipped_version']}) | {alt_cell(alts)} | "
            f"{', '.join(kinds)} | {', '.join(parities)} | {notes} |"
        )
    return "\n".join(out)


HEAD = """# UNE Modpack \u2192 Folia 1.20.1: a Folia replacement for every mod

**Purpose:** this document is the Folia alternative list \u2014 the repo is built for Folia, so every row
below is a Folia replacement, not a Forge version bump. The alternative is the Folia-compatible build
that replaces the Forge mod, with the exact 1.20.1 version that carries Modrinth's `folia` loader tag
(datapacks need no loader). Client-side entries stay as they are \u2014 a Forge client still connects to a
Folia server \u2014 and a Fabric twin is listed where one exists.

Parity: **drop-in** (install and configure) \u00b7 **partial** (core feature covered, behaviour differs) \u00b7
**rebuild** (content must be re-authored) \u00b7 **built-in** (Folia already does it) \u00b7 **keep** (client-side,
no server change) \u00b7 **external** (upstream jar, not on Modrinth) \u00b7 **none** (no equivalent, drop it).

"""

STACK = """## Folia 1.20.1 server stack for this pack

Every jar below is a 1.20.1 build with the `folia` loader tag on Modrinth:

```
plugins/
  voicechat-bukkit-2.6.24.jar           Simple Voice Chat    (was forge-1.20.1-2.6.24)
  veinminer-paper-2.4.2.jar             VeinMiner            (was ChainVein 4.3.0)
  HuskHomes-Paper-4.11.1.jar            HuskHomes            (was Waystones + TPA Teleport)
  TPA-4.0.2.jar                         TPA                  (optional bare /tpa)
  fast-leaf-decay-2.0.1.jar             Fast Leaf Decay      (was 2.0.0 - no Folia tag)
  Chunky-1.3.146.jar                    Chunky               (already in the pack)
  orebfuscator-bukkit-5.6.2.jar         Orebfuscator         (was AntiXray 1.4.6)
  SimpleCombatLog-2.6.1.jar             The Simple Combat Log(was Combatlog 2.8.5)
  simple-player-heads-plugin-1.2.1.jar  Simple Player Heads  (was Just Player Heads)
  TreeChopper-1.7.0.jar                 TreeChopperUltra     (was Timber Strike)
  zItemStacker-2.1.0.jar                zItemStacker         (was Clumps)
  AutoSaveAll-2.0.86-ALPHA.jar          AutoSaveAll          (was BetterAutoSave)
  LPC-4.4.0.jar                         LPC chat formatter   (was Beautified Chat)
  SmartOptimizer.jar                    Smart Optimizer      (was AI Improvements, partial)

world/datapacks/
  darcenos-minecarts-1.3.zip            Darceno's Minecarts  (same release, datapack build)
  timber-strike-3.0.zip                 Timber Strike        (datapack build)
  tectonic-2.2.2.zip                    Tectonic             (2.x line only)
  ultimateantiseedcracker-1.0.0.zip     UltimateAntiSeedCracker
```

"""


def main():
    header = ("| # | Shipped entry | Folia alternative | Kind | Parity | Notes |\n"
              "|---|---------------|-------------------|------|--------|-------|")
    parts = [HEAD, STACK, "## Per-entry mapping\n",
             header + "\n" + table_rows(),
             "\n## Totals\n"]
    counts = {}
    for r in ROWS:
        alts = BY_NUM.get(r["num"], [])
        key = ", ".join(sorted({a["parity"] for a in alts})) if alts else "unmapped"
        counts[key] = counts.get(key, 0) + 1
    parts.append("\n".join(f"- {k}: **{v}**" for k, v in sorted(counts.items(), key=lambda kv: -kv[1])))
    open("/workspace/ALTERNATIVES.md", "w").write("\n".join(parts) + "\n")
    print("wrote ALTERNATIVES.md")


if __name__ == "__main__":
    main()
