# Create Dragons Plus 1.11.9 — Semantic Surface Disposition

> Disposição semântica da superfície técnica do provider. Versão 1.11.9 (física), hash SHA-1 `67FFCB61207A7DBC6B1E70F0473DDBACB19D44EB`.

## Resumo executivo

Create Dragons Plus 1.11.9 **não expõe identidades mágicas independentes** (spells, glyphs, rituals, rites, abilities, supernatural player actions). É uma biblioteca de infraestrutura de processamento/compatibilidade Create.

Disposição canônica:

**`ZERO_SEMANTIC_CREATE_PROCESSING_COMPAT_INFRA`**

- Identidades mágicas provider-owned: **0**
- Delta semântico estrito: **+0**

## Busca limitada na fonte exata (1.11.9)

Realizada sobre o JAR físico extraído (`scratch/create-dragons-plus-1.11.9/`) e bytecode inspecionado via `javap`:

| Termo / Superfície | Ocôrrencias | Evidência |
|---|---|---|
| `registerSpell` | 0 | `grep -r "registerSpell" scratch/create-dragons-plus-1.11.9/` → vazio |
| `SpellRegistry` | 0 | `grep -r "SpellRegistry" scratch/create-dragons-plus-1.11.9/` → vazio |
| `AbstractSpell` | 0 | `grep -r "AbstractSpell" scratch/create-dragons-plus-1.11.9/` → vazio |
| `Ritual` (superfície de registro) | 0 | Nenhuma classe implementa/registra ritual surface |
| `DeferredRegister<Spell>` | 0 | Registries resolvem a recipe types, conditions, item attributes, creative tabs, criterions, fan processing types |
| `Ability` / `Perk` / `Mastery` | 0 | Nenhum registro próprio |

## Superfícies técnicas do provider (não-mágicas)

O provider registra e implementa as seguintes superfícies técnicas **Create-centric**:

### 1. Fan Processing Types (bulk processing)
| Tipo | Classe | Descritor técnico |
|------|--------|-------------------|
| **Bulk Coloring** | `ColoringFanProcessingType` | Implementa `FanProcessingType`; processa itens/blocos com dye variants; caches de crafting automático; contact coloring em entidades |
| **Bulk Freezing** | `FreezingFanProcessingType` | Implementa `FanProcessingType`; receitas de freezing via `FreezingRecipe` |
| **Bulk Ending** | `EndingFanProcessingType` | Implementa `FanProcessingType`; receitas de ending via `EndingRecipe`; `affectEntity` |
| **Bulk Sanding** | `SandingFanProcessingType` | Implementa `DynamicParticleFanProcessingType`; catalisadores via tags; `SandingRecipe` |

Todos estendem/implementam contratos base do Create (`com.simibubi.create.content.kinetics.fan.processing.FanProcessingType`). **Create é owner do contrato base**; CDP contribui implementações de compatibilidade.

### 2. Fluid Systems
| Componente | Classe principal | Função |
|------------|------------------|--------|
| **Dragon's Breath Fluid** | `DragonBreathFluidType`, `DragonBreathCauldronBlock`, `DragonsBreathOpenPipeEffect` | Fluid type customizado + cauldron + pipe effect |
| **Dye Fluid Variants** | `DyeFluidType`, `DyeLiquidBlock`, `DyeVariantRegistry`, `DyeVariant` | Sistema extensível de variantes de dye como fluids; `RegisterDyeVariantsEvent` para integrações |
| **Fluid Hatch** | `FluidHatchBlockEntity`, `FluidHatchItemFilling`, `FluidHatchItemFluidTransfer` | Bloco de transferência fluido-item (Create pipe compat) |
| **Configurable Fluid Tanks** | `ConfigurableFluidTank`, `FluidTankBehaviour` | Tanks com predicates de inserção/extração |

