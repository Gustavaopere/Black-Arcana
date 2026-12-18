# Índice do catálogo — Create Mechanical Companion

> Catálogo documentado, contrato técnico estático, hooks mutadores e QA físico têm estados independentes. Uma pasta antiga ✅ não constitui prova.

**Catálogo desta árvore:** ✅ **CATALOGADO — escopo fechado, 100% provado (Level 2).**

**Fichas catalogadas (somente fichas detectadas): 0/0.**

**Barra das fichas catalogadas:** `████████████████████ — 100% (escopo fechado: zero identidades mágicas provider-owned comprovadas)`

**Limite da prova do catálogo:** Apenas fichas com contratos técnicos estáticos certificados sustentam ✅ individual. O universo integral do provider foi verificado por auditoria exata do artefato físico e fonte oficial (JAR 1.9 / Modrinth 6ZRWru4y) — **zero identidades mágicas provider-owned, zero spells/glyphs/rituals/mana/arcane/summon/soul/teleport/portal/enchant/curse, zero player-action roots mágicos**. Contagens observadas encerram esse escopo.

**Homologadas para perks (somente fichas detectadas): 0/0.**

**Barra dos contratos técnicos estáticos:** `████████████████████ — 100% (contrato estático do provider integralmente verificado)`

**Limite da homologação:** Os certificados acima cobrem contratos técnicos estáticos; catálogo concluído não promove hooks mutadores nem QA físico.

**Homologação integral para perks:** ✅ **HOMOLOGADO COMO 100% — universo integral validado, zero identidades mágicas, escopo Level 2 fechado.**

---

## Resumo do fechamento

| Métrica | Valor | Evidência |
|---|---|---|
| Provider | Create Mechanical Companion | `modid=createmechanicalcompanion` |
| Versão física | 1.9 | JAR `createmechanicalcompanion-1.9-neoforge-1.21.1.jar` |
| Minecraft / loader | 1.21.1 / NeoForge | `META-INF/neoforge.mods.toml` |
| SHA-1 físico | `480d35a7f926c1a2b86521be1feb75710b1c838e` | `Get-FileHash` / PR #554 |
| SHA-256 físico | `06b216b06ef400fe573303a6acbfb5e599474a61c8fd329356397c69b6f4a2ef` | PR #554 |
| Bytes | `357,511` | PR #554 |
| Source pin | Modrinth version `6ZRWru4y` | Publisher artifact |
| Inventário do artefato | **198 entries / 54 classes / 144 resources / 41 data paths / 26 JSONs** | EXACT-1.9-ARTIFACT-AUDIT.md |
| Standalone spells | **0** | Archive keyword: spell=0, magic=0, ritual=0, ability=0, mana=0, arcane=0, glyph=0, summon=0, soul=0, teleport=0, portal=0, enchant=0, curse=0 |
| Glyphs | **0** | Semantic surface: no glyph registry |
| Rituals | **0** | Semantic surface: no ritual registry |
| Provider mana/cast resource | **0** | Exact artifact audit |
| Mixins | **0** | Exact artifact audit |
| Network payloads | **0** | Exact artifact audit |
| Persistent player/world state | **0** | Exact artifact audit |
| Player-action roots mágicos | **0** | Only 2 provider item classes: BlueprintPaintingItem, MechanicalWolfLink — all EXCLUDED |
| Identidades mágicas provider-owned | **0** | Semantic disposition: ZERO_SEMANTIC_MECHANICAL_COMPANION_INFRA |
| Disposição final | `ZERO_SEMANTIC_MECHANICAL_COMPANION_INFRA` | +0 delta estrito |

---

## Índice de arquivos desta pasta (ordem alfabética)

1. `EXACT-1.9-ARTIFACT-AUDIT.md` — Auditoria exata do artefato físico: hashes, contagens de arquivo/classe/recurso, semantic keyword counts, activation index, module surface, provider data
2. `INDEX.md` — Este arquivo
3. `README.md` — Visão geral do provider: identidade física 1.9, pin exato publisher, inventário semântico exato (0 spells), superfícies de ação do jogador (2 item classes, todas EXCLUDED), módulos do companion, fronteira de autoridade
4. `SEMANTIC-SURFACE-DISPOSITION.md` — Disposição detalhada de cada superfície semântica candidate com estado semântico (EXCLUDED_* / ZERO_MAGIC_ROSTER)

---

## Proveniências e referências cruzadas

- **Provider spec:** `PROVIDERS/057-create-mechanical-companion.md` → a mover para `JÁ FOI` após merge
- **Evidência exata:** PR #554 (NON-MERGE) / run `37145583077` — exact physical=publisher artifact closure
- **Branch de trabalho:** `catalog/opencode-create-mechanical-companion-closure`
- **Base main:** `fe515df57dbe6a290accc87e3f5115e95fcdcc24`
- **Provider anterior (056):** Create Fantasizing Again — PR #1392 ✅ merged
- **Provider seguinte (058):** Create Mechanical Spawner

---

## Checklist de fechamento

- [x] 4 arquivos de documentação com evidência SHA-exata e comandos reproduzíveis
- [x] Auditoria exata de identidades mágicas (Level 2): zero spells/glyphs/rituals/mana/arcane/summon/soul/teleport/portal/enchant/curse provider-owned
- [x] Exact artifact audit confirmado: 198 entries, 54 classes, 144 resources, 41 data paths, 26 JSONs
- [x] Semantic keyword counts zerados: spell=0, magic=0, ritual=0, ability=0, mana=0, arcane=0, glyph=0, summon=0, soul=0, teleport=0, portal=0, enchant=0, curse=0
- [x] Player-action surfaces identificadas (2 classes) e todas classificadas como EXCLUDED (companion lifecycle, decoration)
- [x] Mechanical Wolf Link (Curios lifecycle), Blueprint Painting (decoration), Quantum Drive (tech companion movement), Tesla Tail/Mounted Crossbow (tech combat), Booster Rocket/Mob Radar/Mounted Light/Regenerative Casing/Plates/Fangs (tech utility/gear) — todos EXCLUDED
- [x] Recipes / Illager Workshop loot / worldgen — EXCLUDED_CRAFTING_WORLDGEN
- [x] Publisher artifact equality confirmada (PR #554 SUCCESS, SHA-1 match)
- [x] Provider INDEX.md atualizado (ordem alfabética, contagens, 100% barras, homologação 100%)
- [x] Branch `catalog/opencode-create-mechanical-companion-closure` com commit coerente `[OPENCODE]`
- [x] Push não-destrutivo; PR canônico único para o provider
- [x] NO_MUTATION / fail-closed confirmado
- [x] Clean-room confirmado

---

**Estado final:** ✅ **CATALOGADO — ESCOPO FECHADO — 100% BARRAS — HOMOLOGADO 100% PARA PERKS (LEVEL 2)**