# Evidência — salvaging 0.2.4.2

Apothic Compats 0.2.4.2; Minecraft 1.21.1/NeoForge 21.1.250/Java 21; JAR apothic_compats-0.2.4.2.jar, CF 8483936, SHA-1 declarado 46d3699a4af63531fe84c69fdd2623fbe71fbc75; source ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4; host Apotheosis 8.8.0 @e825cd9dcb9a6fff5e163659812ff32390e343a6.

## Universo e produtor

Árvore source completa: 75 JSONs sob src/generated/resources/data/apothic_compats/recipe/salvaging/ (12 namespaces de targets), 12 recuperados diretamente neste lote. RecipeProvider.java (src/main/java/ianm1647/apothic_compats/data, blob 49ee3e7c6587aaa1db69178ca622b327506cb552) genRecipes chama genAe2/genAether/genATM/genArs/genCataclysm/genDeepAether/genDeeperDarker/genStarlight/genMalum/genMekanism/genTwilight/genUndergarden. addSalvaging(String,String,OutputData,Item...) cria Ingredient.of(inputs), uma lista de outputs; overload addSalvaging(String,String,Ingredient,List<OutputData>) chama recipeOutput.accept(ApothicCompats.loc(path),new SalvagingRecipe(input,outputs),null,new ModLoadedCondition(mod)). Não é spell nem implementação de item alvo. Um objeto por recipe ID independente, não por input alternativo. Os demais 63 JSONs aguardam individualização.

## Host Apotheosis 8.8.0

Paths sob src/main/java/dev/shadowsoffire/apotheosis/affix/salvaging/ em e825cd9dcb9a6fff5e163659812ff32390e343a6.

- SalvagingRecipe.java blob f5289622b3cbe5cfe6fbd3bc9532afbeccd7d31b: CODEC Ingredient.CODEC_NONEMPTY input, lista OutputData outputs; STREAM_CODEC de ingredient e lista. matches(SingleRecipeInput,Level) input.test(item0). OutputData(ItemStack,int,int) CODEC min_count 0..99, max_count 1..99, stack ItemStack.CODEC; não demonstra validação cruzada min<=max. RecipeType SALVAGING; assemble/getResultItem vazios, não crafting ordinário. Todos 12 JSONs têm tipo apotheosis:salvaging e um output count 1.
- SalvagingMenu.java blob 1de600de849d6a2d3fed2d770c631929df7945e8: findMatch(Level,ItemStack) RecipeManager.getRecipesFor(SALVAGING,new SingleRecipeInput(stack),level), percorre TODOS matches, não só primeiro. getSalvageCounts(OutputData,ItemStack) inicia [min,max]; se damageable e maxDmg>0, upper=Math.max(min,Math.round(max*(maxDmg-damage)/maxDmg)). Operandos int, divisão inteira truncada antes de Math.round; não arredondar proporção real. maxDmg<=0 log warn e conserva range; não damageable conserva range. getSalvageCount usa rand.nextInt(lower,upper+1). getSalvageResults copia cada stack e seta count sorteado, inclusive zero; getBestPossibleSalvageResults usa upper. Não há gate de raridade/afixo na receita; outras receitas simultâneas podem contribuir outputs.
- SalvagingMenu possui 12 inputs maxStack1, filtro findMatch não vazio, seis outputs sem inserção manual, clickMenuButton id0 chama salvageAll, três sons. salvageAll percorre 12 slots, calcula resultados, esvazia slot, insere outputs em seis slots e entrega excedente via giveItem (drop se morto/desconectado; inventário ServerPlayer senão). removed devolve inputs no servidor; stillValid verifica bloco no servidor. Não inferir autenticação extra ou transação atômica universal.
- SalvagingTableTile.java blob 362099d36a1c7f5f1c3d0ab9c1fd25b24ba2c6e1: IItemHandler slot 0 entrada virtual (limite 1); slots 1..6 saídas; insertItem rejeita slot !=0, sorteia getSalvageResults inclusive em simulate=true, verifica todos outputs via insert simulado com skipSlots, rejeita se não couber. Em !simulate insere outputs reais; retorna stack.copyWithCount(count-1) quando aceito. Não confundir simulação com RNG estável/reserva; código tem hipótese sobre outputs distintos e retorno original se sobra em inserção real, sem rollback explícito. getStackInSlot(0) vazio, extractItem(0) vazio, isItemValid(0) findMatch não vazio. NBT output via serializeNBT/deserializeNBT, clearContent esvazia 6 slots; inputs menu transitórios. Autoridade host, não do addon.
- SalvageItem.java blob 0b4601137d25ef6290990f111bbcfa5fec59b0cc é item material de raridade host (nome e tooltip), não requisito destas receitas de item explícito.

## Registro dos targets declarados

- Ars Nouveau 5.14.0, baileyholl/Ars-Nouveau@a4070672b58183e0a59dd86f3e20ad45dda07d24; ItemsRegistry.java blob 2461ddae2e29b0bc88e49ada365bee77fd2c0e9b e LibItemNames.java blob d5723f848439c98910b3f51c61b769dd5b2df63c confirmam todos os inputs e MAGE_FIBER = magebloom_fiber.
- Cataclysm 3.33, lender544/new1.20.1@025834103d897b723de7e56b890313949606bb98; src/main/java/com/github/L_Ender/cataclysm/init/ModItems.java blob bd09b758f1e217a52a42b5207330655822cdf624 confirma cinco tools e black_steel_ingot.
- Deeper and Darker 1.4.1, KyaniteMods/DeeperAndDarker@f7ba235d078411a1165a8cac184adfe0ccc8cebe; src/main/java/com/kyanite/deeperdarker/content/DDItems.java blob a085e2f5d4ea77a961f272d6258fc825ef6c89fd confirma todos inputs e outputs.
- Malum 1.8.2, SammySemicolon/Malum-Mod@03b743a37f3eeb0cc7f4364f0730e1f135f78408; src/main/java/com/sammy/malum/registry/common/item/MalumItems.java blob 0daac41675b2cfa817770d794e24e9ce1d39b9f0 confirma todos inputs e outputs.

## Validação e limites

Recuperar JSONs por paths e blobs de cada ficha; git show nos SHAs pinados. Dados, registro alvo e consumidores comprovados em fonte, sem SHA-256, configuração/ordem de datapacks, launch ou QA físico. Nenhuma implementação de perk ou hook; NO_MUTATION, fail-closed. Receitas adicionais do host podem coincidir; não garantir rendimento total nem duplicar pipeline.

## Lote condicional AE2/Aether/Allthemodium

15 JSONs recuperados, 27/75 fichas de recipe individualizadas (12 certificadas, 15 condicionadas). Targets não localizados na modlist; não presumir registry ou presença. Restam 48.

## Lote condicional Deep Aether/Eternal Starlight/Mekanism Tools

24 JSONs recuperados, 51/75 fichas de recipe individualizadas (12 certificadas, 39 condicionadas). Targets não localizados na modlist. Restam 24.

## Lote condicional Mekanism Tools/Twilight Forest

12 JSONs recuperados, 63/75 fichas de recipe individualizadas (12 certificadas, 51 condicionadas). Targets não localizados na modlist. Restam 12.

## Lote condicional Twilight Forest/Undergarden

12 JSONs recuperados, 75/75 fichas de recipe individualizadas (12 certificadas, 63 condicionadas). Targets não localizados na modlist. Restam 0. Inventário de receitas source encerrado; não equivale a fechar universo do provider nem certificar targets ausentes.
