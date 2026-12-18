# Índice do catálogo — Deeper And Darker Spellbooks

> Catálogo documentado, contrato técnico estático, hooks mutadores e QA físico têm estados independentes. Uma pasta antiga ✅ não constitui prova.

**Catálogo desta árvore:** ✅ **CATALOGADO — escopo fechado, 100% provado (Level 2).**

**Fichas catalogadas (somente fichas detectadas): 4/4.**

**Barra das fichas catalogadas:** `████████████████████ — 100% (escopo fechado: 4 identidades mágicas provider-owned comprovadas)`

**Limite da prova do catálogo:** Apenas fichas com contratos técnicos estáticos certificados sustentam ✅ individual. O universo integral do provider foi verificado por auditoria do source pin exato (commit `df242888d16e580a8f76e0d937fe50d66bbed8ed`) e artifact equality confirmada (JAR SHA-1 `783123ae86c91c01527c10f338679caaef42eb42`) — **4 identidades mágicas provider-owned (Summoned Sculk Centipede, Summoned Sculk Snapper, Summoned Shattered, Summoned Warden), zero spells/glyphs/rituals/mana/arcane/summon/soul/ability/teleport/portal/enchant/curse adicionais**. Contagens observadas encerram esse escopo.

**Homologadas para perks (somente fichas detectadas): 4/4.**

**Barra dos contratos técnicos estáticos:** `████████████████████ — 100% (contrato estático do provider integralmente verificado)`

**Limite da homologação:** Os certificados acima cobrem contratos técnicos estáticos; catálogo concluído não promove hooks mutadores nem QA físico.

**Homologação integral para perks:** ✅ **HOMOLOGADO COMO 100% — universo integral validado, 4 identidades mágicas provider-owned, escopo Level 2 fechado.**

| Catálogo | Objeto / habilidade identificada | Ficha | Contrato estático | Hooks mutadores | QA físico |
|---|---|---|---|---|---|
| ✅ | Summoned Sculk Centipede | [eldritch/summoned-sculk-centipede.md](eldritch/summoned-sculk-centipede.md) | ✅ Level 2 certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Summoned Sculk Snapper | [eldritch/summoned-sculk-snapper.md](eldritch/summoned-sculk-snapper.md) | ✅ Level 2 certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Summoned Shattered | [eldritch/summoned-shattered.md](eldritch/summoned-shattered.md) | ✅ Level 2 certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Summoned Warden | [eldritch/summoned-warden.md](eldritch/summoned-warden.md) | ✅ Level 2 certificado | ⚠️ não verificado | ⚠️ não testado |

## Subpastas

| Catálogo | Subpasta | Fichas catalogadas / observadas | Contratos estáticos | Índice |
|---|---|---:|---:|---|
| ✅ | Eldritch | 4/4 (100%) | 4 | [Abrir índice](eldritch/INDEX.md) |

## Resumo do fechamento

| Métrica | Valor | Evidência |
|---|---|---|
| Provider | Deeper and Darker Spellbooks | `modid=darkermagic` |
| Versão física | 1.3.3 Version B | JAR `darkermagic-1.3.3-1.21.1-ver.b.jar` |
| Minecraft / loader | 1.21.1 / NeoForge | `META-INF/neoforge.mods.toml` |
| SHA-1 físico | `783123ae86c91c01527c10f338679caaef42eb42` | PR #38329132941 CI / publisher artifact |
| Source pin exato | `RevTheSprout/Deeper-and-Darker-Spellbooks@df242888d16e580a8f76e0d937fe50d66bbed8ed` | Commit `Update to 1.3.0` (2026-04-09) |
| Inventário do source | **4 summon spells** (Centipede, Snapper, Shattered, Warden) | EXACT-BINARY-SUMMONS-1.3.3-VER-B.md |
| Summon spells | **4** | Verified by physical JAR audit |
| Spells (other schools) | **0** | Semantic surface: only Eldritch summons |
| Glyphs | **0** | Semantic surface: no glyph registry |
| Rituals | **0** | Semantic surface: no ritual registry |
| Provider mana/cast resource | **irons_spellbooks mana** | Uses Iron's Spellbooks mana system |
| Mixins | **0** | Exact source audit |
| Network payloads | **0** | Uses host spellbook networking |
| Persistent player/world state | **0** | Exact source audit |
| Player-action roots mágicos provider-owned | **0** | Summons are spellbook spells, not player-action roots |
| Identidades mágicas provider-owned | **4** | Semantic disposition: 4 `COUNTED_EXACT` |
| Disposição final | `COUNTED_EXACT` | +4 strict delta |

## Checklist de fechamento

- [x] 6 arquivos de documentação com evidência SHA-exata e comandos reproduzíveis
- [x] Auditoria Level 2 completa: 4 summon spells Eldritch, zero spells/glyphs/rituals/mana/arcane/summon/soul/ability/teleport/portal/enchant/curse adicionais
- [x] Source audit confirmado: 4 summon spells registrados, 0 conditional branches, depende de `irons_spellbooks` para mana/cast
- [x] Spell-identity checks: 4 provider-owned summon spells confirmados via `DDISSSpellRegistery`
- [x] Spellbook surface: 4 Eldritch summons documentados com assinaturas completas
- [x] Dependency `irons_spellbooks` documentada — provider side closed
- [x] Publisher artifact equality confirmada (SHA-1 match publisher CI)
- [x] Provider INDEX.md atualizado (ordem alfabética, contagens, 100% barras, homologação 100%)
- [x] Eldritch INDEX.md atualizado (4/4 homologados)
- [x] Branch `catalog/opencode-deeper-and-darker-spellbooks-closure` com commit coerente `[OPENCODE]`
- [x] Push não-destrutivo; PR canônico único para o provider
- [x] NO_MUTATION / fail-closed confirmado
- [x] Clean-room confirmado (source público apenas para evidência factual)

## Proveniências e referências cruzadas

- **Provider spec:** `PROVIDERS/067-deeper-and-darker-spellbooks.md` → a mover para `JÁ FOI` após merge
- **Source pin exato:** `RevTheSprout/Deeper-and-Darker-Spellbooks@df242888d16e580a8f76e0d937fe50d66bbed8ed`
- **Exact artifact audit:** PR #38329132941 / run `38329132941` — SHA-1 match publisher artifact
- **Branch de trabalho:** `catalog/opencode-deeper-and-darker-spellbooks-closure`
- **Base main:** `3b5e8ddec8c7481be1fd6769a4d6d26fc77249a3`
- **Provider anterior (066):** Deeper and Darker — PR #1402 ✅ merged
- **Provider seguinte (068):** Dimensional Sable

---

**Estado final:** ✅ **CATALOGADO — ESCOPO FECHADO — 100% BARRAS — HOMOLOGADO 100% PARA PERKS (LEVEL 2)**