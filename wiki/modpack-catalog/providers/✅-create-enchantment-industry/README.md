# Create: Enchantment Industry — 2.5.4b

Status: `✅ CATALOGED / CURRENT PHYSICAL 2.5.4b / EXACT OFFICIAL SOURCE VERSION PIN / XP+ENCHANTMENT INDUSTRIALIZATION SYSTEM / 0 PROVIDER-OWNED ENCHANTMENT IDENTITIES / 0 SPELLS+GLYPHS+RITUALS / +0 STRICT / RUNTIME ECONOMY QA SEPARATE`

## Current physical identity

Current sibling authority rechecked at `neoforge-rpg-skilltree@b9edb403c06567423d6c101d136b73a1065f2ad4`.

Canonical sibling dossier:

`PROJECT-INSTRUCTIONS/modlist/Addons + Create + Storage + Technology/✅-create-enchantment-industry v2.5.4b.md`

- JAR: `create-enchantment-industry-2.5.4b.jar`;
- mod id: `create_enchantment_industry`;
- runtime: `2.5.4b`;
- Minecraft / loader: 1.21.1 / NeoForge;
- physical SHA-1: `48BE078CAF6BE2B3E43787418625618DC39B7AE1`;
- physical SHA-256: `0230B4DFA5AF59BC91AEF6A26F13165AEEEC7026969CE39C823FC3D198E2241D`;
- physical Create line: `6.0.10`;
- physical Create: Dragons Plus: `1.11.8b` (divergence: 2.5.4b source requires `1.11.9+`);
- physical Apothic Enchanting: `1.6.2` according to the sibling dossier.

CurseForge project/file `688768 / 8762719` published `create-enchantment-industry-2.5.3b.jar` for NeoForge 1.21.1. The 2.5.4b source checkpoint is `7cb2e9f59d83c800b3dde4d0a9123cbcc083c9a5` (2026-10-09).

## Exact official source pin

Official repository:

`DragonsPlusMinecraft/CreateEnchantmentIndustry`

Exact 2.5.4b source checkpoint:

`7cb2e9f59d83c800b3dde4d0a9123cbcc083c9a5`

At that commit, `gradle.properties` declares:

- `minecraft_version = 1.21.1`;
- `neo_version = 21.1.248`, range `[21.1.228,)`;
- `mod_id = create_enchantment_industry`;
- `mod_version = 2.5.4b`;
- Create production baseline `6.0.10`;
- Create: Dragons Plus baseline `1.11.9`, range `[1.11.9,)`;
- Apothic Enchanting baseline/range `1.6.1` / `[1.6.1,)`;
- Apotheosis baseline/range `8.7.0` / `[8.7.0,)`;
- Sable baseline/range `1.6.0` / `[1.6.0,)`;
- Touhou Little Maid conditional integration (new in 2.5.4b);
- `conditional_mixin_version = 0.6.4`;
- `vanillin_version = 1.1.3-41`.

This is an exact **source-version pin**, not a byte-for-byte source-build↔physical-JAR equivalence claim.

## Provider role

Create: Enchantment Industry industrializes Minecraft experience and enchantment processing through Create-style machines and data-driven rules.

Important authority split:

- CEI owns its Liquid Experience representation, machines, recipe/process rules and CEI data maps;
- Minecraft/provider enchantment registries own the enchantments being processed;
- Apothic Enchanting/Apotheosis own their enchantment/affix semantics when their integrations are present;
- Sable owns its physics/transport mechanics; CEI provides block mass/volume data via `data/sable/physics_block_properties/**` and Sable tags `create_enchantment_industry:sable/*`;
- Touhou Little Maid owns its entity/maid mechanics; CEI provides Experience Lantern → maid XP drain via mixin (new in 2.5.4b);
- Create owns its kinetic/processing execution framework;
- Black Arcana retains its own casting, costs, cooldowns, hazards, rituals, Corruption, Strain, Arcane Danger and world-safety runtime;
- RPG Skill Tree receives no enchantment/casting authority from CEI.

## Exact magic-relevant surface

### Enchantment registry boundary

The exact `CEIEnchantments` class registers **enchantment tags only**. It defines seven tag surfaces used by the Blaze Enchanter/Printer:

1. `create_enchantment_industry:enchantment/blaze_enchanter/enchanting` — normal enchanting;
2. `create_enchantment_industry:enchantment/blaze_enchanter/enchanting_exclusive` — normal-enchanting exclusive;
3. `create_enchantment_industry:enchantment/blaze_enchanter/super_enchanting` — super enchanting;
4. `create_enchantment_industry:enchantment/blaze_enchanter/super_enchanting_exclusive` — super-enchanting exclusive;
5. `create_enchantment_industry:enchantment/blaze_enchanter/penalty_curses` — penalty curses;
6. `create_enchantment_industry:enchantment/blaze_enchanter/penalty_curses_deny` — denied penalty curses;
7. `create_enchantment_industry:enchantment/printer/deny` — printer deny.

The exact source tree contains **no provider data definitions under `data/create_enchantment_industry/enchantment/**`**. Enchantment-related packaged data are limited to tags and data maps.

Therefore provider-owned enchantment identities established by CEI 2.5.4b: **0**.

### Enchantment data maps

`CEIDataMaps` registers **fourteen** data maps (all `synced(true)`) keyed by vanilla registries:

**Enchantment registry (4):**
- `enchantment/printing/enchanted_book/custom_cost` — enchanted-book printing custom cost;
- `enchantment/forging/cost_multiplier` — forging cost multiplier;
- `enchantment/forging/split_enchantment_cost_multiplier` — split-enchantment forging cost multiplier;
- `enchantment/super_enchanting/custom_level_extension` — super-enchanting custom level extension (empty at this checkpoint);
- `enchantment/enchantment_processing/rules` — enchantment-processing rules.

