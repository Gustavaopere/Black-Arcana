# Ars Elemental

**✅ Checkpoint binário vigente 0.7.11.3 (2026-11-29):** [12 filtros + Carian Phalanx — 13 contratos estáticos SHA-exatos](EXACT-STATIC-CONTRACTS-0.7.11.3.md), JAR `ars_elemental-1.21.1-0.7.11.3.jar`, SHA-1 `7757f06e39eb976172e813ff4899411636b4943b`, SHA-256 `f2cae385ccf7f84b321537dad00c41d8c4a461b66ec240fa9c1b72c18f1adc7d`, **2.383.221 bytes**. `registerGlyphs()` registra **40** partes: 22 Effects, 3 Methods, 2 Propagators, 12 filtros e `EffectNullify`. `MethodCarianPhalanx` passou a ser registrado **incondicionalmente** (offsets 144–147), com **+1 identidade** verificável no denominador do recorte de glifos (39 → 40). Os 12 filtros já estavam contados; sua revalidação altera a base probatória, não o denominador. Nenhum valor de `0.7.10.1` foi transportado sem revalidação. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `NO_MUTATION`.

**Checkpoint histórico 0.7.10.1 (superado pelo artefato vigente):** [47 IDs exatos / 39 glifos de produção + 8 rituais](EXACT-BINARY-GLYPHS-RITUALS-0.7.10.1.md), [Java 21 #38403443682](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38403443682), SHA-1 publisher/físico `a1e4021177aae0e16c1f7c6487a82f0b68bbade3`, **2260550 bytes**. `MethodCarianPhalanx` somente sob `!isProduction()`. `COUNTED_EXACT` exclusivamente para registro estático, **15/39** campanha, **24/39** pendentes; **+0** novos, mínimos **1857/1855**. ID dos 27 glifos não-filtro agora comprovado no JAR. Config real e Survival ⚠️. Os textos source-pinned abaixo são checkpoints históricos e continuam úteis para defaults, não para afirmar registro atual.


Status: `13/48 FICHAS DETECTADAS COM CONTRATO ESTÁTICO SHA-EXATO / RECORTES 12/40 GLYPHS + CARIAN / 8 RITUAIS PENDENTES DE REVALIDAÇÃO / INSTALLED CONFIG + RUNTIME QA PENDING`

- Current JAR: `ars_elemental-1.21.1-0.7.11.3.jar`
- Physical SHA-1: `7757f06e39eb976172e813ff4899411636b4943b`
- Physical SHA-256: `f2cae385ccf7f84b321537dad00c41d8c4a461b66ec240fa9c1b72c18f1adc7d`
- Mod id: `ars_elemental`
- Runtime version: `0.7.11.3`
- Source checkpoint: `Alexthw46/Ars-Elemental@fe9d37e947c5fffd4f89a6ae4dd87ae52489b30d`
- Ars Nouveau 5.13.1 API checkpoint: `baileyholl/Ars-Nouveau@112920ff774831f204031da75b4c4e73d3765157`
- Provider class: `ARS NOUVEAU ADDON / GLYPH + RITUAL + FAMILIAR + PERK + GEAR + WORLD SYSTEM PROVIDER`
- Primary casting authority: Ars Nouveau.

The exact source checkpoint is used as a semantic source pin for 0.7.10.1. It is not cryptographic proof that the installed JAR was built from that exact commit.

## Source-pinned surface

The production/source audit closes:

- 39/39 production spell parts: 23 effects, 2 cast methods, 2 propagators and 12 creature-category filters;
- exact source-default tier/mana plus compatible augments and provider-specific config/limit knobs for all 39 spell parts;
- 39/39 generated glyph learning recipes;
- 8/8 rituals, including inherited Ars 5.13.1 semantics for both Archwood rituals;
- 3/3 familiars;
- 3/3 Ars perks/threads and their event/attribute paths;
- 12 elemental armor sets, 48 armor pieces total, all registered as Ars perk providers;
- 8 SpellCaster providers;
- 32 EntityTypes;
- 16/16 mixins: 14 common and 2 client;
- 2/2 registered network payloads;
- Ars Source-capable advanced relays plus elemental machines, foci, bangles, caster tomes and spell infrastructure;
- provider worldgen and Ars-core mutation boundaries.

`MethodCarianPhalanx` existed only under `!isProduction()` no checkpoint histórico `0.7.10.1`. No JAR vigente `0.7.11.3` o registro é incondicional; veja [dossiê 0.7.11.3](EXACT-STATIC-CONTRACTS-0.7.11.3.md) e a ficha [Carian Phalanx](glyphs/carian-phalanx.md). O texto anterior permanece como afirmação histórica superada, não como contrato do artefato atual.

See:

- [GLYPHS.md](GLYPHS.md)
- [ACQUISITION.md](ACQUISITION.md)
- [RITUALS.md](RITUALS.md)
- [FAMILIARS.md](FAMILIARS.md)
- [PERKS.md](PERKS.md)
- [SYSTEMS.md](SYSTEMS.md)
- [MIXIN-BOUNDARIES.md](MIXIN-BOUNDARIES.md)
- [REGISTRIES.md](REGISTRIES.md)

## Contratos estáticos do artefato vigente — 13/48 fichas detectadas (recorte observado)

- **✅ 12/40 filtros de categoria:** [dossiê 0.7.11.3](EXACT-STATIC-CONTRACTS-0.7.11.3.md), fichas `glyphs/{aquatic,not-aquatic,fiery,not-fiery,aerial,not-aerial,insect,not-insect,undead,not-undead,summon,not-summon}.md`.
- **✅ 1 nova identidade:** [glyphs/carian-phalanx.md](glyphs/carian-phalanx.md), `ars_elemental:glyph_carian_phalanx`, registro incondicional em `0.7.11.3`; denominador do recorte de glifos 39 → 40.
- **⚠️ 35 fichas restantes:** 27 glifos não-filtro e 8 rituais mantêm evidência histórica de `0.7.10.1`; não são promovidas por equivalência presumida.
- **Índices canônicos:** [INDEX.md](INDEX.md) · [glyphs/INDEX.md](glyphs/INDEX.md).

## Checkpoint histórico de fichas do inventário — 47/47 (0.7.10.1, superado)

- **✅ 39/39 partes de spell:** [GLYPH-CARDS-0.7.10.1.md](GLYPH-CARDS-0.7.10.1.md), com fichas em `glyphs/`. Somente os 12 filtros têm IDs literais comprovados na matriz; não deduzir os 27 demais pelo nome.
- **✅ 8/8 rituais:** [RITUAL-CARDS-0.7.10.1.md](RITUAL-CARDS-0.7.10.1.md), fichas em `rituals/cards/`, com IDs source-pinned e semântica herdada.
- **+0 identidades novas:** todos os 47 já contados no ledger; `MethodCarianPhalanx` fica excluído (dev-only), e a receita de Nullify Defense é default-disabled. Config real/Survival, APIs e efeitos físicos continuam ⚠️ pendentes.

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

## Verified source divergences

### Familiar cost descriptions

The Flarecannon and Flashjack book descriptions say their relevant spell costs are reduced by 20%. Their source handlers instead subtract `spell.getCost() * 0.5` from `event.currentCost`. This remains `DESCRIPTION-PATH DIVERGENCE / RUNTIME QA REQUIRED`; the catalog does not choose one behavior by inference.

### Summoning Thread sickness description

The provider description says Summoning Sickness is reduced by 10% per tier. The exact event handler multiplies duration by `1 - countForPerk(...) / 10`. Ars 5.13.1 `countForPerk` returns the maximum worn slot value; for ordinary values 1–3, Java integer division makes the divisor term 0 and leaves the source-path multiplier at 1. This remains `DESCRIPTION-PATH DIVERGENCE / RUNTIME QA REQUIRED`.

### License metadata

The exact README and `neoforge.mods.toml` say LGPL v3, while the root `LICENSE` contains GPL v3 text. Phase 2U records the discrepancy and remains clean-room; it does not resolve the license by assumption.

## QA state

The source catalog is complete for the pinned surface and dependencies used by this phase. Still pending are comparison against the real installed/generated Ars Elemental config/datapack and runtime/client/dedicated/full-modpack interoperability checks. Those pending observations do not convert source defaults into installed-runtime claims.

This provider catalog does not promote any Black Arcana runtime Stage.

## Engenharia de perks — checkpoint de fichas individuais do PR #796

- ✅ 47/47 objetos de núcleo, sendo 23 Effects, 2 Cast Methods, 2 Propagators, 12 Filters e 8 Rituals receberam dossiê individual source-located no draft PR #796. Matriz: [PERK-ENGINEERING-MATRIX-0.7.10.1.md](PERK-ENGINEERING-MATRIX-0.7.10.1.md).
- ⚠️ Host/API, config instalada, equivalência da implementação Java com os bytes físicos do JAR e Survival/client/server QA condicionados. ⛔ Nenhuma perk/bridge do RPG Skill Tree implementada ou validada.
- Black Arcana não se apropria de mana, Source, casting, efeitos derivados, estado de entidade ou world settlement dos addons. +0 identidades semânticas, nenhum Stage promovido.
