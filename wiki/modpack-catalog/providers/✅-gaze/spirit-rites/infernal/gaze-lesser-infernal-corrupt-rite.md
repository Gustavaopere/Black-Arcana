# `corrupt_gaze_lesser_infernal_rite`

- Provider: **Gaze — A Malum Addon** (`gaze`)
- Version: `1.1.7.1`
- Physical JAR SHA-1: `a8cb3190bde157f78160ce65c202ce2d47fb2041`
- Substrate: **Malum Spirit Rite**
- Rite holder identity: `corrupt_gaze_lesser_infernal_rite`
- Family: **Infernal**
- Tier: **Lesser**
- Corrupt variant: **Yes**
- State: `CONDITIONAL` (blocked by missing deployed `disableGazeRites` config)

## 1. Identity

| Campo | Valor |
|-------|-------|
| Rite Type ID | `gaze:corrupt_gaze_lesser_infernal_rite` |
| Effect Type ID | `gaze:corrupt_gaze_lesser_infernal_rite` |
| Effect Class | `com.strawberry.gaze.common.spiritrite.effect.GazeLesserInfernalCorruptedRiteEffect` |
| Rite Tags | `LESSER_RITE` |
| Corrupted Marker | `SpiritRiteTypeBuilder.setCorrupted()` applied at registration |
| Spirit Cost | 1× Eldritch + 1× Earthen + 1× Infernal |

## 2. Activation

| Parâmetro | Valor |
|-----------|-------|
| Trigger | Malum Spirit Rite activation (block-based rite) |
| Target Type | Block-based — transmute netherrack to lava |
| Effect Range | Square radius `max(0, (int)potency - 1)` at activator's Y level |
| Targeting Logic | Iterates X/Z grid at the activator's Y; transmutes `NETHERRACK` blocks to `LAVA` |

**Activation Flow:**
1. Player performs Spirit Rite with required spirits (1 Eldritch + 1 Earthen + 1 Infernal) at a block activator
2. Malum validates rite (corrupt marker accepted by Malum's corrupt-rite path) and calls `applyEffect()`
3. Effect computes `radius = max(0, (int)potency - 1)`
4. Iterates X/Z grid `pos ± radius` (same Y level as activator)
5. For each `NETHERRACK` block → `setBlockAndUpdate(LAVA.defaultBlockState())` + visual effect

## 3. Conditions

| Condição | Detalhe |
|----------|---------|
| Config Gate | `disableGazeRites` must be `false` in deployed Gaze COMMON config |
| Current Pack Status | **UNKNOWN** — no deployed config evidence in project |
| Rite Registration | Conditional — skipped entirely if `disableGazeRites=true` |
| Target Blocks | `NETHERRACK` blocks only at activator's Y level |
| Transmute Condition | Block state is exactly `Blocks.NETHERRACK` |
| Corrupt Acceptance | Malum's rite validation must accept corrupt rites for this holder |

## 4. Effects

| Efeito | Descrição | Evidência |
|--------|-----------|-----------|
| Netherrack to Lava | Transmutes netherrack blocks to flowing lava | Line 26: `setBlockAndUpdate(targetPos, Blocks.LAVA.defaultBlockState())` |
| Spirit Visual Effect | Creates particle effect at each transmute position | Line 27: `[ELDRITCH, EARTHEN, INFERNAL]` |

**Note:** This is the corrupt mirror of the normal Lesser Infernal rite (stone → netherrack). Here it inverts the chain: **netherrack → lava**, turning the transmute output into a hazard.

## 5. Parameters & Formulas

| Parâmetro | Fórmula / Valor |
|-----------|-----------------|
| Transmute Radius | `Math.max(0, (int)potency - 1)` blocks in X/Z |
| Y Level | Activator's Y (no vertical iteration) |
| Input Block | `Blocks.NETHERRACK` |
| Output Block | `Blocks.LAVA.defaultBlockState()` |
| Spirit Signature | `[ELDRITCH_SPIRIT, EARTHEN_SPIRIT, INFERNAL_SPIRIT]` |

## 6. Producers & Consumers

| Role | Component | Relationship |
|------|-----------|--------------|
| **Producer** | `GazeRiteRegistry` | Registers `RiteHolder<SpiritRiteType>` with spirit cost and `.setCorrupted()` marker |
| **Producer** | `GazeSpiritRiteEffectTypes` | Registers `RiteEffectHolder` for `GazeLesserInfernalCorruptedRiteEffect` |
| **Producer** | `GazeLesserInfernalCorruptedRiteEffect` | Implements netherrack-to-lava transmute logic |
| **Consumer** | Malum Spirit Rite System | Hosts rite registration, corrupt-rite validation, activation, spirit consumption |
| **Consumer** | Malum `SpiritRiteBlockEffect` base | Provides block activator context, effect creation pipeline |
| **Consumer** | Malum Spirit Types | Defines spirit costs: `ELDRITCH_SPIRIT`, `EARTHEN_SPIRIT`, `INFERNAL_SPIRIT` |
| **Consumer** | Minecraft `Blocks.NETHERRACK` / `Blocks.LAVA` | Source and target block states |

**Boundary:** Gaze owns effect behavior (transmute rule, radius, spirit signature). Malum owns rite framework, corrupt-rite semantics, spirit economy, block activator system. Minecraft owns block states and lava behavior.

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
| Config Gate | ⚠️ Conditional | `disableGazeRites` blocks all 26 rites if true |
| Black Arcana Adapter | ❌ Não existe | Fail-closed |

---

**Evidência Primária:**
- `GazeRiteRegistry.class` — lines 195-203 (registration, spirit cost, `.setCorrupted()`)
- `GazeSpiritRiteEffectTypes.class` — lines 74-75 (effect registration)
- `GazeLesserInfernalCorruptedRiteEffect.class` — decompiled logic (netherrack-to-lava transmute)
- Physical JAR SHA-1 match via Modrinth `od4ltbRo` (audit PR #201)

**Limite da Prova:** Contrato técnico estático documentado. Habilitação no pack atual (**UNKNOWN** — precisa `disableGazeRites` deployed config). Runtime behavior, lava placement edge cases (adjacent blocks, fire spread), server/client block sync — **NÃO VERIFICADO / fail-closed**.
