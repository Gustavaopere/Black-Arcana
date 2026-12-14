# Ars Elemental

**✅ Checkpoint binário vigente 0.7.12.1 (2026-12-14):** [40 glifos + 8 rituais = 48 contratos estáticos SHA-exatos — UNIVERSO FECHADO](EXACT-STATIC-CONTRACTS-0.7.12.1.md), JAR `ars_elemental-1.21.1-0.7.12.1.jar`, SHA-1 `adfe386f02b4e09fa495e60f5f96374d9fdef2e0`, SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2`, **2.508.450 bytes**. `registerGlyphs()` registra **40** partes: 22 Effects, 3 Methods, 2 Propagators, 12 filtros e `EffectNullify` (inclui `MethodCarianPhalanx` incondicional). `registerRituals()` registra **8** rituais incondicionais. `registerFamiliars()` registra **4** holders (Firenando, Wisp, Wraith, Squirrel). Host re-ancorado a `ars_nouveau-1.21.1-5.14.0` (SHA-256 `24cb2ec429f830428fb7d133c6240605431d3ea6dfa0a0e5dc513a0f52b22092`): `ConjureBiomeRitual.getSourceCost()` = 50, `AbstractRitual.getSourceCost()` = 0 confirmados. Re-validação direta do bytecode 0.7.12.1 contra dossiê 0.7.11.3: **zero divergência** em 40 glifos (fingerprints4.txt) e 8 rituais (rituals_const.txt). `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `NO_MUTATION`, `provider_universe_closed=true`.

**Checkpoint anterior 0.7.11.3 (superado pelo artefato vigente):** [12 filtros + Carian Phalanx — 13 contratos](EXACT-STATIC-CONTRACTS-0.7.11.3.md), JAR `ars_elemental-1.21.1-0.7.11.3.jar`, SHA-1 `7757f06e39eb976172e813ff4899411636b4943b`, SHA-256 `f2cae385ccf7f84b321537dad00c41d8c4a461b66ec240fa9c1b72c18f1adc7d`, **2.383.221 bytes**.

**Checkpoint histórico 0.7.10.1 (superado):** [47 IDs exatos / 39 glifos + 8 rituais](EXACT-BINARY-GLYPHS-RITUALS-0.7.10.1.md), SHA-1 publisher/físico `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`, **2.260.550 bytes**. `MethodCarianPhalanx` somente sob `!isProduction()`. Textos source-pinned abaixo são checkpoints históricos e continuam úteis para defaults, não para afirmar registro atual.


Status: `✅ 48/48 FICHAS COM CONTRATO ESTÁTICO SHA-EXATO CERTIFICADO / UNIVERSO DO PROVIDER FECHADO / INSTALLED CONFIG + RUNTIME QA PENDING`

- Current JAR: `ars_elemental-1.21.1-0.7.12.1.jar`
- Physical SHA-1: `adfe386f02b4e09fa495e60f5f96374d9fdef2e0`
- Physical SHA-256: `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2`
- Artifact size: 2,508,450 bytes
- Mod id: `ars_elemental`
- Runtime version: `0.7.12.1`
- Source checkpoint: `Alexthw46/Ars-Elemental` (commit não verificado criptograficamente contra JAR instalado)
- Host audited: `ars_nouveau-1.21.1-5.14.0.jar` (SHA-256 `24cb2ec429f830428fb7d133c6240605431d3ea6dfa0a0e5dc513a0f52b22092`, 19.964.709 B)
- Provider class: `ARS NOUVEAU ADDON / GLYPH + RITUAL + FAMILIAR + PERK + GEAR + WORLD SYSTEM PROVIDER`
- Primary casting authority: Ars Nouveau.

The exact source checkpoint is used as a semantic source pin. It is not cryptographic proof that the installed JAR was built from that exact commit.

## Source-pinned surface (artefato 0.7.12.1)

The production/source audit closes:

