# `gaze_lesser_aerial_corrupt_rite`

- Provider: **Gaze — A Malum Addon** (`gaze`)
- Version: `1.1.7.1`
- Physical JAR SHA-1: `a8cb3190bde157f78160ce65c202ce2d47fb2041`
- Substrate: **Malum Spirit Rite**
- Rite holder identity: `gaze_lesser_aerial_corrupt_rite`
- Family: **Aerial**
- Tier: **Lesser**
- Corrupt variant: **Yes**
- State: `CONDITIONAL` (blocked by missing deployed `disableGazeRites` config)

## 1. Identity

| Campo | Valor |
|-------|-------|
| Rite Type ID | `gaze:gaze_lesser_aerial_corrupt_rite` |
| Effect Type ID | `gaze:gaze_lesser_aerial_corrupt_rite` |
| Effect Class | `com.strawberry.gaze.common.spiritrite.effect.GazeLesserAerialCorruptRiteEffect` |
| Rite Tags | `RADIAL_EFFECT` |
| Spirit Cost | 1× Eldritch + 2× Aerial |

## 2. Activation

| Parâmetro | Valor |
|-----------|-------|
| Trigger | Malum Spirit Rite activation (player-performed rite) |
| Target Type | `LivingEntity` (all living entities in radius) |
| Effect Range | Determined by rite potency (`v` parameter), radius = `(int)potency - 1` |
| Targeting Logic | `findNearbyTargets()` — uses Malum's base radial target finder, then applies knockback |

**Activation Flow:**
1. Player performs Spirit Rite with required spirits (1 Eldritch + 2 Aerial)
2. Malum validates rite and calls `applyEffect()` for each target found
3. `findNearbyTargets()` gets entities in radius, then applies knockback **away from** the rite center
4. `applyEffect()` called per target, creates visual spirit effect

## 3. Conditions

| Condição | Detalhe |
|----------|---------|
| Config Gate | `disableGazeRites` must be `false` in deployed Gaze COMMON config |
| Current Pack Status | **UNKNOWN** — no deployed config evidence in project |
| Rite Registration | Conditional — skipped entirely if `disableGazeRites=true` |
| Target Filter | Any `LivingEntity` in radius (no additional filters) |
| Valid Target Check | None beyond base Malum radial finder |

## 4. Effects

| Efeito | Descrição | Evidência |
|--------|-----------|-----------|
| Knockback Away from Center | Each target pushed **away from** rite center with velocity 0.5 | `findNearbyTargets()` lines 26-28: `entity.position().subtract(sourceVec).normalize().scale(0.5)` |
| Hurt Marked | `entity.hurtMarked = true` (visual indicator) | Line 29 |
| Spirit Visual Effect | Creates particle effect with spirit signature | `createEffect()` line 36: `[ELDRITCH, AERIAL, AERIAL]` |

**Knockback Direction:** Corrupt variant pushes entities **away from** the rite center (subtract center from entity position — opposite of normal variant).

## 5. Parameters & Formulas

| Parâmetro | Fórmula / Valor |
|-----------|-----------------|
| Radius | `Math.max(0, (int)potency - 1)` |
| Knockback Strength | 0.5 (fixed) |
| Knockback Direction | Away from center: `(entity - source).normalize() * 0.5` |
| Spirit Signature | `[ELDRITCH_SPIRIT, AERIAL_SPIRIT, AERIAL_SPIRIT]` |

## 6. Producers & Consumers

| Role | Component | Relationship |
|------|-----------|--------------|
| **Producer** | `GazeRiteRegistry` | Registers `RiteHolder<SpiritRiteType>` with spirit cost and effect type |
| **Producer** | `GazeSpiritRiteEffectTypes` | Registers `RiteEffectHolder` for `GazeLesserAerialCorruptRiteEffect` |
| **Producer** | `GazeLesserAerialCorruptRiteEffect` | Implements knockback-away-from-center logic |
| **Consumer** | Malum Spirit Rite System | Hosts rite registration, validation, activation, spirit consumption |
| **Consumer** | Malum `SpiritRiteEntityEffect` base | Provides radial target finding, effect creation pipeline |
| **Consumer** | Malum Spirit Types | Defines spirit costs: `ELDRITCH_SPIRIT`, `AERIAL_SPIRIT` |

**Boundary:** Gaze owns effect behavior (knockback direction, spirit signature). Malum owns rite framework, spirit economy, target finding, activation flow.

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
- `GazeSpiritRiteEffectTypes.class` — lines 50-51 (effect registration)
- `GazeLesserAerialCorruptRiteEffect.class` — decompiled logic (knockback away from center)
- Physical JAR SHA-1 match via Modrinth `od4ltbRo` (audit PR #201)

**Limite da Prova:** Contrato técnico estático documentado. Habilitação no pack atual (**UNKNOWN** — precisa `disableGazeRites` deployed config). Runtime behavior, server/client sync, potency scaling edge cases — **NÃO VERIFICADO / fail-closed**.