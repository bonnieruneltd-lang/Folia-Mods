# Newly added mods that are *different projects* from the original Forge equivalents

Two groups: (A) brand-new add-ons that had no Forge counterpart in the pack at all, and (B) Folia
replacements that come from a **different author/project** than the Forge mod they replace. Every
version below is a 1.20.1 build with Modrinth's `folia` loader tag.

## A. Brand-new add-ons (nothing in the pack does this)

| Add-on | Version | File | Adds |
|--------|---------|------|------|
| Steadfast Rechargeable Tools | `1.3.0` | `RechargeableTools-1.3.0-mc1.21.jar` | vein miner + timber + 3x3 + excavator + auto-harvest in one, charge economy |
| JobsPlus | `1.0.3` | `JobsPlus.jar` | jobs/XP/money progression for mining, woodcutting, fishing |
| SmartSpawner | `1.4.1` | `SmartSpawner-1.4.1.jar` | GUI spawners that produce items + XP instead of mobs |
| MCrosAutoMiner | `1.0.0-1.20.all` | `MCrosAutoMiner-1.0.0-1.20.all.jar` | configurable auto-mines |
| Networks | `3.0.12` | `Networks-3.0.12.jar` | automatic chest storage networks (AE2-style) |
| SlateCore (optional) | `1.0.0` | `SlateCore-1.0.0.jar` | deepslate generator |

## B. Server-side swaps \u2014 different project than the shipped mod

| # | Was (Forge) | Becomes (Folia) | Version | File | Parity |
|---|-------------|-----------------|---------|------|--------|
| 2 | ChainVein 4.3.0 | **VeinMiner** | `2.4.2` | `veinminer-paper-2.4.2.jar` | drop-in |
| 3 | Epic Knights 10.15 | **CraftEngine** | `26.11` | `craft-engine-paper-plugin-26.11.jar` | rebuild items |
| 7 | Waystones 14.1.21 | **HuskHomes** | `4.11.1` | `HuskHomes-Paper-4.11.1.jar` | partial (homes/warps, no blocks) |
| 13 | Just Player Heads | **Simple Player Heads** | `1.2.1+plugin` | `simple-player-heads-plugin-1.2.1.jar` | drop-in |
| 14 | Timber Strike | **TreeChopperUltra** | `1.7.0` | `TreeChopper-1.7.0.jar` | partial (plugin form) |
| 28 | Clumps | **zItemStacker** | `2.1.0` | `zItemStacker-2.1.0.jar` | partial |
| 42 | AI Improvements | **Smart Optimizer** | `5.0` | `SmartOptimizer.jar` | partial (adaptive AI throttle) |
| 49 | Shinoyuki-BetterAutoSave 0.20.2 | **AutoSaveAll** | `2.0.86` | `AutoSaveAll-2.0.86-ALPHA.jar` | partial |
| 67 | AntiXray 1.4.6 | **Orebfuscator** | `5.6.2` | `orebfuscator-bukkit-5.6.2.jar` | drop-in |
| 68 | Beautified Chat [Server] | **LPC Minimessage** | `4.4.0` | `LPC-4.4.0.jar` | partial |
| 69 | Combatlog 2.8.5 | **The Simple Combat Log** | `2.6.1` | `SimpleCombatLog-2.6.1.jar` | drop-in |
| 70 | TPA Teleport 1.0.0 | **TPA** | `4.0.2` | `TPA-4.0.2.jar` | drop-in |
| 72 | Forge server jar | **Folia 1.20.1** | `1.20.1` | papermc.io | platform swap |

## C. Client-side swaps \u2014 different project

| # | Was (Forge) | Becomes (Fabric) | Version |
|---|-------------|------------------|---------|
| 57 | Embeddium 0.3.31 | **Sodium** | `mc1.20.1-0.5.13-fabric` |
| 62 | Oculus 1.20.1-1.8.0 | **Iris** | `1.7.6+1.20.1` |
| 64 | Embeddium (Rubidium) Extra 0.5.4.4 | **Sodium Extra** | `mc1.20.1-0.5.9` |

(The three shader packs \u2014 BSL 10.1.8, Complementary Reimagined r5.9.3, Sildur's 2.02 \u2014 are not
replaced at all; they stay the same packs and just need Iris/Oculus as the loader.)

## Not new \u2014 same project, different artefact (for contrast)

Simple Voice Chat `bukkit-2.6.24`, Fast Leaf Decay `2.0.1`, Chunky `1.3.146`, Darceno's Minecarts
datapack `1.3`, Timber datapack `3.0`, Tectonic datapack `2.2.2`, UltimateAntiSeedCracker datapack
`1.0.0`, spark upstream `1.10.53`, and all the Fabric twins (AppleSkin, Cloth Config, Jade, JEI,
BadOptimizations, Cull Leaves, Dynamic FPS, Entity Culling, ImmediatelyFast, Kerria, OBE, RRLS).
