# `gaze_greater_aerial_corrupt_rite`

- Provider: **Gaze — A Malum Addon** (`gaze`)
- Version: `1.1.7.1`
- Physical JAR SHA-1: `a8cb3190bde157f78160ce65c202ce2d47fb2041`
- Substrate: **Malum Spirit Rite**
- Rite holder identity: `gaze_greater_aerial_corrupt_rite`
- Family: **Aerial**
- Tier: **Greater**
- Corrupt variant: **Yes**
- State: `CONDITIONAL` (blocked by missing deployed `disableGazeRites` config)

## 1. Identity

| Campo | Valor |
|-------|-------|
| Rite Type ID | `gaze:gaze_greater_aerial_corrupt_rite` |
| Effect Type ID | `gaze:gaze_greater_aerial_corrupt_rite` |
| Effect Class | `com.strawberry.gaze.common.spiritrite.effect.GazeGreaterAerialCorruptedRiteEffect` |
| Rite Tags | `GREATER_RITE` |
| Spirit Cost | 2× Eldritch + 1× Earthen + 1× Aerial |

## 2. Activation

| Parâmetro | Valor |
|-----------|-------|
| Trigger | Malum Spirit Rite activation (block-based rite) |
| Target Type | `FallingBlockEntity` (falling block entities in area) |
| Effect Range | Cube centered on activator: `v` blocks in each direction (AABB: `x±v, y±v, z±v`) |

**Activation Flow:**
1. Player performs Spirit Rite with required spirits (2 Eldritch + 1 Earthen + 1 Aerial) at a block activator
2. Malum validates rite and calls `applyEffect()` on the block activator
3. Effect finds all `FallingBlockEntity` in cubic area of radius `v` (potency)
4. Each falling block gets activator's delta movement added, `hasImpulse = true`
5. Visual particle effect created at activator position

## 3. Conditions

| Condição | Detalhe |
|----------|---------|
| Config Gate | `disableGazeRites` must be `false` in deployed Gaze COMMON config |
| Current Pack Status | **UNKNOWN** — no deployed config evidence in project |
| Rite Registration | Conditional — skipped entirely if `disableGazeRites=true` |
| Target Filter | Only `FallingBlockEntity` instances in AABB |
| Valid Target Check | None beyond class filter |

## 4. Effects

| Efeito | Descrição | Evidência |
|--------|-----------|-----------|
| Falling Block Momentum Transfer | Each `FallingBlockEntity` in area gets activator's delta movement added, `hasImpulse = true` | Lines 26-28: `setDeltaMovement(block.getDeltaMovement().add(activator.getDeltaMovement()))` |
| Particle Effect | `BLOCK_FALL_RITE_EFFECT` particle at activator position | Line 32: `MalumParticleEffectTypes.BLOCK_FALL_RITE_EFFECT` |
| Spirit Visual Effect | Creates particle effect with spirit signature | `createEffect()` line 31-35: `[ELDRITCH, ELDRITCH, EARTHEN, AERIAL]` |

**Note:** This is a **block-effect rite** (extends `SpiritRiteBlockEffect`), not an entity-effect rite. It affects falling blocks (sand, gravel, anvils, etc.) in a cubic area around the activator.

## 5. Parameters & Formulas

| Parâmetro | Fórmula / Valor |
|-----------|-----------------|
| Effect Area | AABB: `activator.pos ± v` in X, Y, Z (`v` = potency) |
| Momentum Transfer | `block.deltaMovement += activator.deltaMovement` |
| Impulse Flag | `block.hasImpulse = true` |
| Spirit Signature | `[ELDRITCH_SPIRIT, ELDRITCH_SPIRIT, EARTHEN_SPIRIT, AERIAL_SPIRIT]` |

## 6. Producers & Consumers

| Role | Component | Relationship |
|------|-----------|--------------|
| **Producer** | `GazeRiteRegistry` | Registers `RiteHolder<SpiritRiteType>` with spirit cost and effect type |
| **Producer** | `GazeSpiritRiteEffectTypes` | Registers `RiteEffectHolder` for `GazeGreaterAerialCorruptedRiteEffect` |
| **Producer** | `GazeGreaterAerialCorruptedRiteEffect` | Implements falling block momentum transfer logic |
| **Consumer** | Malum Spirit Rite System | Hosts rite registration, validation, activation, spirit consumption |
| **Consumer** | Malum `SpiritRiteBlockEffect` base | Provides block activator context, effect creation pipeline |
| **Consumer** | Malum Spirit Types | Defines spirit costs: `ELDRITCH_SPIRIT`, `EARTHEN_SPIRIT`, `AERIAL_SPIRIT` |
| **Consumer** | Malum Particle Types | `BLOCK_FALL_RITE_EFFECT` for visual |

**Boundary:** Gaze owns effect behavior (momentum transfer to falling blocks, area, spirit signature). Malum owns rite framework, spirit economy, block activator system, activation flow.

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
- `GazeRiteRegistry.class` — lines 121-128 (registration, spirit cost)
- `GazeSpiritRiteEffectTypes.class` — lines 66-67 (effect registration)
- `GazeGreaterAerialCorruptedRiteEffect.class` — decompiled logic (falling block momentum)
- Physical JAR SHA-1 match via Modrinth `od4ltbRo` (audit PR #201)

**Limite da Prova:** Contrato técnico estático documentado. Habilitação no pack atual (**UNKNOWN** — precisa `disableGazeRites` deployed config). Runtime behavior, server/client sync, interaction with other falling block mechanics — **NÃO VERIFICADO / fail-closed**.