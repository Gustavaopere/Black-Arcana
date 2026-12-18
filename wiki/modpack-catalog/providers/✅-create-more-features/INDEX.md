# Índice do catálogo — Create More Features

> Catálogo documentado, contrato técnico estático, hooks mutadores e QA físico têm estados independentes. Uma pasta antiga ✅ não constitui prova.

**Catálogo desta árvore:** ✅ **CATALOGADO — escopo fechado, 100% provado (Level 2).**

**Fichas catalogadas (somente fichas detectadas): 0/0.**

**Barra das fichas catalogadas:** `████████████████████ — 100% (escopo fechado: zero identidades mágicas provider-owned comprovadas)`

**Limite da prova do catálogo:** Apenas fichas com contratos técnicos estáticos certificados sustentam ✅ individual. O universo integral do provider foi verificado por auditoria exata do artefato físico e fonte oficial (JAR 0.1.3 / CurseForge 1091960/8325313) — **zero identidades mágicas provider-owned, zero spells/glyphs/rituals/mana/arcane/summon/soul/ability/teleport/portal/enchant/potion/curse, zero mixins, zero player-action roots mágicos**. Contagens observadas encerram esse escopo.

**Homologadas para perks (somente fichas detectadas): 0/0.**

**Barra dos contratos técnicos estáticos:** `████████████████████ — 100% (contrato estático do provider integralmente verificado)`

**Limite da homologação:** Os certificados acima cobrem contratos técnicos estáticos; catálogo concluído não promove hooks mutadores nem QA físico.

**Homologação integral para perks:** ✅ **HOMOLOGADO COMO 100% — universo integral validado, zero identidades mágicas, escopo Level 2 fechado.**

---

## Resumo do fechamento

| Métrica | Valor | Evidência |
|---|---|---|
| Provider | Create More Features | `modid=create_mf` |
| Versão física | 0.1.3 | JAR `create_mf-0.1.3-neoforge-1.21.1.jar` |
| Minecraft / loader | 1.21.1 / NeoForge | `META-INF/neoforge.mods.toml` |
| SHA-1 físico | `09c4b6ab3ca3c372e2a0b405e75ae19876aebdc4` | `Get-FileHash` / PR #538 |
| SHA-256 físico | `32196d6cc8ba1ad5cac8d4e8828347ac4453c59d8be502c52a77c7799b261f54` | PR #538 |
| Bytes | `10,567,277` | PR #538 |
| Source pin | CurseForge project/file `1091960 / 8325313` | Publisher artifact |
| Inventário do artefato | **615 entries / 145 classes / 470 resources / 108 data paths** | EXACT-0.1.3-ARTIFACT-AUDIT.md |
| Standalone spells | **0** | Archive keyword: spell=0, magic=0, ritual=0, ability=0, mana=0, arcane=0, glyph=0, summon=0, soul=0, teleport=0, portal=0, enchant=0, potion=0, curse=0 |
| Glyphs | **0** | Semantic surface: no glyph registry |
| Rituals | **0** | Semantic surface: no ritual registry |
| Provider mana/cast resource | **0** | Exact artifact audit |
| Mixins | **0** | Exact artifact audit |
| Network payloads | **0** | Exact artifact audit |
| Persistent player/world state | **0** | Exact artifact audit |
| Player-action roots mágicos | **0** | 5 interaction classes (Andesite Box, Brass Box, CKB Vibration Blocker, Refined Radiance Box, Shadow Steel Box) — all EXCLUDED |
| Identidades mágicas provider-owned | **0** | Semantic disposition: ZERO_SEMANTIC_CREATE_AUTOMATION_VILLAGER_INFRA |
| Disposição final | `ZERO_SEMANTIC_CREATE_AUTOMATION_VILLAGER_INFRA` | +0 delta estrito |

---

## Índice de arquivos desta pasta (ordem alfabética)

1. `EXACT-0.1.3-ARTIFACT-AUDIT.md` — Auditoria exata do artefato físico: hashes, contagens de arquivo/classe/recurso, semantic keyword counts, activation index, data surface
2. `INDEX.md` — Este arquivo
3. `README.md` — Visão geral do provider: identidade física 0.1.3, pin exato publisher, inventário semântico exato (0 spells), superfícies de interação (5 classes, todas EXCLUDED), fronteira de autoridade
4. `SEMANTIC-SURFACE-DISPOSITION.md` — Disposição detalhada de cada superfície semântica candidate com estado semântico (todas EXCLUDED)

---

## Proveniências e referências cruzadas

- **Provider spec:** `PROVIDERS/061-create-more-features.md` → a mover para `JÁ FOI` após merge
- **Evidência exata:** PR #538 (NON-MERGE) / run `37020906917` — exact physical=publisher artifact closure
- **Branch de trabalho:** `catalog/opencode-create-more-features-closure`
- **Base main:** `a5c3a7150545347fddc7046dc55c511befb5f0d0`
- **Provider anterior (060):** Create More Automation — PR #1396 ✅ merged
- **Provider seguinte (062):** Create Ore Excavation

---

## Checklist de fechamento

- [x] 4 arquivos de documentação com evidência SHA-exata e comandos reproduzíveis
- [x] Auditoria Level 2 completa: zero spells/glyphs/rituals/mana/arcane/summon/soul/ability/teleport/portal/enchant/potion/curse provider-owned
- [x] Exact artifact audit confirmado: 615 entries, 145 classes, 470 resources, 108 data paths
- [x] Semantic keyword counts zerados: spell=0, magic=0, ritual=0, ability=0, mana=0, arcane=0, glyph=0, summon=0, soul=0, teleport=0, portal=0, enchant=0, potion=0, curse=0
- [x] Player-action surfaces: 5 interaction classes escaneadas (useWithoutItem), todas classificadas como EXCLUDED (container/menu/configuration)
- [x] Andesite Box, Brass Box, CKB Vibration Blocker, Refined Radiance Box, Shadow Steel Box — todas EXCLUDED
- [x] Villager professions/workstations, mechanisms/auto farms, storage/boxes/devices, reintroduced Create items, provider recipes — todas EXCLUDED
- [x] Publisher artifact equality confirmada (PR #538 SUCCESS, SHA-1 match)
- [x] Provider INDEX.md atualizado (ordem alfabética, contagens, 100% barras, homologação 100%)
- [x] Branch `catalog/opencode-create-more-features-closure` com commit coerente `[OPENCODE]`
- [x] Push não-destrutivo; PR canônico único para o provider
- [x] NO_MUTATION / fail-closed confirmado
- [x] Clean-room confirmado

---

**Estado final:** ✅ **CATALOGADO — ESCOPO FECHADO — 100% BARRAS — HOMOLOGADO 100% PARA PERKS (LEVEL 2)**