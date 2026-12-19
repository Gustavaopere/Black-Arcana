# `gaze_greater_aerial_rite`

- Provider: **Gaze — A Malum Addon** (`gaze`)
- Version: `1.1.7.1`
- Physical JAR SHA-1: `a8cb3190bde157f78160ce65c202ce2d47fb2041`
- Substrate: **Malum Spirit Rite**
- Rite holder identity: `gaze_greater_aerial_rite`
- Family: **Aerial**
- Tier: **Greater**
- Corrupt variant: **No**
- State: `CONDITIONAL` (blocked by missing deployed `disableGazeRites` config)

## 1. Identity

| Campo | Valor |
|-------|-------|
| Rite Type ID | `gaze:gaze_greater_aerial_rite` |
| Effect Type ID | `gaze:gaze_greater_aerial_rite` |
| Effect Class | `com.strawberry.gaze.common.spiritrite.effect.GazeGreaterAerialRiteEffect` |
| Rite Tags | (none — no tags in constructor) |
| Spirit Cost | 2× Eldritch + 1× Earthen + 1× Aerial |

## 2. Activation

| Parâmetro | Valor |
|-----------|-------|
| Trigger | Malum Spirit Rite activation (player-performed rite) |
| Target Type | `Player` (only players) |
| Target Filter | Must be **fall flying** (`isFallFlying()` = true) |
| Effect Range | N/A — single target (the player performing the rite) |

**Activation Flow:**
1. Player performs Spirit Rite with required spirits (2 Eldritch + 1 Earthen + 1 Aerial)
2. Malum validates rite and calls `applyEffect()` on the activating player
3. `canApplyEffect()` checks if player is fall flying (elytra)
4. If true, applies forward boost in look direction + visual effect

## 3. Conditions

| Condição | Detalhe |
|----------|---------|
| Config Gate | `disableGazeRites` must be `false` in deployed Gaze COMMON config |
| Current Pack Status | **UNKNOWN** — no deployed config evidence in project |
| Rite Registration | Conditional — skipped entirely if `disableGazeRites=true` |
| Target Filter | Only `Player` entities that are currently fall flying (elytra) |
| Valid Target Check | `canApplyEffect()` returns true only if `target.isFallFlying()` |

## 4. Effects

| Efeito | Descrição | Evidência |
|--------|-----------|-----------|
| Forward Boost | Adds velocity in player's look direction, scaled by 3.0 | Line 25-26: `getLookAngle().scale(3.0)` → `setDeltaMovement()` |
| Hurt Marked | `player.hurtMarked = true` (visual indicator) | Line 27 |
| Spirit Visual Effect | Creates particle effect with spirit signature | `createEffect()` line 28-31: `[ELDRITCH, ELDRITCH, EARTHEN, AERIAL]` |

**Note:** This rite only works during elytra flight. It provides a burst of forward momentum.

## 5. Parameters & Formulas

| Parâmetro | Fórmula / Valor |
|-----------|-----------------|
| Boost Vector | `player.getLookAngle().scale(3.0)` |
| Spirit Signature | `[ELDRITCH_SPIRIT, ELDRITCH_SPIRIT, EARTHEN_SPIRIT, AERIAL_SPIRIT]` |

## 6. Producers & Consumers

| Role | Component | Relationship |
|------|-----------|--------------|
| **Producer** | `GazeRiteRegistry` | Registers `RiteHolder<SpiritRiteType>` with spirit cost and effect type |
| **Producer** | `GazeSpiritRiteEffectTypes` | Registers `RiteEffectHolder` for `GazeGreaterAerialRiteEffect` |
| **Producer** | `GazeGreaterAerialRiteEffect` | Implements elytra boost logic |
| **Consumer** | Malum Spirit Rite System | Hosts rite registration, validation, activation, spirit consumption |
| **Consumer** | Malum `SpiritRiteEntityEffect` base | Provides effect creation pipeline, target class filtering |
| **Consumer** | Malum Spirit Types | Defines spirit costs: `ELDRITCH_SPIRIT`, `EARTHEN_SPIRIT`, `AERIAL_SPIRIT` |

**Boundary:** Gaze owns effect behavior (boost vector, flight requirement, spirit signature). Malum owns rite framework, spirit economy, activation flow.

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
- `GazeRiteRegistry.class` — lines 113-120 (registration, spirit cost)
- `GazeSpiritRiteEffectTypes.class` — lines 64-65 (effect registration)
- `GazeGreaterAerialRiteEffect.class` — decompiled logic (elytra boost)
- Physical JAR SHA-1 match via Modrinth `od4ltbRo` (audit PR #201)

**Limite da Prova:** Contrato técnico estático documentado. Habilitação no pack atual (**UNKNOWN** — precisa `disableGazeRites` deployed config). Runtime behavior, server/client sync, boost interaction with other velocity sources — **NÃO VERIFICADO / fail-closed**.