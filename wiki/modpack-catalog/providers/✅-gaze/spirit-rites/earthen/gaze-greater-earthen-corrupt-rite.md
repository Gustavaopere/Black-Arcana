# `gaze_greater_earthen_corrupt_rite`

- Provider: **Gaze — A Malum Addon** (`gaze`)
- Version: `1.1.7.1`
- Physical JAR SHA-1: `a8cb3190bde157f78160ce65c202ce2d47fb2041`
- Substrate: **Malum Spirit Rite**
- Rite holder identity: `gaze_greater_earthen_corrupt_rite`
- Family: **Earthen**
- Tier: **Greater**
- Corrupt variant: **Yes**
- State: `CONDITIONAL` (blocked by missing deployed `disableGazeRites` config)

## 1. Identity

| Campo | Valor |
|-------|-------|
| Rite Type ID | `gaze:gaze_greater_earthen_corrupt_rite` |
| Effect Type ID | `gaze:gaze_greater_earthen_corrupt_rite` |
| Effect Class | `com.strawberry.gaze.common.spiritrite.effect.GazeGreaterEarthenCorruptedRiteEffect` |
| Rite Tags | `GREATER_RITE` |
| Spirit Cost | 2× Eldritch + 2× Earthen |

## 2. Activation

| Parâmetro | Valor |
|-----------|-------|
| Trigger | Malum Spirit Rite activation (block-based rite) |
| Target Type | Block-based — plants block items from dropped items onto solid ground |
| Effect Range | AABB centered on activator inflated by `range = max(0, (int)potency)` |
| Targeting Logic | For each `ItemEntity` carrying a `BlockItem`, finds a placeable position within 1 block below/around the item |

**Activation Flow:**
1. Player performs Spirit Rite with required spirits (2 Eldritch + 2 Earthen) at a block activator
2. Malum validates rite and calls `applyEffect()` on the block activator
3. Effect computes `range = max(0, (int)potency)` and AABB = `activator.pos inflated by range`
4. For each `ItemEntity` in AABB:
   - If item is a `BlockItem`:
     - Check 3×3 grid below item position (`dx, dz ∈ [-1, 1]`, `groundPos = itemPos.offset(dx, -1, dz)`)
     - If ground is solid render AND block above is empty:
       - `setBlockAndUpdate(placePos, blockItem.getBlock().defaultBlockState())`
       - Shrink stack (discard entity if empty)
       - Create visual effect at placed position
       - Stop after first successful placement

## 3. Conditions

| Condição | Detalhe |
|----------|---------|
| Config Gate | `disableGazeRites` must be `false` in deployed Gaze COMMON config |
| Current Pack Status | **UNKNOWN** — no deployed config evidence in project |
| Rite Registration | Conditional — skipped entirely if `disableGazeRites=true` |
| Target Items | Any `ItemEntity` carrying a `BlockItem` |
| Placement Condition | Solid block below + empty space above (3×3 grid below item) |
| No Limit | No cap on number of blocks placed (all items in range) |

## 4. Effects

| Efeito | Descrição | Evidência |
|--------|-----------|-----------|
| Block Planting | Places `BlockItem`'s block at a valid location near the item | Line 39: `setBlockAndUpdate(placePos, blockItem.getBlock().defaultBlockState())` |
| Item Consumption | Shrinks stack; discards entity when empty | Lines 40-42 |
| Spirit Visual Effect | Creates particle effect at each placed block | Lines 46-51: `[ELDRITCH, ELDRITCH, EARTHEN, EARTHEN]` |

**Note:** This is a **block auto-placement** rite — it places any `BlockItem` dropped near the rite onto nearby solid ground. Unlike the normal Greater (seeds only), this works with ALL block items.

## 5. Parameters & Formulas

| Parâmetro | Fórmula / Valor |
|-----------|-----------------|
| Effect Range | `Math.max(0, (int)potency)` (AABB inflate) |
| Placement Grid | 3×3 below item position (`dx, dz ∈ [-1, 1]`, Y -1) |
| Placement Condition | `groundState.isSolidRender()` AND `level.isEmptyBlock(placePos)` |
| Spirit Signature | `[ELDRITCH_SPIRIT, ELDRITCH_SPIRIT, EARTHEN_SPIRIT, EARTHEN_SPIRIT]` |

## 6. Producers & Consumers

| Role | Component | Relationship |
|------|-----------|--------------|
| **Producer** | `GazeRiteRegistry` | Registers `RiteHolder<SpiritRiteType>` with spirit cost and effect type |
| **Producer** | `GazeSpiritRiteEffectTypes` | Registers `RiteEffectHolder` for `GazeGreaterEarthenCorruptedRiteEffect` |
| **Producer** | `GazeGreaterEarthenCorruptedRiteEffect` | Implements block auto-placement logic |
| **Consumer** | Malum Spirit Rite System | Hosts rite registration, validation, activation, spirit consumption |
| **Consumer** | Malum `SpiritRiteBlockEffect` base | Provides block activator context, effect creation pipeline |
| **Consumer** | Malum Spirit Types | Defines spirit costs: `ELDRITCH_SPIRIT`, `EARTHEN_SPIRIT` |
| **Consumer** | Minecraft `BlockItem` | Item type that triggers placement |
| **Consumer** | Minecraft Block Placement | `setBlockAndUpdate()` with solid/empty checks |

**Boundary:** Gaze owns effect behavior (placement logic, range, spirit signature). Malum owns rite framework, spirit economy, block activator system. Minecraft owns block placement mechanics.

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
- `GazeRiteRegistry.class` — lines 81-88 (registration, spirit cost)
- `GazeSpiritRiteEffectTypes.class` — lines 32-33 (effect registration)
- `GazeGreaterEarthenCorruptedRiteEffect.class` — decompiled logic (block placement)
- Physical JAR SHA-1 match via Modrinth `od4ltbRo` (audit PR #201)

**Limite da Prova:** Contrato técnico estático documentado. Habilitação no pack atual (**UNKNOWN** — precisa `disableGazeRites` deployed config). Runtime behavior, block placement edge cases, server/client sync — **NÃO VERIFICADO / fail-closed**.