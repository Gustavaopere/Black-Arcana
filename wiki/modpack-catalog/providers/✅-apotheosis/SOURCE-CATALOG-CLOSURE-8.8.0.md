# Fechamento estático — Apotheosis 8.8.0, composição declarada

```text
CATALOG_SOURCE_SCOPE_ONLY
Shadows-of-Fire/Apotheosis@e825cd9dcb9a6fff5e163659812ff32390e343a6
version=8.8.0
artifact_sha1=1e4837fcaf24fe73dba1082656736d872690b303
physical_qa=NOT_TESTED
mutating_hook=NOT_VERIFIED
```

## Autoridade e alcance

`STATIC_TECHNICAL_CATALOG_ONLY`; versão 8.8.0, Minecraft 1.21.1 / Java 21 / NeoForge 21.1.250 conforme modlist atual. JAR `Apotheosis-1.21.1-8.8.0.jar`, SHA-1 histórico `1e4837fcaf24fe73dba1082656736d872690b303`. Fonte pinada `Shadows-of-Fire/Apotheosis@e825cd9dcb9a6fff5e163659812ff32390e343a6` ([árvore](https://github.com/Shadows-of-Fire/Apotheosis/tree/e825cd9dcb9a6fff5e163659812ff32390e343a6)); modlist `Gustavaopere/neoforge-rpg-skilltree@6dd67543e5f9093225778120d2a3236c3d7d5605`, blob `15bf19431be467532d97acd3d44ed5d567b44f36`, #030, upgrade bloqueado descrito em #033. [Modlist](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/6dd67543e5f9093225778120d2a3236c3d7d5605/PROJECT-INSTRUCTIONS/modlist/modlist.md). Dossiê individual blob ea82780c430d257ca4f9e331d5ddd4e491516f2c. Dependências declaradas AA 2.10.1, AE 1.6.2, Spawners 1.4.0, Placebo 9.9.2. O escopo é o conteúdo nativo stock da versão declarada e suas rotas nas dependências declaradas, não todo conteúdo de addons, datapacks privados, ou qualquer instalação diferente. O snapshot 8.9.0 anterior é histórico, não prova de versão instalada atual. Grau dos 246 contratos ativos: PINNED_SOURCE_WITH_RELEASE_SHA_ONLY; sem nova paridade binária ou prova de carregamento físico.

## Inventário reproduzível

Reconciliado diretamente com a árvore recursiva não truncada da fonte exata e o [mapa de recursos para fichas](EVIDENCE-8.8.0-8.9.0-ROSTER-RECONCILIATION.md#rastreabilidade-de-perfis-individuais-890). O mapa histórico contém 199 perfis; comparando por caminho com os oito registries da 8.8.0, 194/194 recursos possuem correspondência única, sem caminhos ausentes. 184 deles têm certificado ativo 8.8.0; os dez restantes têm gate negativo individual (abaixo). Os três blobs alterados entre versões são `affixes/armor/attribute/timekeeping.json` (7369c222b080c76627eda3c1f5fb79dba23143c2), `gems/core/lunar.json` (f17e97b3a8d9a6b25b50439939245ac57f062980), `gems/the_end/mageslayer.json` (d510a9aca5c6c4c3c22a362293e52c2ac0051946); as fichas distinguem os parâmetros por versão. A revisão não transfere certificados automaticamente. Os 62 outros contratos estão explicitamente enumerados por caminho no ledger e abaixo; nenhum deles duplica perfil de JSON.

| Família stock | Recursos 8.8.0 | Aplicáveis e certificados | Condicionais |
|---|---:|---:|---:|
| affixes | 94 | 94 | 0 |
| apothic_augments | 1 | 1 | 0 |
| apothic_elites | 4 | 4 | 0 |
| apothic_invaders | 31 | 23 | 8 |
| gems | 23 | 21 | 2 |
| rarities | 5 | 5 | 0 |
| rogue_spawners | 9 | 9 | 0 |
| tier_augments | 27 | 27 | 0 |
| Total | 194 | 184 | 10 |

Os 62 contratos adicionais correspondem a raízes funcionais independentes ou ações parametrizadas já individualizadas. Registros de items, menus, recipe serializers, features, loot modifiers, pools, funções e triggers em Apoth.java (blob 7a26c869e82ba1376746dffa7c5a4822d19fd3f2); bootstrap Apotheosis.java (a91bf132ea7508dea46ab3885513daeb171bf003); AdventureEvents.java (a932667f501bca3827cf58e25b01936e66f60093); ApothMobEvents.java (576ba6bdf49e67dfabd974f01d5e33113eb32e97); 22 mixins registrados e fronteiras de compatibilidade constam do [dossiê de reconciliação](EVIDENCE-8.8.0-8.9.0-ROSTER-RECONCILIATION.md). O grafo de dispatch (incluindo proteção/dano adicionais, callbacks de projétil, durabilidade, socketing e loot) é componente dos contratos, não uma identidade de cast. EnchantmentHelperMixin (b3d9613f), ApothMiscUtil (6fb0b47b) e o componente durability_bonus têm fórmula e consumidor já delimitados em [CORE-GEMS-8.8.0.md](CORE-GEMS-8.8.0.md#durabilidade-e-redução); não contar o agregado de cada combinação de gemas como novo objeto. SalvageItem (0b460113) só modifica nome/tooltip da matéria-prima; não constitui uma habilidade independente. Os menus de refino, augmenting, salvaging, gem cutting e storage estão tratados pelas ações respectivas, não duplicados por blocos ou telas.

### items — 29

- [items/ascent-spawner-upgrade-rune.md](items/ascent-spawner-upgrade-rune.md)
- [items/boss-summoner.md](items/boss-summoner.md)
- [items/burning-spawner-rune.md](items/burning-spawner-rune.md)
- [items/diamond-upgrade-smithing-template.md](items/diamond-upgrade-smithing-template.md)
- [items/echoing-spawner-rune.md](items/echoing-spawner-rune.md)
- [items/frontier-spawner-upgrade-rune.md](items/frontier-spawner-upgrade-rune.md)
- [items/gem-purity-upgrade.md](items/gem-purity-upgrade.md)
- [items/gold-upgrade-smithing-template.md](items/gold-upgrade-smithing-template.md)
- [items/ignore-conditions-spawner-rune.md](items/ignore-conditions-spawner-rune.md)
- [items/ignore-light-spawner-rune.md](items/ignore-light-spawner-rune.md)
- [items/ignore-players-spawner-rune.md](items/ignore-players-spawner-rune.md)
- [items/initial-health-spawner-rune.md](items/initial-health-spawner-rune.md)
- [items/iron-upgrade-smithing-template.md](items/iron-upgrade-smithing-template.md)
- [items/no-ai-spawner-rune.md](items/no-ai-spawner-rune.md)
- [items/pinnacle-spawner-upgrade-rune.md](items/pinnacle-spawner-upgrade-rune.md)
- [items/potion-charm.md](items/potion-charm.md)
- [items/redstone-control-spawner-rune.md](items/redstone-control-spawner-rune.md)
- [items/salvaging.md](items/salvaging.md)
- [items/sigil-of-enhancement.md](items/sigil-of-enhancement.md)
- [items/sigil-of-malice.md](items/sigil-of-malice.md)
- [items/sigil-of-rebirth.md](items/sigil-of-rebirth.md)
- [items/sigil-of-socketing.md](items/sigil-of-socketing.md)
- [items/sigil-of-supremacy.md](items/sigil-of-supremacy.md)
- [items/sigil-of-withdrawal.md](items/sigil-of-withdrawal.md)
- [items/silent-spawner-rune.md](items/silent-spawner-rune.md)
- [items/socketing.md](items/socketing.md)
- [items/spawn-range-spawner-rune.md](items/spawn-range-spawner-rune.md)
- [items/summit-spawner-upgrade-rune.md](items/summit-spawner-upgrade-rune.md)
- [items/youthful-spawner-rune.md](items/youthful-spawner-rune.md)

### loot — 7

- [loot/affix-conversion.md](loot/affix-conversion.md)
- [loot/affix-loot-injection.md](loot/affix-loot-injection.md)
- [loot/gem-entity-drops.md](loot/gem-entity-drops.md)
- [loot/gem-loot-injection.md](loot/gem-loot-injection.md)
- [loot/random-affix-item.md](loot/random-affix-item.md)
- [loot/random-gem.md](loot/random-gem.md)
- [loot/reforge-item.md](loot/reforge-item.md)

### mechanics — 13

- [mechanics/armor-attribute-caps.md](mechanics/armor-attribute-caps.md)
- [mechanics/boss-finalization.md](mechanics/boss-finalization.md)
- [mechanics/boss-suffocation-protection.md](mechanics/boss-suffocation-protection.md)
- [mechanics/elite-passenger-cloud-cleanup.md](mechanics/elite-passenger-cloud-cleanup.md)
- [mechanics/equipment-health-preservation.md](mechanics/equipment-health-preservation.md)
- [mechanics/extra-gem-bonus-registry.md](mechanics/extra-gem-bonus-registry.md)
- [mechanics/gem-case-storage.md](mechanics/gem-case-storage.md)
- [mechanics/gem-case-upgrade.md](mechanics/gem-case-upgrade.md)
- [mechanics/gem-smashing.md](mechanics/gem-smashing.md)
- [mechanics/generation-constraint-gates.md](mechanics/generation-constraint-gates.md)
- [mechanics/golem-boss-despawn.md](mechanics/golem-boss-despawn.md)
- [mechanics/loot-category-resolution.md](mechanics/loot-category-resolution.md)
- [mechanics/skeleton-crossbow.md](mechanics/skeleton-crossbow.md)

### trades — 4

- [trades/affix-trade.md](trades/affix-trade.md)
- [trades/automatic-affix-trade.md](trades/automatic-affix-trade.md)
- [trades/tiered-trade.md](trades/tiered-trade.md)
- [trades/wandering-trader-spawn.md](trades/wandering-trader-spawn.md)

### world-tiers — 5

- [world-tiers/ascent.md](world-tiers/ascent.md)
- [world-tiers/frontier.md](world-tiers/frontier.md)
- [world-tiers/haven.md](world-tiers/haven.md)
- [world-tiers/pinnacle.md](world-tiers/pinnacle.md)
- [world-tiers/summit.md](world-tiers/summit.md)

### worldgen — 4

- [worldgen/boss-dungeon-2.md](worldgen/boss-dungeon-2.md)
- [worldgen/boss-dungeon.md](worldgen/boss-dungeon.md)
- [worldgen/boss-spawner.md](worldgen/boss-spawner.md)
- [worldgen/item-frame-gems.md](worldgen/item-frame-gems.md)

## Delimitações do universo declarado

- 96 affix_loot_entries, 43 gear_sets, 36 wanderer_trades, 144 receitas próprias (141 geradas + 3 manuais), 6 loot_modifiers, 14 loot_table, 2 data_maps, 1 rarity_override, 1 purity_weights e variantes worldgen são parametrizações dos objetos/rotas e não casts independentes. Seus consumidores estão nas fichas e dossiês. 32 receitas no namespace apothic_spawners com condição neoforge:false suprimem receitas originais; não são modificadores adicionais. Tags, registries, codecs, attachments e tipos de dano execute/psychic pertencem às rotas causais documentadas. BasicGemCuttingRecipe não possui instância stock; Unnaming é apenas alteração de nome. Materiais e itens de apresentação sem comportamento independente são insumos/consumidores; as ações efetivas de melhoria, salvaging, socketing e geração têm fichas.
- Quatro torres são variantes do mesmo efeito de processador de gemas; variantes deep/surface parametrizam Features; templates decorativos e contagem de frames não são nova habilidade. Predicados de avanço, seed de reforja, roteamento e sync de payloads são fronteiras de ações existentes. Guia Patchouli, JEI, nomes, música, partículas, linking e tooltips não alteram o efeito mecânico. GameStagesCompat (57d4163754f9738b220daed734e50892f934283a) retorna true quando host ausente ou stages vazio; com host e conjunto não vazio, Inner.hasStage é stub false na fonte pinada e getStages retorna conjunto vazio. Não inferir integração funcional ao GameStages.
- Cinco Gateways (endless_invader e quatro tiered) constam na árvore 8.8.0; registro de codecs/entidade condicionado ao host gateways em Apotheosis.java. Host não declarado na modlist pinada; nenhuma ficha individual certificada nem novo objeto aplicável. [Dossiê condicional com os cinco recursos](EVIDENCE-8.9.0-SPAWNER-CHAIN-OPTIONAL-GATEWAYS.md). As dez fichas Twilight permanecem condicionais, não certificadas para o comportamento com host instalado. Se o host ou os recursos efetivos mudarem, revisar a partição antes de reutilizar o fechamento.
- Apothic Attributes, Enchanting, Spawners e addons possuem ownership próprio. Apenas consumidores e efeitos de interoperabilidade pertinentes foram seguidos; não incluir todos os objetos dos módulos externos no denominador deste provider. A proteção contra conversão de gemas em XP e a infusão Ender na AE 1.6.2 foram complementadas nas respectivas fichas. Não há registry nativo de spells, glyphs, mana, rituais ou casts observado nos registros e bootstrap da versão.

## Partição de fichas preservadas não aplicáveis

Os 262 caminhos detectados são a união disjunta de 246 ativos, dez condicionais e seis efeitos históricos. O ledger mantém os 252 certificados existentes (246 ativos e seis históricos) e não promove os dez condicionais. As linhas a seguir documentam a exclusão do **denominador aplicável**; nenhuma ficha é apagada, transferida de pasta ou declarada certificada por não aplicabilidade. A prova dos gates Twilight é individual no dossiê de reconciliação; os recursos históricos são comparados à árvore exata e o caso Spawner Chain é explicitamente um efeito adicional, não ausência do item.

| Ficha (caminho relativo) | Estado de aplicabilidade | Fundamentação |
|---|---|---|
| `affixes/boots/ability/steadfast.md` | HISTORICAL_ONLY | Recurso affixes/boots/ability/steadfast.json ausente da árvore 8.8.0, presente em 8.9.0 (blob 6dfe71cab528a10cf552222f8e56a672938d2cae). |
| `affixes/boots/ability/surefooted.md` | HISTORICAL_ONLY | Recurso affixes/boots/ability/surefooted.json ausente da árvore 8.8.0, presente em 8.9.0 (blob 6c99650d0d6960703fe16c5e3740af00d91ca289). |
| `affixes/boots/ability/unhurried.md` | HISTORICAL_ONLY | Recurso affixes/boots/ability/unhurried.json ausente da árvore 8.8.0, presente em 8.9.0 (blob 37b61efbf1a94173ec9790be5212cd29a5e3992b). |
| `affixes/weapon/attribute/nullifying.md` | HISTORICAL_ONLY | Recurso affixes/weapon/attribute/nullifying.json ausente da árvore 8.8.0, presente em 8.9.0 (blob 20132b81211306571f3875cd0a9408468704bbd8). |
| `affixes/weapon/attribute/runebreaking.md` | HISTORICAL_ONLY | Recurso affixes/weapon/attribute/runebreaking.json ausente da árvore 8.8.0, presente em 8.9.0 (blob c5590bddfa8796236ef1710a7b6cb09858c35143). |
| `gems/twilight/forest.md` | OPTIONAL_DEPENDENCY_ABSENT | Recurso gems/twilight/forest.json condicionado a twilightforest, ausente da modlist pinada; blob 2a6e74d0eaf9cecd596eeac12deb80f1a3e1c8db. |
| `gems/twilight/queen.md` | OPTIONAL_DEPENDENCY_ABSENT | Recurso gems/twilight/queen.json condicionado a twilightforest, ausente da modlist pinada; blob f646a64d349249760a40b29bd172151950c9afb6. |
| `invaders/carminite-golem-twilight.md` | OPTIONAL_DEPENDENCY_ABSENT | Recurso apothic_invaders/twilight/carminite_golem.json condicionado a twilightforest, ausente da modlist pinada; blob 6ac82f8ee0b47814d007c37256934336afc3d048. |
| `invaders/goblin-knight-twilight.md` | OPTIONAL_DEPENDENCY_ABSENT | Recurso apothic_invaders/twilight/goblin_knight.json condicionado a twilightforest, ausente da modlist pinada; blob 592b8c32f9c389086478a82b1e87abee3d48e4d5. |
| `invaders/helmet-crab-twilight.md` | OPTIONAL_DEPENDENCY_ABSENT | Recurso apothic_invaders/twilight/helmet_crab.json condicionado a twilightforest, ausente da modlist pinada; blob 998645fa9869e22af7b9a63c00a2ac43c93a3f51. |
| `invaders/kobold-twilight.md` | OPTIONAL_DEPENDENCY_ABSENT | Recurso apothic_invaders/twilight/kobold.json condicionado a twilightforest, ausente da modlist pinada; blob a5c96cd48e3f6e2fd17f1b60d1301453880f4a03. |
| `invaders/redcap-sapper-twilight.md` | OPTIONAL_DEPENDENCY_ABSENT | Recurso apothic_invaders/twilight/redcap_sapper.json condicionado a twilightforest, ausente da modlist pinada; blob 28c8cadc537ed2cc447260a84284ce15f71c1b37. |
| `invaders/redcap-twilight.md` | OPTIONAL_DEPENDENCY_ABSENT | Recurso apothic_invaders/twilight/redcap.json condicionado a twilightforest, ausente da modlist pinada; blob edead25b75b6cce957197a2cfe376f3899aa243a. |
| `invaders/skeleton-druid-twilight.md` | OPTIONAL_DEPENDENCY_ABSENT | Recurso apothic_invaders/twilight/skeleton_druid.json condicionado a twilightforest, ausente da modlist pinada; blob 02339816534427e25ba6349ea0493665fd99d5a0. |
| `invaders/skeleton-twilight.md` | OPTIONAL_DEPENDENCY_ABSENT | Recurso apothic_invaders/twilight/skeleton.json condicionado a twilightforest, ausente da modlist pinada; blob 0f65294ef7f0954edf3c64d71149be9fcaf0615b. |
| `items/spawner-chain.md` | HISTORICAL_ONLY | A identidade do insumo existe em 8.8.0 como TooltipItem; a proteção adicional contra fogo e explosão pertence à classe SpawnerChainItem de 8.9.0. |

## Revisão, validação e limites

Reprodução: `git ls-tree -r e825cd9dcb9a6fff5e163659812ff32390e343a6` na fonte oficial, enumerar oito famílias sob `src/generated/resources/data/apotheosis/`, confrontar caminhos com o mapa histórico e a tabela de gates, comparar blobs e consultar os dossiês de consumidores. Confrontar cada uma das 246 fichas listadas no ledger com o certificado individual de versão, artefato e revisão e verificar a união com as 16 fichas preservadas. O gate opt-in de partição verifica a identidade da composição pinada, evidência local, classificação total sem sobreposição e correspondência de todos os certificados ativos. Não substitui a revisão da prova técnica de cada exclusão. Os contadores de fichas detectadas permanecem multiversão (252/262); a homologação estática do escopo declarado usa 246/246. Nenhuma promessa de comportamento em datapacks não inspecionados, confirmação da cópia física, QA futura ou hook mutador: NO_MUTATION / NOT_VERIFIED / NOT_TESTED. A mudança de versão/hash, modlist/dependência pertinente, nova ficha ou prova inválida exige reavaliação; ausência de hook não é lacuna N2. CI do HEAD anterior 35b95fd: 60 checks bem-sucedidos, não aprovação automática deste fechamento.
