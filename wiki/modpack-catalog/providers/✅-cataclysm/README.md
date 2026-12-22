# L_Ender's Cataclysm — 3.33

Status: `✅ CATALOGED / EXACT PHYSICAL=PUBLISHER ARTIFACT / 24 DISCRETE SUPERNATURAL ITEM-EQUIPMENT ACTIONS + 3 DELIBERATE SUMMONING RITUALS / 27 COUNTED_EXACT / ORDINARY WEAPON MODES + BOSS-RESPAWN INFRA EXCLUDED / RUNTIME QA SEPARATE`

## Current physical identity

Current sibling authority: `neoforge-rpg-skilltree@682a62c13c38215691be24361ffd303abb32dc01`.

Certified dossier:

`PROJECT-INSTRUCTIONS/modlist/Adventure and RPG + Armor, Tools, and Weapons + Mobs + Structures/✅-l-enders-cataclysm v3.33.md`

- physical row: **#368**;
- JAR: `L_Ender's Cataclysm 1.21.1-3.33.jar`;
- mod id: `cataclysm`;
- runtime: `3.33`;
- Minecraft / loader: 1.21.1 / NeoForge;
- physical SHA-1: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`.

## Exact publisher-artifact closure

NON-MERGE evidence PR **#495** audited the exact current publisher artifact and hard-gated it against the physical pack fingerprint.

- final exhaustive audit HEAD: `b72fc9ff0ffd23da7bccc11363e3fb8c94f8283a`;
- exact-artifact run: `36893767327` — **SUCCESS**;
- same-head Black Arcana CI: `36893767138` — **SUCCESS**;
- evidence artifact: `11178651951`;
- evidence digest: `sha256:7dcec77b436265c83e30481227fc5effc53bc789cb646bcbbf26f1760d5984b7`;
- CurseForge project/file: `551586 / 8706841`;
- publisher SHA-1: `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`;
- publisher SHA-256: `23921a268acc8b695291f12e89c5e4c261ee5f59a3b6d763793461efb3e7e1d6`;
- bytes: `73,375,661`.

The publisher SHA-1 exactly equals the current physical sibling SHA-1. A later file carrying the same 3.33 version label was explicitly rejected by the audit because its SHA-1 differed; it is not projected onto the installed pack.

The exact artifact contains **4,236 archive entries / 1,313 classes / 2,923 non-class resources / 67 top-level item classes / 63 combat entity-effect classes / 899 provider data paths**. The exhaustive audit disassembled every exact item class and generated an activation index rather than selecting candidates by item name.

See [`EXACT-3.33-ARTIFACT-AUDIT.md`](EXACT-3.33-ARTIFACT-AUDIT.md).

> ⚠️ **Installed-binary drift (logged 2026-12-22).** The catalog closure remains pinned to the exact audited publisher artifact 3.33 (SHA-1 `5ff39c0eddfa08ea0e921bdcb17da7f32f0b00ce`, 73,375,661 B, CurseForge `551586 / 8706841`). The JAR now installed in the pack is `L_Ender's Cataclysm 1.21.1-3.33.jar` (SHA-1 `f0310277167c82fd16a5c2bab220b5c5c262f133`, 73,375,667 B, verified 2026-12-22); the container-repackaging divergence is already noted in the provider ledger and fichas. The static contract against the installed binary therefore remains **conditional / NOT VERIFIED**: no method, constant or flow equivalence is demonstrated for the installed file. Without re-certification or a fresh audit of the installed binary, no behavior claim for the current installation is published; installed-binary identity is not inferred.


Official source repository: `lender544/new1.20.1`, branch `1.21`.

The release-correlated 3.33 checkpoint used for semantic naming/control-flow corroboration is:

`fe6d06e79d98fcbf22fbd8aee153c65a1d9eb3cd`

dated 2026-08-22. Later September commits on the moving branch are not projected backward into the installed artifact.

The source is used only for bounded factual reconciliation. No source implementation, assets or localization prose are copied into Black Arcana.

## Semantic inventory

The exact current Cataclysm base contributes **27 semantic magic objects** under the Black Arcana metric:

- **24 discrete supernatural player actions** hosted by items/equipment;
- **3 deliberate boss-summoning ritual actions** tied to provider world structures.

Detailed cards: [`actions/README.md`](actions/README.md).

27 individual cards are linked in that index. Materialization checkpoint: [`INDIVIDUAL-ACTION-CARDS-CHECKPOINT.md`](INDIVIDUAL-ACTION-CARDS-CHECKPOINT.md).

