# Índice do catálogo — Create Enchantable Machinery

> Catálogo documentado, contrato técnico estático, hooks mutadores e QA físico têm estados independentes. Uma pasta antiga ✅ não constitui prova.

**Catálogo desta árvore:** ✅ **CATALOGADO — escopo fechado, 100% provado (Level 2).**

**Fichas catalogadas (somente fichas detectadas): 0/0.**

**Barra das fichas catalogadas:** `████████████████████ — 100% (escopo fechado: zero identidades mágicas provider-owned comprovadas)`

**Limite da prova do catálogo:** Apenas fichas com contratos técnicos estáticos certificados sustentam ✅ individual. O universo integral do provider foi verificado por auditoria exata do artefato físico (282 entradas / 142 classes) — **zero identidades mágicas provider-owned e zero roster de encantamentos provider-owned**. Contagens observadas encerram esse escopo.

**Homologadas para perks (somente fichas detectadas): 0/0.**

**Barra dos contratos técnicos estáticos:** `████████████████████ — 100% (contrato estático do provider integralmente verificado)`

**Limite da homologação:** Os certificados acima cobrem contratos técnicos estáticos; catálogo concluído não promove hooks mutadores nem QA físico.

**Homologação integral para perks:** ✅ **HOMOLOGADO COMO 100% — universo integral validado, zero identidades mágicas, escopo Level 2 fechado.**

---

## Resumo do fechamento

| Métrica | Valor | Evidência |
|---|---|---|
| Provider | Create Enchantable Machinery | `modid=createenchantablemachinery` |
| Versão física | 3.6.0 | JAR `createenchantablemachinery-3.6.0+mc1.21.1-neoforge.jar` |
| Minecraft / loader | 1.21.1 / NeoForge | `META-INF/neoforge.mods.toml` |
| SHA-1 físico | `ed9a5cf654235f54a3c5aced27ac654d5258e393` | `Get-FileHash` |
| SHA-256 físico | `933ad37b064d8c6005f1f6eb09b3274fe9f5961a6841fb9e7bb65a7bff66f653` | `Get-FileHash` |
| Bytes | `575,739` | `Get-Item` |
| Publisher equality | **PROVEN** | PR #556, run `37159216158` SUCCESS |
| Artefato / digest | `11286842169` / `sha256:fc321c53…55d0` | PR #556 |
| Inventário do artefato | **282 entradas / 142 classes / 140 recursos** | `jar tf` |
| Enchantable machine denominator | **11 blocos** | Tag `createenchantablemachinery:enchantable_blocks` |
| Superfícies semânticas | **9 documentadas** | Tabela em `SEMANTIC-SURFACE-DISPOSITION.md` |
| Identidades mágicas provider-owned | **0** | Busca limitada + bytecode: `spell/ritual/mana/arcane/glyph/rune/cast/magic/teleport/portal` = 0 hits |
| Identidades de encantamento provider-owned | **0** | `ZERO_ENCHANTMENT_ROSTER` (nenhum registro de encantamento próprio) |
| Disposição final | `ZERO_SEMANTIC_MACHINE_ENCHANTMENT_APPLICATION` | +0 delta estrito |

---

## Índice de arquivos desta pasta (ordem alfabética)

1. `EXACT-3.6.0-ARTIFACT-AUDIT.md` — Auditoria exata do artefato físico (hashes, inventário, metadados, registries, denominação das 11 máquinas, bytecode, comandos reproduzíveis)
2. `INDEX.md` — Este arquivo
3. `README.md` — Visão geral do provider: identidade física, pin exato, conjunto de 11 máquinas encantáveis, disposição semântica, fronteira de autoridade
4. `SEMANTIC-SURFACE-DISPOSITION.md` — Disposição detalhada das 9 superfícies técnicas com justificativa, busca limitada, roster mágico = 0, fronteira de autoridade

---

## Proveniências e referências cruzadas

- **Provider spec:** `PROVIDERS/052-create-enchantable-machinery.md` → movido para `JÁ FOI` após merge
- **Evidência exata:** PR #556 (NON-MERGE, exact-artifact gate)
- **Branch de trabalho:** `catalog/opencode-create-enchantable-machinery-3.6.0`
- **Base main:** `47a053e1e185dcc6e3e5921861b870a721bd564e`
- **PR canônico deste provider:** (este PR)
- **Provider anterior (051):** Create Dreams N Desires 2.3a-BETA — PR #1388 ✅ merged
- **Provider seguinte (053):** Create Enchantment Industry (pendente)

---

## Checklist de fechamento

- [x] 4 arquivos de documentação com evidência SHA-exata e comandos reproduzíveis
- [x] Auditoria exata byte-a-byte de todas as 142 classes (Level 2)
- [x] Denominação de 11 máquinas encantáveis confirmada (`enchantable_blocks`)
- [x] 9 superfícies técnicas documentadas e dispostas
- [x] Busca limitada confirmada: zero hits para `spell/ritual/mana/arcane/glyph/rune/cast/magic/teleport/portal`; `ZERO_ENCHANTMENT_ROSTER`
- [x] Publisher/physical equality proven (PR #556 run `37159216158` SUCCESS)
- [x] Provider INDEX.md + sub-index atualizados (ordem alfabética, contagens, 100% barras)
- [x] Branch `catalog/opencode-create-enchantable-machinery-3.6.0` com commits coerentes `[OPENCODE]`
- [x] Push não-destrutivo; PR canônico único para o provider
- [x] Spec movido para JÁ FOI
- [x] NO_MUTATION / fail-closed confirmado
- [x] Clean-room confirmado

---

**Estado final:** ✅ **CATALOGADO — ESCOPO FECHADO — 100% BARRAS — HOMOLOGADO 100% PARA PERKS (LEVEL 2)**
