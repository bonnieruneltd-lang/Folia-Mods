# UNE Modpack → Folia 1.20.1: a Folia replacement for every mod

**Purpose:** this document is the Folia alternative list — the repo is built for Folia, so every row
below is a Folia replacement, not a Forge version bump. The alternative is the Folia-compatible build
that replaces the Forge mod, with the exact 1.20.1 version that carries Modrinth's `folia` loader tag
(datapacks need no loader). Client-side entries stay as they are — a Forge client still connects to a
Folia server — and a Fabric twin is listed where one exists.

Parity: **drop-in** (install and configure) · **partial** (core feature covered, behaviour differs) ·
**rebuild** (content must be re-authored) · **built-in** (Folia already does it) · **not required**
(library mod with no Folia equivalent — nothing to install) · **keep** (client-side,
no server change) · **external** (upstream jar, not on Modrinth) · **none** (no equivalent, drop it).


## Folia 1.20.1 server stack for this pack

Every jar below is a 1.20.1 build with the `folia` loader tag on Modrinth. The add-ons at the
end of `plugins/` are **required** — they are part of the stack, not optional extras.

```
plugins/
  AutoSaveAll-2.0.86-ALPHA.jar           AutoSaveAll  (was Shinoyuki-BetterAutoSave)
  Chunky-1.3.146.jar                     Chunky (Bukkit plugin)  (was Chunky (Pregenerator))
  ExecutableItems-7.26.12.8.jar          ExecutableItems  (was Siege Weapons)
  fast-leaf-decay-2.0.1.jar              Fast Leaf Decay (Bukkit plugin)
  HuskHomes-Paper-4.11.1.jar             HuskHomes  (was Waystones)
  LagFixer-1.7.2-folia.jar               LagFixer  (was ModernFix)
  LPC-4.4.0.jar                          LPC Minimessage - Chat Formatter  (was Beautified Chat [Server])
  MasterOptimizer-1.5.0.jar              Master Optimizer  (was FerriteCore)
  NoLag-21.5.7.jar                       NoLag-Ultimate  (was Saturn)
  OptimizationForLB-3.0.2.jar            OptimizationForLB  (was ServerCore)
  orebfuscator-bukkit-5.6.2.jar          Orebfuscator  (was AntiXray)
  PerfoBooster-2.9.jar                   PerfoBooster  (was Canary)
  RoadSpeedMounts-1.4.3.jar              RoadSpeedMounts  (was Walking Horses)
  RPEngine-0.3.3.jar                     RP Engine  (was Epic Knights: Armor and Weapons)
  simple-player-heads-plugin-1.2.1.jar   Simple Player Heads  (was Just Player Heads)
  voicechat-bukkit-2.6.24.jar            Simple Voice Chat (Bukkit plugin)
  SmartOptimizer.jar                     Smart Optimizer  (was Mobtimizations, AI Improvements)
  StarStacker-1.0.jar                    StarStacker  (was Get It Together, Drops!)
  SimpleCombatLog-2.6.1.jar              The Simple Combat Log  (was Combatlog)
  TPA-4.0.2.jar                          TPA  (was TPA Teleport)
  TreeChopper-1.7.0.jar                  TreeChopperUltra  (was Timber Strike)
  veinminer-paper-2.4.2.jar              VeinMiner  (was ChainVein)

  # required add-ons — part of the stack, not optional
  JobsPlus.jar                           JobsPlus
  MCrosAutoMiner-1.0.0-1.20.all.jar      MCrosAutoMiner
  Networks-3.0.12.jar                    Networks
  SmartSpawner-1.4.1.jar                 SmartSpawner
  RechargeableTools-1.3.0-mc1.21.jar     Steadfast Rechargeable Tools

world/datapacks/
  darcenos-minecarts-1.3.zip             Darceno's Minecarts (datapack)
  tectonic-datapack-v2.2.2.zip           Tectonic (datapack)
  Timber Strike v3.01.20.4.zip           Timber Strike (datapack)
  UltimateAntiSeedCracker.zip            UltimateAntiSeedCracker (datapack)
```

## Required add-ons (part of the stack)

