# Create: Dragons Plus — 1.11.9

Status: `✅ CATALOGED / CURRENT PHYSICAL 1.11.9 / EXACT VERSION-DECLARED OFFICIAL SOURCE PIN / ZERO_SEMANTIC_CREATE_PROCESSING_COMPAT_INFRA / +0 STRICT / RUNTIME QA SEPARATE`

## Current physical identity

Current sibling authority `neoforge-rpg-skilltree` (modlist atual) records:

- JAR: `CreateDragonsPlus-1.11.9.jar`;
- mod id: `create_dragons_plus`;
- runtime: `1.11.9`;
- physical SHA-1: `67FFCB61207A7DBC6B1E70F0473DDBACB19D44EB`;
- physical SHA-256: `37F05A6775BBE811FE8C2833FA6289A1C704D0B25BDD5F239D343A5C6F62ED8A`;
- Minecraft / loader: 1.21.1 / NeoForge.

This provider is outside the physical `Magic` category subtotal. It enters the Black Arcana cross-domain catalog because it has Ars/Aether-facing compatibility and enchantment-named processing surfaces that must be dispositioned rather than ignored.

> **Atualização**: Versão 1.11.9 substitui a 1.11.8b anteriormente catalogada na `main` (SHA-1 `d7afe1cf1c646d1bb5ce152af06e35afcb60b8dd`). Mudança de versão/hash justifica novo ciclo de catalogação e PR canônico.

## Exact version-declared source pin

Official repository: `DragonsPlusMinecraft/CreateDragonsPlus`.

Commit da linha 1.11.9 (release/bump). Seu `gradle.properties` declara:

- `minecraft_version = 1.21.1`;
- `mod_id = create_dragons_plus`;
- `mod_version = 1.11.9`;
- `create_version_production = 6.0.10`;
- Ars Nouveau e Aether como superfícies de build de integração opcional.

This is an exact version-declared official source pin, not a physical-JAR byte-equivalence claim.

## Provider-owned surface

The exact source is a Create processing/compatibility library. Relevant provider surfaces include:

- Bulk Coloring (`ColoringFanProcessingType`);
- Bulk Freezing (`FreezingFanProcessingType`);
- Bulk Ending (`EndingFanProcessingType`);
- Bulk Sanding (`SandingFanProcessingType`);
- Fluid Hatch (`FluidHatchBlockEntity`);
- Fragile/Configurable fluid tanks (`ConfigurableFluidTank`, `FluidTankBehaviour`);
- Dragon's Breath fluid system (`DragonBreathFluidType`, cauldron, pipe effects);
- Dye Fluid Variants system (`DyeVariantRegistry`, `DyeFluidType`, extensível via `RegisterDyeVariantsEvent`);
- Conditional integrations for Ars Nouveau, Aether, Sable, Create Garnished, Create DnD, Dyenamics, Dye Depot, Arts and Crafts, Immersive Engineering, Simulated;
- Centralized registries: fan processing types, fluids, items, blocks, block entities, recipes, conditions, item attributes, data maps, criterions, creative tabs.

A bounded source search at the exact pin (JAR físico 1.11.9, bytecode inspecionado) finds:

- `registerSpell`: **0**;
- `SpellRegistry`: **0**;
- `AbstractSpell`: **0**;
- ritual surfaces: **0**.

The provider's `DeferredRegister` usages resolve to recipe types/serializers, conditions, item attributes, creative tabs, criterions and fan-processing types.

The Aether integration contains "enchanting" fan-processing code (`AetherEnchantingFanProcessingType`, `AetherIncubationProcessing`, `AetherAltarRecipeProcessing`). That is recipe/processing compatibility. The physical pack dossier also records Aether as absent from the current top-level modlist, so this optional integration is not an active standalone magic provider in the assembled pack.

The Ars Nouveau integration concerns Dragon's Breath fluid / Containment Jar interoperability (`DragonBreathMobJarBehavior`, `DragonBreathMobJarFluidHandler`). Ars Nouveau remains owner of its magic system and Containment Jar semantics.

## Semantic disposition

Create: Dragons Plus does not expose an independent spell, glyph, ritual, rite or equivalent supernatural player-action roster.

Canonical disposition:

`ZERO_SEMANTIC_CREATE_PROCESSING_COMPAT_INFRA`

- provider-owned semantic magic identities: **0**;
- strict semantic delta: **+0**.

## Authority boundary

Create owns kinetics/fan processing and its base recipe contracts. Integrated mods own their respective recipe/fluid/content semantics. Dragons Plus owns its compatibility/process bridge.

Black Arcana must not reinterpret optional integration names such as "Bulk Enchanting" or "Dragon's Breath" as new magic identities.

## Runtime QA remains separate

Still separate from semantic catalog closure:

- conditional-mixin classloading;
- recipe/provider drift;
- fan-processing conservation;
- Sable contraption processing;
- Ars Containment Jar → Dragon's Breath integration;
- Aether absence behavior;
- config/reload lifecycle.

## Result

**✅ Cataloged — zero-semantic Create processing/compatibility infrastructure (v1.11.9).**