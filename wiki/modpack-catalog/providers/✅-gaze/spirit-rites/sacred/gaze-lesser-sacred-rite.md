# `gaze_lesser_sacred_rite`

- Provider: **Gaze — A Malum Addon** (`gaze`)
- Version: `1.1.7.1`
- Physical JAR SHA-1: `a8cb3190bde157f78160ce65c202ce2d47fb2041`
- Substrate: **Malum Spirit Rite**
- Rite holder identity: `gaze_lesser_sacred_rite`
- Family: **Sacred**
- Tier: **Lesser**
- Corrupt variant: **No**
- State: `CONDITIONAL` (blocked by missing deployed `disableGazeRites` config)

## 1. Identity

| Campo | Valor |
|-------|-------|
| Rite Type ID | `gaze:gaze_lesser_sacred_rite` |
| Effect Type ID | `gaze:gaze_lesser_sacred_rite` |
| Effect Class | `com.strawberry.gaze.common.spiritrite.effect.GazeLesserSacredRiteEffect` |
| Rite Tags | `SpiritRiteEffectTag.RADIAL_EFFECT` |
| Corrupted Marker | none |
| Spirit Cost | 1× Eldritch + 1× Infernal + 1× Sacred |

## 2. Activation

| Parâmetro | Valor |
|-----------|-------|
| Trigger | Malum Spirit Rite activation (entity-targeted rite, radial) |
| Target Type | `ZombieVillager` only |
| Effect Range | Malum base radial target finder (potency-based), filtered to `ZombieVillager` |
| Targeting Logic | `SpiritRiteEntityEffect<ZombieVillager>` base pipeline |

**Activation Flow:**
1. Player performs Spirit Rite paying 1 Eldritch + 1 Infernal + 1 Sacred
2. Malum validates rite and finds `ZombieVillager` targets via radial finder
3. Per target, `applyEffect()`:
   - Computes `conversionTime = level.getRandom().nextInt(2401) + 3600` (uniform 3600–6000 ticks, i.e. 30–50 s)
   - Writes `CompoundTag{"ConversionTime"}` into the target via `target.readAdditionalSaveData(tag)` — overrides the zombie villager's vanilla conversion countdown NBT
   - Emits spirit visual effect: `createEffect(level, target, [ELDRITCH, INFERNAL, SACRED])`

## 3. Conditions

| Condição | Detalhe |
|----------|---------|
| Config Gate | `disableGazeRites` must be `false` in deployed Gaze COMMON config |
| Current Pack Status | **UNKNOWN** — no deployed config evidence in project |
| Rite Registration | Conditional — skipped entirely if `disableGazeRites=true` |
| Target Filter | `getTargetClass()` returns `ZombieVillager.class` — other entities ignored |
| `canApplyEffect` | `target.isAlive() && !target.isConverting()` — dead or already-convertting targets are skipped |

## 4. Effects

| Efeito | Descrição | Evidência |
|--------|-----------|-----------|
| Conversion-timer override | Overwrites `ConversionTime` NBT with random 3600–6000 ticks | `applyEffect` lines 25–28: `nextInt(2401) + 3600`, `tag.putInt("ConversionTime", ...)`, `target.readAdditionalSaveData(tag)` |
| Spirit Visual Effect | Creates particle effect on target | `createEffect` line 29: `[ELDRITCH_SPIRIT, INFERNAL_SPIRIT, SACRED_SPIRIT]` |

**Note:** Vanilla zombie-villager conversion timers are far shorter (a few hundred ticks); Gaze re-rolls the timer into the 3600–6000-tick window. Exact player-facing consequence (extended vs. controlled conversion window) is a `ZombieVillager`/vanilla semantics boundary — **NÃO VERIFICADO** at level 2.

## 5. Parameters & Formulas

| Parâmetro | Fórmula / Valor |
|-----------|-----------------|
| Target Type | `ZombieVillager.class` |
| Conversion Timer | `level.getRandom().nextInt(2401) + 3600` → uniform in `[3600, 6000]` ticks |
| Guard | `isAlive() && !isConverting()` |
| Spirit Signature | `[ELDRITCH_SPIRIT, INFERNAL_SPIRIT, SACRED_SPIRIT]` |

## 6. Producers & Consumers

| Role | Component | Relationship |
|------|-----------|--------------|
| **Producer** | `GazeRiteRegistry` | Registers `RiteHolder<SpiritRiteType>` with spirit cost |
| **Producer** | `GazeSpiritRiteEffectTypes` | Registers `RiteEffectHolder` for `GazeLesserSacredRiteEffect` |
| **Producer** | `GazeLesserSacredRiteEffect` | Implements conversion-timer override |
| **Consumer** | Malum Spirit Rite System | Hosts rite registration, activation, spirit consumption, radial target finding |
| **Consumer** | Malum `SpiritRiteEntityEffect` base | Provides entity target finding and `createEffect` pipeline |
| **Consumer** | Minecraft `ZombieVillager` NBT | `ConversionTime` field consumed by vanilla conversion logic — semantics outside Gaze scope |

**Boundary:** Gaze owns the timer-override rule and the spirit-cost signature. Vanilla `ZombieVillager` owns what `ConversionTime` means for conversion. Malum owns the rite framework.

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
| Vanilla `ZombieVillager` NBT | ⚠️ Open boundary | Timer override written; vanilla semantics not verified at level 2 |
| Config Gate | ⚠️ Conditional | `disableGazeRites` blocks all 26 rites if true |
| Black Arcana Adapter | ❌ Não existe | Fail-closed |

---

**Evidência Primária:**
- `GazeRiteRegistry.class` — lines 35–42 (registration, spirit cost)
- `GazeSpiritRiteEffectTypes.class` — lines 40–41 (effect registration)
- `GazeLesserSacredRiteEffect.class` — decompiled logic (`applyEffect` lines 24–30)
- Physical JAR SHA-1 match via Modrinth `od4ltbRo` (audit PR #201)

**Limite da Prova:** Contrato técnico estático documentado. Habilitação no pack atual (**UNKNOWN** — precisa `disableGazeRites` deployed config). Semântica vanilla do timer de conversão, runtime behavior, server/client sync — **NÃO VERIFICADO / fail-closed**.
