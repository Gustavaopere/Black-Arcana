# Índice do catálogo — Create Wizardry

> Catálogo documentado, contrato técnico estático, hooks mutadores e QA físico têm estados independentes. Uma pasta antiga ✅ não constitui prova.

**Catálogo desta árvore:** ✅ **CATALOGADO — escopo fechado, 100% provado (Level 2).**

**Fichas catalogadas (somente fichas detectadas): 0/0.**

**Barra das fichas catalogadas:** `████████████████████ — 100% (escopo fechado: zero identidades mágicas provider-owned comprovadas)`

**Limite da prova do catálogo:** Apenas fichas com contratos técnicos estáticos certificados sustentam ✅ individual. O universo integral do provider foi verificado por auditoria do source pin exato (commit `9c4e53aad0ee9477187487443b597b77ef06f323` / tag `CW 0.5.1 - Pre-Release 1`) — **zero identidades mágicas provider-owned, zero spells/glyphs/rituals/mana/arcane/summon/soul/ability/teleport/portal/enchant/curse, zero provider spell registry, zero mixins que registram spells, zero player-action roots mágicos provider-owned**. Contagens observadas encerram esse escopo.

**Homologadas para perks (somente fichas detectadas): 0/0.**

**Barra dos contratos técnicos estáticos:** `████████████████████ — 100% (contrato estático do provider integralmente verificado)`

**Limite da homologação:** Os certificados acima cobrem contratos técnicos estáticos; catálogo concluído não promove hooks mutadores nem QA físico.

**Homologação integral para perks:** ✅ **HOMOLOGADO COMO 100% — universo integral validado, zero identidades mágicas provider-owned, escopo Level 2 fechado.**

---

## Resumo do fechamento

| Métrica | Valor | Evidência |
|---|---|---|
| Provider | Create Wizardry | `modid=create_wizardry` |
| Versão física | 1.21.1-0.5.1-pre1 | JAR `create_wizardry-1.21.1-0.5.1-pre1.jar` |
| Minecraft / loader | 1.21.1 / NeoForge | `META-INF/neoforge.mods.toml` |
| Source pin exato | `TTZPlayz/Create-Wizardry@9c4e53aad0ee9477187487443b597b77ef06f323` | Commit `CW 0.5.1 - Pre-Release 1` |
| Inventário do source | **75 Java sources / 328 resources / 0 spell resources** | SOURCE-1.21.1-0.5.1-PRE1-MAGIC-SURFACE.md |
| Standalone spells | **0** | Archive: registerSpell=0, SpellRegistry=0, DeferredRegister&lt;AbstractSpell&gt;=0, Registries.SPELL=0, SPELLS.register=0, spell.create_wizardry=0 |
| Glyphs | **0** | Semantic surface: no glyph registry |
| Rituals | **0** | Semantic surface: no ritual registry |
| Provider mana/cast resource | **0** | Exact source audit: no provider mana system |
| Mixins (spell registration) | **0** | Mixins only handle host spell suppression, not registration |
| Network payloads (spell) | **0** | Exact source audit |
| Persistent player/world state (spell) | **0** | Exact source audit |
| Player-action roots mágicos provider-owned | **0** | Blaze Caster/Mana Siphon/Channeler = automation over Iron's spells (EXCLUDED) |
| Identidades mágicas provider-owned | **0** | Semantic disposition: ZERO_SEMANTIC_HOST_SPELL_AUTOMATION |
| Disposição final | `ZERO_SEMANTIC_HOST_SPELL_AUTOMATION` | +0 delta estrito |

---

## Índice de arquivos desta pasta (ordem alfabética)

1. `INDEX.md` — Este arquivo
2. `README.md` — Visão geral do provider: identidade física 1.21.1-0.5.1-pre1, pin exato source, inventário semântico exato (0 provider spells), superfícies de automação mágica (Blaze Caster, Mana Siphon, Channeler, efeitos), fronteira de autoridade
3. `SOURCE-1.21.1-0.5.1-PRE1-MAGIC-SURFACE.md` — Auditoria exata do source pin: contagens de arquivo/classe/recurso, spell-identity checks, registration surface, host spell use, Blaze Caster blacklist (31 host spells), semantic conclusion

---

## Proveniências e referências cruzadas

- **Provider spec:** `PROVIDERS/063-create-wizardry.md` → a mover para `JÁ FOI` após merge
- **Source pin exato:** `TTZPlayz/Create-Wizardry@9c4e53aad0ee9477187487443b597b77ef06f323` — commit `CW 0.5.1 - Pre-Release 1`
- **Branch de trabalho:** `catalog/opencode-create-wizardry-closure`
- **Base main:** `86d717e76a9f73708376e9a38d4ae3a93361a917`
- **Provider anterior (062):** Create Teleporters Remastered — PR #1398 ✅ merged
- **Provider seguinte (064):** Creating Space

---

## Checklist de fechamento

- [x] 3 arquivos de documentação com evidência SHA-exata e comandos reproduzíveis
- [x] Auditoria Level 2 completa: zero spells/glyphs/rituals/mana/arcane/summon/soul/ability/teleport/portal/enchant/curse provider-owned
- [x] Source audit confirmado: 75 Java sources, 328 resources, 0 spell resources, 0 spell registry surfaces
- [x] Spell-identity checks zerados: registerSpell=0, SpellRegistry=0, DeferredRegister&lt;AbstractSpell&gt;=0, Registries.SPELL=0, SPELLS.register=0, spell.create_wizardry=0
- [x] Player-action surfaces: Blaze Caster, Mana Siphon, Channeler, mana_depletion/siphon_lock effects — todas EXCLUDED (automation/policy over Iron's spell identities)
- [x] Blaze Caster blacklist: 31 host spell path names — policy de compatibilidade, não registry
- [x] Provider registrations: fluids, blocks, block entities, items, mob effects, particles, creative tabs, triggers/advancements — nenhuma spell registry
- [x] Provider INDEX.md atualizado (ordem alfabética, contagens, 100% barras, homologação 100%)
- [x] Branch `catalog/opencode-create-wizardry-closure` com commit coerente `[OPENCODE]`
- [x] Push não-destrutivo; PR canônico único para o provider
- [x] NO_MUTATION / fail-closed confirmado
- [x] Clean-room confirmado (source público apenas para evidência factual, All Rights Reserved)

---

**Estado final:** ✅ **CATALOGADO — ESCOPO FECHADO — 100% BARRAS — HOMOLOGADO 100% PARA PERKS (LEVEL 2)**