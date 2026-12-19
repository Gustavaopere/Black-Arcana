# `gaze_lesser_earthen_corrupt_rite`

- Provider: **Gaze — A Malum Addon** (`gaze`)
- Version: `1.1.7.1`
- Physical JAR SHA-1: `a8cb3190bde157f78160ce65c202ce2d47fb2041`
- Substrate: **Malum Spirit Rite**
- Rite holder identity: `gaze_lesser_earthen_corrupt_rite`
- Family: **Earthen**
- Tier: **Lesser**
- Corrupt variant: **Yes**
- State: `CONDITIONAL` (blocked by missing deployed `disableGazeRites` config)

## 1. Identity

| Campo | Valor |
|-------|-------|
| Rite Type ID | `gaze:gaze_lesser_earthen_corrupt_rite` |
| Effect Type ID | `gaze:gaze_lesser_earthen_corrupt_rite` |
| Effect Class | `com.strawberry.gaze.common.spiritrite.effect.GazeLesserEarthenCorruptedRiteEffect` |
| Rite Tags | `POTION_EFFECT` (base class `SpiritRitePotionEffect`) |
| Spirit Cost | 1× Eldritch + 1× Aerial + 1× Earthen |
| Potion | `MobEffects.LUCK` |

## 2. Activation

| Parâmetro | Valor |
|-----------|-------|
| Trigger | Malum Spirit Rite activation (entity-targeted rite) |
| Target Type | `LivingEntity` (all living entities in radius) |
| Effect Range | Determined by Malum's base radial target finder (potency-based) |
| Targeting Logic | Base radial effect targeting |

**Activation Flow:**
1. Player performs Spirit Rite with required spirits (1 Eldritch + 1 Aerial + 1 Earthen)
2. Malum validates rite and finds targets via base radial finder
3. For each target, `applyEffect()` applies Luck + visual

## 3. Conditions

| Condição | Detalhe |
|----------|---------|
| Config Gate | `disableGazeRites` must be `false` in deployed Gaze COMMON config |
| Current Pack Status | **UNKNOWN** — no deployed config evidence in project |
| Rite Registration | Conditional — skipped entirely if `disableGazeRites=true` |
| Target Filter | Any `LivingEntity` in radius |
| Valid Target Check | None beyond base Malum radial finder |

## 4. Effects

| Efeito | Descrição | Evidência |
|--------|-----------|-----------|
| Luck Potion | Applies `MobEffects.LUCK` for 600 ticks (30 seconds), amplifier 0 | Line 22: `new MobEffectInstance(MobEffects.LUCK, 600, 0)` |
| Spirit Visual Effect | Creates particle effect with spirit signature | `createEffect()` line 23: `[ELDRITCH, AERIAL, EARTHEN]` |

**Note:** Luck improves fishing rolls, loot table randomization, and other vanilla "luck" mechanics.

## 5. Parameters & Formulas

| Parâmetro | Fórmula / Valor |
|-----------|-----------------|
| Luck Duration | 600 ticks (30 seconds) |
| Luck Amplifier | 0 |
| Spirit Signature | `[ELDRITCH_SPIRIT, AERIAL_SPIRIT, EARTHEN_SPIRIT]` |

## 6. Producers & Consumers

| Role | Component | Relationship |
|------|-----------|--------------|
| **Producer** | `GazeRiteRegistry` | Registers `RiteHolder<SpiritRiteType>` with spirit cost and effect type |
| **Producer** | `GazeSpiritRiteEffectTypes` | Registers `RiteEffectHolder` for `GazeLesserEarthenCorruptedRiteEffect` |
| **Producer** | `GazeLesserEarthenCorruptedRiteEffect` | Implements Luck potion application |
| **Consumer** | Malum Spirit Rite System | Hosts rite registration, validation, activation, spirit consumption |
| **Consumer** | Malum `SpiritRitePotionEffect` base | Provides potion effect framework, spirit holder for effect visual |
| **Consumer** | Malum Spirit Types | Defines spirit costs: `ELDRITCH_SPIRIT`, `AERIAL_SPIRIT`, `EARTHEN_SPIRIT` |
| **Consumer** | Minecraft `MobEffects.LUCK` | Vanilla potion effect applied to targets |

**Boundary:** Gaze owns effect behavior (Luck duration, spirit signature). Malum owns rite framework, spirit economy, potion effect base class. Minecraft owns Luck effect mechanics.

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
- `GazeRiteRegistry.class` — lines 65-72 (registration, spirit cost)
- `GazeSpiritRiteEffectTypes.class` — lines 28-29 (effect registration)
- `GazeLesserEarthenCorruptedRiteEffect.class` — decompiled logic (Luck potion)
- Physical JAR SHA-1 match via Modrinth `od4ltbRo` (audit PR #201)

**Limite da Prova:** Contrato técnico estático documentado. Habilitação no pack atual (**UNKNOWN** — precisa `disableGazeRites` deployed config). Runtime behavior, Luck effect interactions, server/client sync — **NÃO VERIFICADO / fail-closed**.