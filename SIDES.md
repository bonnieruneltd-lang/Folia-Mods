# UNE Modpack — server-side vs client-side

Two sources are shown for every mod: the pack's own flag (`Side` in the mod list: SERVER, BOTH,
CLIENT) and Modrinth's declared `client_side`/`server_side` (req = required, opt = optional,
unsup = unsupported). Where they disagree the Modrinth value wins for deployment, because it is the
author's declaration of what the jar actually does.

- **53 server-side entries** — 21 server-only + 32 packaged for both sides
- **15 client-side entries** — 3 shaders, 1 resource pack, 11 client mods
- **4 unclassifiable** — list entries #8–#11 were never supplied

In the Folia table only the **S** pack matters: everything below that says CLIENT-ONLY or that has
`unsup` in the server column never reaches the server, and of the server-side entries only those with
a `folia` build (READY / DATAPACK) can be installed — the rest are replaced per `ALTERNATIVES.md`.

## 1. Server side — 53 entries


### 1a. Server-only (pack flag SERVER) — 21 entries

| # | Mod | Shipped | Packs | MR C/S | Folia 1.20.1 | Folia alternative |
|---|-----|---------|-------|--------|-------------|-------------------|
| 12 | Darceno's Minecarts | 1.3+mod | S,N,L,M,H | opt/req | DATAPACK `1.3` | Darceno's Minecarts (datapack) 1.3 |
| 13 | Just Player Heads | n/a | S | unsup/req | BLOCKED | Simple Player Heads 1.2.1+plugin |
| 14 | Timber Strike | n/a | S | opt/req | DATAPACK `3.0` | Timber Strike (datapack) 3.0; TreeChopperUltra 1.7.0 |
| 15 | Lithostitched | 1.4.11-forge-1.20 | N,L,M,H | unsup/req | BLOCKED | not required |
| 16 | Tectonic | 3.0.17 | S,N,L,M,H | opt/req | DATAPACK `2.2.2` | Tectonic (datapack) 2.2.2 |
| 26 | Fast Leaf Decay | 2.0.0 | S | ?/? | READY `2.0.1` | Fast Leaf Decay (Bukkit plugin) 2.0.1 |
| 42 | AI Improvements | n/a | S | unsup/req | BLOCKED | Smart Optimizer 5.0 |
| 43 | Async Locator | 1.20-1.3.0 | S | unsup/req | BLOCKED | ChunkManager 1.5.1 |
| 44 | Get It Together, Drops! | n/a | S | unsup/req | BLOCKED | StarStacker 1.0 |
| 45 | Ksyxis | 1.4.6 | S | unsup/req | BLOCKED | built-in |
| 46 | Noisium | n/a | S | unsup/req | BLOCKED | built-in |
| 47 | Radium | 0.12.4 | S | unsup/req | BLOCKED | TickFlow 1.2 |
| 48 | ServerCore | n/a | S | unsup/req | BLOCKED | OptimizationForLB 3.0.2 |
| 49 | Shinoyuki-BetterAutoSave | 0.20.2-forge | S | unsup/req | BLOCKED | AutoSaveAll 2.0.86 |
| 50 | Structure Layout Optimizer | 1.0.11+1.20.1-forge | S | unsup/req | BLOCKED | — |
| 67 | AntiXray | 1.4.6+1.20.1 | S | unsup/req | BLOCKED | Orebfuscator 5.6.2 |
| 68 | Beautified Chat [Server] | n/a | S | unsup/req | BLOCKED | LPC Minimessage - Chat Formatter 4.4.0 |
| 69 | Combatlog | 2.8.5-forge+1.20.1 | S | unsup/req | BLOCKED | The Simple Combat Log 2.6.1 |
| 70 | TPA Teleport | 1.0.0 | S | unsup/req | BLOCKED | TPA 4.0.2 |
| 71 | UltimateAntiSeedCracker | n/a | S | opt/req | DATAPACK `1.0.0` | UltimateAntiSeedCracker (datapack) 1.0.0 |
| 72 | Custom server jar (not a Modrinth record) | build 72 | S | -/- | UNKNOWN | Folia 1.20.1 |

### 1b. Packaged for both sides (pack flag BOTH) — 32 entries

Sub-groups inside this list: required on both sides (content mods), optional on both
(perf/QoL — the server copy is what matters), and libraries that are only there to
satisfy Forge dependencies (9 of them: Architectury API, Balm, Cloth Config API, Collective, MezzConfig, Platform, MidnightLib, Resourceful Config, ShatterLib / OctoLib).

