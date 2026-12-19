# `gaze_greater_aqueous_corrupt_rite`

- Provider: **Gaze — A Malum Addon** (`gaze`)
- Version: `1.1.7.1`
- Physical JAR SHA-1: `a8cb3190bde157f78160ce65c202ce2d47fb2041`
- Substrate: **Malum Spirit Rite**
- Rite holder identity: `gaze_greater_aqueous_corrupt_rite`
- Family: **Aqueous**
- Tier: **Greater**
- Corrupt variant: **Yes**
- State: `CONDITIONAL` (blocked by missing deployed `disableGazeRites` config)

## 1. Identity

| Campo | Valor |
|-------|-------|
| Rite Type ID | `gaze:gaze_greater_aqueous_corrupt_rite` |
| Effect Type ID | `gaze:gaze_greater_aqueous_corrupt_rite` |
| Effect Class | `com.strawberry.gaze.common.spiritrite.effect.GazeGreaterAqueousCorruptedRiteEffect` |
| Rite Tags | (none — no tags in constructor) |
| Spirit Cost | 2× Eldritch + 1× Wicked + 1× Aqueous |

## 2. Activation

| Parâmetro | Valor |
|-----------|-------|
| Trigger | Malum Spirit Rite activation (entity-targeted rite) |
| Target Type | `LivingEntity` (all living entities in radius) |
| Effect Range | Determined by Malum's base radial target finder (potency-based) |
| Target Filter | Must be raining AND target not a creative player |

**Activation Flow:**
1. Player performs Spirit Rite with required spirits (2 Eldritch + 1 Wicked + 1 Aqueous)
2. Malum validates rite and finds targets via base radial finder
3. For each target, `canApplyEffect()` checks: raining + not creative player
4. If valid, `applyEffect()` summons lightning bolt at entity + visual

## 3. Conditions

| Condição | Detalhe |
|----------|---------|
| Config Gate | `disableGazeRites` must be `false` in deployed Gaze COMMON config |
| Current Pack Status | **UNKNOWN** — no deployed config evidence in project |
| Rite Registration | Conditional — skipped entirely if `disableGazeRites=true` |
| Target Filter | `LivingEntity` in radius, raining, not creative player |
| Weather Requirement | `level.isRaining()` must be true |
| Creative Immunity | Creative players excluded |

## 4. Effects

| Efeito | Descrição | Evidência |
|--------|-----------|-----------|
| Lightning Strike | Spawns real (non-visual) lightning bolt at entity position | Lines 27-30: `new LightningBolt(...)`, `setVisualOnly(false)`, `addFreshEntity()` |
| Spirit Visual Effect | Creates particle effect with spirit signature | `createEffect()` line 31-34: `[ELDRITCH, ELDRITCH, WICKED, AQUEOUS]` |

**Note:** The lightning is **real** (`setVisualOnly(false)`), meaning it deals damage, sets fire, and can transform mobs (e.g., creeper → charged creeper, pig → zombified piglin, villager → witch).

## 5. Parameters & Formulas

| Parâmetro | Fórmula / Valor |
|-----------|-----------------|
| Lightning Position | Entity's exact position (`getX(), getY(), getZ()`) |
| Lightning Visual Only | `false` (real lightning with damage/effects) |
| Spirit Signature | `[ELDRITCH_SPIRIT, ELDRITCH_SPIRIT, WICKED_SPIRIT, AQUEOUS_SPIRIT]` |

## 6. Producers & Consumers

| Role | Component | Relationship |
|------|-----------|--------------|
| **Producer** | `GazeRiteRegistry` | Registers `RiteHolder<SpiritRiteType>` with spirit cost and effect type |
| **Producer** | `GazeSpiritRiteEffectTypes` | Registers `RiteEffectHolder` for `GazeGreaterAqueousCorruptedRiteEffect` |
| **Producer** | `GazeGreaterAqueousCorruptedRiteEffect` | Implements rain-conditioned lightning strike |
| **Consumer** | Malum Spirit Rite System | Hosts rite registration, validation, activation, spirit consumption |
| **Consumer** | Malum `SpiritRiteEntityEffect` base | Provides radial target finding, effect creation pipeline |
| **Consumer** | Malum Spirit Types | Defines spirit costs: `ELDRITCH_SPIRIT`, `WICKED_SPIRIT`, `AQUEOUS_SPIRIT` |
| **Consumer** | Minecraft `LightningBolt` | Real lightning entity spawned at target |
| **Consumer** | Minecraft Weather | `level.isRaining()` gate |

**Boundary:** Gaze owns effect behavior (lightning strike, rain condition, spirit signature). Malum owns rite framework, spirit economy, target finding, activation flow. Minecraft owns lightning mechanics and weather.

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
- `GazeRiteRegistry.class` — lines 137-144 (registration, spirit cost)
- `GazeSpiritRiteEffectTypes.class` — lines 70-71 (effect registration)
- `GazeGreaterAqueousCorruptedRiteEffect.class` — decompiled logic (lightning strike)
- Physical JAR SHA-1 match via Modrinth `od4ltbRo` (audit PR #201)

**Limite da Prova:** Contrato técnico estático documentado. Habilitação no pack atual (**UNKNOWN** — precisa `disableGazeRites` deployed config). Runtime behavior, lightning damage/interactions, server/client sync, creative player edge cases — **NÃO VERIFICADO / fail-closed**.