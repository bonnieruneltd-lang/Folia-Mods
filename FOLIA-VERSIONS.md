# UNE Modpack — Folia versions for every pack

**Purpose:** this table exists to produce the Folia replacement list — the repo is built for Folia, so
each row answers "what do I install on Folia 1.20.1 instead of this Forge mod?", never "is there a
newer Forge jar?". Rows with a `folia`-tagged build or a datapack are the Folia replacements; blocked
rows point at the plugin/datapack substitutes in `ALTERNATIVES.md`.

Target: **Minecraft 1.20.1 / Forge 47.4.10** shipped pack, audited against **Folia 1.20.1**.
Data: Modrinth API `v2` (`/project/{slug}/version?game_versions=["1.20.1"]`), generated 2026-12-01.

Legend

| Verdict | Meaning |
|---------|---------|
| **FOLIA BUILD** | The shipped project itself publishes a 1.20.1 build tagged with the `folia` loader — install that file on the Folia server. |
| **DATAPACK** | No Folia/plugin build, but the project ships a 1.20.1 **datapack** build. Datapacks need no mod loader, so they run on Folia; drop the jar and use the datapack. |
| **CLIENT-ONLY** | Shader, resourcepack or client-only mod. A Folia server never loads it — nothing to find. |
| **BLOCKED** | Forge/mixin mod with server-side behaviour and no Folia-compatible build. Cannot be loaded on Folia. |
| **UNKNOWN** | Entry is not on Modrinth or is not in the supplied list. |

`Side / Packs` is copied from the mod list: S = Server, N = No-Shaders, L = Low, M = Mid, H = High.


## Result

72 entries audited: **3 FOLIA BUILD**, **4 DATAPACK**, 15 CLIENT-ONLY, 45 BLOCKED, 5 UNKNOWN.


## 1. Content & Gameplay (14)

folia-build=1 · datapack=2 · client-only=0 · blocked=7 · unknown=4

| # | Mod (shipped version) | Side / Packs | Folia 1.20.1 build | Verified Folia drop-in |
|---|----------------------|--------------|--------------------|------------------------|
| 1 | Banners (Talhanations) (1.0.1) | BOTH / S,N,L,M,H | — | — |
| 2 | ChainVein (4.3.0) | BOTH / S,N,L,M,H | — | — |
| 3 | Epic Knights: Armor and Weapons (10.15) | BOTH / S,N,L,M,H | — | — |
| 4 | Siege Weapons (0.2.5) | BOTH / S,N,L,M,H | — | — |
| 5 | Simple Voice Chat (forge-1.20.1-2.6.24) | BOTH / S,N,L,M,H | `bukkit-2.6.24` (bukkit, folia, paper, purpur, spigot) | — |
| 6 | Walking Horses (1.0.0) | BOTH / S,N,L,M,H | — | — |
| 7 | Waystones (14.1.21+forge-1.20.1) | BOTH / S,N,L,M,H | — | — |
| 8 | Unknown entry #8 (missing from list) | BOTH / S,N,L,M,H | — | — |
| 9 | Unknown entry #9 (missing from list) | BOTH / S,N,L,M,H | — | — |
| 10 | Unknown entry #10 (missing from list) | BOTH / S,N,L,M,H | — | — |
| 11 | Unknown entry #11 (missing from list) | BOTH / S,N,L,M,H | — | — |
| 12 | Darceno's Minecarts (1.3+mod) | SERVER / S,N,L,M,H | `1.3` (datapack) | — |
| 13 | Just Player Heads (n/a) | SERVER / S | — | simple-player-heads `1.2.1+plugin (2026-07-27)` |
| 14 | Timber Strike (n/a) | SERVER / S | `3.0` (datapack) | treechopperultra `1.7.0 (2026-06-23)` |

## 2. World Generation (2)

folia-build=0 · datapack=1 · client-only=0 · blocked=1 · unknown=0

| # | Mod (shipped version) | Side / Packs | Folia 1.20.1 build | Verified Folia drop-in |
|---|----------------------|--------------|--------------------|------------------------|
| 15 | Lithostitched (1.4.11-forge-1.20) | SERVER / N,L,M,H | — | — |
| 16 | Tectonic (3.0.17) | SERVER / S,N,L,M,H | `2.2.2` (datapack) — shipped 3.0.17 has no datapack build | — |

## 3. Utilities, QoL & Libraries (10)

folia-build=1 · datapack=0 · client-only=0 · blocked=9 · unknown=0

| # | Mod (shipped version) | Side / Packs | Folia 1.20.1 build | Verified Folia drop-in |
|---|----------------------|--------------|--------------------|------------------------|
| 17 | AppleSkin (2.5.1+mc1.20.1) | BOTH / S,N,L,M,H | — | — |
| 18 | Architectury API (9.2.14+forge) | BOTH / S,N,L,M,H | — | — |
| 19 | Balm (7.3.44+forge-1.20.1) | BOTH / S,N,L,M,H | — | — |
| 20 | Cloth Config API (11.1.136+forge) | BOTH / N,L,M,H | — | — |
| 21 | Collective (n/a) | BOTH / S | — | — |
| 22 | Jade (11.13.3+forge) | BOTH / S,N,L,M,H | — | — |
| 23 | Just Enough Items (JEI) (15.62.0.219) | BOTH / S,N,L,M,H | — | — |
| 24 | MezzConfig (0.6.8) | BOTH / N,L,M,H | — | — |
| 25 | Platform (1.4.2) | BOTH / S,N,L,M,H | — | — |
| 26 | Fast Leaf Decay (2.0.0) | SERVER / S | `2.0.1` (bukkit, folia, paper, spigot) — shipped 2.0.0 has no Folia build | — |

