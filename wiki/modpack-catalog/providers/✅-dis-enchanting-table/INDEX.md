# Índice do catálogo — Dis Enchanting Table

> Catálogo documentado, contrato técnico estático, hooks mutadores e QA físico têm estados independentes. Uma pasta antiga ✅ não constitui prova.

**Catálogo desta árvore:** ✅ **CATALOGADO — escopo fechado, universo sem identidades mágicas (Level 2).**

**Fichas catalogadas (somente fichas detectadas): 0/0.**

**Barra das fichas catalogadas:** `████████████████████ — 100% (escopo fechado: 0 identidades mágicas provider-owned comprovadas — universo vazio verificado)`

**Limite da prova do catálogo:** Apenas fichas com contratos técnicos estáticos certificados sustentam ✅ individual. O universo integral do provider foi verificado por auditoria do publisher exato (CurseForge `933354 / 6581607`) e artifact equality confirmada (JAR SHA-1 `c054a8bef63addff4d4a9520ec4c7a915c3fc1d1`) — **0 identidades mágicas provider-owned (nenhum spell/glyph/ritual/mana/arcane/summon/soul/ability/teleport/portal/enchant/curse/player-action)**, apenas utilidade de economia de encantamentos (disenchanting transaction). Contagens observadas encerram esse escopo.

**Homologadas para perks (somente fichas detectadas): 0/0.**

**Barra dos contratos técnicos estáticos:** `████████████████████ — 100% (contrato estático do provider integralmente verificado — universo vazio de identidades mágicas)`

**Limite da homologação:** Os certificados acima cobrem contratos técnicos estáticos; catálogo concluído não promove hooks mutadores nem QA físico.

**Homologação integral para perks:** ✅ **HOMOLOGADO COMO 100% — universo integral validado, 0 identidades mágicas provider-owned, escopo Level 2 fechado (enchantment-economy utility only).**

*Nenhuma ficha individual detectada nesta árvore pelas regras conservadoras.* O provider expõe apenas operação transacional de desencantamento (bloco Dis-Enchanting Table, input item encantado, output livro encantado + item sem encantamentos, custo XP, automação hopper), sem registry de spell/glyph/ritual/ability player-facing.

## Subpastas

*Nenhuma subpasta com objetos mágicos detectados.*

## Resumo do fechamento

| Métrica | Valor | Evidência |
|---|---|---|
| Provider | Dis Enchanting Table | `modid=disenchanting_table` |
| Versão física | 5.0.2 | JAR `disenchanting_table-merged-1.21.1-5.0.2.jar` |
| Minecraft / loader | 1.21.1 / NeoForge (merged Fabric/NeoForge) | `META-INF/neoforge.mods.toml` |
| SHA-1 físico | `c054a8bef63addff4d4a9520ec4c7a915c3fc1d1` | Publisher CurseForge `933354 / 6581607` |
| Publisher | CurseForge project `933354`, file `6581607` | Upload 2025-05-26 |
| Inventário do provider | **1 bloco utilitário (Dis-Enchanting Table)** | PUBLISHER-5.0.2-UTILITY-SURFACE.md |
| Spells | **0** | Semantic surface: no spell registry |
| Glyphs | **0** | Semantic surface: no glyph registry |
| Rituals | **0** | Semantic surface: no ritual registry |
| Player abilities | **0** | Semantic surface: no ability registry |
| Mana/cast resource | **0** | Provider has no mana system |
| Mixins | **0** | Exact publisher audit |
| Network payloads | **0** | Block/menu interaction only |
| Persistent player/world state | **0** | Exact publisher audit |
| Player-action roots mágicos provider-owned | **0** | Only disenchanting transaction (utility) |
| Identidades mágicas provider-owned | **0** | Semantic disposition: enchantment-economy utility, +0 strict |
| Disposição final | `ZERO_SPELL_RITUAL_MAGIC_ACTION_OWNERSHIP` | +0 strict delta |

## Checklist de fechamento

- [x] 3 arquivos de documentação com evidência SHA-exata e comandos reproduzíveis
- [x] Auditoria Level 2 completa: 0 identidades mágicas, universo vazio verificado, apenas enchantment-economy utility
- [x] Exact publisher release confirmado: CurseForge `933354 / 6581607` — SHA-1 match physical artifact
- [x] Utility surface confirmado: disenchanting transaction (block, input, output, XP cost, hopper automation)
- [x] Enchantment identity boundary: provider does not mint new enchantment identities; authority remains with original registries
- [x] Publisher artifact equality confirmada (SHA-1 match publisher release)
- [x] Provider INDEX.md atualizado (contagens 0/0, 100% barras, homologação 100%, universo vazio verificado)
- [x] Branch `catalog/opencode-dis-enchanting-table-closure` com commit coerente `[OPENCODE]`
- [x] Push não-destrutivo; PR canônico único para o provider
- [x] NO_MUTATION / fail-closed confirmado
- [x] Clean-room confirmado (source público apenas para evidência factual)

## Proveniências e referências cruzadas

- **Provider spec:** `PROVIDERS/069-dis-enchanting-table.md` → a mover para `JÁ FOI` após merge
- **Publisher utility surface:** `PUBLISHER-5.0.2-UTILITY-SURFACE.md`
- **Exact publisher release:** CurseForge `933354 / 6581607` (2025-05-26)
- **Branch de trabalho:** `catalog/opencode-dis-enchanting-table-closure`
- **Base main:** `bb9423189fdbe4601f863fbb36d873dfe1b52da3`
- **Provider anterior (068):** Dimensional Sable — PR #1404 ✅ merged
- **Provider seguinte (070):** Discerning the Eldritch

---

**Estado final:** ✅ **CATALOGADO — ESCOPO FECHADO — UNIVERSO VAZIO DE IDENTIDADES MÁGICAS VERIFICADO — 100% BARRAS — HOMOLOGADO 100% PARA PERKS (LEVEL 2 — ZERO_SPELL_RITUAL_MAGIC_ACTION_OWNERSHIP / ENCHANTMENT-ECONOMY UTILITY)**