- 40/40 spell parts: 22 effects, 3 cast methods, 2 propagators, 12 creature-category filters, 1 `EffectNullify` (Carian Phalanx incondicional);
- 8/8 rituals, including inherited AR 5.14.0 semantics: ArchwoodForest (SourceCost 50 herdado de `ConjureBiomeRitual`), ArchwoodForestation (SourceCost 0 herdado de `AbstractRitual`);
- 4/4 familiars registered: Firenando (50% cost reduction confirmado no bytecode), Wisp, Squirrel, Wraith (novo em 0.7.12.1, `ISpellCastListener`);
- Ars perks/threads and their event/attribute paths documented in [PERKS.md](PERKS.md);
- Elemental gear, SpellCaster providers, EntityTypes, mixins, network payloads, relays, machines, foci, bangles, tomes, worldgen — authority remains with provider; documented in [SYSTEMS.md](SYSTEMS.md), [REGISTRIES.md](REGISTRIES.md), [MIXIN-BOUNDARIES.md](MIXIN-BOUNDARIES.md).

See:

- [GLYPHS.md](GLYPHS.md)
- [ACQUISITION.md](ACQUISITION.md)
- [RITUALS.md](RITUALS.md)
- [FAMILIARS.md](FAMILIARS.md)
- [PERKS.md](PERKS.md)
- [SYSTEMS.md](SYSTEMS.md)
- [MIXIN-BOUNDARIES.md](MIXIN-BOUNDARIES.md)
- [REGISTRIES.md](REGISTRIES.md)

## Contratos estáticos do artefato vigente — 48/48 fichas certificadas (universo fechado)

- **✅ 40/40 glifos:** [dossiê 0.7.12.1](EXACT-STATIC-CONTRACTS-0.7.12.1.md) — 6 filtros + 34 não-filtro (inclui Carian Phalanx incondicional e EffectNullify). Fichas em `glyphs/cards/`.
- **✅ 8/8 rituais:** [dossiê bytecode 0.7.12.1](EXACT-0.7.12.1-RITUALS-BYTECODE-CONTRACTS.md) — SourceCost herdados de AR 5.14.0 confirmados. Fichas em `rituals/cards/`.
- **✅ Universo fechado:** [ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md](ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md) — entrada `providers["✅-ars-elemental"]` no ledger `PERK-READY-CERTIFICATIONS.json` com `universe_closed=true`, `object_count=48`.
- **Índices canônicos:** [INDEX.md](INDEX.md) · [glyphs/INDEX.md](glyphs/INDEX.md) · [rituals/cards/INDEX.md](rituals/cards/INDEX.md).

## Checkpoint anterior 0.7.11.3 (superado)

- **✅ 13/48 fichas:** 12 filtros + Carian Phalanx; [dossiê 0.7.11.3](EXACT-STATIC-CONTRACTS-0.7.11.3.md). 27 glifos não-filtro e 8 rituais mantinham evidência histórica de `0.7.10.1`.

## Checkpoint histórico 0.7.10.1 (superado)

- **✅ 47/47 objetos:** 39 partes de spell + 8 rituais. [GLYPH-CARDS-0.7.10.1.md](GLYPH-CARDS-0.7.10.1.md), [RITUAL-CARDS-0.7.10.1.md](RITUAL-CARDS-0.7.10.1.md). `MethodCarianPhalanx` dev-only, Nullify Defense default-disabled. Config real/Survival, APIs e efeitos físicos continuam ⚠️ pendentes.

## Authority and deduplication

Ars Nouveau and Ars Elemental remain authority for their own mana, Source, glyph resolution, spell-cost calculation, spell modifiers, familiars, rituals, perk threads, elemental gear, entities and provider world effects.

Black Arcana must not:

- settle a second mana/Source cost for a provider cast;
- treat child projectiles, propagators or familiar event callbacks as new root casts;
- replay provider block mutation, biome conversion, lightning, summons or ritual effects;
- duplicate perk/focus/familiar damage or cost modifiers;
- derive gameplay authority from client VFX or rendering state.

