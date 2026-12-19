# `gaze_lesser_wicked_rite`

- Provider: **Gaze — A Malum Addon** (`gaze`)
- Version: `1.1.7.1`
- Physical JAR SHA-1: `a8cb3190bde157f78160ce65c202ce2d47fb2041`
- Substrate: **Malum Spirit Rite**
- Rite holder identity: `gaze_lesser_wicked_rite`
- Family: **Wicked**
- Tier: **Lesser**
- Corrupt variant: **No**
- State: `CONDITIONAL` (blocked by missing deployed `disableGazeRites` config)

## 1. Identity

| Campo | Valor |
|-------|-------|
| Rite Type ID | `gaze:gaze_lesser_wicked_rite` |
| Effect Type ID | `gaze:gaze_lesser_wicked_rite` |
| Effect Class | `com.strawberry.gaze.common.spiritrite.effect.GazeLesserWickedRiteEffect` |
| Rite Tags | none (empty `SpiritRiteEffectTag[0]`) |
| Corrupted Marker | none |
| Spirit Cost | 1× Eldritch + 1× Earthen + 1× Wicked |

## 2. Activation

| Parâmetro | Valor |
|-----------|-------|
| Trigger | Malum Spirit Rite activation (entity-targeted rite) |
| Target Type | `Monster` (hostile mobs only — excludes players, animals, villagers) |
| Effect Range | Malum base radial target finder (potency-based), filtered to `Monster` |
| Targeting Logic | `SpiritRiteEntityEffect<Monster>` base pipeline |

**Activation Flow:**
1. Player performs Spirit Rite paying 1 Eldritch + 1 Earthen + 1 Wicked
2. Malum validates rite and finds `Monster` targets via radial finder
3. Per target, `applyEffect()` (lines 21–27):
   - If `monster.getHealth() <= 10.0F` → applies `MOVEMENT_SLOWDOWN` (Slowness) for 120 ticks (6 s) at amplifier 4 (Slowness V)
   - Emits `createEffect(level, monster, [ELDRITCH, EARTHEN, WICKED])` — spirit effect fires regardless of the health gate

## 3. Conditions

| Condição | Detalhe |
|----------|---------|
| Config Gate | `disableGazeRites` must be `false` in deployed Gaze COMMON config |
| Current Pack Status | **UNKNOWN** — no deployed config evidence in project |
| Rite Registration | Conditional — skipped entirely if `disableGazeRites=true` |
| Target Filter | `getTargetClass()` returns `Monster.class` |
| Slowness Gate | `monster.getHealth() <= 10.0F` — only monsters at or below 10 health are slowed |

## 4. Effects

| Efeito | Descrição | Evidência |
|--------|-----------|-----------|
| Conditional Slowness | Slowness V (120 ticks) on monsters with ≤ 10.0 health | Line 22–23: `if (monster.getHealth() <= 10.0F) monster.addEffect(new MobEffectInstance(MobEffects.MOVEMENT_SLOWDOWN, 120, 4))` |
| Spirit Visual Effect | Emitted on every target unconditionally | Line 26: `[ELDRITCH_SPIRIT, EARTHEN_SPIRIT, WICKED_SPIRIT]` |

**Note:** The effect is a low-health finisher marker: healthy monsters are untouched except for the visual effect. The health threshold (10.0F) is a hard-coded constant.

## 5. Parameters & Formulas

| Parâmetro | Fórmula / Valor |
|-----------|-----------------|
| Target Type | `Monster.class` |
| Health Gate | `getHealth() <= 10.0F` |
| Slowness | `MobEffects.MOVEMENT_SLOWDOWN`, 120 ticks, amplifier 4 |
| Spirit Signature | `[ELDRITCH_SPIRIT, EARTHEN_SPIRIT, WICKED_SPIRIT]` |

## 6. Producers & Consumers

| Role | Component | Relationship |
|------|-----------|--------------|
| **Producer** | `GazeRiteRegistry` | Registers `RiteHolder<SpiritRiteType>` with spirit cost |
| **Producer** | `GazeSpiritRiteEffectTypes` | Registers `RiteEffectHolder` for `GazeLesserWickedRiteEffect` |
| **Producer** | `GazeLesserWickedRiteEffect` | Implements the health-gated slowness |
| **Consumer** | Malum Spirit Rite System | Hosts rite registration, activation, spirit consumption |
| **Consumer** | Malum `SpiritRiteEntityEffect` base | Provides entity target finding and `createEffect` pipeline |
| **Consumer** | Vanilla `Monster` health / `MobEffects` | Target health and potion-effect application |

**Boundary:** Gaze owns the health gate and effect constants. Malum owns the rite framework; vanilla owns `Monster` health and slowness behavior.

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
| Malum Spirit Rite Registry | ✅ Registrado | Via `GazeRiteRegistry` DeferredRegister |
| Malum Effect Type Registry | ✅ Registrado | Via `GazeSpiritRiteEffectTypes` DeferredRegister |
| Malum Progression/Codex | ✅ Referenciado | Provider progression setup references all 26 rites |
| Spirit Economy | ✅ Compatível | Consumes standard Malum spirits |
| Config Gate | ⚠️ Conditional | `disableGazeRites` blocks all 26 rites if true |
| Black Arcana Adapter | ❌ Não existe | Fail-closed |

---

**Evidência Primária:**
- `GazeRiteRegistry.class` — lines 225–232 (registration, spirit cost)
- `GazeSpiritRiteEffectTypes.class` — lines 80–81 (effect registration)
- `GazeLesserWickedRiteEffect.class` — decompiled logic (`applyEffect` lines 21–27)
- Physical JAR SHA-1 match via Modrinth `od4ltbRo` (audit PR #201)

**Limite da Prova:** Contrato técnico estático documentado. Habilitação no pack atual (**UNKNOWN** — precisa `disableGazeRites` deployed config). Runtime behavior, server/client sync — **NÃO VERIFICADO / fail-closed**.
