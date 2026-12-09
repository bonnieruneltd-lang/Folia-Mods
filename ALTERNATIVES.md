# UNE Modpack → Folia 1.20.1: a Folia replacement for every mod

**Purpose:** this document is the Folia alternative list — the repo is built for Folia, so every row
below is a Folia replacement, not a Forge version bump. The alternative is the Folia-compatible build
that replaces the Forge mod, with the exact 1.20.1 version that carries Modrinth's `folia` loader tag
(datapacks need no loader). Client-side entries stay as they are — a Forge client still connects to a
Folia server — and a Fabric twin is listed where one exists.

Parity: **drop-in** (install and configure) · **partial** (core feature covered, behaviour differs) ·
**rebuild** (content must be re-authored) · **built-in** (Folia already does it) · **keep** (client-side,
no server change) · **external** (upstream jar, not on Modrinth) · **none** (no equivalent, drop it).


## Folia 1.20.1 server stack for this pack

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


## Per-entry mapping

| # | Shipped entry | Folia alternative | Kind | Parity | Notes |
|---|---------------|-------------------|------|--------|-------|
| 1 | Banners (Talhanations) (1.0.1) | — | — | none | Decorative banner content (models/textures). No plugin equivalent; drop it or re-author the props as a resource pack + CraftEngine items. |
| 2 | ChainVein (4.3.0) | [VeinMiner](https://modrinth.com/mod/veinminer) `2.4.2` | Bukkit plugin (folia) | drop-in | Paper/Folia build `veinminer-paper-2.4.2.jar`; same vein-mining behaviour, configured in `plugins/VeinMiner`. |
| 3 | Epic Knights: Armor and Weapons (10.15) | [CraftEngine](https://modrinth.com/mod/craftengine) `26.11` | Plugin framework | rebuild | Armour/weapon content cannot be ported by swapping jars. CraftEngine (Folia-tagged) can host re-authored items, or drop the mod: no 1:1 exists. |
| 4 | Siege Weapons (0.2.5) | — | — | none | Forge content mod (entity + block content). Nothing on Folia; drop. |
| 5 | Simple Voice Chat (forge-1.20.1-2.6.24) | [Simple Voice Chat (Bukkit plugin)](https://modrinth.com/mod/simple-voice-chat) `bukkit-2.6.24` | Bukkit plugin (folia) | drop-in | Ship `voicechat-bukkit-2.6.24.jar` instead of `forge-1.20.1-2.6.24.jar`; same release, `folia` loader tag. Newer 1.20.1 build available: bukkit-2.6.27. |
| 6 | Walking Horses (1.0.0) | — | — | none | Forge-only horse movement tweak; no plugin equivalent. Vanilla horses already walk and sprint. |
| 7 | Waystones (14.1.21+forge-1.20.1) | [HuskHomes](https://modrinth.com/mod/huskhomes) `4.11.1` | Bukkit plugin (folia) | partial | Homes, warps and cross-server teleports. No physical waystone blocks; `/sethome` + `/warp` replaces them, `/tpa` covers teleport requests. |
| 8 | Unknown entry #8 (missing from list) | — | — | — | entry missing from the supplied list |
| 9 | Unknown entry #9 (missing from list) | — | — | — | entry missing from the supplied list |
| 10 | Unknown entry #10 (missing from list) | — | — | — | entry missing from the supplied list |
| 11 | Unknown entry #11 (missing from list) | — | — | — | entry missing from the supplied list |
| 12 | Darceno's Minecarts (1.3+mod) | [Darceno's Minecarts (datapack)](https://modrinth.com/datapack/darcenos-minecarts) `1.3` | Datapack | drop-in | Same release as shipped (`1.3`); install in `world/datapacks`, drop the mod jar. |
| 13 | Just Player Heads (n/a) | [Simple Player Heads](https://modrinth.com/mod/simple-player-heads) `1.2.1+plugin` | Bukkit plugin (folia) | drop-in | `simple-player-heads-plugin-1.2.1.jar`. |
| 14 | Timber Strike (n/a) | [Timber Strike (datapack)](https://modrinth.com/datapack/timber-strike) `3.0`<br>[TreeChopperUltra](https://modrinth.com/mod/treechopperultra) `1.7.0` | Bukkit plugin (folia), Datapack | drop-in, partial | Datapack build of the same project. Plugin alternative if you want per-player toggles: TreeChopperUltra 1.7.0. `TreeChopper-1.7.0.jar` — axe-based tree felling with animation, includes a Folia build. |
| 15 | Lithostitched (1.4.11-forge-1.20) | — | — | none | Library mod required by Tectonic 3.x; not needed once Tectonic is not installed. |
| 16 | Tectonic (3.0.17) | [Tectonic (datapack)](https://modrinth.com/datapack/tectonic) `2.2.2` | Datapack | partial | Only the 2.x line ships datapacks; 3.0.17 has none. Porting to Folia means running 2.2.2 or dropping the terrain overhaul. |
| 17 | AppleSkin (2.5.1+mc1.20.1) | [AppleSkin (Fabric)](https://modrinth.com/mod/appleskin) `2.5.2+mc1.20.1` | Client mod | keep | Client-side HUD; a Forge client still works against Folia. Fabric build if the client moves to Fabric. |
| 18 | Architectury API (9.2.14+forge) | — | — | none | Library for Forge mods; disappears with them. Fabric build exists (`9.2.14+fabric`) if the client becomes Fabric. |
| 19 | Balm (7.3.44+forge-1.20.1) | — | — | none | Library; only needed by the Forge mods that use it. |
| 20 | Cloth Config API (11.1.136+forge) | [Cloth Config API (Fabric)](https://modrinth.com/mod/cloth-config) `11.1.136+fabric` | Client mod | keep | Config library for the client mods; Fabric twin exists if needed. |
| 21 | Collective (n/a) | — | — | none | Library (Serilum); server copy only exists to satisfy Forge dependants. |
| 22 | Jade (11.13.3+forge) | [Jade (Fabric)](https://modrinth.com/mod/jade) `11.13.3+fabric` | Client mod | keep | Client overlay mod; Forge client keeps working, Fabric build available. |
| 23 | Just Enough Items (JEI) (15.62.0.219) | [Just Enough Items (Fabric)](https://modrinth.com/mod/jei) `15.75.0.244` | Client mod | keep | Client recipe viewer; Fabric/NeoForge builds exist. |
| 24 | MezzConfig (0.6.8) | — | — | none | Config library for the Forge mods. |
| 25 | Platform (1.4.2) | — | — | none | Library (Nova); nothing to replace server-side. |
| 26 | Fast Leaf Decay (2.0.0) | [Fast Leaf Decay (Bukkit plugin)](https://modrinth.com/mod/fast-leaf-decay) `2.0.1` | Bukkit plugin (folia) | drop-in | `fast-leaf-decay-2.0.1.jar` — the 2.0.0 you ship has no Folia tag, 2.0.1 does. |
| 27 | Canary (n/a) | — | — | none | Forge chunk-tick optimiser; Folia has its own regionised tick loop, no plugin equivalent. |
| 28 | Clumps (n/a) | [zItemStacker](https://modrinth.com/mod/zitemstacker) `2.1.0` | Bukkit plugin (folia) | partial | Merges ground items like Clumps does; `clumps-plugin` itself has no 1.20.1 Folia build. |
| 29 | FerriteCore (6.0.1) | — | — | none | JVM/model memory dedup mixin; no Folia build. Paper/Folia memory settings are the only lever. |
| 30 | Krypton Reno (26.1.1-1.20.1) | — | — | none | Forge networking mixin; no plugin equivalent (Folia's Netty stack is already tuned). |
| 31 | Memory Leak Fix (v1.1.5) | — | — | none | No Folia-compatible equivalent. (`memory-leak` on Modrinth is a leak *injector* for testing, not a fix.) |
| 32 | MidnightLib (1.9.2+1.20.1-forge) | — | — | none | Config library for the Forge mods. |
| 33 | Mobtimizations (n/a) | — | — | none | Forge entity-tick optimiser; nothing equivalent for Folia. |
| 34 | ModernFix (5.27.85+mc1.20.1) | — | — | none | Forge startup/memory mixin; no plugin equivalent — Paper/Folia handle startup differently. |
| 35 | Not Enough Recipe Book [NERB] (0.4.1) | — | — | none | Client recipe-book rewrite; irrelevant without Forge mods. |
| 36 | Packet Fixer (n/a) | — | — | none | Raises Forge packet limits; needed only for big modded payloads, which Folia does not have. |
| 37 | Resourceful Config (2.1.3) | — | — | none | Library for the Forge mods. |
| 38 | Saturn (n/a) | — | — | none | Forge memory optimiser; no plugin equivalent. |
| 39 | ShatterLib / OctoLib (0.5.0.1) | — | — | none | Library for the Forge mods. |
| 40 | Spark (n/a) | [spark (Bukkit plugin, upstream)](https://modrinth.com/mod/spark) `1.10.53` | Upstream plugin | partial | Modrinth hosts the *mod* only (fabric/forge/neoforge/quilt). Take the Bukkit/paper jar from the upstream GitHub release and confirm Folia support before relying on it. |
| 41 | Starlight (Forge) (1.1.2+1.20) | — | — | built-in | Light-engine replacement; Folia/Paper ship a rewritten light engine of their own, so there is nothing to install. |
| 42 | AI Improvements (n/a) | [Smart Optimizer](https://modrinth.com/mod/smart-optimizer) `5.0` | Bukkit plugin (folia) | partial | `SmartOptimizer.jar` throttles mob AI (and view/simulation distance) when TPS drops — adaptive, not a pathfinding rewrite. |
| 43 | Async Locator (1.20-1.3.0) | — | — | none | Off-thread structure lookup mixin; no Folia build. |
| 44 | Get It Together, Drops! (n/a) | — | — | none | Merges item-drop stacks at spawn; no plugin equivalent. |
| 45 | Ksyxis (1.4.6) | — | — | none | Skips spawn-chunk loading; Folia has no equivalent and spawn chunks behave differently anyway. |
| 46 | Noisium (n/a) | — | — | none | Worldgen feature-ordering mixin; not applicable without Forge. |
| 47 | Radium (0.12.4) | — | — | none | Lithium fork for Forge; Folia is Paper-based and does not take Forge JVM mixins. |
| 48 | ServerCore (n/a) | — | — | none | Forge server optimiser; no Folia build. |
| 49 | Shinoyuki-BetterAutoSave (0.20.2-forge) | [AutoSaveAll](https://modrinth.com/mod/autosaveall) `2.0.86` | Bukkit plugin (folia) | partial | `AutoSaveAll-2.0.86-ALPHA.jar` — interval `save-all`; no dirty-chunk tracking, but it is the Folia-compatible equivalent. |
| 50 | Structure Layout Optimizer (1.0.11+1.20.1-forge) | — | — | none | Mixin on structure placement; no plugin equivalent. |
| 51 | Anti Cords Leaker (n/a) | none (resource pack) | Client mod | keep | Resource pack; works with any client, including vanilla against Folia. |
| 52 | BadOptimizations (2.4.1) | [BadOptimizations (Fabric)](https://modrinth.com/mod/badoptimizations) `3.0.1` | Client mod | keep | Client render/GC tuning; Fabric build available. |
| 53 | BSL Shaders (10.1.8) | [Iris (shader loader)](https://modrinth.com/mod/iris) `1.7.6+1.20.1` | Client mod | keep | Shader itself is loader-agnostic: Oculus on Forge, Iris on Fabric. |
| 54 | Complementary Shaders - Reimagined (r5.9.3) | [Iris (shader loader)](https://modrinth.com/mod/iris) `1.7.6+1.20.1` | Client mod | keep | Same as BSL: keep the pack, use Oculus (Forge) or Iris (Fabric). |
| 55 | Cull Leaves (4.1.1+1.20.1-forge) | [Cull Leaves (Fabric)](https://modrinth.com/mod/cull-leaves) `4.1.1+1.20.1-fabric` | Client mod | keep | Fabric build of the same project. |
| 56 | Dynamic FPS (3.11.4) | [Dynamic FPS (Fabric)](https://modrinth.com/mod/dynamic-fps) `3.11.4` | Client mod | keep | Fabric build of the same project. |
| 57 | Embeddium (0.3.31+mc1.20.1) | [Sodium](https://modrinth.com/mod/sodium) `mc1.20.1-0.5.13-fabric` | Client mod | keep | Embeddium is the Forge port of Sodium; on a Fabric client use Sodium directly. |
| 58 | Entity Culling (1.11.2) | [Entity Culling (Fabric)](https://modrinth.com/mod/entityculling) `1.12.2` | Client mod | keep | Fabric build of the same project. |
| 59 | ImmediatelyFast (1.5.5+1.20.4-forge) | [ImmediatelyFast (Fabric)](https://modrinth.com/mod/immediatelyfast) `1.5.5+1.20.4-fabric` | Client mod | keep | Fabric build of the same project. |
| 60 | Kerria (1.3.2+1.20.1-forge) | [Kerria (Fabric)](https://modrinth.com/mod/kerria-opt) `1.4.0+1.20.1-fabric` | Client mod | keep | Fabric build of the same project. |
| 61 | Optimized Block Entities [OBE] (1.2.1-patch.3) | [Optimized Block Entities (Fabric)](https://modrinth.com/mod/obe) `1.2.16` | Client mod | keep | Fabric build of the same project. |
| 62 | Oculus (shader engine) (1.20.1-1.8.0) | [Iris](https://modrinth.com/mod/iris) `1.7.6+1.20.1` | Client mod | keep | Oculus is the Forge port of Iris; use Iris on Fabric. |
| 63 | Remove Reloading Screen (4.0.6.1+mc1.20.1-forge) | [Remove Reloading Screen (Fabric)](https://modrinth.com/mod/rrls) `4.0.6.1+mc1.20.1-fabric` | Client mod | keep | Fabric build of the same project. |
| 64 | Embeddium (Rubidium) Extra (0.5.4.4+mc1.20.1-build.131) | [Sodium Extra](https://modrinth.com/mod/sodium-extra) `mc1.20.1-0.5.9` | Client mod | keep | Sodium Extra is the Fabric counterpart of Rubidium/Embeddium Extra. |
| 65 | Sildur's Vibrant Shaders (Lite) (2.02) | [Iris (shader loader)](https://modrinth.com/mod/iris) `1.7.6+1.20.1` | Client mod | keep | Shader pack unchanged; needs Oculus or Iris. |
| 66 | Chunky (Pregenerator) (n/a) | [Chunky (Bukkit plugin)](https://modrinth.com/mod/chunky) `1.3.146` | Bukkit plugin (folia) | drop-in | `Chunky-1.3.146.jar` — newest 1.20.1 build with the Folia tag. |
| 67 | AntiXray (1.4.6+1.20.1) | [Orebfuscator](https://modrinth.com/mod/orebfuscator) `5.6.2` | Bukkit plugin (folia) | drop-in | `orebfuscator-bukkit-5.6.2.jar` — packet-level ore obfuscation, Folia-tagged. Lighter alt: Antixray 4.3.0. |
| 68 | Beautified Chat [Server] (n/a) | [LPC Minimessage - Chat Formatter](https://modrinth.com/mod/lpc-chat) `4.4.0` | Bukkit plugin (folia) | partial | `LPC-4.4.0.jar` formats chat via LuckPerms prefixes; heavier alternative with channels: Carbon Chat 3.0.0-beta.26. |
| 69 | Combatlog (2.8.5-forge+1.20.1) | [The Simple Combat Log](https://modrinth.com/mod/thesimplecombatlog) `2.6.1` | Bukkit plugin (folia) | drop-in | `SimpleCombatLog-2.6.1.jar` — stable release. Richer alternative: EternalCombat 2.6.0-SNAPSHOT+3 (snapshot). |
| 70 | TPA Teleport (1.0.0) | [TPA](https://modrinth.com/mod/tpa.66666) `4.0.2` | Bukkit plugin (folia) | drop-in | `TPA-4.0.2.jar` — Folia support stated by the author. Or use HuskHomes 4.11.1, which also covers Waystones. |
| 71 | UltimateAntiSeedCracker (n/a) | [UltimateAntiSeedCracker (datapack)](https://modrinth.com/datapack/ultimateantiseedcracker) `1.0.0` | Datapack | drop-in | Already a datapack; works on Folia unchanged. Plugin alternative: SeedShield 1.0.1. |
| 72 | Custom server jar (not a Modrinth record) (build 72) | Folia 1.20.1 | Server jar | drop-in | Replace the Forge jar with the Folia 1.20.1 build from papermc.io; Forge mods cannot be loaded at all. |

## Totals

- none: **28**
- keep: **19**
- drop-in: **11**
- partial: **7**
- unmapped: **4**
- rebuild: **1**
- drop-in, partial: **1**
- built-in: **1**
