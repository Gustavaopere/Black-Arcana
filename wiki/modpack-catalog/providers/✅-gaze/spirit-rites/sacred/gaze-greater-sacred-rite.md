# `gaze_greater_sacred_rite`

- Provider: **Gaze — A Malum Addon** (`gaze`)
- Version: `1.1.7.1`
- Physical JAR SHA-1: `a8cb3190bde157f78160ce65c202ce2d47fb2041`
- Substrate: **Malum Spirit Rite**
- Rite holder identity: `gaze_greater_sacred_rite`
- Family: **Sacred**
- Tier: **Greater**
- Corrupt variant: **No**
- State: `CONDITIONAL` (blocked by missing deployed `disableGazeRites` config)

## 1. Identity

| Campo | Valor |
|-------|-------|
| Rite Type ID | `gaze:gaze_greater_sacred_rite` |
| Effect Type ID | `gaze:gaze_greater_sacred_rite` |
| Effect Class | `com.strawberry.gaze.common.spiritrite.effect.GazeGreaterSacredRiteEffect` |
| Rite Tags | `SpiritRiteEffectTag.GREATER_RITE` |
| Corrupted Marker | none |
| Spirit Cost | 2× Eldritch + 2× Sacred |

## 2. Activation

| Parâmetro | Valor |
|-----------|-------|
| Trigger | Malum Greater Rite activation (block-targeted rite) |
| Target | `BlockRiteEffectActivatorEntity` + block position + radius `v` (Malum greater-rite parameter) |
| Effect Shape | Cubic AABB `±v` around the activator position |
| Effect Type | `SpiritRiteBlockEffect` (no entity targeting) |

**Activation Flow:**
1. Player performs Greater Spirit Rite paying 2 Eldritch + 2 Sacred
2. Malum delivers the activator entity, block state, position and radius `v` to `applyEffect()` (line 25)
3. Effect logic (lines 29–97):
   - Builds AABB `(x−v, y−v, z−v) … (x+v, y+v, z+v)`
   - Collects `ItemEntity` entities inside; counts `MELON_SLICE`, `CARROT` and Malum `MALIGNANT_LEAD`
   - **Melon branch:** if `melonCount >= 8` → consumes 8 melon slices and spawns **1 glistening melon slice** at `(x, y+1, z)`
   - **Carrot branch:** else if `carrotCount >= 8` → consumes 8 carrots and spawns **1 golden carrot** at `(x, y+1, z)`
   - **Malignant lead branch:** if `malignantLeadCount > 0` → converts **all** malignant lead stacks in range into Malum `CTHONIC_GOLD` 1:1 (one `ItemEntity` per source stack at `y+1`)
   - If any transformation happened (`didTransform`), emits `createEffect(level, blockPos, [ELDRITCH, ELDRITCH, SACRED, SACRED])` — no spirit visual effect otherwise

## 3. Conditions

| Condição | Detalhe |
|----------|---------|
| Config Gate | `disableGazeRites` must be `false` in deployed Gaze COMMON config |
| Current Pack Status | **UNKNOWN** — no deployed config evidence in project |
| Rite Registration | Conditional — skipped entirely if `disableGazeRites=true` |
| Melon Gate | `melonCount >= 8` — counts `Items.MELON_SLICE` item entities only |
| Carrot Gate | `carrotCount >= 8` (evaluated only when melon branch did not fire) |
| Lead Gate | `malignantLeadCount > 0` — independent of the melon/carrot branches |
| Effect Settlement | `createEffect` (spirit consumption visual/economy settlement) fires only if `didTransform` |

## 4. Effects

