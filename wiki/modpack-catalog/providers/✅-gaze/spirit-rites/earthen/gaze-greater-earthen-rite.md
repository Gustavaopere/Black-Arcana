# `gaze_greater_earthen_rite`

- Provider: **Gaze — A Malum Addon** (`gaze`)
- Version: `1.1.7.1`
- Physical JAR SHA-1: `a8cb3190bde157f78160ce65c202ce2d47fb2041`
- Substrate: **Malum Spirit Rite**
- Rite holder identity: `gaze_greater_earthen_rite`
- Family: **Earthen**
- Tier: **Greater**
- Corrupt variant: **No**
- State: `CONDITIONAL` (blocked by missing deployed `disableGazeRites` config)

## 1. Identity

| Campo | Valor |
|-------|-------|
| Rite Type ID | `gaze:gaze_greater_earthen_rite` |
| Effect Type ID | `gaze:gaze_greater_earthen_rite` |
| Effect Class | `com.strawberry.gaze.common.spiritrite.effect.GazeGreaterEarthenRiteEffect` |
| Rite Tags | `GREATER_RITE` |
| Spirit Cost | 2× Eldritch + 2× Earthen |

## 2. Activation

| Parâmetro | Valor |
|-----------|-------|
| Trigger | Malum Spirit Rite activation (block-based rite on farmland) |
| Target Type | Block-based — plants seeds from nearby dropped seed items |
| Effect Range | Cube: `radius = max(0, (int)potency)` blocks in all directions; seeds from `ItemEntity` in AABB, planting on `FarmBlock` with air above |
| Targeting Logic | Finds all `ItemEntity` in AABB containing `ItemTags.VILLAGER_PLANTABLE_SEEDS`, then iterates farmland positions to plant |

**Activation Flow:**
1. Player performs Spirit Rite with required spirits (2 Eldritch + 2 Earthen) on farmland
2. Malum validates rite and calls `applyEffect()` on the block activator
3. Effect computes:
   - `radius = max(0, (int)potency)`
   - AABB effect bounds: `center ± potency` in all directions
   - Collects all `ItemEntity` in AABB that carry `VILLAGER_PLANTABLE_SEEDS` items
4. `maxSeeds = radius * radius` (capped planting count)
5. Iterates X/Z grid `center ± radius` on the **activator's Y level**:
   - If block is `FarmBlock` AND block above is air:
     - Find first seed entity with a `BlockItem` whose block is `CropBlock`
     - `setBlockAndUpdate(above, crop.defaultBlockState())`
     - Shrink the seed stack (discard entity if empty)
     - Create visual effect at planted position
6. No visual effect if no seeds available

## 3. Conditions

