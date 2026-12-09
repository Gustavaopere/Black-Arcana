# Loot Category Overrides — categorização de armas

**✅ Contrato técnico estático — 2.0.2.** `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`, `STATIC_TECHNICAL_CATALOG_ONLY`, `NO_MUTATION`, `NOT_VERIFIED`, `NOT_TESTED`.

## 1. Identidade e proveniência

Provider Apothic Compat (Apothic Category Compat no distribuidor), mod ID `apothic_compat`, versão 2.0.2, Minecraft 1.21.1, NeoForge 21.1.250 declarado na modlist #001, Java 21. JAR declarado `apothic_compat-2.0.2.jar`, SHA-1 físico histórico `868506b8367be2c155acde0ef186b5a3e6ba8db9`; SHA-256 informado pelo asset da release `eaee4ee2be65b95fe10ee749dc2d023b90fb63338825f5ba0b697124f42295de`. Fonte oficial imutável `Nightwielder23/apothic-category-compat@cebf69a37f8c6573fc0c0295e627f4636e7bd026`; host declarado Apotheosis 8.8.0, fonte `Shadows-of-Fire/Apotheosis@e825cd9dcb9a6fff5e163659812ff32390e343a6`. [Proveniência, inventário e reprodução](SOURCE-CATALOG-CLOSURE-2.0.2.md). Nenhuma igualdade binária fonte/JAR local é alegada.

Mecânica declarativa única: data map `apotheosis:loot_category_overrides`, registry ITEM, recurso `data/apotheosis/data_maps/item/loot_category_overrides.json`. O provider não possui registry próprio de arma nem afixo; fornece 13 entradas independentes por chave, mesmo valor e mesmo pipeline. O host mantém a identidade da categoria. Resumo interpretativo: direciona armas de terceiros ao grupo bow para a seleção nativa de afixos e bônus.

## 2. Ativação e condições

Carregamento/reload de datapacks pelo NeoForge/Apotheosis. O addon não percorre as entradas em Java e não tem callback de ataque. Na fonte 8.8.0 `LootCategory.forItem(ItemStack):LootCategory` lança UnsupportedOperationException se categorias ainda não inicializadas, retorna NONE para stack vazia e consulta `BuiltInRegistries.ITEM.getData(DataMaps.LOOT_CATEGORY_OVERRIDES, stack.getItemHolder().getKey())`. Se retorno não nulo, devolve override diretamente antes dos predicados automáticos. Sem override, usa primeira categoria aceita na lista ordenada de prioridade, ou NONE. A entrada efetivamente aplicada depende de item ID existente, data map carregado e prioridade de datapacks; valores ausentes ou substituídos não são inferidos.

## 3. Efeitos e parâmetros exatos

As 13 chaves têm valor **`apotheosis:bow`**; nenhuma outra chave/valor existe no recurso pinado. Categoria stock bow tem prioridade 1000 e grupo HAND; predicado automático BowItem/CrossbowItem é contornado pelo override. Isto altera elegibilidade, não transforma a classe da arma nem cria projétil.

| ID alvo | Valor | Condição na composição |
|---|---|---|
| `alexscaves:dreadbow` | `apotheosis:bow` | port Continued, ID runtime não verificado |
| `alexscaves:raygun` | `apotheosis:bow` | port Continued, ID runtime não verificado |
| `alexsmobs:blood_sprayer` | `apotheosis:bow` | port Continued, ID runtime não verificado |
| `alexsmobs:hemolymph_blaster` | `apotheosis:bow` | port Continued, ID runtime não verificado |
| `born_in_chaos_v1:pumpkinhandgun` | `apotheosis:bow` | mod declarado, ID runtime não verificado |
| `cataclysm:cursed_bow` | `apotheosis:bow` | mod declarado, ID runtime não verificado |
| `cataclysm:laser_gatling` | `apotheosis:bow` | mod declarado, ID runtime não verificado |
| `cataclysm:void_assault_shoulder_weapon` | `apotheosis:bow` | mod declarado, ID runtime não verificado |
| `cataclysm:wither_assault_shoulder_weapon` | `apotheosis:bow` | mod declarado, ID runtime não verificado |
| `cataclysm:wrath_of_the_desert` | `apotheosis:bow` | mod declarado, ID runtime não verificado |
| `twilightforest:block_and_chain` | `apotheosis:bow` | ausente top-level no dossiê, condicional |
| `twilightforest:cube_of_annihilation` | `apotheosis:bow` | ausente top-level no dossiê, condicional |
| `undergarden:slingshot` | `apotheosis:bow` | ausente top-level no dossiê, condicional |

