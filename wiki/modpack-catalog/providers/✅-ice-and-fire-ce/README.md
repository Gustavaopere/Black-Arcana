# Ice And Fire Community Edition - 2.2.2 (physical installed, drift note)

Status: PHYSICAL_ID_CONFIRMED (2.2.2) / PRIOR CATALOG WAS 2.1.2 / ACTION INVENTORY NOT RE-VERIFIED FOR 2.2.2 / FAIL-CLOSED

## Installed physical authority (local modpack, this pass)

- Current JAR (installed): `IceAndFireCE-2.2.2-1.21.1-neoforge.jar`
- Mod id (mods.toml): `iceandfire`
- Runtime version (mods.toml): `2.2.2`
- Minecraft / loader: `1.21.1` / NeoForge ([21.1.248,))
- Physical SHA-1: `4a880074fd19c3d506c122349b7138a239598317`
- Physical size: `20954411 bytes`
- License (mods.toml): LGPL-3.0
- Deps (mods.toml): uranus [2.3.2,), jupiter [2.3,) required; mixin/access transformer declared.

Hash/size computed locally (read-only). mods.toml extracted read-only.

## Drift from prior catalog (2.1.2)

Prior repo catalog documented 2.1.2 (`iceandfire-2.1.2.jar`, SHA-1 `0786f4142b7cabd958688f68beef3e63e9c0ae8b`, CF file `8757837`, source pin `0cf5a245...`). Installed is 2.2.2 (different SHA-1/size/version). The 2.1.2 source-pin, action-family counts (8 COUNTED_EXACT + 1 conditional), and QA notes do NOT transfer automatically to 2.2.2.

## Structural observation (read-only JAR name presence, not semantic certification)

The 2.2.2 JAR contains entries matching the 9 previously cataloged action item families (cockatrice_scepter, deathworm_gauntlet x3 colors, gorgon_head, lich_staff, pixie_wand, siren_flute, summoning_crystal variants, stymphalian_feather_bundle, ghost_sword). This confirms item-name presence only; behavior, gating (e.g. phantasmal blade Jupiter gate), reachability, and runtime semantics for 2.2.2 remain NAO VERIFICADO.

## Prior 2.1.2 catalog (kept below as historical, not re-certified for 2.2.2)

# Ice And Fire Community Edition — 2.1.2

Status: `✅ CATALOGED / EXACT PHYSICAL=PUBLISHER ARTIFACT / EXACT 2.1.2 SOURCE-SEMVER PIN / 9/9 ACTION FAMILIES MATERIALIZED / 8 COUNTED_EXACT + 1 CONDITIONAL / +8 STRICT / RUNTIME QA SEPARATE`

## Current physical authority

- pack JAR: `iceandfire-2.2.2.jar`;
- mod id: `iceandfire`;
- runtime: `2.2.2`;
- Minecraft / loader: 1.21.1 / current pack NeoForge 21.1.250;
- physical SHA-1: `4a880074fd19c3d506c122349b7138a239598317`;
- CurseForge project/file: `1040076 / 8757837`.

Exact NON-MERGE audit branch `audit/iceandfire-ce-2.2.2-exact-artifact-2026-12-20` materialized File `8757837` and hard-verified the same SHA-1. Physical↔publisher identity is closed.

## Exact release source authority

The public `IAFEnvoy/IceAndFire-CE` `1.21.1` branch has since advanced to 2.1.3. The exact last 2.1.2 checkpoint is `0cf5a2458e1ccf552b9859531ee21c4816e5a686`. Its `gradle.properties` declares Minecraft 1.21.1, NeoForge 21.1.248, mod id `iceandfire` and `mod_version=2.1.2`. The following gradle-properties change (`7d0bb2f93db02877c23d49f3379b2857caf3105d`) explicitly bumps the branch to 2.1.3.

The source pin is version-exact for semantic corroboration, but is not asserted byte-identical to the publisher JAR.

## Current semantic inventory

