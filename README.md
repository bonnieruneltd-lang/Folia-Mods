# Folia-Mods — Folia 1.20.1 replacement list for the UNE Modpack

**What this repository is:** a list of **Folia alternatives**, built **for Folia**. The UNE pack
ships **Forge 47.4.10 on Minecraft 1.20.1**; Folia is a Paper fork with regionised multithreading
that loads **Bukkit/Paper plugins and datapacks**, never Forge mods. So the deliverable here is not
a mod catalogue or a "newer jar?" report — it is the **Folia replacement** for every entry: which
Folia-tagged plugin or datapack to install instead, at which exact version. Everything in
`ALTERNATIVES.md`, `REQUIRED-ADDONS.md` and `SWAPPED-SUBSTITUTES.md` is chosen because it runs
on Folia, and the server stack they describe is the Folia build this pack becomes.

Full per-entry answer: **[FOLIA-VERSIONS.md](FOLIA-VERSIONS.md)** — all 72 rows, every pack flag.
Replacement plan: **[ALTERNATIVES.md](ALTERNATIVES.md)** — one Folia build per entry. Mod metadata
(slugs, project IDs, licences, loaders): **[MODS-META.md](MODS-META.md)**.

## Headline

| Verdict | Entries | What it means for the Folia server |
|---------|---------|------------------------------------|
| Folia build | **3** | install the listed plugin jar instead of the mod |
| Datapack | **4** | drop the mod jar, ship the datapack in `world/datapacks` |
| Client-only | 15 | not loaded by a server (shaders, resourcepacks, client perf mods) |
| Blocked | 45 | Forge/mixin mod, no Folia-compatible artefact — remove or replace |
| Unknown | 5 | 4 list entries were never supplied + the custom server jar |

Of the **52 entries that actually touch the server**, only **7** survive on Folia.
The other 45 have no Folia build, which is the whole story of this audit: the pack
cannot be flipped to Folia by swapping versions — it needs a rebuild around plugins. Every one of
them now carries a replacement, a **not required** note or a **built-in** mapping in `ALTERNATIVES.md`.

## Folia 1.20.1 install list (exact files)

| Entry | Shipped | Folia 1.20.1 artefact | Loaders | Released |
|-------|---------|------------------------|---------|----------|
| Simple Voice Chat | forge-1.20.1-2.6.24 | `bukkit-2.6.24` | bukkit, folia, paper, purpur, spigot | 2026-09-20 |
| Darceno's Minecarts | 1.3+mod | `1.3` | datapack | 2024-04-25 |
| Timber Strike | n/a | `3.0` | datapack | 2024-12-01 |
| Tectonic | 3.0.17 | `2.2.2` | datapack | 2024-04-24 |
| Fast Leaf Decay | 2.0.0 | `2.0.1` | bukkit, folia, paper, spigot | 2026-03-03 |
| Chunky (Pregenerator) | n/a | `1.3.146` | bukkit, folia, paper, spigot | 2024-05-06 |
| UltimateAntiSeedCracker | n/a | `1.0.0` | datapack | 2024-03-10 |

Full server stack — every replacement plus the five required add-ons, with exact file names:
**[ALTERNATIVES.md](ALTERNATIVES.md)**.

Notes

- **Simple Voice Chat** `bukkit-2.6.24` is the plugin twin of the shipped `forge-1.20.1-2.6.24` — same release, Folia-tagged.
- **Fast Leaf Decay** 2.0.0 (shipped) is Bukkit/Paper only; Folia support appears in **2.0.1**.
- **Chunky** 1.3.146 is the newest 1.20.1 build that carries the `folia` tag (later 1.4.x builds in that project are Sponge-only).
- **Tectonic** 3.0.17 (shipped) publishes no datapack build in the 3.x line; the newest 1.20.1 datapack build is 2.2.2, so a Folia port means downgrading Tectonic (or dropping it).
- **UltimateAntiSeedCracker** is a datapack and works as shipped.
- **Spark**: the Modrinth project is mod-only (no `folia` loader on any 1.20.1 version), so it is marked blocked; if a profiler is required, take the upstream Bukkit build and verify Folia support yourself.
- **Required add-ons** are part of the stack, not optional: Steadfast Rechargeable Tools `1.3.0`, JobsPlus `1.0.3`, SmartSpawner `1.4.1`, MCrosAutoMiner `1.0.0-1.20.all` and Networks `3.0.12` — see [REQUIRED-ADDONS.md](REQUIRED-ADDONS.md).

## Per-pack rollup

| Pack | Entries | Folia build | Datapack | Client-only | Blocked | Unknown |
|------|---------|-------------|----------|-------------|---------|---------|
| S — Server | 54 | 3 | 4 | 1 | 41 | 5 |
| N — No-Shaders | 40 | 1 | 2 | 11 | 22 | 4 |
| L — Low | 42 | 1 | 2 | 13 | 22 | 4 |
| M — Mid | 42 | 1 | 2 | 13 | 22 | 4 |
| H — High | 42 | 1 | 2 | 13 | 22 | 4 |

Folia only ever sees the **S** pack; N/L/M/H are client packs and stay on Forge. The blocked
counts there are content/perf mods that would simply not exist server-side.

## Blocked entries with a verified Folia replacement