## 4. Targeting, custos, fórmulas e efeitos indiretos

Chave exata do holder do item, não jogador, entidade, distância ou alvo de cast. Sem dano, tipo de dano, cura, AOE, movimento, projétil próprio, cooldown, nível, duração, chance, mana, carga ou consumo; resultado categórico único. `LootController.createLootItem(ItemStack,LootRarity,GenContext):ItemStack` consulta forItem, retorna stack sem conversão se NONE, senão delega criação com categoria. `getAvailableAffixes(ItemStack,LootRarity,AffixType):Stream<DynamicHolder<Affix>>` consulta forItem e aplica canApplyTo e isCompatibleWith; `AffixHelper.getAffixesImpl` filtra holders existentes com canApplyTo; a categoria também é consumida na seleção de bônus de gemas pelo host (ver ficha host abaixo). Nenhum afixo específico, dano ou proc é garantido pela categoria isolada: depende de item, rarity, pool, sockets e consumidores nativos. Sem duplicar eventos.

## 5. Grafo técnico

- [Recurso exato](https://github.com/Nightwielder23/apothic-category-compat/blob/cebf69a37f8c6573fc0c0295e627f4636e7bd026/src/main/resources/data/apotheosis/data_maps/item/loot_category_overrides.json) blob `3ca5eea5c95368b25293b7f7f172ad4de3f66b97`.
- [ApothicCompat.java](https://github.com/Nightwielder23/apothic-category-compat/blob/cebf69a37f8c6573fc0c0295e627f4636e7bd026/src/main/java/com/nightwielder/apothiccompat/ApothicCompat.java): somente eventos administrativos da blacklist; não há caminho Java próprio para estas entradas.
- Host [LootCategory.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/loot/LootCategory.java) blob `ad198894e7937b776f5cb21f4724fef94f4073f9`; [LootController.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/loot/LootController.java) blob `21587136a1725c66677d76e3b3906acaeaa43379`; [AffixHelper.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AffixHelper.java) blob `50ac0fa4a9fbe99f241c9b114f2703ed6f3fe3ed`. [Contrato do consumidor 8.8.0](../✅-apotheosis/mechanics/loot-category-resolution.md) documenta codec e sincronização, Gem.isValidIn/GemInstance.socketed, dados stock e prioridade.

## 6. Autoria, estado e persistência

Data map fornecido pelo addon e resolvido pelo host. Sem estado por item ou jogador escrito pelo addon, sem pacote, NBT, owner ou dano atribuído. O host sincroniza data map e registry; reload pode alterar resolução sem mudar classe do item. A configuração efetiva de datapacks e todos os IDs físicos não foram testados. Ausência de item torna a entrada condicional; não é nova habilidade nem prova de incompatibilidade.

## 7. Interoperabilidade

Ponto observável data map nativo e `LootCategory.forItem`; classificação global por registry key, não parâmetro individual de perk. Alterar valor pode mudar pools, gemas, resolução de afixos e compatibilidade, sem preservar automaticamente a causalidade do ataque. Não atribuir bow proc a projétil cujo host não o reconheça, não forçar categoria pelo tooltip, não adicionar cast paralelo. Dano, alcance, área, projétil, tempo, custos, summons, estados/mundo: N/A nesta mecânica declarativa; authority dos respectivos providers. NO_MUTATION/fail-closed, sem hook mutador verificado.

## 8. Validação

[Fechamento e reprodução](SOURCE-CATALOG-CLOSURE-2.0.2.md), [inventário histórico](DATA-MAP-AND-AFFIX-BLACKLIST.md) e [runtime](RUNTIME-AND-AUTHORITY.md). Fonte e blobs oficiais pinados, consumidor host 8.8.0 confirmado; publisher SHA-256 e SHA-1 histórico como proveniência, sem paridade binária. QA futura de nível 3: IDs dos ports, ordem de datapacks, categoria final, geração de afixos, sockets/procs e reload/sync no servidor dedicado.
