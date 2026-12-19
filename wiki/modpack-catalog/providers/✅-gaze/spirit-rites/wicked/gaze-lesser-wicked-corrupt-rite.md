# `corrupt_gaze_lesser_wicked_rite`

- Provider: **Gaze — A Malum Addon** (`gaze`)
- Version: `1.1.7.1`
- Physical JAR SHA-1: `a8cb3190bde157f78160ce65c202ce2d47fb2041`
- Substrate: **Malum Spirit Rite**
- Rite holder identity: `corrupt_gaze_lesser_wicked_rite`
- Family: **Wicked**
- Tier: **Lesser**
- Corrupt variant: **Yes**
- State: `CONDITIONAL` (blocked by missing deployed `disableGazeRites` config)

## 1. Identity

| Campo | Valor |
|-------|-------|
| Rite Type ID | `gaze:corrupt_gaze_lesser_wicked_rite` |
| Effect Type ID | `gaze:corrupt_gaze_lesser_wicked_rite` |
| Effect Class | `com.strawberry.gaze.common.spiritrite.effect.GazeLesserWickedCorruptedRiteEffect` |
| Rite Tags | none (empty `SpiritRiteEffectTag[0]`) |
| Corrupted Marker | `SpiritRiteTypeBuilder.setCorrupted()` applied at registration |
| Spirit Cost | 1× Eldritch + 1× Earthen + 1× Wicked |

## 2. Activation

| Parâmetro | Valor |
|-----------|-------|
| Trigger | Malum Spirit Rite activation (entity-targeted corrupt rite) |
| Target Type | `ServerPlayer` (players only) |
| Effect Range | Malum base radial target finder (potency-based), filtered to `ServerPlayer` |
| Targeting Logic | `SpiritRiteEntityEffect<ServerPlayer>` base pipeline |

**Activation Flow:**
1. Player performs corrupt Spirit Rite paying 1 Eldritch + 1 Earthen + 1 Wicked
2. Malum validates rite (corrupt path) and finds `ServerPlayer` targets via radial finder
3. Per target, `applyEffect()` (lines 19–22):
   - `serverPlayer.getFoodData().eat(-2, 0.0F)` — with negative amount, vanilla `FoodData.eat` semantics raise hunger by 2 points (net +2 hunger), saturation unchanged (0.0F modifier)
   - Emits `createEffect(serverLevel, serverPlayer, [ELDRITCH, EARTHEN, WICKED])`

## 3. Conditions

| Condição | Detalhe |
|----------|---------|
| Config Gate | `disableGazeRites` must be `false` in deployed Gaze COMMON config |
| Current Pack Status | **UNKNOWN** — no deployed config evidence in project |
| Rite Registration | Conditional — skipped entirely if `disableGazeRites=true` |
| Target Filter | `getTargetClass()` returns `ServerPlayer.class` — player-only target |
| Food State | `FoodData.eat` clamps hunger/saturation to valid ranges (vanilla semantics) |

## 4. Effects

| Efeito | Descrição | Evidência |
|--------|-----------|-----------|
| Hunger refill | `FoodData.eat(-2, 0.0F)` → hunger +2 points net (negative `amount` inverts the vanilla decrement), no saturation change | Line 20: `serverPlayer.getFoodData().eat(-2, 0.0F)` |
| Spirit Visual Effect | Emitted on the player | Line 21: `[ELDRITCH_SPIRIT, EARTHEN_SPIRIT, WICKED_SPIRIT]` |

**Note (semantic flag):** Although registered as a corrupt variant, the observed effect is beneficial (hunger refill). The "corrupt" marker affects Malum's rite path/validation, not necessarily the effect sign. Exact `FoodData.eat` clamp behavior at boundary hunger values is vanilla semantics — **NÃO VERIFICADO** at level 2.

## 5. Parameters & Formulas

| Parâmetro | Fórmula / Valor |
|-----------|-----------------|
| Target Type | `ServerPlayer.class` |
| Hunger Delta | `FoodData.eat(-2, 0.0F)` → `hungerLevel += 2` (subject to vanilla clamping) |
| Saturation Delta | 0 (modifier 0.0F) |
| Spirit Signature | `[ELDRITCH_SPIRIT, EARTHEN_SPIRIT, WICKED_SPIRIT]` |

## 6. Producers & Consumers

| Role | Component | Relationship |
|------|-----------|--------------|
| **Producer** | `GazeRiteRegistry` | Registers `RiteHolder<SpiritRiteType>` with spirit cost and `.setCorrupted()` marker |
| **Producer** | `GazeSpiritRiteEffectTypes` | Registers `RiteEffectHolder` for `GazeLesserWickedCorruptedRiteEffect` |
| **Producer** | `GazeLesserWickedCorruptedRiteEffect` | Implements the food-data interaction |
| **Consumer** | Malum Spirit Rite System | Hosts corrupt-rite validation, activation, spirit consumption |
| **Consumer** | Malum `SpiritRiteEntityEffect` base | Provides entity target finding and `createEffect` pipeline |
| **Consumer** | Vanilla `FoodData` | Hunger/saturation state machine — outside Gaze scope |

**Boundary:** Gaze owns the call and spirit-cost signature. Vanilla owns `FoodData` semantics; Malum owns the rite framework.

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
| Malum Spirit Rite Registry | ✅ Registrado | Via `GazeRiteRegistry` DeferredRegister, corrupt variant |
| Malum Effect Type Registry | ✅ Registrado | Via `GazeSpiritRiteEffectTypes` DeferredRegister |
| Malum Progression/Codex | ✅ Referenciado | Provider progression setup references all 26 rites |
| Spirit Economy | ✅ Compatível | Consumes standard Malum spirits |
| `FoodData` mutation | ⚠️ Mutating | Hunger state change — runtime outcome unverified (NO_MUTATION preserved at catalog level) |
| Config Gate | ⚠️ Conditional | `disableGazeRites` blocks all 26 rites if true |
| Black Arcana Adapter | ❌ Não existe | Fail-closed |

---

**Evidência Primária:**
- `GazeRiteRegistry.class` — lines 233–241 (registration, spirit cost, `.setCorrupted()` at line 239)
- `GazeSpiritRiteEffectTypes.class` — lines 82–83 (effect registration)
- `GazeLesserWickedCorruptedRiteEffect.class` — decompiled logic (`applyEffect` lines 19–22)
- Physical JAR SHA-1 match via Modrinth `od4ltbRo` (audit PR #201)

**Limite da Prova:** Contrato técnico estático documentado. Habilitação no pack atual (**UNKNOWN** — precisa `disableGazeRites` deployed config). Semântica de clamp de `FoodData`, runtime behavior, server/client sync — **NÃO VERIFICADO / fail-closed**.
