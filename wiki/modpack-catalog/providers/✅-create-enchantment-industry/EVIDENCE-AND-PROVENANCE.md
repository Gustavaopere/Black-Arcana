# Create: Enchantment Industry 2.5.4b — evidence and provenance

## Physical authority

Current sibling physical authority at `neoforge-rpg-skilltree@b9edb403c06567423d6c101d136b73a1065f2ad4`:

- JAR `create-enchantment-industry-2.5.4b.jar`;
- mod id `create_enchantment_industry`;
- runtime `2.5.4b`;
- SHA-1 `48BE078CAF6BE2B3E43787418625618DC39B7AE1`;
- SHA-256 `0230B4DFA5AF59BC91AEF6A26F13165AEEEC7026969CE39C823FC3D198E2241D`;
- size 1,607,432 bytes.

The sibling dossier remains the current pack authority for installed identity.

## Publisher release

CurseForge project/file:

- project `688768`;
- file `8762719`;
- filename `create-enchantment-industry-2.5.3b.jar`;
- NeoForge / Minecraft 1.21.1;
- Beta release uploaded 2026-08-29;
- publisher note: Apothic Enchanting integration requires 1.6.1+;
- 2.5.3b fix: Infuser crash with Apothic Enchanting 1.6.1+.

2.5.4b is a later source build (commit `7cb2e9f59d83c800b3dde4d0a9123cbcc083c9a5`, 2026-10-09) not yet mirrored to CurseForge at the time of this audit.

## Exact source-version evidence

Official repository: `DragonsPlusMinecraft/CreateEnchantmentIndustry`.

Exact source checkpoint:

`7cb2e9f59d83c800b3dde4d0a9123cbcc083c9a5`

The commit is titled `2.5.4b`, dated 2026-10-09. Its `gradle.properties` changes the project version to `2.5.4b` and pins the development baseline described in the provider README.

The source files carry SPDX `LGPL-3.0-or-later`. Black Arcana retains only factual registry/API/data-shape facts for cataloging and interoperability; no provider code or assets are copied into Black Arcana.

## Exact semantic checks

### No provider enchantment definitions

At the exact source pin:

- `CEIEnchantments` creates tag keys against `Registries.ENCHANTMENT`; it does not register enchantment objects (source: `plus.dragons.createenchantmentindustry.api.registry.CEIEnchantments` — 53 lines, extends `TagRegistry<Enchantment, RegistrateTagsProvider<Enchantment>>`, defines 7 `ModTags` static fields);
- `grep -r "newEnchantment\|\.enchantment(\|EnchantmentTypes" --include="*.java" scratch/decomp_cei_254b` returns **0 hits**;
- recursive source-tree inspection finds no packaged `data/create_enchantment_industry/enchantment/**` definitions (confirmed by JAR inventory: 0 entries under that path);
- packaged enchantment data are under `tags/enchantment/**` (7 JSONs, matching the 7 tag keys 1:1) and `data_maps/enchantment/**` (5 JSONs, matching 4 of the 5 `CEIDataMaps` enchantment data maps — `super_enchanting/custom_level_extension` is empty at source);
- `CEIDataMaps` operates on existing `Registries.ENCHANTMENT` entries.

Result: **0 CEI-owned enchantment identities established**.

### No spell/glyph construction surface

The exact source audit found no provider spell/glyph registry surface. No CEI path or inspected registration class establishes an Ars `AbstractSpellPart`, Iron's `AbstractSpell`, spell registry, glyph registry or ritual registry.

`grep -ri "AbstractSpell\|SpellRegistry\|GlyphRegistry\|RitualRegistry" --include="*.java" scratch/decomp_cei_254b` returns 0 hits.

Result:

- standalone spells: **0**;
- glyphs: **0**;
- rituals: **0**.

### Enchantment system surfaces

Exact source establishes seven CEI enchantment tags and **fourteen** data maps (5 enchantment-keyed, 1 item-keyed, 8 fluid-keyed — `fluid/printing/*` expanded from 5 to 9 entries vs 2.5.3b). These govern eligibility/cost/level-extension/processing behavior of existing enchantments and fluid/item conversions.

The exact generated super-enchanting custom-level-extension map contains an empty `values` object. This is not evidence of provider enchantment creation.

### Sable integration (new in 2.5.4b)

JAR inventory confirms:

- `data/sable/physics_block_properties/create_enchantment_industry_heavy_machines.json` → `{'selector': '#create_enchantment_industry:sable/heavy_machines', 'properties': {'sable:mass': 4.0}}`
- `data/sable/physics_block_properties/create_enchantment_industry_light_machines.json` → `{'selector': '#create_enchantment_industry:sable/light_machines', 'properties': {'sable:mass': 0.5, 'sable:volume': 0.5}}`
- `data/sable/physics_block_properties/create_enchantment_industry_medium_machines.json` → `{'selector': '#create_enchantment_industry:sable/medium_machines', 'properties': {'sable:mass': 2.0}}`
- `data/sable/physics_block_properties/create_enchantment_industry_super_heavy_machines.json` → `{'selector': '#create_enchantment_industry:sable/super_heavy_machines', 'properties': {'sable:mass': 8.0}}`
- 4 CEI Sable block tags under `data/create_enchantment_industry/tags/block/sable/**` with `values` arrays including conditional (`required: false`) entries for Apothic/Apotheosis machines.

