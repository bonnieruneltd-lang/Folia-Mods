#!/usr/bin/env python3
"""Render SIDES.md: the pack split into server-side and client-side lists."""
import json

ROWS = json.load(open("/workspace/data/mods_meta.json"))
SIDE_LABEL = {"required": "req", "optional": "opt", "unsupported": "unsup", "unknown": "?", "": "-"}


def mr(r):
    c = SIDE_LABEL.get(r["client_side"] or "", r["client_side"] or "-")
    s = SIDE_LABEL.get(r["server_side"] or "", r["server_side"] or "-")
    return f"{c}/{s}"


def row(r):
    folia = r["folia_verdict"] + (f" `{r['folia_version']}`" if r["folia_version"] else "")
    alt = r["alternative"] or "\u2014"
    return (f"| {r['num']} | {r['name']} | {r['shipped_version']} | {r['packs']} | {mr(r)} | "
            f"{folia} | {alt} |")


HEAD = ("| # | Mod | Shipped | Packs | MR C/S | Folia 1.20.1 | Folia alternative |\n"
        "|---|-----|---------|-------|--------|-------------|-------------------|")


def table(rows):
    return HEAD + "\n" + "\n".join(row(r) for r in rows)


def bucket():
    server_only, both, client, unknown = [], [], [], []
    for r in ROWS:
        if r["num"] in (8, 9, 10, 11):
            unknown.append(r)
        elif r["side"] == "CLIENT":
            client.append(r)
        elif r["side"] == "SERVER":
            server_only.append(r)
        else:
            both.append(r)
    return server_only, both, client, unknown


def main():
    server_only, both, client, unknown = bucket()
    server_total = len(server_only) + len(both)
    libs = [r for r in both if r["kind"] == "mod" and r["name"] in
            ("Architectury API", "Balm", "Cloth Config API", "Collective", "MezzConfig", "Platform",
             "MidnightLib", "Resourceful Config", "ShatterLib / OctoLib", "Lithostitched")]
    parts = [f"""# UNE Modpack \u2014 server-side vs client-side

Two sources are shown for every mod: the pack's own flag (`Side` in the mod list: SERVER, BOTH,
CLIENT) and Modrinth's declared `client_side`/`server_side` (req = required, opt = optional,
unsup = unsupported). Where they disagree the Modrinth value wins for deployment, because it is the
author's declaration of what the jar actually does.

- **{server_total} server-side entries** \u2014 {len(server_only)} server-only + {len(both)} packaged for both sides
- **{len(client)} client-side entries** \u2014 3 shaders, 1 resource pack, {len(client)-4} client mods
- **{len(unknown)} unclassifiable** \u2014 list entries #8\u2013#11 were never supplied

In the Folia table only the **S** pack matters: everything below that says CLIENT-ONLY or that has
`unsup` in the server column never reaches the server, and of the server-side entries only those with
a `folia` build (READY / DATAPACK) can be installed \u2014 the rest are replaced per `ALTERNATIVES.md`.

## 1. Server side \u2014 {server_total} entries
"""]
    parts.append(f"\n### 1a. Server-only (pack flag SERVER) \u2014 {len(server_only)} entries\n")
    parts.append(table(server_only))
    parts.append(f"\n### 1b. Packaged for both sides (pack flag BOTH) \u2014 {len(both)} entries\n")
    parts.append("Sub-groups inside this list: required on both sides (content mods), optional on both\n"
                 "(perf/QoL \u2014 the server copy is what matters), and libraries that are only there to\n"
                 f"satisfy Forge dependencies ({len(libs)} of them: " +
                 ", ".join(r["name"] for r in libs) + ").\n")
    parts.append(table(both))
    parts.append(f"\n## 2. Client side \u2014 {len(client)} entries\n")
    parts.append("Never installed on a server (`server_side = unsupported` for all of them). A Forge\n"
                 "client still connects to a Folia server, so these keep working; the Fabric twin is\n"
                 "listed for a Fabric client.\n")
    parts.append(table(client))
    parts.append(f"\n## 3. Unclassifiable \u2014 {len(unknown)} entries\n")
    parts.append("The supplied list jumps from #7 to #12; these four Content & Gameplay BOTH entries\n"
                 "were never provided. They are almost certainly server-side content mods.\n")
    parts.append(table(unknown))
    open("/workspace/SIDES.md", "w").write("\n".join(parts) + "\n")
    print(f"wrote SIDES.md: server {server_total} (only {len(server_only)} / both {len(both)}), "
          f"client {len(client)}, unknown {len(unknown)}")


if __name__ == "__main__":
    main()
