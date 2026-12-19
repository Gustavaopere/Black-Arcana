# `gaze_greater_wicked_rite`

- Provider: **Gaze — A Malum Addon** (`gaze`)
- Version: `1.1.7.1`
- Physical JAR SHA-1: `a8cb3190bde157f78160ce65c202ce2d47fb2041`
- Substrate: **Malum Spirit Rite**
- Rite holder identity: `gaze_greater_wicked_rite`
- Family: **Wicked**
- Tier: **Greater**
- Corrupt variant: **No**
- State: `CONDITIONAL` (blocked by missing deployed `disableGazeRites` config)

## 1. Identity

| Campo | Valor |
|-------|-------|
| Rite Type ID | `gaze:gaze_greater_wicked_rite` |
| Effect Type ID | `gaze:gaze_greater_wicked_rite` |
| Effect Class | `com.strawberry.gaze.common.spiritrite.effect.GazeGreaterWickedRiteEffect` |
| Rite Tags | none (empty `SpiritRiteEffectTag[0]`) |
| Corrupted Marker | none |
| Spirit Cost | 2× Eldritch + 1× Arcane + 1× Wicked |

## 2. Activation

| Parâmetro | Valor |
|-----------|-------|
| Trigger | Malum Spirit Rite activation (entity-targeted rite) |
| Target Type | `Mob` (any mob class — includes animals, monsters, villagers) |
| Effect Range | Malum base radial target finder (potency-based), filtered to `Mob` |
| Targeting Logic | `SpiritRiteEntityEffect<Mob>` base pipeline |

**Activation Flow:**
1. Player performs Spirit Rite paying 2 Eldritch + 1 Arcane + 1 Wicked
2. Malum validates rite and finds `Mob` targets via radial finder
3. Per target, `applyEffect()` (lines 19–26):
   - `mob.heal(2.0F)` — heals the target mob by 2 health points
   - Emits `createEffect(serverLevel, mob, [ELDRITCH, ELDRITCH, ARCANE, WICKED])`

## 3. Conditions

| Condição | Detalhe |
|----------|---------|
| Config Gate | `disableGazeRites` must be `false` in deployed Gaze COMMON config |
| Current Pack Status | **UNKNOWN** — no deployed config evidence in project |
| Rite Registration | Conditional — skipped entirely if `disableGazeRites=true` |
| Target Filter | `getTargetClass()` returns `Mob.class` — broader than `Monster` |
| Heal Cap | Vanilla `LivingEntity.heal` clamps at maximum health (vanilla semantics boundary) |

## 4. Effects

| Efeito | Descrição | Evidência |
|--------|-----------|-----------|
| Mob Healing | `mob.heal(2.0F)` on every target mob | Line 20: `mob.heal(2.0F)` |
| Spirit Visual Effect | Emitted on every target | Lines 21–25: `[ELDRITCH_SPIRIT, ELDRITCH_SPIRIT, ARCANE_SPIRIT, WICKED_SPIRIT]` |

**Note:** Despite the "Wicked" family naming, the observed effect is beneficial (healing). Effect sign is decoupled from family naming. `heal(2.0F)` is vanilla API; clamping at max health is vanilla semantics — **NÃO VERIFICADO** at level 2.

## 5. Parameters & Formulas

| Parâmetro | Fórmula / Valor |
|-----------|-----------------|
| Target Type | `Mob.class` |
| Heal Amount | 2.0 health points |
| Spirit Signature | `[ELDRITCH_SPIRIT, ELDRITCH_SPIRIT, ARCANE_SPIRIT, WICKED_SPIRIT]` |

## 6. Producers & Consumers

| Role | Component | Relationship |
|------|-----------|--------------|
| **Producer** | `GazeRiteRegistry` | Registers `RiteHolder<SpiritRiteType>` with spirit cost |
| **Producer** | `GazeSpiritRiteEffectTypes` | Registers `RiteEffectHolder` for `GazeGreaterWickedRiteEffect` |
| **Producer** | `GazeGreaterWickedRiteEffect` | Implements the heal logic |
| **Consumer** | Malum Spirit Rite System | Hosts rite registration, activation, spirit consumption |
| **Consumer** | Malum `SpiritRiteEntityEffect` base | Provides entity target finding and `createEffect` pipeline |
| **Consumer** | Vanilla `LivingEntity.heal` | Health state — outside Gaze scope |

**Boundary:** Gaze owns the heal constant and spirit-cost signature. Malum owns the rite framework; vanilla owns health semantics.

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
| Entity mutation | ⚠️ Mutating | `heal(2.0F)` — runtime outcome unverified (NO_MUTATION preserved at catalog level) |
| Config Gate | ⚠️ Conditional | `disableGazeRites` blocks all 26 rites if true |
| Black Arcana Adapter | ❌ Não existe | Fail-closed |

---

**Evidência Primária:**
- `GazeRiteRegistry.class` — lines 242–251 (registration, spirit cost)
- `GazeSpiritRiteEffectTypes.class` — lines 84–85 (effect registration)
- `GazeGreaterWickedRiteEffect.class` — decompiled logic (`applyEffect` lines 19–26)
- Physical JAR SHA-1 match via Modrinth `od4ltbRo` (audit PR #201)

**Limite da Prova:** Contrato técnico estático documentado. Habilitação no pack atual (**UNKNOWN** — precisa `disableGazeRites` deployed config). Clamp de `heal`, runtime behavior, server/client sync — **NÃO VERIFICADO / fail-closed**.