Mixin config `create_enchantment_industry.sable.mixins.json` (SHA-1 `D04656EBE9F5139FD65437EADF4808D708001F53`) defines 4 mixins: `CaptureEntityBehaviourMixin`, `ExperienceLightningChargerMixin`, `ExperienceLanternBlockEntityMixin`, `SubLevelAssemblyHelperMixin` — all `@Restriction(require = @Condition("sable"))`.

### Touhou Little Maid integration (new in 2.5.4b)

Mixin config `create_enchantment_industry.touhou_little_maid.mixins.json` (SHA-1 `0618C73F4E6083FF78746EDA6E39712372056D3D`) defines 2 mixins: `ExperienceLanternBlockEntityMixin`, `ExperienceLanternMovementBehaviourMixin` — both `@Restriction(require = @Condition("touhou_little_maid"))`.

Source: `plus.dragons.createenchantmentindustry.integration.touhou_little_maid.mixin.ExperienceLanternBlockEntityMixin` injects at `TAIL` of `drainExp` calling `TouhouLittleMaidExperienceHelper.drainMaidExperience(level, effectiveAABB, tank.getPrimaryHandler())` when `level != null && !level.isClientSide`.

Config `CEITouhouLittleMaidServerConfig` gates the behavior.

### Ponder datagen fix (2.5.4b delta)

`CEIPonderScenes.register` and `CEIAPonderScenes.register` / `CEIAXPonderScenes.register` now guard Apothic/Apotheosis scene registration with `ModIntegration.APOTHIC_ENCHANTING.enabled()` / `ModIntegration.APOTHEOSIS.enabled()` and `DatagenModLoader.isRunningDataGen()` — preventing client crashes when those mods are absent (changelog item for 2.5.4b).

### Apothic Enchanting / Apotheosis (carried forward)

Apothic Enchanting mixin config (3 mixins, SHA-1 `5E0E379F23043F673C69286C1D8B17F45DE55741`), Apotheosis mixin config (3 mixins, SHA-1 `3CCE11D041F27F4D7E0AF5B5AEB6246FEE9C7F58`) — both conditional.

Integration packages unchanged from 2.5.3b: Infuser, Brass/Creative Bookshelf, Ender Woven Bag (Apothic); Blaze Composer, Affix Augmentor, Gem Cutter, Salvage Fan, ApEx Ponder (Apotheosis).

### Custom registry and content support

`CEIRegistries` adds a CEI registry key for `printing_behaviour` (`ResourceKey<Registry<PrintingBehaviourProvider>>`). `CEIDamageTypes` defines `create_enchantment_industry:grind`; CEI also registers Liquid Experience plus processing blocks/items.

### Apotheosis stat consumption (consumer-side)

`ApotheosisStatsHelper` reads Apotheosis stat types (`Eterna`, `Quanta`, `Arcana`) for CEI bookshelves/Infuser. This is **consumer-side** integration: CEI does not own or define these stats; it reads them when Apotheosis is present. Grep for `ARCANA`/`Arcana`/`Eterna`/`Quanta` in CEI source returns only reads from Apotheosis APIs, no definitions.

### Access transformer

`META-INF/accesstransformer.cfg` (SHA-1 `ABD72405DF06BA65DCFBE18BC19D4321C7A37CED`) exposes 4 members of `ExperienceOrb` (`count`, `tryMergeToExisting`, `repairPlayerItems`) and `RecipeProvider.getName()` — all `public`/`public-f` for datagen access.

### Mixin summary

Main config `create_enchantment_industry.mixins.json` (SHA-1 `4BCC787837AAD3DA2C15C9100696BF326D172904`): 12 mixins including `EnchantmentHelperMixin`, `LightningBoltMixin`, `DeployerHandlerMixin`, `ExperienceOrbMixin`, `ItemStackMixin`, `PlayerMixin`, `ServerLevelMixin`, `VillagerTradesMixin`, `BlazeEnchanterBlockEntityMixin`, `BlazeForgerBlockEntityMixin`, `ExperienceLanternBlockEntityMixin`, `PrinterBlockEntityMixin`.

Conditional configs: Apothic (3), Apotheosis (3), Sable (4), Touhou Little Maid (2) — total 24 mixin entries across 5 configs.

## Clean-room conclusion

Catalog decision:

`✅ CATALOGED / +0 STRICT MAGIC IDENTITIES`

Reason: exact physical identity and exact source version are known; the provider's magic relevance is enchantment/XP processing rather than ownership of new spell, glyph, ritual or enchantment identities.

Runtime balance, transaction conservation and integration behavior remain a separate validation layer.