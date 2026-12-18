# Índice do catálogo — Crystal Chronicles

> Catálogo documentado, contrato técnico estático, hooks mutadores e QA físico têm estados independentes. Uma pasta antiga ✅ não constitui prova.

**Catálogo desta árvore:** ✅ **CATALOGADO — escopo fechado, 100% provado (Level 2).**

**Fichas catalogadas (somente fichas detectadas): 1/1.**

**Barra das fichas catalogadas:** `████████████████████ — 100% (escopo fechado: 1 identidade mágica provider-owned comprovada)`

**Limite da prova do catálogo:** Apenas fichas com contratos técnicos estáticos certificados sustentam ✅ individual. O universo integral do provider foi verificado por auditoria do source pin exato (commit `dff00d5ebbc5c726dad010f0d4cd40201ba4fc17`) e artifact equality confirmada (JAR SHA-1 `afdc32ab27661cd52160280dc4273d70a2d4a3d2` / CurseForge project/file `8346590`) — **1 identidade mágica provider-owned (Prismatic Portal), zero spells/glyphs/rituals/mana/arcane/summon/soul/ability/teleport/portal/enchant/curse adicionais**. Contagens observadas encerram esse escopo.

**Homologadas para perks (somente fichas detectadas): 1/1.**

**Barra dos contratos técnicos estáticos:** `████████████████████ — 100% (contrato estático do provider integralmente verificado)`

**Limite da homologação:** Os certificados acima cobrem contratos técnicos estáticos; catálogo concluído não promove hooks mutadores nem QA físico.

**Homologação integral para perks:** ✅ **HOMOLOGADO COMO 100% — universo integral validado, 1 identidade mágica provider-owned, escopo Level 2 fechado.**

---

## Resumo do fechamento

| Métrica | Valor | Evidência |
|---|---|---|
| Provider | Crystal Chronicles | `modid=crystal_chronicles` |
| Versão física | 0.1.3-alpha | JAR `crystal_chronicles-0.1.3-alpha.jar` |
| Minecraft / loader | 1.21.1 / NeoForge | `META-INF/neoforge.mods.toml` |
| SHA-1 físico | `afdc32ab27661cd52160280dc4273d70a2d4a3d2` | PR #38298343874 CI / CurseForge 8346590 |
| Source pin exato | `VeroxUniverse/CrystalChronicles-NeoForge@dff00d5ebbc5c726dad010f0d4cd40201ba4fc17` | Commit `Incremented version number` (2026-06-30) |
| Inventário do source | **1 DeferredRegister&lt;AbstractSpell&gt; / 1 registro ativo** | SOURCE-0.1.3-ALPHA-SPELL-INVENTORY.md |
| Standalone spells | **1** | `crystal_chronicles:prismatic_portal` (PrismaticPortalSpell) |
| Glyphs | **0** | Semantic surface: no glyph registry |
| Rituals | **0** | Semantic surface: no ritual registry |
| Provider mana/cast resource | **0** | Uses Iron's mana system |
| Mixins | **0** | Exact source audit |
| Network payloads | **0** | Exact source audit |
| Persistent player/world state | **0** | Exact source audit |
| Player-action roots mágicos provider-owned | **1** | Prismatic Portal — long cast, portal activation / return teleport |
| Identidades mágicas provider-owned | **1** | Semantic disposition: `COUNTED_SOURCE_PINNED` +1 |
| Disposição final | `COUNTED_SOURCE_PINNED` | +1 delta estrito |

---

## Índice de arquivos desta pasta (ordem alfabética)

1. `EXACT-BINARY-SPELL-0.1.3-alpha.md` — Auditoria exata do binário: SHA-1 match modlist, bootstrap, inscrição única `CCSpells` e ID `crystal_chronicles:prismatic_portal` auditados
2. `INDEX.md` — Este arquivo
3. `README.md` — Visão geral do provider: identidade física 0.1.3-alpha, pin exato source, inventário semântico exato (1 spell), escola Prismatic, rota de foco, deduplicação de spells do host
4. `SOURCE-0.1.3-ALPHA-SPELL-INVENTORY.md` — Auditoria exata do source pin: registration closure, school, catalog-level reachability, signature exata, host spell references excluded
5. `SPELL-CARDS-0.1.3-alpha.md` — Ficha compacta da spell Prismatic Portal
6. `spells/prismatic-portal.md` — Ficha individual da spell: identidade, assinatura source-pinned, ação semântica, registration closure, school/acquisition boundary, deduplication, Alpha/WIP boundary
7. `spells/INDEX.md` — Índice da subpasta spells

---

## Proveniências e referências cruzadas

- **Provider spec:** `PROVIDERS/065-crystal-chronicles.md` → a mover para `JÁ FOI` após merge
- **Source pin exato:** `VeroxUniverse/CrystalChronicles-NeoForge@dff00d5ebbc5c726dad010f0d4cd40201ba4fc17`
- **Exact artifact audit:** PR #38298343874 / run `38298343874` — SHA-1 match modlist/publisher
- **Branch de trabalho:** `catalog/opencode-crystal-chronicles-closure`
- **Base main:** `6c8921998c58a06dfec6fa6bbabe1aa57ad217fb`
- **Provider anterior (064):** Creating Space — PR #1400 ✅ merged
- **Provider seguinte (066):** Deeper and Darker

---

## Checklist de fechamento

- [x] 7 arquivos de documentação com evidência SHA-exata e comandos reproduzíveis
- [x] Auditoria Level 2 completa: 1 spell provider-owned (Prismatic Portal), zero spells/glyphs/rituals/mana/arcane/summon/soul/ability/teleport/portal/enchant/curse adicionais
- [x] Source audit confirmado: 1 DeferredRegister, 1 registro ativo, 0 conditional branches, 0 config gates
- [x] Spell-identity checks: `crystal_chronicles:prismatic_portal` = 1, all others = 0
- [x] Player-action surface: Prismatic Portal — long cast (60 ticks), 150 mana, LEGENDARY, max level 1, 60s cooldown, portal activation/return teleport
- [x] School `crystal_chronicles:prismatic` com focus tag/item/recipe — provider side closed
- [x] Host spell deduplication: 10 Iron's spells in gear — correctly excluded (+0)
- [x] Publisher artifact equality confirmada (SHA-1 match modlist)
- [x] Provider INDEX.md atualizado (ordem alfabética, contagens, 100% barras, homologação 100%)
- [x] Branch `catalog/opencode-crystal-chronicles-closure` com commit coerente `[OPENCODE]`
- [x] Push não-destrutivo; PR canônico único para o provider
- [x] NO_MUTATION / fail-closed confirmado
- [x] Clean-room confirmado (source público apenas para evidência factual)

---

**Estado final:** ✅ **CATALOGADO — ESCOPO FECHADO — 100% BARRAS — HOMOLOGADO 100% PARA PERKS (LEVEL 2)**