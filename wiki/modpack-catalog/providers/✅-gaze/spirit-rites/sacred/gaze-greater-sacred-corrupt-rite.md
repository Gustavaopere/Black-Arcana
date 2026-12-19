# `corrupt_gaze_greater_sacred_rite`

- Provider: **Gaze — A Malum Addon** (`gaze`)
- Version: `1.1.7.1`
- Physical JAR SHA-1: `a8cb3190bde157f78160ce65c202ce2d47fb2041`
- Substrate: **Malum Spirit Rite**
- Rite holder identity: `corrupt_gaze_greater_sacred_rite`
- Family: **Sacred**
- Tier: **Greater**
- Corrupt variant: **Yes**
- State: `CONDITIONAL` (blocked by missing deployed `disableGazeRites` config)

## 1. Identity

| Campo | Valor |
|-------|-------|
| Rite Type ID | `gaze:corrupt_gaze_greater_sacred_rite` |
| Effect Type ID | `gaze:corrupt_gaze_greater_sacred_rite` |
| Effect Class | `com.strawberry.gaze.common.spiritrite.effect.GazeGreaterSacredCorruptedRiteEffect` |
| Rite Tags | none (empty `SpiritRiteEffectTag[0]`) |
| Corrupted Marker | `SpiritRiteTypeBuilder.setCorrupted()` applied at registration |
| Spirit Cost | 2× Eldritch + 2× Sacred |
| Companion effect | Custom `JoyfulEffect` (Gaze registry `gaze:joyful`) |
| Companion handler | `JoyfulEffectHandler` (NeoForge event bus) |

## 2. Activation

| Parâmetro | Valor |
|-----------|-------|
| Trigger | Malum Spirit Rite activation (entity-targeted corrupt rite) |
| Target Type | `Player` only |
| Effect Range | `this.getEffectRange()` cube around the player (for the cake-scan sub-effect) |
| Targeting Logic | `SpiritRiteEntityEffect<Player>` base pipeline |

**Activation Flow:**
1. Player performs corrupt Greater Spirit Rite paying 2 Eldritch + 2 Sacred
2. Malum validates rite (corrupt path) and delivers the player target to `applyEffect()` (lines 24–42)
3. Per target:
   - `player.addEffect(new MobEffectInstance(GazeMod.JOYFUL, 100, 0, true, true, true))` — custom `JoyfulEffect` for 100 ticks (5 s), amplifier 0, icon + particles shown
   - Scans the cube `±getEffectRange()` around the player; every `CakeBlock` state with the `BITES` property has a **20% chance** (`level.random.nextFloat() <= 0.2F`) to lose one bite (when `0 < bites <= maxBites`)
   - Emits `createEffect(level, player, [ELDRITCH, ELDRITCH, SACRED, SACRED])`
4. **Companion handler** (`JoyfulEffectHandler.onRightClickBlock`, lines 14–28, registered in `GazeMod` line 170 on `NeoForge.EVENT_BUS`): when a player currently under `JOYFUL` right-clicks a `CakeBlock` and `food.needsFood()`, calls `player.getFoodData().eat(1, 2.0F)`

## 3. Conditions

| Condição | Detalhe |
|----------|---------|
| Config Gate | `disableGazeRites` must be `false` in deployed Gaze COMMON config |
| Current Pack Status | **UNKNOWN** — no deployed config evidence in project |
| Rite Registration | Conditional — skipped entirely if `disableGazeRites=true` |
| Target Filter | `getTargetClass()` returns `Player.class` |
| Cake-scan Gate | `CakeBlock` + `BITES` property + 20% random roll + `bites > 0` |
| Handler Gate | Player has active `JOYFUL` effect **and** `FoodData.needsFood()` **and** right-clicks a cake block |

## 4. Effects

| Efeito | Descrição | Evidência |
|--------|-----------|-----------|
| Joyful Effect | Applies custom beneficial `JoyfulEffect` (color `4463365`, `BENEFICIAL`) for 100 ticks, amp 0 | Line 25: `new MobEffectInstance(GazeMod.JOYFUL, 100, 0, true, true, true)` |
| Cake-bite drain | Each cake in range has a 20% chance to lose one bite | Lines 28–36: `betweenClosedStream` over `±radius`, `CakeBlock.BITES` decrement via `level.setBlock(..., 3)` |
| Handler food interaction | Right-clicking a cake while `JOYFUL` and hungry calls `FoodData.eat(1, 2.0F)` (vanilla `eat` decreases hunger by 1 and saturation by up to 2; no `addNutrition` observed in the handler) | `JoyfulEffectHandler` lines 22–24 |
| Spirit Visual Effect | Emitted on the player | Lines 38–42: `[ELDRITCH, ELDRITCH, SACRED, SACRED]` |

