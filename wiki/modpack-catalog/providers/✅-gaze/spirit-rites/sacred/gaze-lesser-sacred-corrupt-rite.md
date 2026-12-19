# `corrupt_gaze_lesser_sacred_rite`

- Provider: **Gaze — A Malum Addon** (`gaze`)
- Version: `1.1.7.1`
- Physical JAR SHA-1: `a8cb3190bde157f78160ce65c202ce2d47fb2041`
- Substrate: **Malum Spirit Rite**
- Rite holder identity: `corrupt_gaze_lesser_sacred_rite`
- Family: **Sacred**
- Tier: **Lesser**
- Corrupt variant: **Yes**
- State: `CONDITIONAL` (blocked by missing deployed `disableGazeRites` config)

## 1. Identity

| Campo | Valor |
|-------|-------|
| Rite Type ID | `gaze:corrupt_gaze_lesser_sacred_rite` |
| Effect Type ID | `gaze:corrupt_gaze_lesser_sacred_rite` |
| Effect Class | `com.strawberry.gaze.common.spiritrite.effect.GazeLesserSacredCorruptedRiteEffect` |
| Rite Tags | `SpiritRiteEffectTag.RADIAL_EFFECT` |
| Corrupted Marker | `SpiritRiteTypeBuilder.setCorrupted()` applied at registration |
| Spirit Cost | 1× Eldritch + 1× Infernal + 1× Sacred |

## 2. Activation

| Parâmetro | Valor |
|-----------|-------|
| Trigger | Malum Spirit Rite activation (entity-targeted rite, radial, corrupt path) |
| Target Type | `Villager` only |
| Effect Range | Malum base radial target finder (potency-based), filtered to `Villager` |
| Targeting Logic | `SpiritRiteEntityEffect<Villager>` base pipeline |

**Activation Flow:**
1. Player performs corrupt Spirit Rite paying 1 Eldritch + 1 Infernal + 1 Sacred
2. Malum validates rite (corrupt marker accepted by Malum's corrupt-rite path) and finds `Villager` targets via radial finder
3. Per target, `applyEffect()` (lines 26–36):
   - Records the villager's position `pos`
   - Creates `EntityType.ZOMBIE_VILLAGER.create(level)` at `pos` with the villager's `getYRot()`/`getXRot()`
   - Copies villager data: `zombie.setVillagerData(target.getVillagerData())` (profession/level)
   - Discards the original villager: `target.discard()`
   - Adds the zombie to the world: `level.addFreshEntity(zombie)`
   - Emits spirit visual effect: `createEffect(level, target, [ELDRITCH, INFERNAL, SACRED])`

## 3. Conditions

| Condição | Detalhe |
|----------|---------|
| Config Gate | `disableGazeRites` must be `false` in deployed Gaze COMMON config |
| Current Pack Status | **UNKNOWN** — no deployed config evidence in project |
| Rite Registration | Conditional — skipped entirely if `disableGazeRites=true` |
| Target Filter | `getTargetClass()` returns `Villager.class` |
| `canApplyEffect` | `target.isAlive()` only — no conversion-state guard |
| Spawn Null Guard | Effect proceeds only if `zombie != null` (create can return null) |

## 4. Effects

| Efeito | Descrição | Evidência |
|--------|-----------|-----------|
| Villager → Zombie Villager conversion | Replaces a living villager with a `ZombieVillager` at the same position, preserving villager data; original entity discarded | Lines 27–33: `EntityType.ZOMBIE_VILLAGER.create(level)`, `setVillagerData`, `target.discard()`, `level.addFreshEntity(zombie)` |
| Spirit Visual Effect | Creates particle effect on target | `createEffect` line 34: `[ELDRITCH_SPIRIT, INFERNAL_SPIRIT, SACRED_SPIRIT]` |

**Note:** This is the mirror inverse of the normal Lesser Sacred rite (which retimes `ZombieVillager` conversion). The corrupt variant instead *produces* a zombie villager from a villager. New zombie conversion behavior (vanilla `ConversionTime` default) is outside Gaze scope — **NÃO VERIFICADO**.

## 5. Parameters & Formulas

| Parâmetro | Fórmula / Valor |
|-----------|-----------------|
| Target Type | `Villager.class` |
| Spawn Entity | `EntityType.ZOMBIE_VILLAGER` at target position, same rotations |
| Data Transfer | `setVillagerData(target.getVillagerData())` |
| Disposal | `target.discard()` before `addFreshEntity` |
| Spirit Signature | `[ELDRITCH_SPIRIT, INFERNAL_SPIRIT, SACRED_SPIRIT]` |

## 6. Producers & Consumers

| Role | Component | Relationship |
|------|-----------|--------------|
| **Producer** | `GazeRiteRegistry` | Registers `RiteHolder<SpiritRiteType>` with spirit cost and `.setCorrupted()` marker |
| **Producer** | `GazeSpiritRiteEffectTypes` | Registers `RiteEffectHolder` for `GazeLesserSacredCorruptedRiteEffect` |
| **Producer** | `GazeLesserSacredCorruptedRiteEffect` | Implements villager→zombie-villager replacement |
| **Consumer** | Malum Spirit Rite System | Hosts corrupt-rite validation, activation, spirit consumption |
| **Consumer** | Malum `SpiritRiteEntityEffect` base | Provides entity target finding and `createEffect` pipeline |
| **Consumer** | Minecraft `ZombieVillager` | Spawned entity; vanilla zombie-villager semantics outside Gaze scope |

**Boundary:** Gaze owns the replacement rule and spirit-cost signature. Malum owns rite framework; Minecraft owns zombie-villager lifecycle.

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
| Entity replacement | ⚠️ Mutating | Villager destroyed and zombie added — runtime outcome unverified (NO_MUTATION preserved at catalog level) |
| Config Gate | ⚠️ Conditional | `disableGazeRites` blocks all 26 rites if true |
| Black Arcana Adapter | ❌ Não existe | Fail-closed |

---

**Evidência Primária:**
- `GazeRiteRegistry.class` — lines 43–51 (registration, spirit cost, `.setCorrupted()` at line 49)
- `GazeSpiritRiteEffectTypes.class` — lines 42–43 (effect registration)
- `GazeLesserSacredCorruptedRiteEffect.class` — decompiled logic (`applyEffect` lines 26–36)
- Physical JAR SHA-1 match via Modrinth `od4ltbRo` (audit PR #201)

**Limite da Prova:** Contrato técnico estático documentado. Habilitação no pack atual (**UNKNOWN** — precisa `disableGazeRites` deployed config). Semântica do zombie villager criado, runtime behavior, server/client sync — **NÃO VERIFICADO / fail-closed**.
