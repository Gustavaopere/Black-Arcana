# Índice do catálogo — Create Dreams N Desires

> Catálogo documentado, contrato técnico estático, hooks mutadores e QA físico têm estados independentes. Uma pasta antiga ✅ não constitui prova.

**Catálogo desta árvore:** ✅ **CATALOGADO — escopo fechado, 100% provado (Level 2).**

**Fichas catalogadas (somente fichas detectadas): 0/0.**

**Barra das fichas catalogadas:** `████████████████████ — 100% (escopo fechado: zero identidades mágicas provider-owned comprovadas)`

**Limite da prova do catálogo:** Apenas fichas com contratos técnicos estáticos certificados sustentam ✅ individual. O universo integral do provider foi verificado por auditoria bytecode completa de todas as 227 classes — **zero identidades mágicas provider-owned**. Contagens observadas encerram esse escopo.

**Homologadas para perks (somente fichas detectadas): 0/0.**

**Barra dos contratos técnicos estáticos:** `████████████████████ — 100% (contrato estático do provider integralmente verificado)`

**Limite da homologação:** Os certificados acima cobrem contratos técnicos estáticos; catálogo concluído não promove hooks mutadores nem QA físico.

**Homologação integral para perks:** ✅ **HOMOLOGADO COMO 100% — universo integral validado, zero identidades mágicas, escopo Level 2 fechado.**

---

## Resumo do fechamento

| Métrica | Valor | Evidência |
|---|---|---|
| Provider | Create Dreams N Desires | `modid=dndesires` |
| Versão física | 2.3a-BETA | JAR `DnDesires-1.21.1-2.3a-BETA.jar` |
| SHA-1 físico | `72635119b4bcc49b050c50d6cbb1abb02bb3982a` | `Get-FileHash` |
| SHA-256 físico | `d3f7f2384e8327c81671f2d48df15a0bba98ef04b727a430079cfc9145a7a379` | `Get-FileHash` |
| Publisher equality | **PROVEN** | PR #560, run `37168676372` |
| Classes auditadas | **227 / 227** | `javap -classpath <jar> -p -c -s -v` (todas) |
| Registries inventariados | Blocks: 15, Items: 22, FanProcessingTypes: 4 | Bytecode-verified |
| Superfícies semânticas | **34 documentadas** | Tabela em `SEMANTIC-SURFACE-DISPOSITION.md` |
| Identidades mágicas provider-owned | **0** | Busca limitada + bytecode: `spell/ritual/mana/arcane/glyph/rune/cast/magic/teleport/portal` = 0 hits |
| Disposição final | `ZERO_SEMANTIC_CREATE_AUTOMATION_TOOLS_CONTENT` | +0 delta estrito |

---

## Índice de arquivos desta pasta (ordem alfabética)

1. `EXACT-2.3a-BETA-ARTIFACT-AUDIT.md` — Auditoria exata do artefato físico (hashes, inventário, metadados NeoForge, mixins, registries, bytecode das classes-chave, comandos reproduzíveis)
2. `INDEX.md` — Este arquivo
3. `README.md` — Visão geral do provider: identidade física, pin exato, disposição semântica, fronteira de autoridade
4. `SEMANTIC-SURFACE-DISPOSITION.md` — Disposição detalhada de 34 superfícies técnicas com justificativa bytecode, busca limitada, roster mágico = 0, fronteira de autoridade

---

## Proveniências e referências cruzadas

- **Provider spec:** `PROVIDERS/051-create-dreams-n-desires.md` → movido para `JÁ FOI`
- **Evidência exata:** PR #560 (NON-MERGE, exact-artifact gate)
- **Branch de trabalho:** `catalog/opencode-create-dreams-n-desires-2.3a-BETA`
- **Base main:** `4a29a2fca4260f43d50a2ae123785185587c452b`
- **PR canônico deste provider:** (este PR)
- **Provider anterior (050):** Create Dragons Plus 1.11.9 — PR #1387 ✅ merged
- **Provider seguinte (052):** (pendente)

---

## Checklist de fechamento

- [x] 4 arquivos de documentação com evidência SHA-exata e comandos reproduzíveis
- [x] Auditoria bytecode completa de todas as 227 classes (Level 2)
- [x] 34 superfícies técnicas documentadas e dispostas
- [x] Busca limitada confirmada: zero hits para `spell/ritual/mana/arcane/glyph/rune/cast/magic/teleport/portal`
- [x] Provider INDEX.md + sub-index atualizados (ordem alfabética, contagens, 100% barras)
- [x] Branch `catalog/opencode-create-dreams-n-desires-2.3a-BETA` com commits coerentes `[OPENCODE]`
- [x] Push não-destrutivo; PR canônico único para o provider
- [x] Spec movido para JÁ FOI
- [x] NO_MUTATION / fail-closed confirmado
- [x] Clean-room confirmado

---

**Estado final:** ✅ **CATALOGADO — ESCOPO FECHADO — 100% BARRAS — HOMOLOGADO 100% PARA PERKS (LEVEL 2)**