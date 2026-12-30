# Evidence — Universo fechado (ars_n_spells 3.4.5, SHA-exato)

## Identidade
- Provider/modId: `ars_n_spells` (Ars n Spells)
- Versão alvo: `3.4.5` (NeoForge 1.21.1, Java 21)
- Artefato: `C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\ars_n_spells-3.4.5.jar` (somente leitura)
- SHA-1: `d11957e862798c47b41fb0cee175bf3e4ef57676`
- SHA-256: `646560ae1eec91af1886fe1963efb0a7e26df443b4fe7fa0099abb3f57a71cd7`
- Tamanho: `3885178` bytes
- `claim_scope`: `STATIC_TECHNICAL_CATALOG_ONLY` | `NO_MUTATION` | `mutating_hook=NOT_VERIFIED` | `physical_qa=NOT_TESTED` | `perk_certification=NOT_CERTIFIED`

## Motivo da reabertura (17 -> 21)
Auditoria independente em 2026-12-30 comprovou que as 17 fichas certificadas para 3.4.5 não cobriam o universo catalogável real: havia classes/recursos de produção com comportamento relevante para interoperabilidade fora das fichas (scaling de dano cross-mod, desconto por curio, bind/extraction na Inscription Table de Iron's e sinergia de Source Jar ambiente), além de correções §4.6.3 em fichas existentes. Nenhuma ficha existente foi removida; 4 novas raízes semânticas foram adicionadas. Contagem anterior (denominador): 17. Contagem nova: 21. IDs adicionados: `systems/cross-mod-damage-scaling.md`, `systems/curio-spell-discount.md`, `systems/irons-table-binding-and-extraction.md`, `systems/ambient-source-jar-synergy.md`. IDs removidos: nenhum.

## Correções §4.6.3 (sem alterar contagem das fichas corrigidas)
| Ficha | Trecho | Motivo | Evidência | Impacto |
|---|---|---|---|---|
| `systems/compat-guards-and-proxy-hiding.md` | F1/F5 + ledger `costs.reason`/`integration.reason` (P2 #1451) | Ledger citava `PlayerSpellbookHelper`/`SchoolCooldownTracker`; a guarda real é Chronomancy freeze (`TemporalPlayerRate.server <= 1.0E-4`) e Discerning Eldritch silence (`discerning_the_eldritch:silence_potion_effect`). F5 também atribuía ownership da sinergia Source Jar a esta ficha. | Vineflower/javap: `ChronomancyCompat.isManaRegenFrozen` (offsets 0-79), `DiscerningEldritchCompat` (0-113/0-21), `RegenSynergyHandler` sem ref a `ResonanceManager`; ledger objeto `compat-guards-and-proxy-hiding.md`. | 0 (correção de proveniência/ownership) |
| `systems/resonance.md` | F5 | Afirmava `RegenSynergyHandler` como origem de `computeResonance`; bytecode mostra chamadores reais de `computeResonance`: `ResonanceEvents` e `ArsNSpellsCommands`; `getResonance`: `SpellScalingUtil`, `MixinIronsSpellPowerResonance`, `ResonanceSyncPayload`, `CapabilityResyncHandler`, `StateEvictionHandler`. | `javap` refs + `scratch/audit-index.pkl` ref_by/blocks. | 0 |
| `systems/school-progression-equipment.md` | F3/F5 | F5 listava `IronsCurioDiscountHandler` como consumidor de `EquipmentIntegration` (falso; desconto de curio é raiz separada) e omitía donos reais (ProgressionHandler/IronsProgressionHandler/AffinityDecayHandler/Sync...). F3 apresentava `AffinityCalculator.getDamageBonus/getPenalty` como produtores ativos; bytecode 3.4.5 não mostra chamador externo. | ref_by callers; `AffinityBonuses` (0-41) é o produtor usado por `SpellScalingUtil`. | 0 |
| `systems/glyph-press.md` | F5 | Dizia que `SourceSynergyPolicy` fornece Source de jars próximos; o press usa `GlyphPressSourceBuffer` (ISourceCap receive-only) + `SourceUtil.canTakeSource` nativo Ars. `SourceSynergyPolicy` é usado por `RegenSynergyHandler`. | Vineflower `GlyphPressBlockEntity`/`GlyphPressSourceBuffer`/`SourceSynergyPolicy`. | 0 |
| `EXACT-BINARY-3.4.5.md` | delta 3.4.5->3.4.5 | Delta estava zerado por auto-comparação; reabertura exige delta real 3.4.3->3.4.5. | SHA-256 por arquivo entre árvores extraídas 3.4.3 e 3.4.5. | 0 (metadado de evidência) |

## Histórico de denominador (§4.6.4)
- 17 (fechamento anterior, 2026-10-08/3.4.5) -> 21 (este fechamento).
- Adicionados: `cross-mod-damage-scaling`, `curio-spell-discount`, `irons-table-binding-and-extraction`, `ambient-source-jar-synergy`.
- Removidos: nenhum. Motivo: cobertura causal incompleta do universo de produção para 3.4.5.

## Delta 3.4.3 -> 3.4.5 (SHA-256 por arquivo)
- Base: `scratch/ars-n-spells-343-evidence/extracted` (640 arquivos) vs alvo `scratch/ars-n-spells-345-evidence/extracted` (3275 arquivos).
- Iguais: 594. Adicionados: 2635. Removidos: 0. Alterados: 46.
- Adições: `assets/ars_n_spells` 2581, `ars_n_spells` resources 12, `com/otectus/arsnspells/gametest` 11, `com/otectus/arsnspells/compat` 7, `assets/ars_nouveau` 6, `com/otectus/arsnspells/glyph` 6, `META-INF` 3, `com/otectus/arsnspells/mixin` 2, `ans_glyph_catalog` 1, mixin JSONs 2, `assets/minecraft` 1, `data/minecraft/tags` 1, `data/neoforge/loot_modifiers` 1, `pack.mcmeta` 1.
- Alterados: gametest 16, glyph 12, compat 7, mixin 5, commands 2, events 2, `META-INF/MANIFEST.MF` 1, `spell/CrossModSpellComponents` 1.
- Fonte detalhada: `scratch/delta-343-345.json` (gerado localmente; não commitado).

## Partição do universo (total e disjunta)
- Classes: 636 (431 top-level + 205 inner/nested) — partição completa em `scratch/partition-345-classes.json` (não commitado; reproduzível pelo script de auditoria).
- Recursos não-classe: 2639 — partição completa em `scratch/partition-345-resources.json` (não commitado; reproduzível).
- Total arquivos no JAR: 3275.

### Classes por owner
| Owner | Classes |
|---|---:|
| `systems/imported-glyphs.md` | 101 |
| `EXCLUDE:gametest` | 99 |
| `EXCLUDE:client-ui-smoke-render` | 66 |
| `systems/cast-payment-pipeline.md` | 60 |
| `systems/cross-casting-and-proxy-pool.md` | 42 |
| `systems/school-progression-equipment.md` | 33 |
| `systems/glyph-press.md` | 30 |
| `systems/spell-loom-and-carriers.md` | 29 |
| `systems/mana-unification.md` | 28 |
| `systems/cross-mod-damage-scaling.md` | 16 |
| `SHARED:config-admin-network-settings` | 15 |
| `SHARED:bootstrap-registries` | 14 |
| `SHARED:spell-inscription-crosscut` | 14 |
| `SHARED:cross-cutting-infra` | 13 |
| `systems/irons-table-binding-and-extraction.md` | 12 |
| `systems/unified-cooldown.md` | 9 |
| `systems/compat-guards-and-proxy-hiding.md` | 8 |
| `EXCLUDE:admin-diagnostic-commands` | 7 |
| `SHARED:network-infra` | 7 |
| `systems/resonance.md` | 6 |
| `EXCLUDE:client-presentation-mixin` | 6 |
| `systems/ambient-source-jar-synergy.md` | 4 |
| `systems/curio-spell-discount.md` | 3 |
| `rituals/spellbook-binding.md` | 3 |
| `EXCLUDE:jei-presentation` | 2 |
| `rituals/*` | 2 |
| `rituals/spell-transcription.md` | 2 |
| `EXCLUDE:gametest-mixin` | 1 |
| `rituals/mana-infusion.md` | 1 |
| `rituals/mana-well.md` | 1 |
| `rituals/*shared` | 1 |
| `rituals/spell-uninscription.md` | 1 |

### Recursos por owner (resumo)
| Owner | Recursos |
|---|---:|
| `SHARED:ui-presentation-assets` | 1405 |
| `systems/imported-glyphs.md (asset/model)` | 1110 |
| `rituals/*shared (asset/texture)` | 25 |
| `systems/bundled-catalogs.md (bundled catalog resource)` | 11 |
| `SHARED:bootstrap-registries (asset/model)` | 11 |
| `systems/glyph-press.md (asset/texture)` | 9 |
| `systems/spell-loom-and-carriers.md (asset/texture)` | 8 |
| `rituals/*shared (asset/model)` | 5 |
| `EXCLUDE:jar-metadata-signature` | 4 |
| `systems/spell-loom-and-carriers.md (loot modifier: blank_scroll)` | 4 |
| `SHARED:bootstrap-registries/mixin-config` | 3 |
| `systems/spell-loom-and-carriers.md (asset/model)` | 3 |
| `systems/spell-loom-and-carriers.md (advancement/recipe unlock)` | 3 |
| `systems/spell-loom-and-carriers.md (recipe)` | 3 |
| `systems/imported-glyphs.md (glyph catalog resource)` | 1 |
| `systems/imported-glyphs.md (ledger resource)` | 1 |
| `systems/glyph-press.md (asset/blockstate)` | 1 |
| `systems/spell-loom-and-carriers.md (asset/blockstate)` | 1 |
| `SHARED:localization (all owners referenced; no separate mechanic)` | 1 |
| `systems/glyph-press.md (asset/model)` | 1 |
| `systems/glyph-press.md (sound asset/registry)` | 1 |
| `SHARED:provider-docs (patchouli category)` | 1 |
| `rituals/spellbook-binding.md (patchouli doc)` | 1 |
| `systems/spell-loom-and-carriers.md (patchouli doc)` | 1 |
| `SHARED:provider-docs (patchouli rules)` | 1 |
| `rituals/spell-transcription.md (patchouli doc)` | 1 |
| `rituals/spell-uninscription.md (patchouli doc)` | 1 |
| `systems/imported-glyphs.md (atlas include for glyph textures)` | 1 |
| `systems/irons-table-binding-and-extraction.md (advancement)` | 1 |
| `systems/spell-loom-and-carriers.md (advancement)` | 1 |
| `systems/cross-casting-and-proxy-pool.md (advancement)` | 1 |
| `systems/glyph-press.md (advancement)` | 1 |
| `rituals/spell-transcription.md (advancement)` | 1 |
| `systems/school-progression-equipment.md (datapack school mapping)` | 1 |
| `systems/glyph-press.md (loot table)` | 1 |
| `systems/spell-loom-and-carriers.md (loot table)` | 1 |
| `rituals/mana-infusion.md (recipe)` | 1 |
| `rituals/mana-well.md (recipe)` | 1 |
| `rituals/spell-transcription.md (recipe)` | 1 |
| `rituals/spell-uninscription.md (recipe)` | 1 |
| `rituals/spellbook-binding.md (recipe)` | 1 |
| `systems/glyph-press.md (recipe)` | 1 |
| `systems/ambient-source-jar-synergy.md (tag)` | 1 |
| `systems/cross-casting-and-proxy-pool.md (tag)` | 1 |
| `systems/curio-spell-discount.md (tag)` | 1 |
| `systems/glyph-press.md (tag)` | 1 |
| `SHARED:spell-inscription-crosscut (tag)` | 1 |
| `SHARED:bootstrap-registries (minecraft tag wiring)` | 1 |
| `systems/spell-loom-and-carriers.md (global loot modifier wiring)` | 1 |

## Observações de fronteira
- `gametest/*` (74 classes) e mixin de gametest: exclusão de infraestrutura de teste/QA, não mecânica de runtime do jogador.
- `client/*` (66 classes) e mixins de apresentação client-only: UI/render/smoke; contratos de mecânica documentados nas fichas donas quando o comportamento de jogo é servidor/comum.
- `commands/*`: diagnóstico/admin read-only ou gates de configuração; não objeto de gameplay independente.
- `AnsSettingsService`/`AnsConfig`/payloads de settings: infraestrutura de configuração/admin. Chaves mutáveis por `AnsSettingsService`: `enable_mana_unification`, `mana_unification_mode`, `enable_resonance_system`, `enable_cooldown_system`, `enable_progression_system`, `enable_affinity_system`, `respect_armor_bonuses`, `respect_enchantments`, `enable_source_jar_synergy`, `inscribed_ars_default_cooldown_ticks`, `debug_mode`. `ConfigAuthority`: operador nível 2 ou owner em singleplayer não dedicado.
- `GlyphPressSourceBuffer`/`SourceUtil.canTakeSource` pertencem ao Glyph Press; `SourceSynergyPolicy`/`ChunkScanUtil`/tag `source_jars` pertencem à sinergia ambiente (raiz separada).
- `CrossCastValidator`/`CrossCastContext`/`CastValidationScope`/`ArsCrossProxySpell`/proxy pool/runtime são componentes da raiz de cross-casting/proxy pool; não recebem ficha própria.
- Config efetiva da instalação local: `NÃO VERIFICADO`. Modlist/dossiê: fonte oficial rev `ebc94bc01367bcb02a0364cfbfc33b4d4c6f78bd` (divergências históricas L271/L906/L1074/L1948 preservadas como registro; dossiê sem hash upstream declarado).

## Fontes
- `scratch/javap-all-636.txt`, `scratch/ansconfig-clean.json`, `scratch/audit-index.pkl` (blocos javap e ref_by), fontes Vineflower `scratch/ars345-vf-out/`.
- `scratch/delta-343-345.json`, `scratch/partition-345-classes.json`, `scratch/partition-345-resources.json` (artefatos locais reproduzíveis).
