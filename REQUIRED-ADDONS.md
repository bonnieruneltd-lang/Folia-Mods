# Required add-ons — harvesting, generation & storage (Folia 1.20.1)

Part of the core Folia stack in `ALTERNATIVES.md`: these five are **required**, not optional — the Folia
build installs them alongside the 1:1 replacements. Every Modrinth row below is a
**1.20.1 build carrying the `folia` loader tag**, verified against the live API, with the exact file.

## The five required add-ons

| Add-on | Version | File | What it adds | Download |
|--------|---------|------|--------------|----------|
| **Steadfast Rechargeable Tools** | `1.3.0` | `RechargeableTools-1.3.0-mc1.21.jar` | Vein miner + timber + 3x3 mining + tree felling + excavator + auto-harvest in one plugin, with a charge-based economy | [Modrinth](https://modrinth.com/mod/steadfast-rechargeable-tools) |
| **JobsPlus** | `1.0.3` | `JobsPlus.jar` | XP and money for mining / woodcutting / fishing / building; levels and prestige | [Modrinth](https://modrinth.com/mod/jobs-plus) |
| **SmartSpawner** | `1.4.1` | `SmartSpawner-1.4.1.jar` | Placed spawners with a GUI that *produce items and XP* instead of spawning mobs | [Modrinth](https://modrinth.com/mod/smartspawner) |
| **MCrosAutoMiner** | `1.0.0-1.20.all` | `MCrosAutoMiner-1.0.0-1.20.all.jar` | Fully customisable auto-mines — set it up once and let it dig for you | [Modrinth](https://modrinth.com/mod/mcrosautominer) |
| **Networks** | `3.0.12` | `Networks-3.0.12.jar` | Redstone-free automatic storage networks (input / sorting / misc chests) — the AE2-style answer for a plugin server | [Modrinth](https://modrinth.com/mod/networks) |

## Huge storage networks

**Networks 3.0.12** — `Networks-3.0.12.jar` is the one to use. Apache-2.0, source at
`github.com/kwantux/networks`, docs at `networks.kwantux.de`. A network is a group of linked chests:
input containers feed it, sorting containers take only their filtered item, leftover goes to the misc
containers — so a base can dump everything into one wall of chests and have it sorted automatically.
Folia support has been in since 3.0.0 (all 3.0.x builds are tagged `folia, paper, purpur`).
The additional **Networks Terminals** addon (ME-like central access terminal) is distributed from the
project's wiki/Discord, not Modrinth — grab it there if you want AE2-style terminal access.

Applied Energistics 2 and Refined Storage are Forge/Fabric **mods**: they cannot be loaded by Folia,
which is exactly why a plugin network like this is the replacement.

Other Folia-tagged storage options — only if you deliberately replace Networks:

| Plugin | Version | File | What it is |
|--------|---------|------|------------|
| [Backpack Plus](https://modrinth.com/mod/backpack-plus) | `3.2.0` | — | per-player backpacks (Basic / Golden / Diamond tiers) |
| [AxVaults](https://modrinth.com/mod/axvaults) | `2.9.3` | — | permission-based player vaults, any item |
| [ExtraStorage](https://modrinth.com/mod/extrastorage-plugin) | `3.16.3` | — | personal storage that soaks up mined/picked-up items |

## Install (server `plugins/` folder — part of the stack)

```
plugins/
  RechargeableTools-1.3.0-mc1.21.jar
  JobsPlus.jar
  SmartSpawner-1.4.1.jar
  MCrosAutoMiner-1.0.0-1.20.all.jar
  Networks-3.0.12.jar
```

## Notes

- **Rechargeable Tools** ships a single `-mc1.21`-named jar whose game versions also list 1.20.1
  (cross-version jar) — smoke-test it on the Folia 1.20.1 server before going live.
- **JobsPlus** is small/third-party (~700 downloads); `JobSystem` 1.1.5 and `xJobs` 1.0.2 are the
  closest Folia-tagged alternates if you outgrow it.
- **SmartSpawner** is also the anti-lag choice: it produces resources without spawning entities, which
  suits Folia's regionised ticking.
- No auto-pickup helper is included in this set — the Networks input chests already collect what your
  farms and auto-mines drop.

Machine-readable: `data/required_addons.json`; search code `tools/find_generators.py` and
`tools/find_storage.py`.
