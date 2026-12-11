# Loot Category Exclusion

**✅ Contrato técnico estático delimitado**

## Identidade e proveniência

Apothic Compats 0.2.4.2; Minecraft 1.21.1, NeoForge 21.1.250, Java 21; apothic_compats-0.2.4.2.jar, CF 8483936, SHA-1 declarado 46d3699a4af63531fe84c69fdd2623fbe71fbc75; source ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4; host Apotheosis 8.8.0 @e825cd9dcb9a6fff5e163659812ff32390e343a6. Data map apotheosis:loot_category_overrides, registry ITEM, JSON blob 94a8772ac3660874b998f81a7ab7502cbe43607c. Uma regra, dois seletores apotheosis:potion_charm e #apothic_compats:curio_blacklist. [Matriz](EVIDENCE-DATA-MAPS-0.2.4.2.md).

## Ativação, condições e targeting

Ambos value apotheosis:none, replace true, sem gate de mod. Potion Charm registrado em Apoth.Items.POTION_CHARM. CURIO_BLACKLIST declarada em ModTags, sem recurso de membros na árvore source; não equivale a curios_filter ou todos Curios. Regra sobre membros resolvidos, não prova tag existente em runtime. LootCategory.forItem consulta map antes de predicados; NONE alwaysFalse, ANY, Integer.MAX_VALUE.

## Efeitos, parâmetros e custos

Override resolvido NONE retorna NONE diretamente; LootController.createLootItem(ItemStack,LootRarity,GenContext) devolve stack original; AffixLootRegistry.validateItem rejeita NONE. Exclusão de classificação/geração normal, não remoção de afixos existentes, bloqueio universal ou supressão dos efeitos Potion Charm. Sem chance, tier, dano, mana, cast, cooldown, custo próprios. replace true declarado, prioridade externa não demonstrada.

## Grafo, estado, interoperabilidade

DataMapProvider.gather → Apoth.DataMaps.LOOT_CATEGORY_OVERRIDES (ITEM, OPTIONAL_CODEC, synced true) → LootCategory.forItem(ItemStack) → LootController.createLootItem/AffixLootRegistry.validateItem. Dados recarregáveis, sem estado/caster/persistência próprios; autoridade host. Não contornar NONE ou aplicar affixes fora do pipeline.

## Validação

JSONs/blobs source e host na matriz, item registrado e mapa stock sem colisão destas chaves. Membros tag, ordem datapack, reload, launch, SHA-256 e QA não demonstrados. PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
