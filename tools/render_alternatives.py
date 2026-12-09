#!/usr/bin/env python3
"""Render ALTERNATIVES.md: one Folia-compatible replacement per UNE entry."""
import json

ROWS = json.load(open("/workspace/data/folia_versions.json"))
STACK_FILES = json.load(open("/workspace/data/stack_files.json"))
ADDONS = json.load(open("/workspace/data/required_addons.json"))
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
**rebuild** (content must be re-authored) \u00b7 **built-in** (Folia already does it) \u00b7 **not required**
(library mod with no Folia equivalent \u2014 nothing to install) \u00b7 **keep** (client-side,
no server change) \u00b7 **external** (upstream jar, not on Modrinth) \u00b7 **none** (no equivalent, drop it).

"""

def stack():
    """Build the install list from the curated map + verified file names."""
    plugins = {}
    datapacks = {}
    for a in ALTS:
        if a["slug"] not in STACK_FILES or a["name"] == "none":
            continue
        bucket = datapacks if a["kind"] == "datapack" else plugins
        rec = bucket.setdefault(a["slug"], {"name": a["name"], "was": []})
        rec["was"].append(a["entry"])
    lines = ["## Folia 1.20.1 server stack for this pack", "",
             "Every jar below is a 1.20.1 build with the `folia` loader tag on Modrinth. The add-ons at the",
             "end of `plugins/` are **required** — they are part of the stack, not optional extras.", "",
             "```", "plugins/"]
    for slug in sorted(plugins, key=lambda s: plugins[s]["name"].lower()):
        rec = plugins[slug]
        was = [e for e in rec["was"] if e not in rec["name"]]
        suffix = f"  (was {', '.join(was)})" if was else ""
        lines.append(f"  {STACK_FILES[slug]['file']:<38} {rec['name']}{suffix}")
    lines.append("")
    lines.append("  # required add-ons — part of the stack, not optional")
    for slug in sorted(ADDONS, key=lambda s: ADDONS[s]["title"].lower()):
        a = ADDONS[slug]
        lines.append(f"  {a['file']:<38} {a['title']}")
    lines.append("")
    lines.append("world/datapacks/")
    for slug in sorted(datapacks, key=lambda s: datapacks[s]["name"].lower()):
        rec = datapacks[slug]
        was = [e for e in rec["was"] if e not in rec["name"]]
        suffix = f"  (was {', '.join(was)})" if was else ""
        lines.append(f"  {STACK_FILES[slug]['file']:<38} {rec['name']}{suffix}")
    lines += ["```", "", "## Required add-ons (part of the stack)", "",
              "These five are promoted from optional to required: the Folia build installs them alongside the",
              "1:1 replacements. All are 1.20.1 builds tagged `folia` on Modrinth.", "",
              "| Add-on | Version | File | What it adds |", "|--------|---------|------|--------------|"]
    for slug in sorted(ADDONS, key=lambda s: ADDONS[s]["title"].lower()):
        a = ADDONS[slug]
        lines.append(f"| [{a['title']}]({a['url']}) | `{a['version']}` | `{a['file']}` | "
                     f"{a['desc'].split(' - ')[0].rstrip('.')} |")
    lines.append("")
    return "\n".join(lines)


def main():
    header = ("| # | Shipped entry | Folia alternative | Kind | Parity | Notes |\n"
              "|---|---------------|-------------------|------|--------|-------|")
    parts = [HEAD, stack(), "## Per-entry mapping\n",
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