| Efeito | Descrição | Evidência |
|--------|-----------|-----------|
| Melon → Glistening Melon | 8 `MELON_SLICE` → 1 `GLISTERING_MELON_SLICE` at `y+1` | Lines 48–67: branch `melonCount >= 8`, `stack.shrink`, `new ItemEntity(..., GLISTERING_MELON_SLICE)` |
| Carrot → Golden Carrot | 8 `CARROT` → 1 `GOLDEN_CARROT` at `y+1` | Lines 48–67: branch `carrotCount >= 8` |
| Malignant Lead → Cthonic Gold | All Malum `MALIGNANT_LEAD` → Malum `CTHONIC_GOLD`, 1:1, per stack at `y+1` | Lines 69–87: `stack.shrink(convertAmount)`, `new ItemStack(CTHONIC_GOLD, convertAmount)` |
| Spirit Visual Effect | Emitted only when a transformation occurred | Lines 89–97: `didTransform` guard |

**Note:** Melon and carrot branches are mutually exclusive per activation (melon checked first); the lead branch is additive. Item consumption shrinks the source stacks; empty stacks are discarded. The 8:1 and 1:1 ratios are hard-coded.

## 5. Parameters & Formulas

| Parâmetro | Fórmula / Valor |
|-----------|-----------------|
| Effect Bounds | AABB `±v` around activator (`v` = Malum greater-rite radius parameter) |
| Melon Ratio | 8× `MELON_SLICE` → 1× `GLISTERING_MELON_SLICE` |
| Carrot Ratio | 8× `CARROT` → 1× `GOLDEN_CARROT` |
| Lead Ratio | N× Malum `MALIGNANT_LEAD` → N× Malum `CTHONIC_GOLD` |
| Spawn Position | `(x, y+1.0, z)` of activator |
| Spirit Signature | `[ELDRITCH_SPIRIT, ELDRITCH_SPIRIT, SACRED_SPIRIT, SACRED_SPIRIT]` |

## 6. Producers & Consumers

| Role | Component | Relationship |
|------|-----------|--------------|
| **Producer** | `GazeRiteRegistry` | Registers `RiteHolder<SpiritRiteType>` with spirit cost |
| **Producer** | `GazeSpiritRiteEffectTypes` | Registers `RiteEffectHolder` for `GazeGreaterSacredRiteEffect` |
| **Producer** | `GazeGreaterSacredRiteEffect` | Implements item-transformation logic |
| **Consumer** | Malum Spirit Rite System | Hosts greater-rite activation, activator entity, radius `v` |
| **Consumer** | Malum `SpiritRiteBlockEffect` base | Provides block-effect pipeline and `createEffect` |
| **Consumer** | Malum Items | `MALIGNANT_LEAD` (input) and `CTHONIC_GOLD` (output) are Malum-registry items |
| **Consumer** | Vanilla items | `MELON_SLICE`, `CARROT`, `GLISTERING_MELON_SLICE`, `GOLDEN_CARROT` |

**Boundary:** Gaze owns the transformation rules and spirit-cost signature. Malum owns the rite framework, radius, and the two Malum item identities; vanilla owns the food items.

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
| Malum Items | ✅ Dependência | `MALIGNANT_LEAD` input, `CTHONIC_GOLD` output (Malum registry) |
| Item world mutation | ⚠️ Mutating | Consumes/creates `ItemEntity` — runtime outcome unverified (NO_MUTATION preserved at catalog level) |
| Config Gate | ⚠️ Conditional | `disableGazeRites` blocks all 26 rites if true |
| Black Arcana Adapter | ❌ Não existe | Fail-closed |

---

**Evidência Primária:**
- `GazeRiteRegistry.class` — lines 52–61 (registration, spirit cost)
- `GazeSpiritRiteEffectTypes.class` — lines 44–45 (effect registration)
- `GazeGreaterSacredRiteEffect.class` — decompiled logic (`applyEffect` lines 25–98)
- Physical JAR SHA-1 match via Modrinth `od4ltbRo` (audit PR #201)

**Limite da Prova:** Contrato técnico estático documentado. Habilitação no pack atual (**UNKNOWN** — precisa `disableGazeRites` deployed config). Identidade dos itens Malum `MALIGNANT_LEAD`/`CTHONIC_GOLD`, runtime behavior, server/client sync — **NÃO VERIFICADO / fail-closed**.
