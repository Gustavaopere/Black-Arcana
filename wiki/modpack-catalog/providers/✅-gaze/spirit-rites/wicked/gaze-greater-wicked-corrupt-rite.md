# `corrupt_gaze_greater_wicked_rite`

- Provider: **Gaze — A Malum Addon** (`gaze`)
- Version: `1.1.7.1`
- Physical JAR SHA-1: `a8cb3190bde157f78160ce65c202ce2d47fb2041`
- Substrate: **Malum Spirit Rite**
- Rite holder identity: `corrupt_gaze_greater_wicked_rite`
- Family: **Wicked**
- Tier: **Greater**
- Corrupt variant: **Yes**
- State: `CONDITIONAL` (blocked by missing deployed `disableGazeRites` config)

## 1. Identity

| Campo | Valor |
|-------|-------|
| Rite Type ID | `gaze:corrupt_gaze_greater_wicked_rite` |
| Effect Type ID | `gaze:corrupt_gaze_greater_wicked_rite` |
| Effect Class | `com.strawberry.gaze.common.spiritrite.effect.GazeGreaterWickedCorruptedRiteEffect` |
| Rite Tags | `SpiritRiteEffectTag.GREATER_RITE` |
| Corrupted Marker | `SpiritRiteTypeBuilder.setCorrupted()` applied at registration |
| Spirit Cost | 2× Eldritch + 1× Arcane + 1× Wicked |

## 2. Activation

| Parâmetro | Valor |
|-----------|-------|
| Trigger | Malum Greater Rite activation (block-targeted corrupt rite) |
| Target | `BlockRiteEffectActivatorEntity` + block position + radius `v` (Malum greater-rite parameter) |
| Effect Shape | Cubic AABB `±v` around the activator position |
| Effect Type | `SpiritRiteBlockEffect` (no entity targeting) |

**Activation Flow:**
1. Player performs corrupt Greater Spirit Rite paying 2 Eldritch + 1 Arcane + 1 Wicked
2. Malum delivers the activator, block state, position and radius `v` to `applyEffect()` (lines 25–63)
3. **50% gate:** the entire effect body runs only when `!level.random.nextBoolean()` (line 27)
4. When the gate passes, over every block position in the `±v` AABB (lines 32–55):
   - If the block entity is a `SpawnerBlockEntity`:
     - `spawner.getOrCreateDisplayEntity(level, blockPos)` → the entity type currently shown in the spawner
     - Spawns **`v` copies** of that entity type around the spawner: X/Z within `range = 4.0` (`(random.nextDouble() - random.nextDouble()) * range + 0.5`), Y offset `random.nextInt(3) - 1` (−1..+2)
     - `toSpawn.moveTo(...)`, `level.addFreshEntity(toSpawn)`; `spawnAnim()` if the spawn is a `Mob`
5. Emits block-rite particle effect `MalumParticleEffectTypes.BLOCK_RITE_EFFECT` and `createEffect(level, BLOCK_RITE_EFFECT, blockPos, [ELDRITCH, ELDRITCH, ARCANE, WICKED])`

## 3. Conditions

| Condição | Detalhe |
|----------|---------|
| Config Gate | `disableGazeRites` must be `false` in deployed Gaze COMMON config |
| Current Pack Status | **UNKNOWN** — no deployed config evidence in project |
| Rite Registration | Conditional — skipped entirely if `disableGazeRites=true` |
| Chance Gate | 50%: `level.random.nextBoolean()` must be `false` for the body to execute |
| Spawner Presence | Only `SpawnerBlockEntity` blocks inside the AABB produce spawns |
| Display Entity | Requires `getOrCreateDisplayEntity` to return non-null; empty/null spawners are skipped |

## 4. Effects

| Efeito | Descrição | Evidência |
|--------|-----------|-----------|
| Spawner Duplication | Spawns `v` copies of the spawner's displayed entity type around each spawner in range (50% chance the whole effect fires) | Lines 33–54: `SpawnerBlockEntity`, `getOrCreateDisplayEntity`, `type.create(level)`, `moveTo`, `addFreshEntity` |
| Spawn Animation | `mob.spawnAnim()` when the spawn is a `Mob` | Line 51 |
| Block Rite Particle | Malum `BLOCK_RITE_EFFECT` particle at the activator position | Lines 57–62 |
| Spirit Settlement | `createEffect` with block-particle overload, 4-spirit signature | Lines 57–62 |

**Note:** The effect duplicates the *displayed* entity type only (not the full spawner spawn list), and the spawn count equals the greater-rite radius parameter `v`. Spawn positions are randomized within 4.0 blocks X/Z and −1..+2 Y. The 50% gate makes the effect stochastic.

## 5. Parameters & Formulas

| Parâmetro | Fórmula / Valor |
|-----------|-----------------|
| Effect Bounds | AABB `±v` around activator (`v` = Malum greater-rite radius parameter) |
| Fire Chance | 50% (`!level.random.nextBoolean()`) |
| Spawns per Spawner | `v` entities of the displayed type |
| Spawn X/Z Spread | `blockPos + (random.nextDouble() - random.nextDouble()) * 4.0 + 0.5` |
| Spawn Y Offset | `random.nextInt(3) - 1` → −1..+2 |
| Spirit Signature | `[ELDRITCH_SPIRIT, ELDRITCH_SPIRIT, ARCANE_SPIRIT, WICKED_SPIRIT]` |

## 6. Producers & Consumers

| Role | Component | Relationship |
|------|-----------|--------------|
| **Producer** | `GazeRiteRegistry` | Registers `RiteHolder<SpiritRiteType>` with spirit cost and `.setCorrupted()` marker |
| **Producer** | `GazeSpiritRiteEffectTypes` | Registers `RiteEffectHolder` for `GazeGreaterWickedCorruptedRiteEffect` |
| **Producer** | `GazeGreaterWickedCorruptedRiteEffect` | Implements spawner-duplication logic |
| **Consumer** | Malum Spirit Rite System | Hosts corrupt greater-rite activation, activator entity, radius `v` |
| **Consumer** | Malum `SpiritRiteBlockEffect` base | Provides block-effect pipeline and block-particle `createEffect` |
| **Consumer** | Vanilla `SpawnerBlockEntity` / `BaseSpawner` | Spawner display-entity API — outside Gaze scope |

**Boundary:** Gaze owns the duplication rule, chance gate and spirit-cost signature. Malum owns the rite framework; vanilla owns spawner/entity-spawn semantics.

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
| World mutation | ⚠️ Mutating | Spawns entities (50% chance) — runtime outcome unverified (NO_MUTATION preserved at catalog level) |
| Config Gate | ⚠️ Conditional | `disableGazeRites` blocks all 26 rites if true |
| Black Arcana Adapter | ❌ Não existe | Fail-closed |

---

**Evidência Primária:**
- `GazeRiteRegistry.class` — lines 252–262 (registration, spirit cost, `.setCorrupted()` at line 260)
- `GazeSpiritRiteEffectTypes.class` — lines 86–87 (effect registration)
- `GazeGreaterWickedCorruptedRiteEffect.class` — decompiled logic (`applyEffect` lines 25–64)
- Physical JAR SHA-1 match via Modrinth `od4ltbRo` (audit PR #201)

**Limite da Prova:** Contrato técnico estático documentado. Habilitação no pack atual (**UNKNOWN** — precisa `disableGazeRites` deployed config). Semântica de spawner/spawn, runtime behavior, server/client sync — **NÃO VERIFICADO / fail-closed**.
