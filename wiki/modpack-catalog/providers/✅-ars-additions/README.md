# Ars Additions — Ars Nouveau Extension Provider

Status: `COUNTED_EXACT MAGIC ROOTS 5/5 (JAR 21.3.0 + HOST ARS 5.13.1 MATCHED) / OTHER REGISTRIES SOURCE-PINNED / RUNTIME+PACK QA PENDING`

## Exact installed identity

- JAR: `ars_additions-1.21.1-21.3.0.jar`
- Mod id: `ars_additions`
- Runtime/version metadata: `1.21.1-21.3.0`
- Physical SHA-1: `ce2440b606acb20b79a42bf7c6c24d163c93241f`
- CurseForge project/file: `974408` / `7646325`
- Loader/game: NeoForge 1.21.1

A autoridade física corrente permanece o snapshot certificado de 587 posições, com Ars Additions na posição #040; a referência antiga a 612 entradas não substitui esse snapshot. The publisher release is the 1.21.1 NeoForge `21.3.0` file published on 2026-02-18.

## Exact source checkpoint used by Phase 2Q

Read-only factual cataloging is pinned to `Jarva/Ars-Additions@91f102a90dc058cf40e4eac5a67a881e48b856b4`.

At that commit:

- the repository `version` file is exactly `21.3.0`;
- the commit is the publisher's `ci: bump version` revision dated 2026-02-18;
- root `LICENSE` is GNU LGPL v3;
- `gradle.properties` targets Minecraft 1.21.1 / NeoForge 21.1.x and declares `mod_license=LGPLv3`;
- the source build baseline references Ars Nouveau `5.11.2.1298`, while the physical pack currently runs Ars Nouveau `5.13.1`; source semantics may be cataloged, but runtime compatibility with the newer installed Ars base remains a separate QA gate.

The matching version label/date is strong release-line evidence but is not treated as a cryptographic proof that the physical CurseForge JAR was built from this exact commit.

## Provider relationship and authority

Ars Additions extends Ars Nouveau rather than replacing it.

Ars Nouveau remains authority for:

- player mana and spell cost settlement;
- Source as the canonical Ars world/automation resource;
- spell grammar, `SpellContext`, resolver execution and glyph learning;
- Ritual framework and base Ars infrastructure such as Storage Lecterns, Wixie, Imbuement Chamber and Enchanting Apparatus.

Ars Additions owns its added glyphs, rituals, items, charms, blocks, persisted reference/warp state and addon-specific recipes. Black Arcana must not create parallel Source/mana/inventory/reference stores, replay provider effects or convert provider child execution into independent Black Arcana casts.

## Closed source-catalog surface

- Glyphs: **3/3** — Retaliate, Mark, Recall.
- Rituals: **2/2** — Arcane Permanence and Locate Structure.
- Perks: **1/1** — Reach.
- Mob effects: **1/1** — Marked.
- Charms: **12/12** with executable event semantics, charges, crafting and recharge behavior.
- Direct item registry: **26 direct items**, including **14 non-charm direct items + 12 charms**.
- Blocks/block items: **35 blocks + 35 block items**; total registered item count remains **61**.
- Block entities: **5**; custom EntityTypes: **0**.
- Data components: **11**; attachments: **4**.
- Recipe serializers/types: **5/5**.
- Stateful/provider systems source-audited: Warp Index/Stabilized Warp Index, Warp Nexus, Ender Source Jar, Source Spawner, Handy Haversack, Memory Crystal, Advanced Dominion Wand, XP Jar, Spellweave, Enchanting Wixie, Bulk Scribing and Locate Structure recipes.
- Worldgen/config source-audited: Arcane Library, Nexus Tower and Ruined Warp Portal families.
- Dormant local-weather plumbing is recorded as registered infrastructure but is not promoted as active magic without an executable production path.

