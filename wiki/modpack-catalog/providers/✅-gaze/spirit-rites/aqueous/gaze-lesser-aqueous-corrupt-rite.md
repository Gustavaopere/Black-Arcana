# `gaze_lesser_aqueous_corrupt_rite`

- Provider: **Gaze — A Malum Addon** (`gaze`)
- Version: `1.1.7.1`
- Physical JAR SHA-1: `a8cb3190bde157f78160ce65c202ce2d47fb2041`
- Substrate: **Malum Spirit Rite**
- Rite holder identity: `gaze_lesser_aqueous_corrupt_rite`
- Family: **Aqueous**
- Tier: **Lesser**
- Corrupt variant: **Yes**
- State: `CONDITIONAL` (blocked by missing deployed `disableGazeRites` config)

## 1. Identity

| Campo | Valor |
|-------|-------|
| Rite Type ID | `gaze:gaze_lesser_aqueous_corrupt_rite` |
| Effect Type ID | `gaze:gaze_lesser_aqueous_corrupt_rite` |
| Effect Class | `com.strawberry.gaze.common.spiritrite.effect.GazeLesserAqueousCorruptedRiteEffect` |
| Rite Tags | `LESSER_RITE` |
| Spirit Cost | 1× Eldritch + 1× Aerial + 1× Aqueous |

## 2. Activation

| Parâmetro | Valor |
|-----------|-------|
| Trigger | Malum Spirit Rite activation (block-based rite) |
| Target Type | Block-based — affects blocks in cubic radius |
| Effect Range | Cube centered on activator: radius = `(int)potency - 1` blocks in each direction |
| Targeting Logic | Iterates all block positions in cube, applies transformations |

**Activation Flow:**
1. Player performs Spirit Rite with required spirits (1 Eldritch + 1 Aerial + 1 Aqueous) at a block activator
2. Malum validates rite and calls `applyEffect()` on the block activator
3. Effect computes radius = `max(0, (int)potency - 1)`
4. Iterates all block positions in cube `center ± radius` (X, Y, Z)
5. Applies block transformations per position
6. Creates visual spirit effect at each position

## 3. Conditions

| Condição | Detalhe |
|----------|---------|
| Config Gate | `disableGazeRites` must be `false` in deployed Gaze COMMON config |
| Current Pack Status | **UNKNOWN** — no deployed config evidence in project |
| Rite Registration | Conditional — skipped entirely if `disableGazeRites=true` |
| Target Blocks | Fire, lit campfires, lava (each has specific transformation) |
| Valid Target Check | Block state checks per transformation rule |

## 4. Effects

| Efeito | Descrição | Evidência |
|--------|-----------|-----------|
| Fire Extinguish | Removes fire blocks (`Blocks.FIRE`) | Line 28-30: `level.removeBlock(targetPos, false)` |
| Campfire Extinguish | Sets lit campfires to unlit (`CampfireBlock.LIT = false`) | Line 32-34: `setValue(CampfireBlock.LIT, false)` |
| Lava to Obsidian | Replaces lava with obsidian | Line 36-38: `setBlock(targetPos, Blocks.OBSIDIAN.defaultBlockState(), 3)` |
| Spirit Visual Effect | Creates particle effect at each checked position | Line 40: `[ELDRITCH, AERIAL, AQUEOUS]` per position |

**Note:** The visual effect is created at **every position in the cube**, not just transformed blocks. Block updates use flag `3` (notify neighbors + block update).

## 5. Parameters & Formulas

| Parâmetro | Fórmula / Valor |
|-----------|-----------------|
| Radius | `Math.max(0, (int)potency - 1)` |
| Effect Volume | Cube: `(2*radius + 1)³` blocks checked |
| Fire Removal | `level.removeBlock(pos, false)` — no drop |
| Campfire Update | `setBlock(pos, state.setValue(LIT, false), 3)` |
| Lava Conversion | `setBlock(pos, OBSIDIAN.defaultBlockState(), 3)` |
| Spirit Signature | `[ELDRITCH_SPIRIT, AERIAL_SPIRIT, AQUEOUS_SPIRIT]` per position |

## 6. Producers & Consumers

| Role | Component | Relationship |
|------|-----------|--------------|
| **Producer** | `GazeRiteRegistry` | Registers `RiteHolder<SpiritRiteType>` with spirit cost and effect type |
| **Producer** | `GazeSpiritRiteEffectTypes` | Registers `RiteEffectHolder` for `GazeLesserAqueousCorruptedRiteEffect` |
| **Producer** | `GazeLesserAqueousCorruptedRiteEffect` | Implements block transformation logic (fire/campfire/lava) |
| **Consumer** | Malum Spirit Rite System | Hosts rite registration, validation, activation, spirit consumption |
| **Consumer** | Malum `SpiritRiteBlockEffect` base | Provides block activator context, effect creation pipeline |
| **Consumer** | Malum Spirit Types | Defines spirit costs: `ELDRITCH_SPIRIT`, `AERIAL_SPIRIT`, `AQUEOUS_SPIRIT` |
| **Consumer** | Minecraft Blocks | `FIRE`, `CAMPFIRE`, `LAVA`, `OBSIDIAN` — vanilla block transformations |

**Boundary:** Gaze owns effect behavior (transformation rules, radius, spirit signature). Malum owns rite framework, spirit economy, block activator system. Minecraft owns block states and updates.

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
- `GazeRiteRegistry.class` — lines 97-104 (registration, spirit cost)
- `GazeSpiritRiteEffectTypes.class` — lines 54-55 (effect registration)
- `GazeLesserAqueousCorruptedRiteEffect.class` — decompiled logic (block transformations)
- Physical JAR SHA-1 match via Modrinth `od4ltbRo` (audit PR #201)

**Limite da Prova:** Contrato técnico estático documentado. Habilitação no pack atual (**UNKNOWN** — precisa `disableGazeRites` deployed config). Runtime behavior, server/client block sync, performance at high potency — **NÃO VERIFICADO / fail-closed**.