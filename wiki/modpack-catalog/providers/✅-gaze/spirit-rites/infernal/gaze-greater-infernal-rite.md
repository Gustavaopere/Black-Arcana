# `gaze_greater_infernal_rite`

- Provider: **Gaze — A Malum Addon** (`gaze`)
- Version: `1.1.7.1`
- Physical JAR SHA-1: `a8cb3190bde157f78160ce65c202ce2d47fb2041`
- Substrate: **Malum Spirit Rite**
- Rite holder identity: `gaze_greater_infernal_rite`
- Family: **Infernal**
- Tier: **Greater**
- Corrupt variant: **No**
- State: `CONDITIONAL` (blocked by missing deployed `disableGazeRites` config)

## 1. Identity

| Campo | Valor |
|-------|-------|
| Rite Type ID | `gaze:gaze_greater_infernal_rite` |
| Effect Type ID | `gaze:gaze_greater_infernal_rite` |
| Effect Class | `com.strawberry.gaze.common.spiritrite.effect.GazeGreaterInfernalRiteEffect` |
| Rite Tags | none (empty `SpiritRiteEffectTag[0]`) |
| Spirit Cost | 2× Eldritch + 1× Sacred + 1× Infernal |

## 2. Activation

| Parâmetro | Valor |
|-----------|-------|
| Trigger | Malum Spirit Rite activation (entity-targeted rite) |
| Target Type | `LivingEntity` (all living entities in radius) |
| Effect Range | Determined by Malum's base radial target finder (potency-based) |
| Targeting Logic | Base radial effect targeting |

**Activation Flow:**
1. Player performs Spirit Rite with required spirits (2 Eldritch + 1 Sacred + 1 Infernal)
2. Malum validates rite and finds `LivingEntity` targets via base radial finder
3. For each target, `applyEffect()` sets fire ticks + visual

## 3. Conditions

| Condição | Detalhe |
|----------|---------|
| Config Gate | `disableGazeRites` must be `false` in deployed Gaze COMMON config |
| Current Pack Status | **UNKNOWN** — no deployed config evidence in project |
| Rite Registration | Conditional — skipped entirely if `disableGazeRites=true` |
| Target Filter | Any `LivingEntity` in radius (players, mobs, animals) |
| Fire Immunity | Entities with fire resistance or water are unaffected by vanilla fire tick logic |

## 4. Effects

| Efeito | Descrição | Evidência |
|--------|-----------|-----------|
| Ignite Target | Sets 60 remaining fire ticks (3 seconds of burning) on each target | Line 20: `entity.setRemainingFireTicks(60)` |
| Spirit Visual Effect | Creates particle effect on target | `createEffect()` lines 21-25: `[ELDRITCH, ELDRITCH, SACRED, INFERNAL]` |

**Note:** This is a **direct ignition** rite — targets burn for 3 seconds. Unlike block-based fire rites, this applies to any living entity in radius. Fire tick reset (set, not incremented) means repeated activations refresh the 3-second burn.

## 5. Parameters & Formulas

| Parâmetro | Fórmula / Valor |
|-----------|-----------------|
| Fire Duration | 60 ticks (3 seconds) |
| Fire Mechanic | `LivingEntity.setRemainingFireTicks(60)` (vanilla fire tick system) |
| Spirit Signature | `[ELDRITCH_SPIRIT, ELDRITCH_SPIRIT, SACRED_SPIRIT, INFERNAL_SPIRIT]` |

## 6. Producers & Consumers

| Role | Component | Relationship |
|------|-----------|--------------|
| **Producer** | `GazeRiteRegistry` | Registers `RiteHolder<SpiritRiteType>` with spirit cost and effect type |
| **Producer** | `GazeSpiritRiteEffectTypes` | Registers `RiteEffectHolder` for `GazeGreaterInfernalRiteEffect` |
| **Producer** | `GazeGreaterInfernalRiteEffect` | Implements ignition logic |
| **Consumer** | Malum Spirit Rite System | Hosts rite registration, validation, activation, spirit consumption |
| **Consumer** | Malum `SpiritRiteEntityEffect` base | Provides entity target finding, effect creation pipeline |
| **Consumer** | Malum Spirit Types | Defines spirit costs: `ELDRITCH_SPIRIT`, `SACRED_SPIRIT`, `INFERNAL_SPIRIT` |
| **Consumer** | Minecraft `LivingEntity.setRemainingFireTicks` | Vanilla fire tick mechanic (burn damage, fire spread) |

**Boundary:** Gaze owns effect behavior (fire duration, spirit signature). Malum owns rite framework, spirit economy, entity targeting. Minecraft owns fire tick mechanics and damage.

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
- `GazeRiteRegistry.class` — lines 204-213 (registration, spirit cost)
- `GazeSpiritRiteEffectTypes.class` — lines 76-77 (effect registration)
- `GazeGreaterInfernalRiteEffect.class` — decompiled logic (ignition)
- Physical JAR SHA-1 match via Modrinth `od4ltbRo` (audit PR #201)

**Limite da Prova:** Contrato técnico estático documentado. Habilitação no pack atual (**UNKNOWN** — precisa `disableGazeRites` deployed config). Runtime behavior, fire damage interactions, fire spread, server/client sync — **NÃO VERIFICADO / fail-closed**.