Certificação estática adicional (2026-11-29): oito objetos não sistêmicos — Marked, Reach, três Codex Entries, Exploration Warp Scroll, Imbued Spell Parchment, Unstable Reliquary, Wayfinder e Nexus Warp Scroll — receberam contrato técnico estático SHA-exato sobre o JAR físico `21.3.0`; dossiê comum em [EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md](EXACT-21.3.0-CORE8-BYTECODE-CONTRACTS.md). O ✅ cobre apenas contrato estático: nenhum hook mutador, QA físico, config efetiva, runtime ou universo integral do provider foi verificado.

Certificação estática adicional (2026-11-29): três objetos `systems/` — Ender Source, Handy Haversack e XP Jar — receberam contrato técnico estático SHA-exato sobre o mesmo JAR físico `21.3.0`; dossiê comum em [EXACT-21.3.0-SYSTEMS-PERSISTENCE-BYTECODE-CONTRACTS.md](EXACT-21.3.0-SYSTEMS-PERSISTENCE-BYTECODE-CONTRACTS.md). Os oito objetos `systems/` restantes — Advanced Dominion Wand, Bulk Scribing, Enchanting Wixie, Local Weather Infrastructure, Memory Crystal, Spellweave, Structure Locator e Warp Index/Stabilized/Nexus — foram elevados na mesma data com dossiê em [EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md](EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md), fechando o recorte observado de **11/11 fichas `systems/`**. O ✅ cobre somente contrato estático; nenhum hook mutador, QA físico, config efetiva, runtime ou universo integral do provider foi verificado.

Memory Crystal runtime/state semantics are confirmed, but a normal default acquisition path was not proven in the audited generated recipes/loot setup. That gap remains explicit rather than being guessed.

## High-value overlap findings

- Mark + Recall already occupy persistent stored-target / remote-resolution territory. A Black Arcana mark/remote-cast mechanic must prove a materially distinct contract.
- Retaliate occupies event-context reactive targeting, but its executable 21.3.0 class does not itself enforce the five-second window stated in its description; this remains a runtime QA divergence.
- Arcane Permanence is an actual provider force-loading ritual. Its existence does not weaken Black Arcana's no-force-load safety policy.
- Ender Source Jar uses one provider-owned Source economy keyed by owner identity; it must not become a Black Arcana resource mirror.
- Spellweave extends Ars Thread slots onto eligible non-Ars armor; RPG Skill Tree/Black Arcana must not add a second perk-slot interpretation for the same item state.
- Explorer/Nexus warp mechanics, Advanced Dominion linking, Memory Crystal state transfer and Haversack remote inventory all have provider-owned validation/persistence contracts and must not be reproduced by heuristic NBT or client-side inference.

## Prova binária dos cinco IDs com host exato — 2026-10-12

