# `gaze_lesser_aqueous_rite`

- Provider: **Gaze — A Malum Addon** (`gaze`)
- Version: `1.1.7.1`
- Physical JAR SHA-1: `a8cb3190bde157f78160ce65c202ce2d47fb2041`
- Substrate: **Malum Spirit Rite**
- Rite holder identity: `gaze_lesser_aqueous_rite`
- Family: **Aqueous**
- Tier: **Lesser**
- Corrupt variant: **No**
- State: `CONDITIONAL` (blocked by missing deployed `disableGazeRites` config)

## 1. Identity

| Campo | Valor |
|-------|-------|
| Rite Type ID | `gaze:gaze_lesser_aqueous_rite` |
| Effect Type ID | `gaze:gaze_lesser_aqueous_rite` |
| Effect Class | `com.strawberry.gaze.common.spiritrite.effect.GazeLesserAqueousRiteEffect` |
| Rite Tags | `LESSER_RITE` |
| Spirit Cost | 1× Eldritch + 1× Aerial + 1× Aqueous |

## 2. Activation

| Parâmetro | Valor |
|-----------|-------|
| Trigger | Malum Spirit Rite activation (block-based rite at totem) |
| Target Type | Block-based — triggers on `TotemBaseBlock` |
| Effect Range | Weather toggle (global) + visual at totem position |
| Targeting Logic | `triggerRiteEffect()` toggles rain/thunder; `applyEffect()` only triggers visual on totem blocks |

**Activation Flow:**
1. Player performs Spirit Rite with required spirits (1 Eldritch + 1 Aerial + 1 Aqueous) at a totem
2. Malum validates rite and calls `triggerRiteEffect()` — toggles weather:
   - If NOT raining/thundering: sets rain for 6000 ticks (5 minutes)
   - If raining/thundering: clears weather
3. `applyEffect()` called — if block is `TotemBaseBlock`, creates visual spirit effect

## 3. Conditions

| Condição | Detalhe |
|----------|---------|
| Config Gate | `disableGazeRites` must be `false` in deployed Gaze COMMON config |
| Current Pack Status | **UNKNOWN** — no deployed config evidence in project |
| Rite Registration | Conditional — skipped entirely if `disableGazeRites=true` |
| Target Block | Must be `TotemBaseBlock` for visual effect |
| Weather Toggle | Always executes on `triggerRiteEffect()` regardless of block type |

## 4. Effects

| Efeito | Descrição | Evidência |
|--------|-----------|-----------|
| Weather Toggle | Toggles rain: sets 6000-tick rain if clear, clears if raining | `triggerRiteEffect()` lines 20-25: `level.setWeatherParameters()` |
| Spirit Visual Effect | Creates particle effect at totem position (only on totem blocks) | `applyEffect()` line 32: `[ELDRITCH, AERIAL, AQUEOUS]` |

**Note:** The weather toggle is **global** (affects entire level), not local to the rite area. The visual effect only appears on totem blocks.

## 5. Parameters & Formulas

| Parâmetro | Fórmula / Valor |
|-----------|-----------------|
| Rain Duration | 6000 ticks (5 minutes) when enabling |
| Weather Clear | Immediate (0 ticks) when disabling |
| Spirit Signature (visual) | `[ELDRITCH_SPIRIT, AERIAL_SPIRIT, AQUEOUS_SPIRIT]` |

## 6. Producers & Consumers

| Role | Component | Relationship |
|------|-----------|--------------|
| **Producer** | `GazeRiteRegistry` | Registers `RiteHolder<SpiritRiteType>` with spirit cost and effect type |
| **Producer** | `GazeSpiritRiteEffectTypes` | Registers `RiteEffectHolder` for `GazeLesserAqueousRiteEffect` |
| **Producer** | `GazeLesserAqueousRiteEffect` | Implements weather toggle + totem visual logic |
| **Consumer** | Malum Spirit Rite System | Hosts rite registration, validation, activation, spirit consumption |
| **Consumer** | Malum `SpiritRiteBlockEffect` base | Provides block activator context, `triggerRiteEffect` + `applyEffect` pipeline |
| **Consumer** | Malum Spirit Types | Defines spirit costs: `ELDRITCH_SPIRIT`, `AERIAL_SPIRIT`, `AQUEOUS_SPIRIT` |
| **Consumer** | Malum `TotemBaseBlock` | Target block type for visual effect |
| **Consumer** | Minecraft Level Weather | Global weather state modified via `setWeatherParameters()` |

**Boundary:** Gaze owns effect behavior (weather toggle logic, totem check, spirit signature). Malum owns rite framework, spirit economy, block activator system, totem blocks. Minecraft owns weather system.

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
- `GazeRiteRegistry.class` — lines 89-96 (registration, spirit cost)
- `GazeSpiritRiteEffectTypes.class` — lines 52-53 (effect registration)
- `GazeLesserAqueousRiteEffect.class` — decompiled logic (weather toggle + totem)
- Physical JAR SHA-1 match via Modrinth `od4ltbRo` (audit PR #201)

**Limite da Prova:** Contrato técnico estático documentado. Habilitação no pack atual (**UNKNOWN** — precisa `disableGazeRites` deployed config). Runtime behavior, server/client weather sync, totem block detection edge cases — **NÃO VERIFICADO / fail-closed**.