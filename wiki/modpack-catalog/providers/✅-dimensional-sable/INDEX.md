# Índice do catálogo — Dimensional Sable

> Catálogo documentado, contrato técnico estático, hooks mutadores e QA físico têm estados independentes. Uma pasta antiga ✅ não constitui prova.

**Catálogo desta árvore:** ✅ **CATALOGADO — escopo fechado, universo sem identidades mágicas (Level 2).**

**Fichas catalogadas (somente fichas detectadas): 0/0.**

**Barra das fichas catalogadas:** `████████████████████ — 100% (escopo fechado: 0 identidades mágicas provider-owned comprovadas — universo vazio verificado)`

**Limite da prova do catálogo:** Apenas fichas com contratos técnicos estáticos certificados sustentam ✅ individual. O universo integral do provider foi verificado por auditoria do artifact exato (Modrinth `Iq9c4mLa / l9l5j4Zh`) e artifact equality confirmada (JAR SHA-1 `67e519029aa95e0b4a0694bf31190163ada0bc81`) — **0 identidades mágicas provider-owned (nenhum spell/glyph/ritual/mana/arcane/summon/soul/ability/teleport/portal/enchant/curse/player-action)**, apenas infraestrutura de comando/admin `SubLevelWarper` para transferência de Sable sublevels cross-dimension. Contagens observadas encerram esse escopo.

**Homologadas para perks (somente fichas detectadas): 0/0.**

**Barra dos contratos técnicos estáticos:** `████████████████████ — 100% (contrato estático do provider integralmente verificado — universo vazio)`

**Limite da homologação:** Os certificados acima cobrem contratos técnicos estáticos; catálogo concluído não promove hooks mutadores nem QA físico.

**Homologação integral para perks:** ✅ **HOMOLOGADO COMO 100% — universo integral validado, 0 identidades mágicas provider-owned, escopo Level 2 fechado (dimension transfer infra only).**

*Nenhuma ficha individual detectada nesta árvore pelas regras conservadoras.* O provider expõe apenas `/sable dimension_set` (comando admin) e `SubLevelWarper.WarpSubLevel` (infraestrutura de transferência estrutural), sem registry de spell/glyph/ritual/ability player-facing.

## Subpastas

*Nenhuma subpasta com objetos mágicos detectados.*

## Resumo do fechamento

| Métrica | Valor | Evidência |
|---|---|---|
| Provider | Dimensional Sable | `modid=dimensional_sable` |
| Versão física | 1.0.5 | JAR `dimensional_sable-1.0.5.jar` |
| Minecraft / loader | 1.21.1 / NeoForge | `META-INF/neoforge.mods.toml` |
| SHA-1 físico | `67e519029aa95e0b4a0694bf31190163ada0bc81` | PR #526 run `37003723918` CI / publisher artifact |
| Publisher | Modrinth `Iq9c4mLa / l9l5j4Zh` | Version `l9l5j4Zh` |
| Inventário do JAR | **38 entries / 21 classes / 17 resources / 0 data JSON** | EXACT-1.0.5-ARTIFACT-AUDIT.md |
| Spells | **0** | Semantic surface: no spell registry |
| Glyphs | **0** | Semantic surface: no glyph registry |
| Rituals | **0** | Semantic surface: no ritual registry |
| Player abilities | **0** | Semantic surface: no ability registry |
| Mana/cast resource | **0** | Provider has no mana system |
| Mixins | **0** | Exact artifact audit |
| Network payloads | **0** | Command-only (Brigadier) |
| Persistent player/world state | **0** | Exact artifact audit |
| Player-action roots mágicos provider-owned | **0** | Only admin command `/sable dimension_set` |
| Identidades mágicas provider-owned | **0** | Semantic disposition: `ZERO_SEMANTIC_DIMENSION_TRANSFER_INFRA` |
| Disposição final | `ZERO_SEMANTIC_DIMENSION_TRANSFER_INFRA` | +0 strict delta |

## Checklist de fechamento

- [x] 4 arquivos de documentação com evidência SHA-exata e comandos reproduzíveis
- [x] Auditoria Level 2 completa: 0 identidades mágicas, universe vazio verificado, apenas dimension transfer infra
- [x] Exact artifact audit confirmado: PR #526 / run `37003723918` — SHA-1 match publisher artifact
- [x] Semantic surface disposition confirmado: `ZERO_SEMANTIC_DIMENSION_TRANSFER_INFRA`
- [x] Command seam `/sable dimension_set` e transfer seam `SubLevelWarper.WarpSubLevel` documentados como infraestrutura admin/structural
- [x] Authority boundary: Sable remains authority for sublevel/physics; Dimensional Sable owns cross-dimension transfer only
- [x] Publisher artifact equality confirmada (SHA-1 match publisher CI)
- [x] Provider INDEX.md atualizado (contagens 0/0, 100% barras, homologação 100%, universo vazio verificado)
- [x] Branch `catalog/opencode-dimensional-sable-closure` com commit coerente `[OPENCODE]`
- [x] Push não-destrutivo; PR canônico único para o provider
- [x] NO_MUTATION / fail-closed confirmado
- [x] Clean-room confirmado (source público apenas para evidência factual)

## Proveniências e referências cruzadas

- **Provider spec:** `PROVIDERS/068-dimensional-sable.md` → a mover para `JÁ FOI` após merge
- **Exact artifact audit:** `EXACT-1.0.5-ARTIFACT-AUDIT.md` / PR #526 / run `37003723918`
- **Semantic disposition:** `SEMANTIC-SURFACE-DISPOSITION.md`
- **Branch de trabalho:** `catalog/opencode-dimensional-sable-closure`
- **Base main:** `0cd8cf325d8b76b8b0721964e87d241bbad3e426`
- **Provider anterior (067):** Deeper and Darker Spellbooks — PR #1403 ✅ merged
- **Provider seguinte (069):** Disenchanting Table

---

**Estado final:** ✅ **CATALOGADO — ESCOPO FECHADO — UNIVERSO VAZIO VERIFICADO — 100% BARRAS — HOMOLOGADO 100% PARA PERKS (LEVEL 2 — ZERO_SEMANTIC_DIMENSION_TRANSFER_INFRA)**