[HOST-GLYPH-IDS-EXACT-5.13.1.md](HOST-GLYPH-IDS-EXACT-5.13.1.md) + [run #38266741543](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38266741543) fecharam o `GlyphLib.prependGlyph` no JAR físico do Ars Nouveau **5.13.1** (SHA-1 `02782d071ee5fab3b5c4b8ced67b7e1748277dfd`), junto ao Ars Additions **21.3.0** (SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f`). Resultado: **3 glifos** `ars_additions:glyph_retaliate`, `ars_additions:glyph_mark`, `ars_additions:glyph_recall` e **2 rituais** `ars_additions:ritual_chunk_loading`, `ars_additions:ritual_locate_structure` resolvidos e deduplicados. **1/39 providers promovido integralmente para `COUNTED_EXACT` no registro mágico; 38/39 ainda pendentes; +0 identidades novas**.

⚠️ Outros registries do addon, config/Source/mana, compatibilidade runtime, aquisição e Survival seguem como evidência **source-pinned / não testada**. O resultado de `GlyphLib.prependGlyph` foi **comprovado por método binário** e não por partida de Minecraft; esta prova é de **ID de registro**, não de gameplay.

## Auditoria binária de registro — 2026-10-12

**✅ 1/39 providers com evidência estrutural binária exata**, no [audit SHA-matched](BINARY-REGISTRATION-21.3.0.md): **3 classes de glyph + 2 classes de ritual**, com 1 perk excluído da contagem. [Run #38261401056](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38261401056) confirma bootstrap e contagens; [run #38261976223](https://github.com/Gustavaopere/Black-Arcana/actions/runs/38261976223) confirma expressões de identificação no JAR físico. O método `GlyphLib.prependGlyph` pertence ao host e não foi resolvido/rodado: **0/39 promoções completas**; este provider permanece `COUNTED_SOURCE_PINNED` até fechamento dos gates.

## Validation boundary

Phase 2Q is documentation/provenance/deduplication work. `CATALOG COMPLETE` means the material source surface for this provider has been cataloged at the pinned revision; it does **not** mean the installed 21.3.0 JAR has passed runtime/config/client/full-modpack acceptance against Ars Nouveau 5.13.1.

No Ars Additions adapter is implemented by this phase and no Black Arcana runtime Stage is promoted.

## Engenharia de perks — checkpoint de fichas individuais do PR #796

- ✅ 5/5 raízes mágicas, sendo 3 Glyphs e 2 Rituals receberam dossiê individual source-located no draft PR #796. Matriz: [PERK-ENGINEERING-MATRIX-21.3.0.md](PERK-ENGINEERING-MATRIX-21.3.0.md).
- ⚠️ Host/API, config instalada, equivalência da implementação Java com os bytes físicos do JAR e Survival/client/server QA condicionados. ⛔ Nenhuma perk/bridge do RPG Skill Tree implementada ou validada.
- Black Arcana não se apropria de mana, Source, casting, efeitos derivados, estado de entidade ou world settlement dos addons. +0 identidades semânticas, nenhum Stage promovido.

## Reconciliação de universo — 2026-12-13

Na base `72ddfd6dccc153cb1d27ab8c483ad6639a2625b2`, as 36 fichas certificadas permanecem válidas, mas o inventário de 35 blocos/5 tiles revela duas raízes funcionais não contabilizadas no índice (Magelight Lantern não tinha ficha; Source Spawner já tinha ficha source-pinned omitida por filtro genérico source-*): [Magelight Lantern](systems/magelight-lantern.md) (seis variantes, um contrato de luz) e [Source Spawner](systems/source-spawner.md) (um contrato de spawning/Source, codecs auxiliares descritos na ficha). Ambas foram investigadas no pin 21.3.0 e registradas como parciais, sem promoção no ledger. A ficha existente Source Spawner foi aprofundada no caminho original, com exceção estritamente localizada no auditor e teste de regressão para não incluir evidências source-*. Denominador observado passa de 36 para 38; universo integral ainda aberto. A documentação [WORLDGEN.md](WORLDGEN.md) permanece inventário agregado: verificar se suas três famílias de exploração e seus processadores exigem fichas independentes e confirmar mixins/loot/config relevantes antes de fechar. Não confundir 38 fichas observadas com o universo integral. NO_MUTATION, QA NOT_TESTED.

### Segundo lote de reconciliação — 2026-12-13

[Tag/release e triagem de universo](RELEASE-PROVENANCE-21.3.0.md) confirmam pin oficial 21.3.0 e SHA-256 publicado pelo GitHub. Quatro raízes adicionais: Arcane Library, Nexus Tower, Ruined Warp Portals e Experience Gem Dispenser, separadas por comportamento causal; o denominador observado passa de 38 a 42. O universo permanece aberto e os 36 certificados anteriores intactos. Não afirmar bytecode ou QA de objetos novos. As três famílias de worldgen têm loot/estado relevantes, não somente decoração. CI de índices do HEAD anterior #49164204276 aprovou a exceção Source Spawner; novo HEAD exige nova CI.

### Terceiro lote — validação causal de recursos

25/25 templates oficiais NBT decodificados com CRC e tamanho validados, [WORLDGEN](WORLDGEN.md). Três modificadores globais de loot e consumidor host 5.13.1 conferidos. Complemento de aquisição Magelight e consumidores Source Spawner/Experience Gem. Nenhum novo objeto independente encontrado neste lote; 36/42 no ledger canônico da branch, seis propostas source-bounded a aplicar. [Candidatos](N2-LEDGER-CANDIDATES-21.3.0.json) não são certificados integrados. NO_MUTATION.