| # | Mod | Shipped | Packs | MR C/S | Folia 1.20.1 | Folia alternative |
|---|-----|---------|-------|--------|-------------|-------------------|
| 1 | Banners (Talhanations) | 1.0.1 | S,N,L,M,H | req/req | BLOCKED | FlagsH 4.5.5 |
| 2 | ChainVein | 4.3.0 | S,N,L,M,H | req/req | BLOCKED | VeinMiner 2.4.2 |
| 3 | Epic Knights: Armor and Weapons | 10.15 | S,N,L,M,H | req/req | BLOCKED | RP Engine 0.3.3 |
| 4 | Siege Weapons | 0.2.5 | S,N,L,M,H | req/req | BLOCKED | ExecutableItems 7.26.12.8 |
| 5 | Simple Voice Chat | forge-1.20.1-2.6.24 | S,N,L,M,H | opt/opt | READY `bukkit-2.6.24` | Simple Voice Chat (Bukkit plugin) bukkit-2.6.24 |
| 6 | Walking Horses | 1.0.0 | S,N,L,M,H | req/req | BLOCKED | RoadSpeedMounts 1.4.3 |
| 7 | Waystones | 14.1.21+forge-1.20.1 | S,N,L,M,H | req/req | BLOCKED | HuskHomes 4.11.1 |
| 17 | AppleSkin | 2.5.1+mc1.20.1 | S,N,L,M,H | opt/opt | BLOCKED | AppleSkin (Fabric) 2.5.2+mc1.20.1 |
| 18 | Architectury API | 9.2.14+forge | S,N,L,M,H | req/req | BLOCKED | not required |
| 19 | Balm | 7.3.44+forge-1.20.1 | S,N,L,M,H | opt/opt | BLOCKED | not required |
| 20 | Cloth Config API | 11.1.136+forge | N,L,M,H | opt/opt | BLOCKED | Cloth Config API (Fabric) 11.1.136+fabric |
| 21 | Collective | n/a | S | opt/opt | BLOCKED | not required |
| 22 | Jade | 11.13.3+forge | S,N,L,M,H | opt/opt | BLOCKED | Jade (Fabric) 11.13.3+fabric |
| 23 | Just Enough Items (JEI) | 15.62.0.219 | S,N,L,M,H | opt/opt | BLOCKED | Just Enough Items (Fabric) 15.75.0.244 |
| 24 | MezzConfig | 0.6.8 | N,L,M,H | opt/opt | BLOCKED | not required |
| 25 | Platform | 1.4.2 | S,N,L,M,H | opt/opt | BLOCKED | not required |
| 27 | Canary | n/a | S | opt/opt | BLOCKED | PerfoBooster 2.9 |
| 28 | Clumps | n/a | S | opt/opt | BLOCKED | zItemStacker 2.1.0 |
| 29 | FerriteCore | 6.0.1 | S,N,L,M,H | opt/opt | BLOCKED | Master Optimizer 1.5.0 |
| 30 | Krypton Reno | 26.1.1-1.20.1 | S | opt/opt | BLOCKED | Modern Networking 1.2.8-bukkit |
| 31 | Memory Leak Fix | v1.1.5 | S,N,L,M,H | opt/opt | BLOCKED | built-in |
| 32 | MidnightLib | 1.9.2+1.20.1-forge | N,L,M,H | opt/opt | BLOCKED | not required |
| 33 | Mobtimizations | n/a | S | req/req | BLOCKED | Smart Optimizer 5.0 |
| 34 | ModernFix | 5.27.85+mc1.20.1 | S,N,L,M,H | opt/opt | BLOCKED | LagFixer 1.7.2-folia |
| 35 | Not Enough Recipe Book [NERB] | 0.4.1 | S,N,L,M,H | req/req | BLOCKED | Not Enough Recipe Book (Fabric) 0.4.1 |
| 36 | Packet Fixer | n/a | S | opt/opt | BLOCKED | PacketEvents 2.15.0+spigot |
| 37 | Resourceful Config | 2.1.3 | S | opt/opt | BLOCKED | not required |
| 38 | Saturn | n/a | S | opt/opt | BLOCKED | NoLag-Ultimate 21.5.7 |
| 39 | ShatterLib / OctoLib | 0.5.0.1 | S,N,L,M,H | req/req | BLOCKED | not required |
| 40 | Spark | n/a | S | opt/opt | BLOCKED | spark (Bukkit plugin, upstream) 1.10.53 |
| 41 | Starlight (Forge) | 1.1.2+1.20 | S,N,L,M,H | opt/opt | BLOCKED | built-in |
| 66 | Chunky (Pregenerator) | n/a | S | opt/opt | READY `1.3.146` | Chunky (Bukkit plugin) 1.3.146 |