## 4. Performance, Rendering & Visuals (39)

folia-build=0 · datapack=0 · client-only=15 · blocked=24 · unknown=0

| # | Mod (shipped version) | Side / Packs | Folia 1.20.1 build | Verified Folia drop-in |
|---|----------------------|--------------|--------------------|------------------------|
| 27 | Canary (n/a) | BOTH / S | — | — |
| 28 | Clumps (n/a) | BOTH / S | — | clumps-plugin — no 1.20.1 Folia build |
| 29 | FerriteCore (6.0.1) | BOTH / S,N,L,M,H | — | — |
| 30 | Krypton Reno (26.1.1-1.20.1) | BOTH / S | — | — |
| 31 | Memory Leak Fix (v1.1.5) | BOTH / S,N,L,M,H | — | — |
| 32 | MidnightLib (1.9.2+1.20.1-forge) | BOTH / N,L,M,H | — | — |
| 33 | Mobtimizations (n/a) | BOTH / S | — | — |
| 34 | ModernFix (5.27.85+mc1.20.1) | BOTH / S,N,L,M,H | — | — |
| 35 | Not Enough Recipe Book [NERB] (0.4.1) | BOTH / S,N,L,M,H | — | — |
| 36 | Packet Fixer (n/a) | BOTH / S | — | — |
| 37 | Resourceful Config (2.1.3) | BOTH / S | — | — |
| 38 | Saturn (n/a) | BOTH / S | — | — |
| 39 | ShatterLib / OctoLib (0.5.0.1) | BOTH / S,N,L,M,H | — | — |
| 40 | Spark (n/a) | BOTH / S | — | — |
| 41 | Starlight (Forge) (1.1.2+1.20) | BOTH / S,N,L,M,H | — | — |
| 42 | AI Improvements (n/a) | SERVER / S | — | — |
| 43 | Async Locator (1.20-1.3.0) | SERVER / S | — | — |
| 44 | Get It Together, Drops! (n/a) | SERVER / S | — | — |
| 45 | Ksyxis (1.4.6) | SERVER / S | — | — |
| 46 | Noisium (n/a) | SERVER / S | — | — |
| 47 | Radium (0.12.4) | SERVER / S | — | — |
| 48 | ServerCore (n/a) | SERVER / S | — | — |
| 49 | Shinoyuki-BetterAutoSave (0.20.2-forge) | SERVER / S | — | autosaveall `2.0.86 (2026-09-20)` |
| 50 | Structure Layout Optimizer (1.0.11+1.20.1-forge) | SERVER / S | — | — |
| 51 | Anti Cords Leaker (n/a) | CLIENT / N,L,M,H | — | — |
| 52 | BadOptimizations (2.4.1) | CLIENT / S,N,L,M,H | — | — |
| 53 | BSL Shaders (10.1.8) | CLIENT / H | — | — |
| 54 | Complementary Shaders - Reimagined (r5.9.3) | CLIENT / M | — | — |
| 55 | Cull Leaves (4.1.1+1.20.1-forge) | CLIENT / N,L,M,H | — | — |
| 56 | Dynamic FPS (3.11.4) | CLIENT / N,L,M,H | — | — |
| 57 | Embeddium (0.3.31+mc1.20.1) | CLIENT / N,L,M,H | — | — |
| 58 | Entity Culling (1.11.2) | CLIENT / N,L,M,H | — | — |
| 59 | ImmediatelyFast (1.5.5+1.20.4-forge) | CLIENT / N,L,M,H | — | — |
| 60 | Kerria (1.3.2+1.20.1-forge) | CLIENT / N,L,M,H | — | — |
| 61 | Optimized Block Entities [OBE] (1.2.1-patch.3) | CLIENT / N,L,M,H | — | — |
| 62 | Oculus (shader engine) (1.20.1-1.8.0) | CLIENT / L,M,H | — | — |
| 63 | Remove Reloading Screen (4.0.6.1+mc1.20.1-forge) | CLIENT / N,L,M,H | — | — |
| 64 | Embeddium (Rubidium) Extra (0.5.4.4+mc1.20.1-build.131) | CLIENT / N,L,M,H | — | — |
| 65 | Sildur's Vibrant Shaders (Lite) (2.02) | CLIENT / L | — | — |

## 5. Server Management & Security (6)

folia-build=1 · datapack=1 · client-only=0 · blocked=4 · unknown=0

| # | Mod (shipped version) | Side / Packs | Folia 1.20.1 build | Verified Folia drop-in |
|---|----------------------|--------------|--------------------|------------------------|
| 66 | Chunky (Pregenerator) (n/a) | BOTH / S | `1.3.146` (bukkit, folia, paper, spigot) | — |
| 67 | AntiXray (1.4.6+1.20.1) | SERVER / S | — | antyxray `4.3.0 (2026-11-29)` |
| 68 | Beautified Chat [Server] (n/a) | SERVER / S | — | — |
| 69 | Combatlog (2.8.5-forge+1.20.1) | SERVER / S | — | eternalcombat `2.6.0-SNAPSHOT+3 (2026-10-21)` |
| 70 | TPA Teleport (1.0.0) | SERVER / S | — | ps-tpa `1.0.0 (2026-01-25)` |
| 71 | UltimateAntiSeedCracker (n/a) | SERVER / S | `1.0.0` (datapack) | — |

## Not on Modrinth (1)

folia-build=0 · datapack=0 · client-only=0 · blocked=0 · unknown=1

| # | Mod (shipped version) | Side / Packs | Folia 1.20.1 build | Verified Folia drop-in |
|---|----------------------|--------------|--------------------|------------------------|
| 72 | Custom server jar (not a Modrinth record) (build 72) | SERVER / S | — | — |
