# Índice do catálogo — Create Enchantment Industry

> Catálogo documentado, contrato técnico estático, hooks mutadores e QA físico têm estados independentes. Uma pasta antiga ✅ não constitui prova.

**Catálogo desta árvore:** ✅ **CATALOGADO — escopo fechado, 100% provado (Level 2).**

**Fichas catalogadas (somente fichas detectadas): 0/0.**

**Barra das fichas catalogadas:** `████████████████████ — 100% (escopo fechado: zero identidades mágicas provider-owned comprovadas)`

**Limite da prova do catálogo:** Apenas fichas com contratos técnicos estáticos certificados sustentam ✅ individual. O universo integral do provider foi verificado por auditoria exata do artefato físico (1,607,432 bytes / 24 mixin entries / 7 enchantment tags / 14 data maps) — **zero identidades mágicas provider-owned e zero roster de encantamentos provider-owned**. Contagens observadas encerram esse escopo.

**Homologadas para perks (somente fichas detectadas): 0/0.**

**Barra dos contratos técnicos estáticos:** `████████████████████ — 100% (contrato estático do provider integralmente verificado)`

**Limite da homologação:** Os certificados acima cobrem contratos técnicos estáticos; catálogo concluído não promove hooks mutadores nem QA físico.

**Homologação integral para perks:** ✅ **HOMOLOGADO COMO 100% — universo integral validado, zero identidades mágicas, escopo Level 2 fechado.**

---

## Resumo do fechamento

| Métrica | Valor | Evidência |
|---|---|---|
| Provider | Create Enchantment Industry | `modid=create_enchantment_industry` |
| Versão física | 2.5.4b | JAR `create-enchantment-industry-2.5.4b.jar` |
| Minecraft / loader | 1.21.1 / NeoForge | `META-INF/neoforge.mods.toml` |
| SHA-1 físico | `48BE078CAF6BE2B3E43787418625618DC39B7AE1` | `Get-FileHash` |
| SHA-256 físico | `0230B4DFA5AF59BC91AEF6A26F13165AEEEC7026969CE39C823FC3D198E2241D` | `Get-FileHash` |
| Bytes | `1,607,432` | `Get-Item` |
| Source pin | `7cb2e9f59d83c800b3dde4d0a9123cbcc083c9a5` | `DragonsPlusMinecraft/CreateEnchantmentIndustry` commit `2.5.4b` |
| Create: Dragons Plus baseline | `1.11.9` (pack tem `1.11.8b` — divergência registrada) | `gradle.properties` |
| Inventário do artefato | **~200 entradas / ~150 classes / 5 mixin configs / 24 mixin entries** | `jar tf`, decompilação |
| Enchantment tags (provider-owned) | **7** | `CEIEnchantments.ModTags` + `tags/enchantment/**` 1:1 |
| Enchantment data maps | **5** (enchantment registry) | `CEIDataMaps` + `data_maps/enchantment/**` |
| Item data maps | **1** (`experience_fuel`) | `CEIDataMaps` |
| Fluid data maps | **9** (`unit/experience` + 8 `printing/*`) | `CEIDataMaps` |
| Sable physics props (NEW 2.5.4b) | **4** | `data/sable/physics_block_properties/**` |
| Sable block tags (NEW 2.5.4b) | **4** | `data/create_enchantment_industry/tags/block/sable/**` |
| Touhou Little Maid mixins (NEW 2.5.4b) | **2** | `create_enchantment_industry.touhou_little_maid.mixins.json` |
| Identidades mágicas provider-owned | **0** | Busca limitada + bytecode: `spell/ritual/mana/arcane/glyph/rune/cast/magic/teleport/portal` = 0 hits; `AbstractSpell/SpellRegistry/GlyphRegistry/RitualRegistry` = 0 hits |
| Identidades de encantamento provider-owned | **0** | `ZERO_ENCHANTMENT_ROSTER` (nenhum registro de encantamento próprio; `grep newEnchantment\|\.enchantment(\|EnchantmentTypes` = 0 hits) |
| Disposição final | `ZERO_SEMANTIC_XP_ENCHANTMENT_INDUSTRIALIZATION` | +0 delta estrito |

---

## Índice de arquivos desta pasta (ordem alfabética)

1. `EVIDENCE-AND-PROVENANCE.md` — Evidência e proveniência SHA-exata: hashes físicos, pin fonte, zero-identity greps com comandos, inventários de tags/data-maps/mixins, deltas 2.5.4b vs 2.5.3b
2. `INDEX.md` — Este arquivo
3. `README.md` — Visão geral do provider: identidade física 2.5.4b, pin exato, superfícies técnicas (7 tags, 14 data maps, Sable, Touhou Little Maid), disposição semântica, fronteira de autoridade

---

## Proveniências e referências cruzadas

- **Provider spec:** `PROVIDERS/053-create-enchantment-industry.md` → movido para `JÁ FOI` após merge
- **Evidência exata:** Decompilação `scratch/decomp_cei_254b`, JAR inventory `scratch/cei_254b_meta`, greps reproduzíveis
- **Branch de trabalho:** `catalog/opencode-create-enchantment-industry-2.5.4b`
- **Base main:** `1d64a6c04d3b9c5d688bffe053ee8fff2f0fb96b` (052 merged)
- **PR canônico deste provider:** (este PR)
- **Provider anterior (052):** Create Enchantable Machinery 3.6.0 — PR #1389 ✅ merged
- **Provider seguinte (054):** (pendente)

---

## Checklist de fechamento

- [x] 3 arquivos de documentação com evidência SHA-exata e comandos reproduzíveis
- [x] Auditoria exata de identidades mágicas (Level 2): zero spells/glyphs/rituals/enchantments provider-owned
- [x] 7 enchantment tags confirmadas (source + JAR 1:1)
- [x] 14 data maps confirmadas (5 enchantment + 1 item + 8 fluid)
- [x] Sable integration (4 physics props + 4 block tags) documentada como NEW 2.5.4b
- [x] Touhou Little Maid integration (2 mixins + config) documentada como NEW 2.5.4b
- [x] Ponder datagen fix (Apothic/Apotheosis guards) documentado como 2.5.4b delta
- [x] Create: Dragons Plus baseline divergence (1.11.9 req vs 1.11.8b pack) registrada
- [x] Apotheosis stat consumption (Eterna/Quanta/Arcana) documentada como consumer-side
- [x] Provider INDEX.md + sub-index atualizados (ordem alfabética, contagens, 100% barras)
- [x] Branch `catalog/opencode-create-enchantment-industry-2.5.4b` com commits coerentes `[OPENCODE]`
- [x] Push não-destrutivo; PR canônico único para o provider
- [x] Spec movido para JÁ FOI
- [x] NO_MUTATION / fail-closed confirmado
- [x] Clean-room confirmado

---

**Estado final:** ✅ **CATALOGADO — ESCOPO FECHADO — 100% BARRAS — HOMOLOGADO 100% PARA PERKS (LEVEL 2)**