## 2. Client side — 15 entries

Never installed on a server (`server_side = unsupported` for all of them). A Forge
client still connects to a Folia server, so these keep working; the Fabric twin is
listed for a Fabric client.

| # | Mod | Shipped | Packs | MR C/S | Folia 1.20.1 | Folia alternative |
|---|-----|---------|-------|--------|-------------|-------------------|
| 51 | Anti Cords Leaker | n/a | N,L,M,H | req/unsup | CLIENT | none (resource pack) |
| 52 | BadOptimizations | 2.4.1 | S,N,L,M,H | req/unsup | CLIENT | BadOptimizations (Fabric) 3.0.1 |
| 53 | BSL Shaders | 10.1.8 | H | req/unsup | CLIENT | Iris (shader loader) 1.7.6+1.20.1 |
| 54 | Complementary Shaders - Reimagined | r5.9.3 | M | req/unsup | CLIENT | Iris (shader loader) 1.7.6+1.20.1 |
| 55 | Cull Leaves | 4.1.1+1.20.1-forge | N,L,M,H | req/unsup | CLIENT | Cull Leaves (Fabric) 4.1.1+1.20.1-fabric |
| 56 | Dynamic FPS | 3.11.4 | N,L,M,H | req/unsup | CLIENT | Dynamic FPS (Fabric) 3.11.4 |
| 57 | Embeddium | 0.3.31+mc1.20.1 | N,L,M,H | req/unsup | CLIENT | Sodium mc1.20.1-0.5.13-fabric |
| 58 | Entity Culling | 1.11.2 | N,L,M,H | req/unsup | CLIENT | Entity Culling (Fabric) 1.12.2 |
| 59 | ImmediatelyFast | 1.5.5+1.20.4-forge | N,L,M,H | req/unsup | CLIENT | ImmediatelyFast (Fabric) 1.5.5+1.20.4-fabric |
| 60 | Kerria | 1.3.2+1.20.1-forge | N,L,M,H | req/unsup | CLIENT | Kerria (Fabric) 1.4.0+1.20.1-fabric |
| 61 | Optimized Block Entities [OBE] | 1.2.1-patch.3 | N,L,M,H | req/unsup | CLIENT | Optimized Block Entities (Fabric) 1.2.16 |
| 62 | Oculus (shader engine) | 1.20.1-1.8.0 | L,M,H | req/unsup | CLIENT | Iris 1.7.6+1.20.1 |
| 63 | Remove Reloading Screen | 4.0.6.1+mc1.20.1-forge | N,L,M,H | req/unsup | CLIENT | Remove Reloading Screen (Fabric) 4.0.6.1+mc1.20.1-fabric |
| 64 | Embeddium (Rubidium) Extra | 0.5.4.4+mc1.20.1-build.131 | N,L,M,H | req/unsup | CLIENT | Sodium Extra mc1.20.1-0.5.9 |
| 65 | Sildur's Vibrant Shaders (Lite) | 2.02 | L | req/unsup | CLIENT | Iris (shader loader) 1.7.6+1.20.1 |

## 3. Unclassifiable — 4 entries

The supplied list jumps from #7 to #12; these four Content & Gameplay BOTH entries
were never provided. They are almost certainly server-side content mods.

| # | Mod | Shipped | Packs | MR C/S | Folia 1.20.1 | Folia alternative |
|---|-----|---------|-------|--------|-------------|-------------------|
| 8 | Unknown entry #8 (missing from list) | n/a | S,N,L,M,H | -/- | UNKNOWN | — |
| 9 | Unknown entry #9 (missing from list) | n/a | S,N,L,M,H | -/- | UNKNOWN | — |
| 10 | Unknown entry #10 (missing from list) | n/a | S,N,L,M,H | -/- | UNKNOWN | — |
| 11 | Unknown entry #11 (missing from list) | n/a | S,N,L,M,H | -/- | UNKNOWN | — |