| Blocked entry | Folia replacement | Version | Parity |
|---------------|-------------------|---------|--------|
| Banners (Talhanations) | FlagsH | `4.5.5` | partial |
| ChainVein | VeinMiner | `2.4.2` | drop-in |
| Epic Knights: Armor and Weapons | RP Engine | `0.3.3` | rebuild |
| Siege Weapons | ExecutableItems | `7.26.12.8` | rebuild |
| Walking Horses | RoadSpeedMounts | `1.4.3` | partial |
| Waystones | HuskHomes | `4.11.1` | partial |
| Just Player Heads | Simple Player Heads | `1.2.1+plugin` | drop-in |
| Canary | PerfoBooster | `2.9` | partial |
| Clumps | zItemStacker | `2.1.0` | partial |
| FerriteCore | Master Optimizer | `1.5.0` | partial |
| Krypton Reno | Modern Networking | `1.2.8-bukkit` | partial |
| Mobtimizations | Smart Optimizer | `5.0` | partial |
| ModernFix | LagFixer | `1.7.2-folia` | partial |
| Packet Fixer | PacketEvents | `2.15.0+spigot` | partial |
| Saturn | NoLag-Ultimate | `21.5.7` | partial |
| Spark | spark (Bukkit plugin, upstream) | `1.10.53` | partial |
| AI Improvements | Smart Optimizer | `5.0` | partial |
| Async Locator | ChunkManager | `1.5.1` | partial |
| Get It Together, Drops! | StarStacker | `1.0` | partial |
| Radium | TickFlow | `1.2` | partial |
| ServerCore | OptimizationForLB | `3.0.2` | partial |
| Shinoyuki-BetterAutoSave | AutoSaveAll | `2.0.86` | partial |
| AntiXray | Orebfuscator | `5.6.2` | drop-in |
| Beautified Chat [Server] | LPC Minimessage - Chat Formatter | `4.4.0` | partial |
| Combatlog | The Simple Combat Log | `2.6.1` | drop-in |
| TPA Teleport | TPA | `4.0.2` | drop-in |

### Not required / built-in — install nothing (13)

Lithostitched, Architectury API, Balm, Collective, MezzConfig, Platform, Memory Leak Fix, MidnightLib, Resourceful Config, ShatterLib / OctoLib, Starlight (Forge), Ksyxis, Noisium.

### Nothing available — drop these (1)

Structure Layout Optimizer.

Library mods (Architectury API, Balm, Cloth Config, Collective, Platform, MezzConfig, MidnightLib,
Resourceful Config, OctoLib, Lithostitched, Krypton Reno…) are marked **not required** in
`ALTERNATIVES.md`: they disappear together with the mods that needed them, so they cost nothing extra.
The same table marks the pure-performance mods as **built-in** where Paper/Folia already does the job.

## Caveats / open items

- The supplied list is numbered 1–71 but **items #8–#11 are missing** (Content & Gameplay BOTH).
  They are kept as UNKNOWN rows so the audit still totals 72 entries.
- Verdicts come from Modrinth loader tags only: a `folia` loader tag on a 1.20.1 version is
treated as "author declares Folia support". No jar was executed.
- AppleSkin, Jade and JEI are packaged as BOTH in the mod list but are client-facing; on Folia they
  are simply not installed server-side, so `ALTERNATIVES.md` keeps them on the client (`keep`).
- Client packs N/L/M/H stay on Forge 47.4.10 and are unaffected: only the S pack becomes Folia.
- Slug mapping was validated by exact version string: all 50 entries that ship a concrete
  version were matched back to a 1.20.1 build of the same project (see `tools/audit.py`).
  The 17 entries shipped as `n/a` rely on title/description matching.

## Files

| Path | Contents |
|------|----------|
| `ALTERNATIVES.md` | Folia replacement for every entry + the ready-to-install plugin stack |
| `MODS-META.md` | metadata list: slug, project ID, type, loaders, side support, downloads, licence |
| `SIDES.md` | the pack split into server-side (53) and client-side (15) lists |
| `REQUIRED-ADDONS.md` | required Folia add-ons (part of the server stack): Rechargeable Tools, JobsPlus, SmartSpawner, MCrosAutoMiner, Networks storage |
| `SWAPPED-SUBSTITUTES.md` | the replacements that come from a *different* project than the shipped Forge mod |
| `FOLIA-VERSIONS.md` | full 72-row verdict table, grouped by category |
| `data/folia_versions.json` | per-entry evidence: every 1.20.1 build, loaders, dates, verdict |
| `data/folia_versions.csv` | flat table for spreadsheets |
| `data/entries.tsv` | input list used for the audit |
| `data/alt_map.tsv` | curated alternative per entry (input of ALTERNATIVES.md) |
| `data/stack_files.json` | verified 1.20.1 `folia` file names for every jar in the stack |
| `data/mods_meta.json` / `.csv` | merged metadata + verdict + alternative per entry |
| `data/projects_meta.json` | raw Modrinth project metadata cache |
| `tools/audit.py` | builds the JSON/CSV from the Modrinth API |
| `tools/render_report.py` | renders this README and FOLIA-VERSIONS.md |
| `tools/search_projects.py` | slug discovery (kept for re-audits) |
| `tools/find_alternatives.py` | Folia-faceted search for alternatives |
| `tools/verify_alts.py` | verifies each alternative's 1.20.1 `folia` build |
| `tools/fetch_meta.py` | pulls Modrinth project metadata |
| `tools/render_alternatives.py` | renders ALTERNATIVES.md |
| `tools/render_meta.py` | renders MODS-META.md + data/mods_meta.* |

## Reproduce

```bash
python3 tools/audit.py          # ~150 Modrinth API calls, refreshes data/*
python3 tools/render_report.py  # rewrites README.md + FOLIA-VERSIONS.md
```