**Item registry (1):**
- `item/experience_fuel` — experience fuel values for furnace-like consumers.

**Fluid registry (9):**
- `fluid/unit/experience` — unit experience value for fluid containers;
- `fluid/printing/address` — printing address data;
- `fluid/printing/pattern` — printing pattern data;
- `fluid/printing/copy` — printing copy flags;
- `fluid/printing/custom_name+style` — printing custom name/style;
- `fluid/printing/written_book` — printing written book data;
- `fluid/printing/banner_pattern` — printing banner pattern data.

These maps parameterize processing of existing enchantments/items/fluids. They do not register new enchantments. The packaged `super_enchanting/custom_level_extension.json` is empty at this exact checkpoint.

The generated processing rules explicitly reference existing vanilla `minecraft:mending` and `minecraft:infinity`; those remain Minecraft-owned enchantments.

### Experience / machine domain

Exact source establishes CEI-owned processing infrastructure including:

- `create_enchantment_industry:experience` / Liquid Experience;
- Experience Hatch conversion between player XP and supported experience fluid (2.5.4b: high-level deposit crash fix);
- Mechanical Grindstone / Grindstone Drain;
- Blaze Enchanter;
- Blaze Forger;
- Classic Blaze Enchanter;
- Printer and printing-behaviour registry (`CEIRegistries.PRINTING_BEHAVIOUR_PROVIDER`);
- Experience Lantern (drain/pull XP from players/orbs; 2.5.4b: Touhou Little Maid XP drain via mixin);
- enchanting/super-enchanting templates and Super Experience items/blocks;
- one provider damage type, `create_enchantment_industry:grind`, used by the machinery domain.

These are processing/system/content surfaces, not standalone spells, glyphs or rituals.

### Cross-mod data integration

The exact data maps recognize compatible experience resources, including Ars Nouveau experience gems when Ars is loaded. That is an XP-conversion compatibility route; it does not transfer Ars spell/glyph ownership to CEI.

New in 2.5.4b:
- **Sable integration**: 4 physics block property files (`data/sable/physics_block_properties/create_enchantment_industry_*.json`) assigning `sable:mass` (0.5–8.0) and `sable:volume` (0.5) via Sable tag selectors `#create_enchantment_industry:sable/{light,medium,heavy,super_heavy}_machines`. CEI also defines 4 Sable block tags under `data/create_enchantment_industry/tags/block/sable/**` listing its machines (Infuser, Ender Woven Bag, Gem Cutter, Affix Augmentor, Creative Bookshelf are conditional `required: false`).
- **Touhou Little Maid integration**: Mixin on `ExperienceLanternBlockEntity.drainExp` (tail) calling `TouhouLittleMaidExperienceHelper.drainMaidExperience` when `touhou_little_maid` is loaded. Config `CEITouhouLittleMaidServerConfig` gates the behavior.

Apothic Enchanting and Apotheosis integrations carry forward from 2.5.3b (Infuser, Brass/Creative Bookshelf, Ender Woven Bag; Blaze Composer, Affix Augmentor, Gem Cutter, Salvage Fan, ApEx Ponder).

Ponder datagen fix in 2.5.4b: client ponder scenes no longer crash when Apothic Enchanting/Apotheosis are absent (guarded by `DatagenModLoader.isRunningDataGen()` and `ModIntegration.enabled()` checks).

### Custom registry and content support

`CEIRegistries` adds a CEI registry key for `printing_behaviour`. `CEIDamageTypes` defines `create_enchantment_industry:grind`; CEI also registers Liquid Experience plus processing blocks/items.

These are provider infrastructure/content facts and are not promoted into spell/glyph/ritual identities.

### Apotheosis stat consumption (consumer-side)

CEI bookshelves/Infuser read Apotheosis enchantment stat types (`Eterna`, `Quanta`, `Arcana`) via `ApotheosisStatsHelper`. This is **consumer-side** integration: CEI does not own or define these stats; it reads them when Apotheosis is present.

## Semantic disposition

Under the Black Arcana semantic-magic ledger:

- provider-owned standalone spells: **0**;
- provider-owned glyphs: **0**;
- provider-owned rituals: **0**;
- provider-owned enchantment identities: **0**;
- provider-owned magic semantic identities added to the strict spell/glyph/ritual denominator: **+0**.

CEI remains magic-relevant because it changes enchantment acquisition, levels, processing cost, XP economy and automation. Those are system/economy effects rather than new atomic magic identities.

## Runtime / economy QA remains separate

Catalog closure does not assert that every physical-pack processing path has been runtime-tested.

Important fail-closed QA includes:

- XP ↔ Liquid Experience conservation;
- repeated Experience Hatch transactions (including high-level deposit);
- Mechanical Grindstone disenchant output/XP exactly once;
- Blaze Enchanter and Blaze Forger level/cost settlement;
- super-enchanting caps and per-enchantment data-map overrides;
- Mending interaction;
- Apothic Enchanting Infuser compatibility;
- Printer copying/cost semantics;
- Sable physics/transport behavior with CEI machines;
- Touhou Little Maid XP drain from Experience Lantern;
- recipe/datapack reload idempotence;
- multiplayer/dedicated-server behavior.

No Black Arcana fallback should duplicate those provider-owned settlements.

## Current result

**✅ Cataloged.**

Create: Enchantment Industry 2.5.4b is cataloged as an enchantment/experience industrialization provider with **zero provider-owned spell, glyph, ritual or enchantment identities**. It contributes `+0` to the strict magic-identity denominator while remaining relevant to acquisition/economy/runtime QA.