Exact artifact inspection + exact 2.2.2 source close **9 independent active magic-action families**. Hash-gated exact-JAR run `36323035696` closes provider-native recipe/loot acquisition for seven; current-pack runtime audit `36327488231` closes Dread Lich Staff acquisition through exact 2.1.2 equipment behavior plus NeoForge 21.1.250 inherited equipment-drop semantics.

### Strict-counted — 8

1. Cockatrice Scepter — sustained withering beam; exact current recipe + recipe advancement;
2. Deathworm Gauntlet — active lunge/strike family; three color recipes, one semantic family;
3. Gorgon Head — petrification action; exact Gorgon entity loot table;
4. Dread Lich Staff — projectile staff; exact current JAR equips Dread Liches in `MAINHAND`, and exact current-pack NeoForge 21.1.250 gives ordinary hand equipment a `0.085` drop chance through the inherited `Mob` equipment-drop path;
5. Pixie Wand — pixie magic-charge projectile; exact current recipe;
6. Siren Flute — targeted charm/love action; exact current recipe;
7. Summoning Crystal — teleport a bound Fire/Ice/Lightning dragon; three variant recipes, one semantic family;
8. Stymphalian Feather Bundle — radial eight-feather volley; exact current recipe.

These eight contribute **+8 `COUNTED_EXACT`** semantic objects.

### Remaining conditional — 1

- **Ghost Sword / Phantasmal Blade** — exact current recipe/advancement acquisition is closed, but the swing projectile reads provider-native Jupiter gate `tools.phantasmalBladeAbility`. The deployed value is not available in authoritative project evidence.
See [`ACTIVE-MAGIC-INVENTORY.md`](ACTIVE-MAGIC-INVENTORY.md) and [`DREAD-LICH-STAFF-EXACT-RUNTIME-REACHABILITY.md`](DREAD-LICH-STAFF-EXACT-RUNTIME-REACHABILITY.md).

Object-level catalog: [ACTION-CARDS-2.1.2.md](ACTION-CARDS-2.1.2.md).

Individual-card materialization checkpoint: [`INDIVIDUAL-ACTION-CARDS-CHECKPOINT.md`](INDIVIDUAL-ACTION-CARDS-CHECKPOINT.md).

## Explicit exclusions

- Dread Queen Staff — exact 2.1.2 source says it currently has no usage;
- Cyclops Eye — passive `inventoryTick` aura, not a player-selected action;
- Dragon Flute — provider creature-command/control utility;
- Dragon Horn — dragon storage/restore lifecycle utility;
- Tide Trident — provider trident weapon mechanics rather than a distinct magic-action identity;
- silver/dragonblood/dragonsteel post-hit `BuiltinAbilities` — downstream weapon procs, not independently selected casts/actions.

## Runtime authority

Ice And Fire CE remains authority for dragons, mythical mobs, tame/ownership/growth state, Dragon Forge, item/power settlement, Jupiter config and worldgen. Black Arcana must not duplicate those runtimes.

## Runtime QA remains separate

Strict semantic inventory closure does not certify:

- deployed `tools.phantasmalBladeAbility`;
- current full-pack worldgen/entity availability;
- multiplayer/network settlement;
- item durability/cooldown/config balance;
- interaction with addons or other magic providers.

## Result

**✅ Cataloged.** All **9/9** independent magic-action families are materialized object-by-object. Eight exact, provider-reachable families are strict-counted; Ghost Sword / Phantasmal Blade remains deployment-config conditional. Current strict contribution: **+8**.

## References
- `SummoningCrystalItem.javap.txt` (scratch/evidence/iaf-222/)
- SHA-1 do JAR: `4a880074fd19c3d506c122349b7138a239598317`
- `DragonSummoning.boundDragon(itemStack)` método
- `IafDataComponents.NBT_COMPOUND` registry
- `IafDataComponents.CRYSTAL_DRAGON_DATA` registry
- `IafCommonConfig.tools.summoningCrystalCooldown` config entry
- `StoneStatueEntity.buildStatueEntity` entity