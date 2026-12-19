# `corrupt_gaze_greater_infernal_rite`

- Provider: **Gaze — A Malum Addon** (`gaze`)
- Version: `1.1.7.1`
- Physical JAR SHA-1: `a8cb3190bde157f78160ce65c202ce2d47fb2041`
- Substrate: **Malum Spirit Rite**
- Rite holder identity: `corrupt_gaze_greater_infernal_rite`
- Family: **Infernal**
- Tier: **Greater**
- Corrupt variant: **Yes**
- State: `CONDITIONAL` (blocked by missing deployed `disableGazeRites` config)

## 1. Identity

| Campo | Valor |
|-------|-------|
| Rite Type ID | `gaze:corrupt_gaze_greater_infernal_rite` |
| Effect Type ID | `gaze:corrupt_gaze_greater_infernal_rite` |
| Effect Class | `com.strawberry.gaze.common.spiritrite.effect.GazeGreaterInfernalCorruptedRiteEffect` |
| Rite Tags | none (empty `SpiritRiteEffectTag[0]`) |
| Corrupted Marker | `SpiritRiteTypeBuilder.setCorrupted()` applied at registration |
| Spirit Cost | 2× Eldritch + 1× Sacred + 1× Infernal |

## 2. Activation

| Parâmetro | Valor |
|-----------|-------|
| Trigger | Malum Spirit Rite activation (entity-targeted rite) |
| Target Type | `Monster` (hostile mobs only — excludes players, animals, villagers) |
| Effect Range | Determined by Malum's base radial target finder (potency-based) |
| Targeting Logic | Base radial effect targeting, filtered to `Monster` instances |

**Activation Flow:**
1. Player performs Spirit Rite with required spirits (2 Eldritch + 1 Sacred + 1 Infernal)
2. Malum validates rite (corrupt marker accepted by Malum's corrupt-rite path) and finds `Monster` targets via base radial finder
3. For each monster, `applyEffect()`:
   - If the monster's registry name contains `"hoglin"` or `"piglin"` (case-insensitive substring match on `monster.getType().toString()`) → adds entity tag `gaze.prevent_zombify`
   - Creates visual spirit effect at the monster

## 3. Conditions

| Condição | Detalhe |
|----------|---------|
| Config Gate | `disableGazeRites` must be `false` in deployed Gaze COMMON config |
| Current Pack Status | **UNKNOWN** — no deployed config evidence in project |
| Rite Registration | Conditional — skipped entirely if `disableGazeRites=true` |
| Target Filter | Only `Monster` subclasses in radius (players/neutral/animals excluded) |
| Zombify-Guard Branch | Substring match on type registry name for "hoglin"/"piglin" — catches `hoglin`, `zoglin`, `piglin` and any future type containing these tokens |
| Tag Semantics | `gaze.prevent_zombify` is **set but not consumed anywhere in the Gaze JAR** (grep: single occurrence, the setter itself). Consumer is outside Gaze scope — presumed a Malum zombification hook (zombification of piglin/hoglin). **NÃO VERIFICADO.** |

## 4. Effects

| Efeito | Descrição | Evidência |
|--------|-----------|-----------|
| Zombify-Guard Tag | Adds `gaze.prevent_zombify` entity tag to hoglin/piglin-family monsters | Line 21: `monster.addTag("gaze.prevent_zombify")` |
| Spirit Visual Effect | Creates particle effect on target | `createEffect()` lines 24-28: `[ELDRITCH, ELDRITCH, SACRED, INFERNAL]` |

**Note:** Unlike the normal Greater Infernal (which ignites any `LivingEntity`), the corrupt variant **does not set fire**. It applies a protective marker tag to Nether mobs. The tag's downstream effect (presumably preventing Malum or mod-driven zombification of hoglins/piglins) is outside the Gaze JAR and **NÃO VERIFICADO** at level 2.

## 5. Parameters & Formulas

| Parâmetro | Fórmula / Valor |
|-----------|-----------------|
| Target Type | `Monster.class` (hostile only) |
| Zombify-Guard Match | `type.toString().toLowerCase().contains("hoglin") \|\| contains("piglin")` |
| Entity Tag | `gaze.prevent_zombify` (vanilla entity tag API) |
| Spirit Signature | `[ELDRITCH_SPIRIT, ELDRITCH_SPIRIT, SACRED_SPIRIT, INFERNAL_SPIRIT]` |

## 6. Producers & Consumers

| Role | Component | Relationship |
|------|-----------|--------------|
| **Producer** | `GazeRiteRegistry` | Registers `RiteHolder<SpiritRiteType>` with spirit cost and `.setCorrupted()` marker |
| **Producer** | `GazeSpiritRiteEffectTypes` | Registers `RiteEffectHolder` for `GazeGreaterInfernalCorruptedRiteEffect` |
| **Producer** | `GazeGreaterInfernalCorruptedRiteEffect` | Implements zombify-guard tag logic |
| **Consumer** | Malum Spirit Rite System | Hosts rite registration, corrupt-rite validation, activation, spirit consumption |
| **Consumer** | Malum `SpiritRiteEntityEffect` base | Provides entity target finding, effect creation pipeline |
| **Consumer** | Malum Spirit Types | Defines spirit costs: `ELDRITCH_SPIRIT`, `SACRED_SPIRIT`, `INFERNAL_SPIRIT` |
| **Consumer (unknown)** | Out-of-Gaze tag reader | Presumed Malum zombification hook consuming `gaze.prevent_zombify` — **NÃO VERIFICADO** |

**Boundary:** Gaze owns the tag-setting behavior and matching rule. The tag's semantic effect belongs to the consumer (presumed Malum zombification system). Malum owns rite framework, spirit economy, entity targeting.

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
| Malum Spirit Rite Registry | ✅ Registrado | Via `GazeRiteRegistry.RITES` DeferredRegister, corrupt variant |
| Malum Effect Type Registry | ✅ Registrado | Via `GazeSpiritRiteEffectTypes.EFFECTS` DeferredRegister |
| Malum Progression/Codex | ✅ Referenciado | Provider progression setup references all 26 rites |
| Spirit Economy | ✅ Compatível | Consumes standard Malum spirits |
| Entity Tag `gaze.prevent_zombify` | ⚠️ Open boundary | Set inside Gaze; consumer outside Gaze scope, presumed Malum zombification hook — not verified at level 2 |
| Config Gate | ⚠️ Conditional | `disableGazeRites` blocks all 26 rites if true |
| Black Arcana Adapter | ❌ Não existe | Fail-closed |

---

**Evidência Primária:**
- `GazeRiteRegistry.class` — lines 214-224 (registration, spirit cost, `.setCorrupted()`)
- `GazeSpiritRiteEffectTypes.class` — lines 78-79 (effect registration)
- `GazeGreaterInfernalCorruptedRiteEffect.class` — decompiled logic (zombify-guard tag)
- Grep across decompiled Gaze classes: `prevent_zombify` has exactly one occurrence (the setter)
- Physical JAR SHA-1 match via Modrinth `od4ltbRo` (audit PR #201)

**Limite da Prova:** Contrato técnico estático documentado. Habilitação no pack atual (**UNKNOWN** — precisa `disableGazeRites` deployed config). Semântica downstream do tag `gaze.prevent_zombify`, runtime behavior, server/client sync — **NÃO VERIFICADO / fail-closed**.
