# Salvaging Deeperdarker Stratus Tools

**✅ Contrato técnico estático delimitado — fonte e registry target pinados.**

## Identidade e proveniência

Apothic Compats 0.2.4.2; Minecraft 1.21.1/NeoForge 21.1.250/Java 21; JAR apothic_compats-0.2.4.2.jar, CF 8483936, SHA-1 declarado 46d3699a4af63531fe84c69fdd2623fbe71fbc75; source ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4; host Apotheosis 8.8.0 @e825cd9dcb9a6fff5e163659812ff32390e343a6. Recipe ID apothic_compats:salvaging/deeperdarker/stratus_tools; type apotheosis:salvaging; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/recipe/salvaging/deeperdarker/stratus_tools.json), blob eca108ee9374f71bec98287572c4c0afaf59f1d2. RecipeProvider.addSalvaging, blob 49ee3e7c6587aaa1db69178ca622b327506cb552. Deeper and Darker 1.4.1, KyaniteMods/DeeperAndDarker@f7ba235d078411a1165a8cac184adfe0ccc8cebe; src/main/java/com/kyanite/deeperdarker/content/DDItems.java blob a085e2f5d4ea77a961f272d6258fc825ef6c89fd confirma todos inputs e outputs. [Evidência compartilhada](EVIDENCE-SALVAGING-0.2.4.2.md).

## Ativação, condições e targeting

Gate mod_loaded deeperdarker. Ingredient alternativo por item: deeperdarker:resonarium_axe, deeperdarker:resonarium_pickaxe, deeperdarker:resonarium_shovel, deeperdarker:resonarium_sword, deeperdarker:resonarium_hoe. SalvagingRecipe.matches(SingleRecipeInput,Level) usa Ingredient.test; SalvagingMenu.findMatch consulta todos matches no RecipeManager, sem requisito explícito de tier, raridade ou afixo. Uma stack item por slot de menu; automação slot 0 virtual. Não são entradas simultâneas obrigatórias.

## Efeitos, parâmetros e custos

Output único deeperdarker:resonarium_plate, template count 1, min_count 0, max_count 2. Para item damageable com maxDmg>0, upper=max(0, Math.round(2*(maxDmg-damage)/maxDmg)), divisão inteira Java antes do Math.round; senão upper=2. RNG nextInt(0,upper+1), inclusivo; output count pode ser zero se min 0. Custo consome item de entrada; menu processa até 12 slots e esvazia cada um, distribui seis saídas/overflow player; automação verifica capacidade, aceita uma unidade por inserção. Outros matches podem acrescentar outputs. Sem mana, cast, cooldown, charges ou dano próprios; não confundir dano de durabilidade com dano de combate.

## Grafo, estado, interoperabilidade

RecipeProvider.addSalvaging → SalvagingRecipe.CODEC/STREAM_CODEC/matches → SalvagingMenu.findMatch/getSalvageCounts/getSalvageCount/getSalvageResults → salvageAll ou SalvagingTableTile.SalvagingItemHandler.insertItem. Assinaturas/blobs e riscos de simulação/overflow em [evidência](EVIDENCE-SALVAGING-0.2.4.2.md). Estado: saída em NBT output do tile, inputs menu transitórios, owner/autoridade host, sem estado próprio. Candidatos conceituais: rendimento e durabilidade, elegibilidade de receita; não duplicar salvaging nem alterar RNG/inventário sem hook verificado.

## Validação

JSON recuperado diretamente e inputs/outputs confrontados com registry target; fonte host pinada. Sem SHA-256, datapack efetivo, launch, QA. STATIC_TECHNICAL_CATALOG_ONLY / PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
