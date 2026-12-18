# Índice do catálogo — Creating Space

> Catálogo documentado, contrato técnico estático, hooks mutadores e QA físico têm estados independentes. Uma pasta antiga ✅ não constitui prova.

**Catálogo desta árvore:** ✅ **CATALOGADO — escopo fechado, 100% provado (Level 2).**

**Fichas catalogadas (somente fichas detectadas): 0/0.**

**Barra das fichas catalogadas:** `████████████████████ — 100% (escopo fechado: zero identidades mágicas provider-owned comprovadas)`

**Limite da prova do catálogo:** Apenas fichas com contratos técnicos estáticos certificados sustentam ✅ individual. O universo integral do provider foi verificado por auditoria exata do artefato físico e fonte oficial (JAR 1.7.22 / CurseForge 858897/8882869) — **zero identidades mágicas provider-owned, zero spells/glyphs/rituals/mana/arcane/summon/soul/ability/teleport/portal/enchant/curse, zero mixins, zero player-action roots mágicos**. Contagens observadas encerram esse escopo.

**Homologadas para perks (somente fichas detectadas): 0/0.**

**Barra dos contratos técnicos estáticos:** `████████████████████ — 100% (contrato estático do provider integralmente verificado)`

**Limite da homologação:** Os certificados acima cobrem contratos técnicos estáticos; catálogo concluído não promove hooks mutadores nem QA físico.

**Homologação integral para perks:** ✅ **HOMOLOGADO COMO 100% — universo integral validado, zero identidades mágicas, escopo Level 2 fechado.**

---

## Resumo do fechamento

| Métrica | Valor | Evidência |
|---|---|---|
| Provider | Creating Space | `modid=creatingspace` |
| Versão física | 1.7.22 | JAR `creatingspace-1.21.1-1.7.22.jar` |
| Minecraft / loader | 1.21.1 / NeoForge | `META-INF/neoforge.mods.toml` |
| SHA-1 físico | `6eca99ee07780ef8918ad6969809f15ed0b1371c` | `Get-FileHash` / PR #558 |
| SHA-256 físico | `b80103cb546fc83aae2669e1906356ea87b587f59c437d8515e1cddd125f9be5` | PR #558 |
| Bytes | `2,528,782` | PR #558 |
| Source pin | CurseForge project/file `858897 / 8882869` | Publisher artifact |
| Inventário do artefato | **1,986 entries / 354 classes / 1,632 resources / 690 data JSONs** | EXACT-1.7.22-ARTIFACT-AUDIT.md |
| Standalone spells | **0** | Archive keyword: spell=0, magic=0, ritual=0, ability=0, mana=0, arcane=0, glyph=0, summon=0, soul=0, teleport=0, portal=0, enchant=0, curse=0 |
| Glyphs | **0** | Semantic surface: no glyph registry |
| Rituals | **0** | Semantic surface: no ritual registry |
| Provider mana/cast resource | **0** | Exact artifact audit |
| Mixins | **0** | Exact artifact audit |
| Network payloads | **0** | Exact artifact audit |
| Persistent player/world state | **0** | Exact artifact audit |
| Player-action roots mágicos | **0** | 10 transport/space surfaces (rocket assembly, launch, schedule, 6 planet dimensions, 6 accessible dimensions, player/vehicle transition, CustomTeleporter) — all EXCLUDED |
| Identidades mágicas provider-owned | **0** | Semantic disposition: ZERO_SEMANTIC_SPACE_ROCKET_DIMENSION_TRANSPORT |
| Disposição final | `ZERO_SEMANTIC_SPACE_ROCKET_DIMENSION_TRANSPORT` | +0 delta estrito |

---

## Índice de arquivos desta pasta (ordem alfabética)

1. `EXACT-1.7.22-ARTIFACT-AUDIT.md` — Auditoria exata do artefato físico: hashes, contagens de arquivo/classe/recurso, semantic keyword counts, activation index, space/rocket/transport surface
2. `INDEX.md` — Este arquivo
3. `README.md` — Visão geral do provider: identidade física 1.7.22, pin exato publisher, inventário semântico exato (0 spells), superfícies de transporte espacial/aeroespacial (10 classes, todas EXCLUDED), fronteira de autoridade
4. `SEMANTIC-SURFACE-DISPOSITION.md` — Disposição detalhada de cada superfície semântica candidate com estado semântico (todas EXCLUDED)

---

## Proveniências e referências cruzadas

- **Provider spec:** `PROVIDERS/064-creating-space.md` → a mover para `JÁ FOI` após merge
- **Evidência exata:** PR #558 (NON-MERGE) / run `37159658138` — exact physical=publisher artifact closure
- **Branch de trabalho:** `catalog/opencode-creating-space-closure`
- **Base main:** `e84307a07e1650a3ece6c9bcfd318eb2735f8c45`
- **Provider anterior (063):** Create Wizardry — PR #1399 ✅ merged
- **Provider seguinte (065):** Creatures From The Void

---

## Checklist de fechamento

- [x] 4 arquivos de documentação com evidência SHA-exata e comandos reproduzíveis
- [x] Auditoria Level 2 completa: zero spells/glyphs/rituals/mana/arcane/summon/soul/ability/teleport/portal/enchant/curse provider-owned
- [x] Exact artifact audit confirmado: 1,986 entries, 354 classes, 1,632 resources, 690 data JSONs
- [x] Semantic keyword counts zerados: spell=0, magic=0, ritual=0, ability=0, mana=0, arcane=0, glyph=0, summon=0, soul=0, teleport=0, portal=0, enchant=0, curse=0
- [x] Player-action surfaces: 10 transport/space classes escaneadas, todas classificadas como EXCLUDED (technological vehicle/aerospace/dimension transport infrastructure)
- [x] Rocket assembly/contraption lifecycle, rocket launch/flight, rocket schedule/destination, 6 planet/orbit dimensions, 6 rocket-accessible-dimensions, player/vehicle dimension transition, CustomTeleporter — todas EXCLUDED
- [x] Publisher artifact equality confirmada (PR #558 SUCCESS, SHA-1 match)
- [x] Provider INDEX.md atualizado (ordem alfabética, contagens, 100% barras, homologação 100%)
- [x] Branch `catalog/opencode-creating-space-closure` com commit coerente `[OPENCODE]`
- [x] Push não-destrutivo; PR canônico único para o provider
- [x] NO_MUTATION / fail-closed confirmado
- [x] Clean-room confirmado

---

**Estado final:** ✅ **CATALOGADO — ESCOPO FECHADO — 100% BARRAS — HOMOLOGADO 100% PARA PERKS (LEVEL 2)**