### 3. Registries centralizadas (provider-owned)
| Registry | Classe | Conteúdo |
|----------|--------|----------|
| `CDPFanProcessingTypes` | Registra os 4 fan processing types acima |
| `CDPFluidTypes` | Registra Dragon's Breath + Dye fluids |
| `CDPItems` / `CDPBlocks` / `CDPBlockEntities` | Itens, blocos, block entities do mod |
| `CDPRecipes` | Recipe serializers (Coloring, Freezing, Ending, Sanding, Blaze, etc.) |
| `CDPConditions` | Recipe conditions customizadas |
| `CDPItemAttributes` | Item attributes (ex: coloring reach, sanding catalysts) |
| `CDPDataMaps` | Data maps para runtime recipes |
| `CDPCriterions` | Advancement criterions |
| `CDPCreativeModeTabs` | Creative tabs |

### 4. Integrações condicionais (carregadas se mod alvo presente)

| Integração | Superfície exposta | Owner semântico |
|------------|-------------------|-----------------|
| **Ars Nouveau** | `DragonBreathMobJarBehavior` (JarBehavior para EnderDragon → Dragon's Breath fluid), `DragonBreathMobJarFluidHandler` | **Ars Nouveau** (Containment Jar, Mob Jar, sistema de magia) |
| **Aether** | `AetherEnchantingFanProcessingType` (incubation/enchanting via fan), `AetherAltarRecipeProcessing`, `AetherFreezingCompat` | **Aether** (Incubation, Enchanting, Freezing recipes) |
| **Sable** | Mixins para contraption processing | **Sable** |
| **Create Garnished** | `CreateGarnishedFanCompat` (freezing), data maps | **Create Garnished** |
| **Create DnD** | `CreateDndFanCompat` (ending, freezing, sanding) | **Create DnD** |
| **Dyenamics / Dye Depot / Arts & Crafts** | Dye variant registrations | Respectivos mods |
| **Immersive Engineering** | `ImmersiveEngineeringFluidHatchCompat` | **Immersive Engineering** |
| **Simulated** | Fragile fluid tanks, fan processing extensions | **Simulated** |

**Regra de fronteira**: Cada mod integrado é owner de sua semântica mágica/receita. CDP expõe **apenas bridges de processamento Create** (fan processing, fluid transfer, data maps).

## Nomes que **não** criam identidades mágicas

Os seguintes termos aparecem no código mas **não** denotam spells/rituals/abilities player-facing:

| Termo | Contexto real | Por que não é identidade mágica |
|-------|--------------|--------------------------------|
| "Enchanting" (em `AetherEnchantingFanProcessingType`) | Fan processing type que consome Aether Incubation/Enchanting recipes | É **recipe processing via Create fan**, não spell casting |
| "Dragon's Breath" | Fluid type + Mob Jar behavior para extrair fluid do Ender Dragon | É **fluid logistics**, não dragon magic player-facing |
| "Incubation" (em `AetherIncubationProcessing`) | Tenta achar e processar `IncubationRecipe` do Aether via fan | É **automação de receita Aether**, não ritual player |
| "Bulk Coloring/Freezing/Ending/Sanding" | Fan processing types para processamento em massa | São **industrial processing**, não magia |
| "MobJarBehavior" | Behavior para Containment Jar do Ars Nouveau | É **integração de fluid handler**, não spell |

## Authority boundary (reafirmado)

| Domínio | Owner |
|---------|-------|
| Kinetics/fan processing base contracts | **Create** |
| Recipe types/serializers base | **Create** |
| Ars Nouveau magic system, Containment Jar, spells | **Ars Nouveau** |
| Aether Incubation, Enchanting, Freezing, items | **Aether** |
| Sable contraptions | **Sable** |
| Create Garnished / DnD content | **Respectivos mods** |
| CDP fan processing implementations, fluid systems, compat bridges | **Create Dragons Plus** |

Black Arcana **não deve** reinterpretar nomes de compatibilidade ("Bulk Enchanting", "Dragon's Breath processing") como novas identidades mágicas player-facing.

## Resultado

**Disposição confirmada: `ZERO_SEMANTIC_CREATE_PROCESSING_COMPAT_INFRA`**

- 0 identidades mágicas provider-owned
- +0 delta semântico estrito
- Catálogo técnico estático nivel 2: superfícies técnicas documentadas, contratos Create mapeados, integrações condicionais dispostas
- Runtime QA (mixin classloading, recipe drift, fan processing conservation, config/reload) permanece **separado** do fechamento semântico