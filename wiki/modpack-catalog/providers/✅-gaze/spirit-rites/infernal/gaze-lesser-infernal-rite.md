# `gaze_lesser_infernal_rite`

- Provider: **Gaze — A Malum Addon** (`gaze`)
- Version: `1.1.7.1`
- Physical JAR SHA-1: `a8cb3190bde157f78160ce65c202ce2d47fb2041`
- Substrate: **Malum Spirit Rite**
- Rite holder identity: `gaze_lesser_infernal_rite`
- Family: **Infernal**
- Tier: **Lesser**
- Corrupt variant: **No**
- State: `CONDITIONAL` (blocked by missing deployed `disableGazeRites` config)

## 1. Identity

| Campo | Valor |
|-------|-------|
| Rite Type ID | `gaze:gaze_lesser_infernal_rite` |
| Effect Type ID | `gaze:gaze_lesser_infernal_rite` |
| Effect Class | `com.strawberry.gaze.common.spiritrite.effect.GazeLesserInfernalRiteEffect` |
| Rite Tags | `LESSER_RITE` |
| Spirit Cost | 1× Eldritch + 1× Earthen + 1× Infernal |

## 2. Activation

| Parâmetro | Valor |
|-----------|-------|
| Trigger | Malum Spirit Rite activation (block-based rite) |
| Target Type | Block-based — transmute stone to netherrack |
| Effect Range | Square radius `max(0, (int)potency - 1)` at activator's Y level |
| Targeting Logic | Iterates X/Z grid, checks for stone blocks, transmutes to netherrack |

**Activation Flow:**
1. Player performs Spirit Rite with required spirits (1 Eldritch + 1 Earthen + 1 Infernal) at a block activator
2. Malum validates rite and calls `applyEffect()` on the block activator
3. Effect computes `radius = max(0, (int)potency - 1)`
4. Iterates X/Z grid `activator.pos ± radius` (same Y level)
5. For each `STONE` block → `setBlockAndUpdate(NETHERRACK)` + visual effect
6. Creates visual spirit effect at each transmute position

## 3. Conditions

| Condição | Detalhe |
|----------|---------|
| Config Gate | `disableGazeRites` must be `false` in deployed Gaze COMMON config |
| Current Pack Status | **UNKNOWN** — no deployed config evidence in project |
| Rite Registration | Conditional — skipped entirely if `disableGazeRites=true` |
| Target Blocks | `STONE` blocks only at activator's Y level |
| Transmute Condition | Block state is exactly `Blocks.STONE` |

## 4. Effects

| Efeito | Descrição | Evidência |
|--------|-----------|-----------|
| Stone to Netherrack | Transmutes stone blocks to netherrack | Line 26: `setBlockAndUpdate(targetPos, Blocks.NETHERRACK.defaultBlockState())` |
| Spirit Visual Effect | Creates particle effect at each transmute position | Line 27: `[ELDRITCH, EARTHEN, INFERNAL]` |

**Note:** This is a **block transmutation** rite — it converts stone to netherrack, useful for building nether-like terrain without a portal.

## 5. Parameters & Formulas

| Parâmetro | Fórmula / Valor |
|-----------|-----------------|
| Transmute Radius | `Math.max(0, (int)potency - 1)` blocks in X/Z |
| Y Level | Activator's Y (no vertical iteration) |
| Block Check | `Blocks.STONE` only |
| Output Block | `Blocks.NETHERRACK.defaultBlockState()` |
| Spirit Signature | `[ELDRITCH_SPIRIT, EARTHEN_SPIRIT, INFERNAL_SPIRIT]` |

## 6. Producers & Consumers

| Role | Component | Relationship |
|------|-----------|--------------|
| **Producer** | `GazeRiteRegistry` | Registers `RiteHolder<SpiritRiteType>` with spirit cost and effect type |
| **Producer** | `GazeSpiritRiteEffectTypes` | Registers `RiteEffectHolder` for `GazeLesserInfernalRiteEffect` |
| **Producer** | `GazeLesserInfernalRiteEffect` | Implements stone-to-netherrack transmute logic |
| **Consumer** | Malum Spirit Rite System | Hosts rite registration, validation, activation, spirit consumption |
| **Consumer** | Malum `SpiritRiteBlockEffect` base | Provides block activator context, effect creation pipeline |
| **Consumer** | Malum Spirit Types | Defines spirit costs: `ELDRITCH_SPIRIT`, `EARTHEN_SPIRIT`, `INFERNAL_SPIRIT` |
| **Consumer** | Minecraft `Blocks.STONE` / `Blocks.NETHERRACK` | Source and target block states |

**Boundary:** Gaze owns effect behavior (transmute rule, radius, spirit signature). Malum owns rite framework, spirit economy, block activator system. Minecraft owns block states and updates.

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
- `GazeRiteRegistry.class` — lines 145-152 (registration, spirit cost)
- `GazeSpiritRiteEffectTypes.class` — lines 72-73 (effect registration)
- `GazeLesserInfernalRiteEffect.class` — decompiled logic (stone transmute)
- Physical JAR SHA-1 match via Modrinth `od4ltbRo` (audit PR #201)

**Limite da Prova:** Contrato técnico estático documentado. Habilitação no pack atual (**UNKNOWN** — precisa `disableGazeRites` deployed config). Runtime behavior, server/client block sync, performance at high potency — **NÃO VERIFICADO / fail-closed**.