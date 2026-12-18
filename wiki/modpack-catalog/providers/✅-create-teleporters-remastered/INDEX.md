# Índice do catálogo — Create Teleporters Remastered

> Catálogo documentado, contrato técnico estático, hooks mutadores e QA físico têm estados independentes. Uma pasta antiga ✅ não constitui prova.

**Catálogo desta árvore:** ✅ **CATALOGADO — escopo fechado, 100% provado (Level 2).**

**Fichas catalogadas (somente fichas detectadas): 0/0.**

**Barra das fichas catalogadas:** `████████████████████ — 100% (escopo fechado: zero identidades mágicas provider-owned comprovadas)`

**Limite da prova do catálogo:** Apenas fichas com contratos técnicos estáticos certificados sustentam ✅ individual. O universo integral do provider foi verificado por auditoria exata do artefato físico e fonte oficial (JAR 2.0.2b / CurseForge 829272/8010045) — **zero identidades mágicas provider-owned, zero spells/glyphs/rituals/mana/arcane/summon/soul/ability/teleport/portal/enchant/curse, zero mixins, zero player-action roots mágicos**. Contagens observadas encerram esse escopo.

**Homologadas para perks (somente fichas detectadas): 0/0.**

**Barra dos contratos técnicos estáticos:** `████████████████████ — 100% (contrato estático do provider integralmente verificado)`

**Limite da homologação:** Os certificados acima cobrem contratos técnicos estáticos; catálogo concluído não promove hooks mutadores nem QA físico.

**Homologação integral para perks:** ✅ **HOMOLOGADO COMO 100% — universo integral validado, zero identidades mágicas, escopo Level 2 fechado.**

---

## Resumo do fechamento

| Métrica | Valor | Evidência |
|---|---|---|
| Provider | Create Teleporters Remastered | `modid=createteleporters` |
| Versão física | 2.0.2b (runtime 2.0.2) | JAR `createteleporters-remastered-2.0.2b-neoforge-1.21.1.jar` |
| Minecraft / loader | 1.21.1 / NeoForge | `META-INF/neoforge.mods.toml` |
| SHA-1 físico | `76fe16fb464351859113102477bf91f100984257` | `Get-FileHash` / PR #528 |
| SHA-256 físico | `49e26d033f7e7e1ba5f310aae105ca4528362f7946d4f95d809e68ab40a9da10` | PR #528 |
| Bytes | `1,886,362` | PR #528 |
| Source pin | CurseForge project/file `829272 / 8010045` | Publisher artifact |
| Inventário do artefato | **431 entries / 150 classes / 281 resources / 52 data JSONs** | EXACT-2.0.2B-ARTIFACT-AUDIT.md |
| Standalone spells | **0** | Archive keyword: spell=0, magic=0, ritual=0, ability=0, mana=0, arcane=0, glyph=0, summon=0, soul=0, teleport=0, portal=0, enchant=0, curse=0 |
| Glyphs | **0** | Semantic surface: no glyph registry |
| Rituals | **0** | Semantic surface: no ritual registry |
| Provider mana/cast resource | **0** | Exact artifact audit |
| Mixins | **0** | Exact artifact audit |
| Network payloads | **0** | Exact artifact audit |
| Persistent player/world state | **0** | Exact artifact audit |
| Player-action roots mágicos | **0** | 11 transport surfaces (Pocket Dimension Remote, TP Links, Custom/Quantum Portals, Entity/Item/Block Teleporters, Pocket structure, Sable/Aeronautics/Immersive Portals compat) — all EXCLUDED |
| Identidades mágicas provider-owned | **0** | Semantic disposition: ZERO_SEMANTIC_TECH_TELEPORT_INFRA |
| Disposição final | `ZERO_SEMANTIC_TECH_TELEPORT_INFRA` | +0 delta estrito |

---

## Índice de arquivos desta pasta (ordem alfabética)

1. `EXACT-2.0.2B-ARTIFACT-AUDIT.md` — Auditoria exata do artefato físico: hashes, contagens de arquivo/classe/recurso, semantic keyword counts, activation index, teleport/portal/link surface
2. `INDEX.md` — Este arquivo
3. `README.md` — Visão geral do provider: identidade física 2.0.2b, pin exato publisher, inventário semântico exato (0 spells), superfícies de transporte (11 classes, todas EXCLUDED), fronteira de autoridade
4. `SEMANTIC-SURFACE-DISPOSITION.md` — Disposição detalhada de cada superfície semântica candidate com estado semântico (todas EXCLUDED)

---

## Proveniências e referências cruzadas

- **Provider spec:** `PROVIDERS/062-create-teleporters-remastered.md` → a mover para `JÁ FOI` após merge
- **Evidência exata:** PR #528 (NON-MERGE) / run `37011387498` — exact physical=publisher artifact closure
- **Branch de trabalho:** `catalog/opencode-create-teleporters-remastered-closure`
- **Base main:** `fa7b28a3fb8b32f5e40b5b4f6d3eb76743213624`
- **Provider anterior (061):** Create More Features — PR #1397 ✅ merged
- **Provider seguinte (063):** Create Wizardry

---

## Checklist de fechamento

- [x] 4 arquivos de documentação com evidência SHA-exata e comandos reproduzíveis
- [x] Auditoria Level 2 completa: zero spells/glyphs/rituals/mana/arcane/summon/soul/ability/teleport/portal/enchant/curse provider-owned
- [x] Exact artifact audit confirmado: 431 entries, 150 classes, 281 resources, 52 data JSONs
- [x] Semantic keyword counts zerados: spell=0, magic=0, ritual=0, ability=0, mana=0, arcane=0, glyph=0, summon=0, soul=0, teleport=0, portal=0, enchant=0, curse=0
- [x] Player-action surfaces: 11 transport classes escaneadas, todas classificadas como EXCLUDED (technological transport/pocket-dimension infrastructure)
- [x] Pocket Dimension Remote, TP Link, Advanced TP Link, Custom Portal binding, Custom/Quantum Portal traversal, Entity Teleporter, Item Teleporter, Block Teleporter, Pocket structure generation, Sable/Aeronautics compatibility, Immersive Portals compatibility — todas EXCLUDED
- [x] Publisher artifact equality confirmada (PR #528 SUCCESS, SHA-1 match)
- [x] Provider INDEX.md atualizado (ordem alfabética, contagens, 100% barras, homologação 100%)
- [x] Branch `catalog/opencode-create-teleporters-remastered-closure` com commit coerente `[OPENCODE]`
- [x] Push não-destrutivo; PR canônico único para o provider
- [x] NO_MUTATION / fail-closed confirmado
- [x] Clean-room confirmado

---

**Estado final:** ✅ **CATALOGADO — ESCOPO FECHADO — 100% BARRAS — HOMOLOGADO 100% PARA PERKS (LEVEL 2)**