These five are promoted from optional to required: the Folia build installs them alongside the
1:1 replacements. All are 1.20.1 builds tagged `folia` on Modrinth.

| Add-on | Version | File | What it adds |
|--------|---------|------|--------------|
| [JobsPlus](https://modrinth.com/mod/jobs-plus) | `1.0.3` | `JobsPlus.jar` | Earn XP and money as you play, level up and prestige |
| [MCrosAutoMiner](https://modrinth.com/mod/mcrosautominer) | `1.0.0-1.20.all` | `MCrosAutoMiner-1.0.0-1.20.all.jar` | Adds auto‑mines with full customization |
| [Networks](https://modrinth.com/mod/networks) | `3.0.12` | `Networks-3.0.12.jar` | Redstone-Free Automatic Storage Systems, Vanilla-integrated |
| [SmartSpawner](https://modrinth.com/mod/smartspawner) | `1.4.1` | `SmartSpawner-1.4.1.jar` | Add custom GUI spawners that generate items and XP instead of spawning mobs |
| [Steadfast Rechargeable Tools](https://modrinth.com/mod/steadfast-rechargeable-tools) | `1.3.0` | `RechargeableTools-1.3.0-mc1.21.jar` | Vein Miner, Timber, 3x3 Mining, Tree Felling, Excavator, Auto Harvest |

## Per-entry mapping

| # | Shipped entry | Folia alternative | Kind | Parity | Notes |
|---|---------------|-------------------|------|--------|-------|
| 1 | Banners (Talhanations) (1.0.1) | datapack rebuild (banner patterns) | Datapack | rebuild | 54 banner patterns are content, not a plugin feature: re-author them as a 1.20.1 datapack (`data/<ns>/banner_pattern/*.json`) plus a resource pack. FlagsH only displays existing banners as flags - it does not add patterns. |
| 2 | ChainVein (4.3.0) | [VeinMiner](https://modrinth.com/mod/veinminer) `2.4.2` | Bukkit plugin (folia) | drop-in | Paper/Folia build `veinminer-paper-2.4.2.jar`; same vein-mining behaviour, configured in `plugins/VeinMiner`. |
| 3 | Epic Knights: Armor and Weapons (10.15) | [RP Engine](https://modrinth.com/mod/rp-engine) `0.3.3` | Bukkit plugin (folia) | rebuild | Folia-tagged resource-pack engine that positions itself as a free ItemsAdder/Nexo alternative. Armour and weapon models must be re-authored as RP Engine items. |
| 4 | Siege Weapons (0.2.5) | [ExecutableItems](https://modrinth.com/mod/executableitems) `7.26.12.8` | Bukkit plugin (folia) | rebuild | Custom-item plugin with activators; siege engines must be re-authored as custom items/abilities. No 1:1 entity content. |
| 5 | Simple Voice Chat (forge-1.20.1-2.6.24) | [Simple Voice Chat (Bukkit plugin)](https://modrinth.com/mod/simple-voice-chat) `bukkit-2.6.24` | Bukkit plugin (folia) | drop-in | Ship `voicechat-bukkit-2.6.24.jar` instead of `forge-1.20.1-2.6.24.jar`; same release, `folia` loader tag. Newer 1.20.1 build available: bukkit-2.6.27. |
| 6 | Walking Horses (1.0.0) | [RoadSpeedMounts](https://modrinth.com/mod/roadspeedmounts) `1.4.3` | Bukkit plugin (folia) | partial | RoadSpeedMounts only speeds mounts on road blocks; Walking Horses restores walk/sprint movement itself. Different mechanic - travel QoL, not a movement rewrite. |
| 7 | Waystones (14.1.21+forge-1.20.1) | [HuskHomes](https://modrinth.com/mod/huskhomes) `4.11.1` | Bukkit plugin (folia) | partial | HuskHomes covers the teleport function (homes, warps, /tpa). There are no physical waystone blocks, no discovery/activation or waystone GUI - players use /sethome and /warp instead. |
| 8 | Unknown entry #8 (missing from list) | — | — | — | entry missing from the supplied list |
| 9 | Unknown entry #9 (missing from list) | — | — | — | entry missing from the supplied list |
| 10 | Unknown entry #10 (missing from list) | — | — | — | entry missing from the supplied list |
| 11 | Unknown entry #11 (missing from list) | — | — | — | entry missing from the supplied list |
| 12 | Darceno's Minecarts (1.3+mod) | [Darceno's Minecarts (datapack)](https://modrinth.com/datapack/darcenos-minecarts) `1.3` | Datapack | drop-in | Same release as shipped (`1.3`); install in `world/datapacks`, drop the mod jar. |
| 13 | Just Player Heads (n/a) | [Simple Player Heads](https://modrinth.com/mod/simple-player-heads) `1.2.1+plugin` | Bukkit plugin (folia) | drop-in | `simple-player-heads-plugin-1.2.1.jar`. |
| 14 | Timber Strike (n/a) | [Timber Strike (datapack)](https://modrinth.com/datapack/timber-strike) `3.0`<br>[TreeChopperUltra](https://modrinth.com/mod/treechopperultra) `1.7.0` | Bukkit plugin (folia), Datapack | drop-in, partial | Datapack build of the same project. Plugin alternative if you want per-player toggles: TreeChopperUltra 1.7.0. Plugin form of the same felling behaviour (axe-based, auto-replant, leaf decay, player-placed protection). The datapack build above is the drop-in; this plugin adds per-player commands but is not identical to Timber shift-toggle. |
| 15 | Lithostitched (1.4.11-forge-1.20) | not required | — | not required | Worldgen library: datapack-driven worldgen needs no loader on Folia, so the library is simply not installed. |
| 16 | Tectonic (3.0.17) | [Tectonic (datapack)](https://modrinth.com/datapack/tectonic) `2.2.2` | Datapack | partial | Same project, older line: only Tectonic 2.x ships a 1.20.1 datapack, so 3.x terrain features are missing. It is a downgrade, not an equivalent. |
| 17 | AppleSkin (2.5.1+mc1.20.1) | [AppleSkin (Fabric)](https://modrinth.com/mod/appleskin) `2.5.2+mc1.20.1` | Client mod | keep | Client-side HUD; a Forge client still works against Folia. Fabric build if the client moves to Fabric. |
| 18 | Architectury API (9.2.14+forge) | not required | — | not required | Multi-loader library: not required on Folia - plugin jars are self-contained. |
| 19 | Balm (7.3.44+forge-1.20.1) | not required | — | not required | Library mod: not required on Folia; drops with the mods that needed it. |
| 20 | Cloth Config API (11.1.136+forge) | [Cloth Config API (Fabric)](https://modrinth.com/mod/cloth-config) `11.1.136+fabric` | Client mod | keep | Config library for the client mods; Fabric twin exists if needed. |
| 21 | Collective (n/a) | not required | — | not required | Library mod: not required on Folia; drops with the mods that needed it. |
| 22 | Jade (11.13.3+forge) | [Jade (Fabric)](https://modrinth.com/mod/jade) `11.13.3+fabric` | Client mod | keep | Client overlay mod; Forge client keeps working, Fabric build available. |
| 23 | Just Enough Items (JEI) (15.62.0.219) | [Just Enough Items (Fabric)](https://modrinth.com/mod/jei) `15.75.0.244` | Client mod | keep | Client recipe viewer; Fabric/NeoForge builds exist. |
| 24 | MezzConfig (0.6.8) | not required | — | not required | Config library: not required on Folia; plugin configs are self-contained. |
| 25 | Platform (1.4.2) | not required | — | not required | Library mod: not required on Folia; drops with the mods that needed it. |
| 26 | Fast Leaf Decay (2.0.0) | [Fast Leaf Decay (Bukkit plugin)](https://modrinth.com/mod/fast-leaf-decay) `2.0.1` | Bukkit plugin (folia) | drop-in | `fast-leaf-decay-2.0.1.jar` — the 2.0.0 you ship has no Folia tag, 2.0.1 does. |
| 27 | Canary (n/a) | [PerfoBooster](https://modrinth.com/mod/perfobooster) `2.9` | Bukkit plugin (folia) | partial | Canary is a Lithium fork (tick/game-logic patches). PerfoBooster manages resources at runtime (limits/cleanup); it does not patch the tick loop. Folia's regionised ticking already removes much of Canary's target. |
| 28 | Clumps (n/a) | — | — | none | No Folia XP-orb merger exists. Clumps merges XP orbs, not dropped items - zItemStacker stacks items and is a different target, so it is not a replacement. |
| 29 | FerriteCore (6.0.1) | [Master Optimizer](https://modrinth.com/mod/masteroptimizer) `1.5.0` | Bukkit plugin (folia) | partial | Master Optimizer frees RAM at runtime (entity/chunk/plugin cleanup); FerriteCore reduces the memory footprint of blockstates/models by deduplication. You lose the memory-layout saving; you gain periodic cleanup. |
| 30 | Krypton Reno (26.1.1-1.20.1) | — | — | none | No Folia plugin optimises the netty stack. Modern Networking/PacketEvents are packet APIs for developers, not network optimisers - Paper/Folia's own networking is the only equivalent. |
| 31 | Memory Leak Fix (v1.1.5) | built-in | — | built-in | No standalone plugin exists; Paper/Folia carry the upstream leak fixes. (The Modrinth project 'Memory Leak' is a stress-test tool, not a fix.) |
| 32 | MidnightLib (1.9.2+1.20.1-forge) | not required | — | not required | Config library: not required on Folia; plugin configs are self-contained. |
| 33 | Mobtimizations (n/a) | [Smart Optimizer](https://modrinth.com/mod/smart-optimizer) `5.0` | Bukkit plugin (folia) | partial | Smart Optimizer reacts to low TPS by throttling view/simulation distance and mob AI; Mobtimizations fixes wasteful entity AI tasks in code. Reactive throttle, not the same savings. |
| 34 | ModernFix (5.27.85+mc1.20.1) | [LagFixer](https://modrinth.com/mod/lagfixer) `1.7.2-folia` | Bukkit plugin (folia) | partial | LagFixer is an async lag-relief plugin; ModernFix is a bundle of startup/memory/bug fixes (dynamic resources, mixin patches). Only the 'less lag' outcome overlaps. |
| 35 | Not Enough Recipe Book [NERB] (0.4.1) | [Not Enough Recipe Book (Fabric)](https://modrinth.com/mod/notenoughrecipebook) `0.4.1` | Client mod | keep | Client-side recipe-book removal; Fabric 1.20.1 build of the same release. The Folia server is unaffected. |
| 36 | Packet Fixer (n/a) | — | — | none | No Folia equivalent: PacketEvents is a protocol library for developers, not a fix for oversized packets/NBT/timeouts. Drop it. |
| 37 | Resourceful Config (2.1.3) | not required | — | not required | Config library: not required on Folia; plugin configs are self-contained. |
| 38 | Saturn (n/a) | [NoLag-Ultimate](https://modrinth.com/mod/nolag-ultimate) `21.5.7` | Bukkit plugin (folia) | partial | NoLag-Ultimate's RamFixer does periodic memory cleanup plus TPS monitoring; Saturn tunes memory usage/GC in code. Cleanup vs GC tuning. |
| 39 | ShatterLib / OctoLib (0.5.0.1) | not required | — | not required | Library mod: not required on Folia; drops with the mods that needed it. |
| 40 | Spark (n/a) | [spark (Bukkit plugin, upstream)](https://modrinth.com/mod/spark) `1.10.53` | Upstream plugin | partial | Modrinth hosts the mod only; the Bukkit/paper jar comes from the upstream GitHub release. Same profiler, but Folia support must be verified yourself. |
| 41 | Starlight (Forge) (1.1.2+1.20) | built-in | — | built-in | Paper/Folia ship their own optimised lighting engine - no plugin needed. |
| 42 | AI Improvements (n/a) | [Smart Optimizer](https://modrinth.com/mod/smart-optimizer) `5.0` | Bukkit plugin (folia) | partial | Smart Optimizer throttles AI (and view/sim distance) when TPS drops; AI Improvements tunes vanilla AI goals in code and can disable behaviours. Adaptive throttle vs structural tuning. |
| 43 | Async Locator (1.20-1.3.0) | — | — | none | No Folia equivalent: ChunkManager optimises chunk loading; it does not make /locate structure searches async. Drop it or accept synchronous locate lag. |
| 44 | Get It Together, Drops! (n/a) | [StarStacker](https://modrinth.com/mod/starstacker) `1.0` | Bukkit plugin (folia) | partial | StarStacker merges dropped items into stacks (GITD's core job), but it is a small 1.21.10-targeted plugin with a 1.20.1 folia tag: fewer merge-radius/despawn controls and thin maintenance. |
| 45 | Ksyxis (1.4.6) | built-in | — | built-in | Spawn chunks: Paper/Folia expose keep-spawn-loaded / keep-spawn-loaded-range in world config - no plugin needed. |
| 46 | Noisium (n/a) | built-in | — | built-in | Worldgen-noise optimisation; Folia's regionised chunk generation covers it and no plugin build exists. |
| 47 | Radium (0.12.4) | — | — | none | No Folia equivalent: TickFlow throttles to hold 20 TPS; it is not a Lithium-port game-logic patch set. Drop it. |
| 48 | ServerCore (n/a) | [OptimizationForLB](https://modrinth.com/mod/optimizationforlb) `3.0.2` | Bukkit plugin (folia) | partial | OptimizationForLB is a plugin-level all-in-one (mob stacker, redstone limiter, chunk manager, RAM trimmer, TPS auto-fix); ServerCore is a bundle of code-level patches. Overlap is partial and behaviour differs. |
| 49 | Shinoyuki-BetterAutoSave (0.20.2-forge) | [AutoSaveAll](https://modrinth.com/mod/autosaveall) `2.0.86` | Bukkit plugin (folia) | partial | AutoSaveAll runs a periodic save-all; BetterAutoSave moves chunk/entity serialisation off the main thread. AutoSaveAll does not remove autosave lag spikes and can add them - use it only as a data-loss guard. |
| 50 | Structure Layout Optimizer (1.0.11+1.20.1-forge) | — | — | none | No Folia plugin equivalent - drop it; Paper/Folia worldgen handles structure placement. |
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
| 68 | Beautified Chat [Server] (n/a) | [LPC Minimessage - Chat Formatter](https://modrinth.com/mod/lpc-chat) `4.4.0` | Bukkit plugin (folia) | partial | LPC formats chat from LuckPerms prefixes; Beautified Chat styles individual messages/ranks. No per-message styling or channels - Carbon Chat is the heavier alternative. |
| 69 | Combatlog (2.8.5-forge+1.20.1) | [The Simple Combat Log](https://modrinth.com/mod/thesimplecombatlog) `2.6.1` | Bukkit plugin (folia) | drop-in | `SimpleCombatLog-2.6.1.jar` — stable release. Richer alternative: EternalCombat 2.6.0-SNAPSHOT+3 (snapshot). |
| 70 | TPA Teleport (1.0.0) | [TPA](https://modrinth.com/mod/tpa.66666) `4.0.2` | Bukkit plugin (folia) | drop-in | `TPA-4.0.2.jar` — Folia support stated by the author. Or use HuskHomes 4.11.1, which also covers Waystones. |
| 71 | UltimateAntiSeedCracker (n/a) | [UltimateAntiSeedCracker (datapack)](https://modrinth.com/datapack/ultimateantiseedcracker) `1.0.0` | Datapack | drop-in | Already a datapack; works on Folia unchanged. Plugin alternative: SeedShield 1.0.1. |
| 72 | Custom server jar (not a Modrinth record) (build 72) | Folia 1.20.1 | Server jar | drop-in | Replace the Forge jar with the Folia 1.20.1 build from papermc.io; Forge mods cannot be loaded at all. |

## Totals

- keep: **20**
- partial: **14**
- drop-in: **11**
- not required: **9**
- none: **6**
- unmapped: **4**
- built-in: **4**
- rebuild: **3**
- drop-in, partial: **1**