| Condição | Detalhe |
|----------|---------|
| Config Gate | `disableGazeRites` must be `false` in deployed Gaze COMMON config |
| Current Pack Status | **UNKNOWN** — no deployed config evidence in project |
| Rite Registration | Conditional — skipped entirely if `disableGazeRites=true` |
| Target Blocks | `FarmBlock` positions with air above (activator's Y level) |
| Seed Source | `ItemEntity` in AABB with items tagged `VILLAGER_PLANTABLE_SEEDS` |
| Plant Filter | Seed item must be `BlockItem` whose block is `CropBlock` |
| Planting Cap | `radius * radius` seeds maximum |

## 4. Effects

| Efeito | Descrição | Evidência |
|--------|-----------|-----------|
| Seed Planting | Plants crops on bare farmland using nearby dropped seeds | Line 46: `level.setBlockAndUpdate(above, crop.defaultBlockState())` |
| Seed Consumption | Shrinks seed stack; discards entity when empty | Lines 47-49 |
| Spirit Visual Effect | Creates particle effect at each planted position | Lines 53-61: `[ELDRITCH, ELDRITCH, EARTHEN, EARTHEN]` |

**Note:** This rite **plants** crops (opposite of the Lesser harvest rite). It uses seeds dropped on the ground within the effect area.

## 5. Parameters & Formulas

| Parâmetro | Fórmula / Valor |
|-----------|-----------------|
| Plant Radius (X/Z) | `Math.max(0, (int)potency)` |
| Seed Collection Bounds | AABB: `center ± potency` in X, Y, Z |
| Max Seeds Planted | `radius * radius` |
| Seed Tag Filter | `ItemTags.VILLAGER_PLANTABLE_SEEDS` |
| Plant Condition | `FarmBlock` + air above |
| Spirit Signature | `[ELDRITCH_SPIRIT, ELDRITCH_SPIRIT, EARTHEN_SPIRIT, EARTHEN_SPIRIT]` |

## 6. Producers & Consumers

| Role | Component | Relationship |
|------|-----------|--------------|
| **Producer** | `GazeRiteRegistry` | Registers `RiteHolder<SpiritRiteType>` with spirit cost and effect type |
| **Producer** | `GazeSpiritRiteEffectTypes` | Registers `RiteEffectHolder` for `GazeGreaterEarthenRiteEffect` |
| **Producer** | `GazeGreaterEarthenRiteEffect` | Implements seed planting logic |
| **Consumer** | Malum Spirit Rite System | Hosts rite registration, validation, activation, spirit consumption |
| **Consumer** | Malum `SpiritRiteBlockEffect` base | Provides block activator context, effect creation pipeline |
| **Consumer** | Malum Spirit Types | Defines spirit costs: `ELDRITCH_SPIRIT`, `EARTHEN_SPIRIT` |
| **Consumer** | Minecraft `ItemTags.VILLAGER_PLANTABLE_SEEDS` | Seed item filter |
| **Consumer** | Minecraft `CropBlock` / `FarmBlock` | Plant target and source |

**Boundary:** Gaze owns effect behavior (planting logic, cap, spirit signature). Malum owns rite framework, spirit economy, block activator system. Minecraft owns seed/crop/farmland mechanics.

## 7. Authorship & State

| Atributo | Valor |
|----------|-------|
| Mod Author | Strawberry (Gaze) |
| Mod ID | `gaze` |
| Version | `1.1.7.1` |
| JAR SHA-1 | `a8cb3190bde157f78160ce65c202ce2d47fb2041` |
| Minecraft | 1.21.1 |
| Loader | NeoForge 21.1.248 |
| Audit Status | **EXACT HASH-MATCHED ARTIFACT / STRUCTURAL REGISTRY AUDIT CLOSED** |
| Catalog State | `CONDITIONAL` (Phase 2BJ) — blocked by missing deployed `disableGazeRites` config |
| Config Gate | `disableGazeRites` (COMMON boolean, default `false` in code) |
| Deployed Config Evidence | **NÃO DISPONÍVEL** |
| Runtime QA | **NÃO VERIFICADO** |

## 8. Interoperabilidade Observável

| Ponto | Status | Detalhe |
|-------|--------|---------|
| Malum Spirit Rite Registry | ✅ Registrado | Via `GazeRiteRegistry.RITES` DeferredRegister |
| Malum Effect Type Registry | ✅ Registrado | Via `GazeSpiritRiteEffectTypes.EFFECTS` DeferredRegister |
| Malum Progression/Codex | ✅ Referenciado | Provider progression setup references all 26 rites |
| Spirit Economy | ✅ Compatível | Consumes standard Malum spirits |
| Config Gate | ⚠️ Conditional | `disableGazeRites` blocks all 26 rites if true |
| Black Arcana Adapter | ❌ Não existe | Fail-closed |

---

**Evidência Primária:**
- `GazeRiteRegistry.class` — lines 73-80 (registration, spirit cost)
- `GazeSpiritRiteEffectTypes.class` — lines 30-31 (effect registration)
- `GazeGreaterEarthenRiteEffect.class` — decompiled logic (seed planting)
- Physical JAR SHA-1 match via Modrinth `od4ltbRo` (audit PR #201)

**Limite da Prova:** Contrato técnico estático documentado. Habilitação no pack atual (**UNKNOWN** — precisa `disableGazeRites` deployed config). Runtime behavior, seed item interactions, server/client sync — **NÃO VERIFICADO / fail-closed**.