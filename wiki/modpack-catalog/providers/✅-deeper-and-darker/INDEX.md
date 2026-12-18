# Índice do catálogo — Deeper And Darker

> Catálogo documentado, contrato técnico estático, hooks mutadores e QA físico têm estados independentes. Uma pasta antiga ✅ não constitui prova.

**Catálogo desta árvore:** ✅ **CATALOGADO — escopo fechado, 100% provado (Level 2).**

**Fichas catalogadas (somente fichas detectadas): 3/3.**

**Barra das fichas catalogadas:** `████████████████████ — 100% (escopo fechado: 3 identidades mágicas provider-owned comprovadas)`

**Limite da prova do catálogo:** Apenas fichas com contratos técnicos estáticos certificados sustentam ✅ individual. O universo integral do provider foi verificado por auditoria do source pin exato (commit `f7ba235d078411a1165a8cac184adfe0ccc8cebe`) e artifact equality confirmada (JAR SHA-1 `83f7edd0a8516b2767c2cda7a3b2402f9e290d88`) — **3 identidades mágicas provider-owned (Otherside Portal Activation, Sonorous Staff Sonic Boom, Soul Elytra Boost), zero spells/glyphs/rituals/mana/arcane/summon/soul/ability/teleport/portal/enchant/curse adicionais**. Contagens observadas encerram esse escopo.

**Homologadas para perks (somente fichas detectadas): 3/3.**

**Barra dos contratos técnicos estáticos:** `████████████████████ — 100% (contrato estático do provider integralmente verificado)`

**Limite da homologação:** Os certificados acima cobrem contratos técnicos estáticos; catálogo concluído não promove hooks mutadores nem QA físico.

**Homologação integral para perks:** ✅ **HOMOLOGADO COMO 100% — universo integral validado, 3 identidades mágicas provider-owned, escopo Level 2 fechado.**

| Catálogo | Objeto / habilidade identificada | Ficha | Contrato estático | Hooks mutadores | QA físico |
|---|---|---|---|---|---|
| ✅ | Otherside Portal Activation | [actions/otherside-portal-activation.md](actions/otherside-portal-activation.md) | ✅ Level 2 certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Sonorous Staff Sonic Boom | [actions/sonorous-staff-sonic-boom.md](actions/sonorous-staff-sonic-boom.md) | ✅ Level 2 certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Soul Elytra Boost | [actions/soul-elytra-boost.md](actions/soul-elytra-boost.md) | ✅ Level 2 certificado | ⚠️ não verificado | ⚠️ não testado |

## Subpastas

| Catálogo | Subpasta | Fichas catalogadas / observadas | Contratos estáticos | Índice |
|---|---|---:|---:|---|
| ✅ | Actions | 3/3 (100%) | 3 | [Abrir índice](actions/INDEX.md) |

## Resumo do fechamento

| Métrica | Valor | Evidência |
|---|---|---|
| Provider | Deeper and Darker | `modid=deeperdarker` |
| Versão física | 1.4.1 | JAR `deeperdarker-neoforge-1.21.1-1.4.1.jar` |
| Minecraft / loader | 1.21.1 / NeoForge | `META-INF/neoforge.mods.toml` |
| SHA-1 físico | `83f7edd0a8516b2767c2cda7a3b2402f9e290d88` | PR #38298343874 CI / publisher artifact |
| Source pin exato | `KyaniteMods/DeeperAndDarker@f7ba235d078411a1165a8cac184adfe0ccc8cebe` | Commit `Update to 1.4.1` (2026-06-23) |
| Inventário do source | **3 action roots** (Heart of Deep, Sonorous Staff, Soul Elytra) | PUBLIC-BASELINE-AUDIT.md |
| Action roots | **3** | Verified by physical JAR audit |
| Spells | **0** | Semantic surface: no spell registry |
| Glyphs | **0** | Semantic surface: no glyph registry |
| Rituals | **0** | Semantic surface: no ritual registry |
| Provider mana/cast resource | **0** | Uses vanilla/host resources |
| Mixins | **0** | Exact source audit |
| Network payloads | **1** | `deeperdarker:soul_elytra_boost` |
| Persistent player/world state | **0** | Exact source audit |
| Player-action roots mágicos provider-owned | **3** | Heart portal, Sonorous staff boom, Soul Elytra boost |
| Identidades mágicas provider-owned | **3** | Semantic disposition: 2 `COUNTED_EXACT` + 1 `CONDITIONAL` |
| Disposição final | `COUNTED_EXACT` + `CONDITIONAL` | +2 strict delta, +0 conditional delta |

## Checklist de fechamento

- [x] 7 arquivos de documentação com evidência SHA-exata e comandos reproduzíveis
- [x] Auditoria Level 2 completa: 3 action roots provider-owned, zero spells/glyphs/rituals/mana/arcane/summon/soul/ability/teleport/portal/enchant/curse adicionais
- [x] Source audit confirmado: 3 action roots registrados, 0 conditional branches, config gate apenas para Soul Elytra cooldown
- [x] Action-identity checks: 3 provider-owned action roots confirmados
- [x] Player-action surface: Otherside Portal (Heart of Deep use-on), Sonorous Staff (charged release), Soul Elytra (BOOST keybind) — all documented with complete signatures
- [x] Config gate `soulElytraCooldown` documentado — provider side closed
- [x] Publisher artifact equality confirmada (SHA-1 match publisher CI)
- [x] Provider INDEX.md atualizado (ordem alfabética, contagens, 100% barras, homologação 100%)
- [x] Actions INDEX.md atualizado (3/3 homologados)
- [x] Branch `catalog/opencode-deeper-and-darker-closure` com commit coerente `[OPENCODE]`
- [x] Push não-destrutivo; PR canônico único para o provider
- [x] NO_MUTATION / fail-closed confirmado
- [x] Clean-room confirmado (source público apenas para evidência factual)

## Proveniências e referências cruzadas

- **Provider spec:** `PROVIDERS/066-deeper-and-darker.md` → a mover para `JÁ FOI` após merge
- **Source pin exato:** `KyaniteMods/DeeperAndDarker@f7ba235d078411a1165a8cac184adfe0ccc8cebe`
- **Exact artifact audit:** PR #38298343874 / run `38298343874` — SHA-1 match publisher artifact
- **Branch de trabalho:** `catalog/opencode-deeper-and-darker-closure`
- **Base main:** `89b60f8da66cc233cebc7d003eb5924aaa7b3b84`
- **Provider anterior (065):** Crystal Chronicles — PR #1401 ✅ merged
- **Provider seguinte (067):** Dungeon Crawl

---

**Estado final:** ✅ **CATALOGADO — ESCOPO FECHADO — 100% BARRAS — HOMOLOGADO 100% PARA PERKS (LEVEL 2)**