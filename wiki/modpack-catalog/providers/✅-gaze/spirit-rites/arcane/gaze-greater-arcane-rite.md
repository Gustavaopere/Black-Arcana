# `gaze_greater_arcane_rite`

- Provider: **Gaze — A Malum Addon** (`gaze`)
- Version: `1.1.7.1`
- Physical JAR SHA-1: `a8cb3190bde157f78160ce65c202ce2d47fb2041`
- Substrate: **Malum Spirit Rite**
- Rite holder identity: `gaze_greater_arcane_rite`
- Family: **Arcane**
- Tier: **Greater**
- Corrupt variant: **No** (Arcane has no corrupt variants)
- State: `CONDITIONAL` (blocked by missing deployed `disableGazeRites` config)

## 1. Identity

| Campo | Valor |
|-------|-------|
| Rite Type ID | `gaze:gaze_greater_arcane_rite` |
| Effect Type ID | `gaze:gaze_greater_arcane_rite` |
| Effect Class | `com.strawberry.gaze.common.spiritrite.effect.GazeGreaterArcaneRiteEffect` |
| Rite Tags | `GREATER_RITE` |
| Spirit Cost | 2× Eldritch + 1× Sacred + 2× Arcane |

## 2. Activation

| Parâmetro | Valor |
|-----------|-------|
| Trigger | Malum Spirit Rite activation (block-based rite) |
| Target Type | Block-based — collects dropped items (spirit shards) into nearby storage |
| Effect Range | Horizontal radius = `potency - 1` blocks, vertical 0-5 blocks above activator for chest/jar detection |
| Pre-scan | `triggerRiteEffect()` scans for chests (`RandomizableContainerBlockEntity`) and Spirit Jars within 5-block horizontal radius, 5 blocks up |

**Activation Flow:**
1. Player performs Spirit Rite with required spirits (2 Eldritch + 1 Sacred + 2 Arcane) at a block activator
2. `triggerRiteEffect()` scans for nearby chests and Spirit Jars, caches positions
   - Returns `false` (cancels rite) if NO chests AND NO jars found
3. Malum validates rite and calls `applyEffect()` on the block activator
4. `applyEffect()` finds all `ItemEntity` (dropped items) in horizontal radius `potency - 1` around activator
5. For each item entity:
   - If item is a `SpiritShardItem` → tries to insert into nearby Spirit Jars first
   - Otherwise → tries to insert into nearby chests
   - If fully inserted → discards item entity
   - If partially inserted → updates item entity with remaining stack
6. Creates visual spirit effect at activator position

## 3. Conditions

| Condição | Detalhe |
|----------|---------|
| Config Gate | `disableGazeRites` must be `false` in deployed Gaze COMMON config |
| Current Pack Status | **UNKNOWN** — no deployed config evidence in project |
| Rite Registration | Conditional — skipped entirely if `disableGazeRites=true` |
| Pre-requisite | At least one chest (`RandomizableContainerBlockEntity`) OR Spirit Jar within 5-block horizontal radius, 5 blocks up |
| Target Items | Any `ItemEntity` that is alive and non-empty |
| Priority | Spirit Shards → Spirit Jars first, then all items → Chests |

## 4. Effects

| Efeito | Descrição | Evidência |
|--------|-----------|-----------|
| Spirit Shard Auto-Collect | Spirit shards sucked into nearby Spirit Jars | Lines 89-102: `SpiritJarBlockEntity.insertItem()` |
| General Item Auto-Collect | Non-shard items sucked into nearby chests | Lines 105-117: `insertIntoChest()` helper |
| Item Entity Cleanup | Fully collected items discarded (`itemEntity.discard()`) | Lines 95, 111 |
| Partial Stack Handling | Remaining stack stays as item entity | Lines 100, 115 |
| Spirit Visual Effect | Creates particle effect with spirit signature | `createEffect()` lines 121-130: `[ELDRITCH, ELDRITCH, SACRED, ARCANE, ARCANE]` |

**Note:** This is an **item vacuum** rite — it automatically collects dropped items into nearby storage. Spirit shards prioritize Spirit Jars; everything else goes to chests.

## 5. Parameters & Formulas

| Parâmetro | Fórmula / Valor |
|-----------|-----------------|
| Chest/Jar Scan Radius | 5 blocks horizontal, 0-5 blocks vertical (Y) |
| Item Collection Radius | `potency - 1` blocks horizontal (AABB inflate) |
| Chest Insert Logic | First empty slot → stack matching → partial fill |
| Spirit Jar Insert | Slot 1 (Direction.NORTH), validates via `isItemValid()` |
| Spirit Signature | `[ELDRITCH_SPIRIT, ELDRITCH_SPIRIT, SACRED_SPIRIT, ARCANE_SPIRIT, ARCANE_SPIRIT]` |

## 6. Producers & Consumers

| Role | Component | Relationship |
|------|-----------|--------------|
| **Producer** | `GazeRiteRegistry` | Registers `RiteHolder<SpiritRiteType>` with spirit cost and effect type |
| **Producer** | `GazeSpiritRiteEffectTypes` | Registers `RiteEffectHolder` for `GazeGreaterArcaneRiteEffect` |
| **Producer** | `GazeGreaterArcaneRiteEffect` | Implements item vacuum + storage logic |
| **Consumer** | Malum Spirit Rite System | Hosts rite registration, validation, activation, spirit consumption |
| **Consumer** | Malum `SpiritRiteBlockEffect` base | Provides block activator context, `triggerRiteEffect` + `applyEffect` pipeline |
| **Consumer** | Malum Spirit Types | Defines spirit costs: `ELDRITCH_SPIRIT`, `SACRED_SPIRIT`, `ARCANE_SPIRIT` |
| **Consumer** | Malum `SpiritJarBlockEntity` | Storage target for spirit shards |
| **Consumer** | Malum `SpiritShardItem` | Item type prioritized for Spirit Jars |
| **Consumer** | Minecraft `ChestBlockEntity` / `RandomizableContainerBlockEntity` | General item storage targets |
| **Consumer** | Minecraft `ItemEntity` | Source of items to collect |

**Boundary:** Gaze owns effect behavior (vacuum logic, priority rules, spirit signature). Malum owns rite framework, spirit economy, Spirit Jars, Spirit Shards, block activator system. Minecraft owns chest/inventory mechanics, item entities.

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
- `GazeRiteRegistry.class` — lines 105-112 (registration, spirit cost)
- `GazeSpiritRiteEffectTypes.class` — lines 56-57 (effect registration)
- `GazeGreaterArcaneRiteEffect.class` — decompiled logic (item vacuum)
- Physical JAR SHA-1 match via Modrinth `od4ltbRo` (audit PR #201)

**Limite da Prova:** Contrato técnico estático documentado. Habilitação no pack atual (**UNKNOWN** — precisa `disableGazeRites` deployed config). Runtime behavior, inventory race conditions, server/client item sync, performance with many items — **NÃO VERIFICADO / fail-closed**.