### Action-owner summary

| Provider owner | Counted actions |
|---|---:|
| Ancient Spear | 1 |
| Astrape | 1 |
| Bulwark of the Flame | 1 |
| Ceraunus | 1 |
| Gauntlet of Bulwark | 2 |
| Gauntlet of Guard | 1 |
| Gauntlet of Maelstrom | 1 |
| Infernal Forge | 1 |
| Sandstorm in a Bottle | 1 |
| Soul Render | 2 |
| The Annihilator | 1 |
| The Immolator | 1 |
| The Incinerator | 1 |
| Tidal Claws | 2 |
| Void Core | 1 |
| Void Forge | 1 |
| Wrath of the Desert | 1 |
| Ignitium Helmet | 1 |
| Cursium Helmet | 1 |
| Cursium Boots | 1 |
| Bloom Stone Pauldrons | 1 |
| Altar of Fire / Ignis summon | 1 |
| Altar of Abyss / Leviathan summon | 1 |
| Cursed Tombstone / Maledictus summon | 1 |
| **Total** | **27** |

Each counted item/equipment root has an exact current provider acquisition reference in the hash-matched JAR through a recipe, smithing/weapon-infusion route or boss loot table. Ritual reachability is separately closed by exact structure NBT plus provider-owned trigger-item/acquisition evidence where applicable.

## Ritual closure

Three world interactions qualify as discrete ritual identities rather than ordinary machines or encounter triggers:

1. **Ignis Summoning** — player places the provider Burning Ashes offering into the Altar of Fire; the altar runs a timed sequence and server-spawns Ignis. The exact JAR places the altar in the Burning Arena structure and supplies provider routes for Burning Ashes.
2. **Leviathan Summoning** — player places Abyssal Sacrifice into the Altar of Abyss; the altar runs the timed sequence and server-spawns The Leviathan. The exact JAR places the altar in the Sunken City and packages two Abyssal Sacrifice recipes.
3. **Maledictus Summoning** — after the provider cooldown powers the Cursed Tombstone, deliberate player interaction lights it and starts the timed Maledictus summon. The exact JAR places the tombstone in the Frosted Prison structure.

These are counted once each. Particles, block breaking, screen shake, spawned attack entities and boss lifecycle are downstream consequences.

## Cataloged but excluded from the semantic numerator

The exact provider also contains many active gameplay surfaces that do **not** become separate semantic magic objects:

- ordinary primary weapon modes such as conventional throw/fire/launcher behavior;
- Ceraunus normal anchor throw, while its separate wave-fan branch is counted;
- Brontes and Coral Spear/Bardiche throw behavior;
- Cursed Bow, Laser Gatling, Meat Shredder and shoulder-weapon primary firing modes;
- Dungeon Eyes / structure locators;
- skull/effigy/bucket pet or entity materialization;
- passive armor/Curios effects and ordinary on-hit behavior;
- Altar of Amethyst recipe processing;
- Altar of Void automatic proximity encounter spawn;
- five post-defeat `Boss Respawner` configurations.

The five boss-respawner variants are one generic post-defeat encounter-reset mechanism parameterized with boss EntityType + Eye item. Counting Ender Guardian, Harbinger, Scylla, Ancient Remnant and Netherite Monstrosity as five separate rituals would duplicate one infrastructure mechanism rather than enumerate five provider-owned magic identities.

Reliquified L_Ender's Cataclysm remains a separate provider and its seven Relics ability roots are not duplicates of these Cataclysm base actions.

## Authority boundary

L_Ender's Cataclysm owns its boss/structure lifecycle, weapon and equipment actions, attachments/cooldowns, projectiles/effects, ritual blocks, offerings, boss respawn infrastructure, loot and worldgen.

Black Arcana catalogs those identities but must not create a second Cataclysm cooldown, action settlement, boss spawn or loot authority. Cataclysm addons remain separate semantic owners where they register their own actions/spells/abilities.

## Runtime QA remains separate

Catalog closure does not assert assembled-pack runtime PASS. Remaining QA includes full-pack dedicated-server behavior, deployed Cataclysm config, action cooldown values, multiplayer packets, block protection/destruction interaction, worldgen coexistence, boss lifecycle/restart behavior, exact addon compatibility and post-defeat respawn behavior.

These gates do not reopen the closed semantic denominator.

## Result

**✅ Cataloged — `COUNTED_EXACT`.**

Current Cataclysm 3.33 semantic inventory: **27 exact-current discrete supernatural actions/rituals**.

Strict semantic delta: **+27**.