**Note (semantic anomaly, flagged not fixed):** `JoyfulEffectHandler` calls `FoodData.eat(1, 2.0F)` without a paired `addNutrition`; per vanilla `FoodData.eat` semantics this *reduces* hunger/saturation. The intended "eat cake while joyful" behavior is therefore a vanilla `FoodData` semantics boundary — **NÃO VERIFICADO** at level 2. No block-state cake decrement occurs in the handler (only in the rite's area scan).

## 5. Parameters & Formulas

| Parâmetro | Fórmula / Valor |
|-----------|-----------------|
| Joyful Duration | 100 ticks (5 s), amplifier 0 |
| Cake Scan Radius | `this.getEffectRange()` (Malum base), cubical |
| Cake Bite Probability | `level.random.nextFloat() <= 0.2F` → 20% |
| Cake Bite Range | `bites > 0 && bites <= maxBites` (max from `CakeBlock.BITES.getPossibleValues()`) |
| Handler Food Call | `FoodData.eat(1, 2.0F)` |
| Spirit Signature | `[ELDRITCH_SPIRIT, ELDRITCH_SPIRIT, SACRED_SPIRIT, SACRED_SPIRIT]` |

## 6. Producers & Consumers

| Role | Component | Relationship |
|------|-----------|--------------|
| **Producer** | `GazeRiteRegistry` | Registers `RiteHolder<SpiritRiteType>` with spirit cost and `.setCorrupted()` marker |
| **Producer** | `GazeSpiritRiteEffectTypes` | Registers `RiteEffectHolder` for `GazeGreaterSacredCorruptedRiteEffect` |
| **Producer** | `GazeGreaterSacredCorruptedRiteEffect` | Applies `JOYFUL` + cake-bite drain |
| **Producer** | `GazeMod` | Registers `JoyfulEffect` (`gaze:joyful`, line 144) and `JoyfulEffectHandler` (line 170) |
| **Consumer** | Malum Spirit Rite System | Hosts corrupt-rite validation, activation, spirit consumption |
| **Consumer** | Malum `SpiritRiteEntityEffect` base | Provides entity target finding, `getEffectRange`, `createEffect` |
| **Consumer** | NeoForge Event Bus | `RightClickBlock` event consumed by `JoyfulEffectHandler` |
| **Consumer** | Vanilla `CakeBlock` / `FoodData` | Block mutation and food semantics — outside Gaze scope |

**Boundary:** Gaze owns the rite effect, the custom effect registration and the handler logic. Vanilla owns cake/food semantics; Malum owns the rite framework and range.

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
| Gaze Mob Effect Registry | ✅ Registrado | `gaze:joyful` (`JoyfulEffect`) via `GazeMod.EFFECTS` line 144 |
| NeoForge Event Bus | ✅ Registrado | `JoyfulEffectHandler` on `NeoForge.EVENT_BUS` (line 170) |
| Malum Progression/Codex | ✅ Referenciado | Provider progression setup references all 26 rites |
| Block mutation | ⚠️ Mutating | Cake `BITES` decrement — runtime outcome unverified (NO_MUTATION preserved at catalog level) |
| `FoodData.eat` semantics | ⚠️ Open boundary | Handler call lacks `addNutrition` — vanilla semantics, NOT VERIFIED |
| Config Gate | ⚠️ Conditional | `disableGazeRites` blocks all 26 rites if true |
| Black Arcana Adapter | ❌ Não existe | Fail-closed |

---

**Evidência Primária:**
- `GazeRiteRegistry.class` — lines 62–72 (registration, spirit cost, `.setCorrupted()` at line 70)
- `GazeSpiritRiteEffectTypes.class` — lines 46–47 (effect registration)
- `GazeGreaterSacredCorruptedRiteEffect.class` — decompiled logic (`applyEffect` lines 24–43)
- `GazeMod.class` — lines 144 (`JOYFUL` registration), 170 (handler registration)
- `JoyfulEffect.class` — constructor `MobEffectCategory.BENEFICIAL, 4463365`
- `JoyfulEffectHandler.class` — decompiled logic (lines 14–28)
- Physical JAR SHA-1 match via Modrinth `od4ltbRo` (audit PR #201)

**Limite da Prova:** Contrato técnico estático documentado. Habilitação no pack atual (**UNKNOWN** — precisa `disableGazeRites` deployed config). Semântica de `FoodData.eat`, runtime behavior, server/client sync — **NÃO VERIFICADO / fail-closed**.
