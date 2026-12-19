# `gaze_lesser_earthen_rite`

- Provider: **Gaze — A Malum Addon** (`gaze`)
- Version: `1.1.7.1`
- Physical JAR SHA-1: `a8cb3190bde157f78160ce65c202ce2d47fb2041`
- Substrate: **Malum Spirit Rite**
- Rite holder identity: `gaze_lesser_earthen_rite`
- Family: **Earthen**
- Tier: **Lesser**
- Corrupt variant: **No**
- State: `CONDITIONAL` (blocked by missing deployed `disableGazeRites` config)

## 1. Identity

| Campo | Valor |
|-------|-------|
| Rite Type ID | `gaze:gaze_lesser_earthen_rite` |
| Effect Type ID | `gaze:gaze_lesser_earthen_rite` |
| Effect Class | `com.strawberry.gaze.common.spiritrite.effect.GazeLesserEarthenRiteEffect` |
| Rite Tags | `LESSER_RITE` |
| Spirit Cost | 1× Eldritch + 1× Aerial + 1× Earthen |

## 2. Activation

| Parâmetro | Valor |
|-----------|-------|
| Trigger | Malum Spirit Rite activation (block-based rite on farmland) |
| Target Type | Block-based — harvests mature crops |
| Effect Range | Cube above center: `radius = (int)potency - 1` blocks in X/Z, 1 block up |
| Targeting Logic | Checks block above activator; if mature crop, harvests all mature crops in radius |

**Activation Flow:**
1. Player performs Spirit Rite with required spirits (1 Eldritch + 1 Aerial + 1 Earthen) on farmland
2. Malum validates rite and calls `applyEffect()` on the block activator
3. Effect checks block above activator — if `CropBlock` at max age:
   - Iterates X/Z grid `center.above() ± radius`
   - For each `CropBlock` at max age → `destroyBlock(pos, true)` (drops items)
4. Creates visual spirit effect at each harvested position

## 3. Conditions

| Condição | Detalhe |
|----------|---------|
| Config Gate | `disableGazeRites` must be `false` in deployed Gaze COMMON config |
| Current Pack Status | **UNKNOWN** — no deployed config evidence in project |
| Rite Registration | Conditional — skipped entirely if `disableGazeRites=true` |
| Trigger Block | Must be on farmland with mature crop **directly above** activator |
| Harvest Filter | Only `CropBlock` at max age within X/Z radius |
| No Yield | `destroyBlock` with `true` = drops items normally |

## 4. Effects

| Efeito | Descrição | Evidência |
|--------|-----------|-----------|
| Crop Harvest | Destroys mature crops, dropping items (`destroyBlock(pos, true)`) | Line 30: `level.destroyBlock(targetPos, true)` |
| Spirit Visual Effect | Creates particle effect at each harvested position | Line 31-33: `[ELDRITCH, AERIAL, EARTHEN]` |

**Note:** This is a **harvest** rite — it only works on mature crops directly above the rite block. It drops the items like a normal harvest (no XP, no bonemeal interaction).

## 5. Parameters & Formulas

| Parâmetro | Fórmula / Valor |
|-----------|-----------------|
| Harvest Radius | `Math.max(0, (int)potency - 1)` blocks in X/Z |
| Trigger | `CropBlock.isMaxAge()` on block above activator |
| Harvest Filter | `CropBlock.isMaxAge()` at each position |
| Spirit Signature | `[ELDRITCH_SPIRIT, AERIAL_SPIRIT, EARTHEN_SPIRIT]` per harvested crop |

## 6. Producers & Consumers

| Role | Component | Relationship |
|------|-----------|--------------|
| **Producer** | `GazeRiteRegistry` | Registers `RiteHolder<SpiritRiteType>` with spirit cost and effect type |
| **Producer** | `GazeSpiritRiteEffectTypes` | Registers `RiteEffectHolder` for `GazeLesserEarthenRiteEffect` |
| **Producer** | `GazeLesserEarthenRiteEffect` | Implements crop harvest logic |
| **Consumer** | Malum Spirit Rite System | Hosts rite registration, validation, activation, spirit consumption |
| **Consumer** | Malum `SpiritRiteBlockEffect` base | Provides block activator context, effect creation pipeline |
| **Consumer** | Malum Spirit Types | Defines spirit costs: `ELDRITCH_SPIRIT`, `AERIAL_SPIRIT`, `EARTHEN_SPIRIT` |
| **Consumer** | Minecraft `CropBlock` | Target block type for harvest |

**Boundary:** Gaze owns effect behavior (harvest logic, radius, spirit signature). Malum owns rite framework, spirit economy, block activator system. Minecraft owns crop blocks and item drops.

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
- `GazeRiteRegistry.class` — lines 57-64 (registration, spirit cost)
- `GazeSpiritRiteEffectTypes.class` — lines 26-27 (effect registration)
- `GazeLesserEarthenRiteEffect.class` — decompiled logic (crop harvest)
- Physical JAR SHA-1 match via Modrinth `od4ltbRo` (audit PR #201)

**Limite da Prova:** Contrato técnico estático documentado. Habilitação no pack atual (**UNKNOWN** — precisa `disableGazeRites` deployed config). Runtime behavior, crop item drops, server/client sync — **NÃO VERIFICADO / fail-closed**.