Independent Black Arcana destructive effects still pass through `WorldEffectPolicy`.

## High-impact overlaps

### Arcana Vincular

`ars_elemental:glyph_life_link` directly occupies generic damage/healing life-link semantics. Black Arcana's Vincular identity therefore requires a larger typed-link infrastructure: explicit ownership/consent rules, persistence/lifecycle, transactional cost sources, failure behavior and loop prevention.

### Chaos

Charm, Rage, state detonations, homing/propagation and Randomize-compatible effects mean that generic mind control, explosions or visually erratic projectiles are not a sufficient Chaos delta.

### Order

Bubble Shield, Nullify Defense and the twelve targeting filters already provide protection/filter/constraint primitives. Order requires canonical law/seal/contract semantics rather than renamed filters or barriers.

### Witchcraft / toxin

Envenom, Poison Spores, Charm, Rage and Phantom Grasp overlap toxin, curse, domination and occult-support fantasies.

## Verified source divergences (resolvidas no artefato 0.7.12.1)

### Familiar Firenando cost description

**Resolvida por bytecode 0.7.12.1:** `FirenandoFamiliar.onCostCalc` = `currentCost -= spell.getCost() * 0.5` → **50% base cost reduction** (`dmul 0.5`, `dsub`). Book description "20% less" is stale; bytecode is authoritative. `SpellCostCalcEvent` listener documented as potential mutation point only (NO_MUTATION).

### Familiar Wisp cost description

Book description "20% movement-spell cost reduction"; executable source subtracts 50% of base spell cost (`spell.getCost() * 0.5`). Re-validated zero delta from 0.7.11.3 dossier; bytecode 0.7.12.1 confirms 50%.

### Summoning Thread sickness description

The provider description says Summoning Sickness is reduced by 10% per tier. The exact event handler multiplies duration by `1 - countForPerk(...) / 10`. Ars 5.14.0 `countForPerk` returns the maximum worn slot value; for ordinary values 1–3, Java integer division makes the divisor term 0 and leaves the source-path multiplier at 1. This remains `DESCRIPTION-PATH DIVERGENCE / RUNTIME QA REQUIRED`.

### License metadata

The exact README and `neoforge.mods.toml` say LGPL v3, while the root `LICENSE` contains GPL v3 text. Phase 2U records the discrepancy and remains clean-room; it does not resolve the license by assumption.

## QA state

The static technical catalog is complete for the 48 objects in artifact 0.7.12.1, with SHA-exact bytecode evidence. Still pending are comparison against the real installed/generated Ars Elemental config/datapack and runtime/client/dedicated/full-modpack interoperability checks. Those pending observations do not convert source defaults into installed-runtime claims.

This provider catalog does not promote any Black Arcana runtime Stage. `NO_MUTATION`, `fail-closed`.

## Engenharia de perks — checkpoint de fichas individuais

- ✅ 48/48 objetos de núcleo (40 glifos + 8 rituais) com dossiê individual SHA-exato no lote de catalogação Nível 2. Matriz de evidência: [EXACT-STATIC-CONTRACTS-0.7.12.1.md](EXACT-STATIC-CONTRACTS-0.7.12.1.md) + [EXACT-0.7.12.1-RITUALS-BYTECODE-CONTRACTS.md](EXACT-0.7.12.1-RITUALS-BYTECODE-CONTRACTS.md).
- ⚠️ Host/API (AR 5.14.0), config instalada, equivalência da implementação Java com os bytes físicos do JAR e Survival/client/server QA condicionados. ⛔ Nenhuma perk/bridge do RPG Skill Tree implementada ou validada.
- Black Arcana não se apropria de mana, Source, casting, efeitos derivados, estado de entidade ou world settlement dos addons. +0 identidades semânticas, nenhum Stage promovido.
