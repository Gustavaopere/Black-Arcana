# `gaze_lesser_arcane_rite`

- Provider: **Gaze — A Malum Addon** (`gaze`)
- Version: `1.1.7.1`
- Physical JAR SHA-1: `a8cb3190bde157f78160ce65c202ce2d47fb2041`
- Substrate: **Malum Spirit Rite**
- Rite holder identity: `gaze_lesser_arcane_rite`
- Family: **Arcane**
- Tier: **Lesser**
- Corrupt variant: **No** (Arcane has no corrupt variants)
- State: `CONDITIONAL` (blocked by missing deployed `disableGazeRites` config)

## 1. Identity

| Campo | Valor |
|-------|-------|
| Rite Type ID | `gaze:gaze_lesser_arcane_rite` |
| Effect Type ID | `gaze:gaze_lesser_arcane_rite` |
| Effect Class | `com.strawberry.gaze.common.spiritrite.effect.GazeLesserArcaneRiteEffect` |
| Rite Tags | `AURA` |
| Spirit Cost | 2× Arcane + 1× Eldritch |

## 2. Activation

| Parâmetro | Valor |
|-----------|-------|
| Trigger | Malum Spirit Rite activation (entity-targeted rite) |
| Target Type | `ServerPlayer` (only server players) |
| Effect Range | Determined by Malum's base aura target finder (potency-based) |
| Targeting Logic | Base aura effect targeting (player-centric) |

**Activation Flow:**
1. Player performs Spirit Rite with required spirits (2 Arcane + 1 Eldritch)
2. Malum validates rite and finds targets via base aura finder
3. For each target, `applyEffect()` recovers Soul Ward + visual

## 3. Conditions

| Condição | Detalhe |
|----------|---------|
| Config Gate | `disableGazeRites` must be `false` in deployed Gaze COMMON config |
| Current Pack Status | **UNKNOWN** — no deployed config evidence in project |
| Rite Registration | Conditional — skipped entirely if `disableGazeRites=true` |
| Target Filter | Only `ServerPlayer` entities (no other entity types) |
| Soul Ward Requirement | Target must have `MalumAttachmentTypes.SOUL_WARD` attachment |

## 4. Effects

| Efeito | Descrição | Evidência |
|--------|-----------|-----------|
| Soul Ward Recovery | Recovers 3.0 Soul Ward points on target | Line 23: `data.recoverSoulWard(target, 3.0)` |
| Spirit Visual Effect | Creates particle effect with spirit signature | `createEffect()` line 24: `[ARCANE, ARCANE, ELDRITCH]` |

**Note:** This rite directly heals the player's Soul Ward (Malum's mana-like resource). It's an aura-type effect centered on the player.

## 5. Parameters & Formulas

| Parâmetro | Fórmula / Valor |
|-----------|-----------------|
| Soul Ward Recovery | 3.0 (fixed float value) |
| Spirit Signature | `[ARCANE_SPIRIT, ARCANE_SPIRIT, ELDRITCH_SPIRIT]` |

## 6. Producers & Consumers

| Role | Component | Relationship |
|------|-----------|--------------|
| **Producer** | `GazeRiteRegistry` | Registers `RiteHolder<SpiritRiteType>` with spirit cost and effect type |
| **Producer** | `GazeSpiritRiteEffectTypes` | Registers `RiteEffectHolder` for `GazeLesserArcaneRiteEffect` |
| **Producer** | `GazeLesserArcaneRiteEffect` | Implements Soul Ward recovery logic |
| **Consumer** | Malum Spirit Rite System | Hosts rite registration, validation, activation, spirit consumption |
| **Consumer** | Malum `SpiritRiteEntityEffect` base | Provides aura target finding, effect creation pipeline |
| **Consumer** | Malum Spirit Types | Defines spirit costs: `ARCANE_SPIRIT`, `ELDRITCH_SPIRIT` |
| **Consumer** | Malum `SoulWardData` | Provides `recoverSoulWard(player, amount)` method |
| **Consumer** | Malum `MalumAttachmentTypes.SOUL_WARD` | Attachment type key for Soul Ward data |

**Boundary:** Gaze owns effect behavior (recovery amount, spirit signature). Malum owns rite framework, spirit economy, Soul Ward system, attachment types, aura targeting.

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
- `GazeRiteRegistry.class` — lines 49-56 (registration, spirit cost)
- `GazeSpiritRiteEffectTypes.class` — lines 24-25 (effect registration)
- `GazeLesserArcaneRiteEffect.class` — decompiled logic (Soul Ward recovery)
- Physical JAR SHA-1 match via Modrinth `od4ltbRo` (audit PR #201)

**Limite da Prova:** Contrato técnico estático documentado. Habilitação no pack atual (**UNKNOWN** — precisa `disableGazeRites` deployed config). Runtime behavior, Soul Ward max cap interaction, server/client sync — **NÃO VERIFICADO / fail-closed**.