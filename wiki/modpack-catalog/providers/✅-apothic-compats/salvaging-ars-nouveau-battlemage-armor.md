# Salvaging Ars Nouveau Battlemage Armor

**✅ Contrato técnico estático delimitado — fonte e registry target pinados.**

## Identidade e proveniência

Apothic Compats 0.2.4.2; Minecraft 1.21.1/NeoForge 21.1.250/Java 21; JAR apothic_compats-0.2.4.2.jar, CF 8483936, SHA-1 declarado 46d3699a4af63531fe84c69fdd2623fbe71fbc75; source ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4; host Apotheosis 8.8.0 @e825cd9dcb9a6fff5e163659812ff32390e343a6. Recipe ID apothic_compats:salvaging/ars_nouveau/battlemage_armor; type apotheosis:salvaging; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/recipe/salvaging/ars_nouveau/battlemage_armor.json), blob 2c1d0f6f7cc7f80e2098e29d76389c7b1e41399c. RecipeProvider.addSalvaging, blob 49ee3e7c6587aaa1db69178ca622b327506cb552. Ars Nouveau 5.14.0, baileyholl/Ars-Nouveau@a4070672b58183e0a59dd86f3e20ad45dda07d24; ItemsRegistry.java blob 2461ddae2e29b0bc88e49ada365bee77fd2c0e9b e LibItemNames.java blob d5723f848439c98910b3f51c61b769dd5b2df63c confirmam todos os inputs e MAGE_FIBER = magebloom_fiber. [Evidência compartilhada](EVIDENCE-SALVAGING-0.2.4.2.md).

## Ativação, condições e targeting

Gate mod_loaded ars_nouveau. Ingredient alternativo por item: ars_nouveau:battlemage_hood, ars_nouveau:battlemage_robes, ars_nouveau:battlemage_leggings, ars_nouveau:battlemage_boots. SalvagingRecipe.matches(SingleRecipeInput,Level) usa Ingredient.test; SalvagingMenu.findMatch consulta todos matches no RecipeManager, sem requisito explícito de tier, raridade ou afixo. Uma stack item por slot de menu; automação slot 0 virtual. Não são entradas simultâneas obrigatórias.

## Efeitos, parâmetros e custos

Output único ars_nouveau:magebloom_fiber, template count 1, min_count 0, max_count 1. Para item damageable com maxDmg>0, upper=max(0, Math.round(1*(maxDmg-damage)/maxDmg)), divisão inteira Java antes do Math.round; senão upper=1. RNG nextInt(0,upper+1), inclusivo; output count pode ser zero se min 0. Custo consome item de entrada; menu processa até 12 slots e esvazia cada um, distribui seis saídas/overflow player; automação verifica capacidade, aceita uma unidade por inserção. Outros matches podem acrescentar outputs. Sem mana, cast, cooldown, charges ou dano próprios; não confundir dano de durabilidade com dano de combate.

## Grafo, estado, interoperabilidade

RecipeProvider.addSalvaging → SalvagingRecipe.CODEC/STREAM_CODEC/matches → SalvagingMenu.findMatch/getSalvageCounts/getSalvageCount/getSalvageResults → salvageAll ou SalvagingTableTile.SalvagingItemHandler.insertItem. Assinaturas/blobs e riscos de simulação/overflow em [evidência](EVIDENCE-SALVAGING-0.2.4.2.md). Estado: saída em NBT output do tile, inputs menu transitórios, owner/autoridade host, sem estado próprio. Candidatos conceituais: rendimento e durabilidade, elegibilidade de receita; não duplicar salvaging nem alterar RNG/inventário sem hook verificado.

## Validação

JSON recuperado diretamente e inputs/outputs confrontados com registry target; fonte host pinada. Sem SHA-256, datapack efetivo, launch, QA. STATIC_TECHNICAL_CATALOG_ONLY / PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
