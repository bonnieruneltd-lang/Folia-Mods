# Recommended add-ons \u2014 more ways to harvest & generate resources (Folia 1.20.1)

Optional additions on top of the 1:1 replacements in `ALTERNATIVES.md`. Every row below is a **1.20.1
build carrying Modrinth's `folia` loader tag**, verified against the live API, with the exact file to
download.

## Featured (the three adds)

| Add-on | Version | File | What it adds | Download |
|--------|---------|------|--------------|----------|
| **Steadfast Rechargeable Tools** | `1.3.0` | `RechargeableTools-1.3.0-mc1.21.jar` | Vein miner + timber + 3x3 mining + tree felling + excavator + auto-harvest, all in one, driven by a charge-based economy | [Modrinth](https://modrinth.com/mod/steadfast-rechargeable-tools) |
| **JobsPlus** | `1.0.3` | `JobsPlus.jar` | Earn XP and money for mining / woodcutting / fishing / building; level up and prestige | [Modrinth](https://modrinth.com/mod/jobs-plus) |
| **Minecubes (generators)** | `2.1.0` | `MineCubes-2.1.0.jar` | 3D cube generator machines with GUI editor, AutoMine, Auto Smelt and virtual storage \u2014 the "resource generator" pick | [Modrinth](https://modrinth.com/mod/ocean-minecubes) |

Notes
- **Rechargeable Tools** ships a single `-mc1.21`-named jar that also lists 1.20.1 in its game versions
  (cross-version jar) \u2014 drop it in and smoke-test on your Folia 1.20.1 server before going live.
- **JobsPlus** is small/third-party (3.7k downloads); reward amounts and action hooks live in
  `plugins/JobsPlus/`. If you want a bigger jobs ecosystem later, `JobSystem` 1.1.5 and `xJobs` 1.0.2
  are the closest Folia-tagged alternates.
- **Minecubes** is the generator answer \u2014 generators you configure in a GUI that auto-mine and
  auto-smelt into virtual storage. Pair with **Magnetic** (`telekinesis-paper-2.3.2-1.20.1.jar`) so the
  output and mob/XP drops flow straight into inventories.

## Generator options (pick one)

| Plugin | Version | File | What it generates |
|--------|---------|------|-------------------|
| [Minecubes](https://modrinth.com/mod/ocean-minecubes) | `2.1.0` | `MineCubes-2.1.0.jar` | Configurable 3D cube generators + auto-mine + auto-smelt + virtual storage |
| [SmartSpawner](https://modrinth.com/mod/smartspawner) | `1.4.1` | `SmartSpawner-1.4.1.jar` | Placed spawners that produce items + XP (no mob load) |
| [MCrosAutoMiner](https://modrinth.com/mod/mcrosautominer) | `1.0.0-1.20.all` | `MCrosAutoMiner-1.0.0-1.20.all.jar` | Fully customisable auto-mines (quarry-like) |
| [SlateCore](https://modrinth.com/mod/slatecore) | `1.0.0` | `SlateCore-1.0.0.jar` | Deepslate generator, like a cobblestone generator |

(World generators \u2014 `VoidGen`, `TerraformGenerator`, `VoidWorldGenerator` \u2014 also appear under
"generator" and are Folia-tagged, but they shape the world rather than produce resources.)

## Install (server `plugins/` folder)

```
plugins/
  RechargeableTools-1.3.0-mc1.21.jar
  JobsPlus.jar
  MineCubes-2.1.0.jar
  telekinesis-paper-2.3.2-1.20.1.jar   # Magnetic, optional
```

Machine-readable: `data/recommended_addons.json`; search code `tools/find_generators.py`.
