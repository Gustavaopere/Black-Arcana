# Alex's Caves Continued 1.0.10 — poções: registro e brewing

**Estado:** 12 identidades e payloads comprovados; seis contratos individuais estáticos completos, seis parciais. Provider OPEN, NO_MUTATION, mutating_hook=NOT_VERIFIED, physical_qa=NOT_TESTED. Nenhuma nova raiz semântica.

## Autoridade e reprodução

[Físico/publisher](EXACT-1.0.10-ARTIFACT-AUDIT.md): alexscaves-1.0.10-neoforge+1.21.1.jar, 75.279.314 bytes, SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`, SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`. Minecraft 1.21.1, Java 21, distribuição NeoForge 21.1.250 documental. [Run 46346260774/job 141609142583](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46346260774/job/141609142583), HEAD `f8f8aceba4e9f2b4f1195b4ff91b4ec95a9c6d53`, 42/42 workflows aprovados. Modo --potion-registry-only: dois relatórios idênticos, 504.457 bytes, SHA-256 `6f7a33defaa06d459f16bb04883d0564ae7b360f9b0d6d78f1391484a5f885cf`, 10 owners, 46 projeções. O Jelly Bean preservou o relatório de 1.092.513 bytes SHA-256 9c678d559a86e6120c609f014e743b03c93a54c0a15c8c62b73c887af557de52. Logs SEMANTIC/REGISTRY_METADATA. Reproduzir via [sonda](../../../../docs/qa/alexscaves_1010_jelly_bean_potion_probe.py) e [workflow](../../../../.github/workflows/alexscaves-1010-jelly-bean-potion.yml). Sem execução do jogo.

## Registro e parâmetros

ACEffectRegistry (com/github/alexmodguy/alexscaves/server/potion), SHA-256 f60c1a6704c39eecace6522db8a36ed3219ed13a329f0c56c368737533c51d82. <clinit>()V Code `07684ec42fb9645fab2ef6639caea97850a4a518b703baf3ebfd2ddef7ac46ce`: DeferredRegister.create(Registries.POTION,"alexscaves") @11–19, separado de MOB_EFFECT @0–8. Cada grupo vincula nome, bootstrap Supplier, register e campo. Todas as factories ()Lnet/minecraft/world/item/alchemy/Potion; criam array de uma MobEffectInstance. Potion(String,MobEffectInstance[]) grava name @13 e List.of(array) @18/21; getEffects retorna campo @1. ACCompat.effect(MobEffect)Holder usa BuiltInRegistries.MOB_EFFECT.wrapAsHolder @0/4; vanilla usa holder direto.

| ID POTION | Campo | Factory | Ticks | Amplifier | Holder |
|---|---|---|---:|---:|---|
| [alexscaves:deepsight](potions/deepsight.md) | DEEPSIGHT_POTION | lambda$static$10 | 3600 | 0 | ACEffectRegistry.DEEPSIGHT |
| [alexscaves:glowing](potions/glowing.md) | GLOWING_POTION | lambda$static$12 | 3600 | 0 | MobEffects.GLOWING |
| [alexscaves:haste](potions/haste.md) | HASTE_POTION | lambda$static$14 | 3600 | 0 | MobEffects.DIG_SPEED |
| [alexscaves:long_deepsight](potions/long-deepsight.md) | LONG_DEEPSIGHT_POTION | lambda$static$11 | 9600 | 0 | ACEffectRegistry.DEEPSIGHT |
| [alexscaves:long_glowing](potions/long-glowing.md) | LONG_GLOWING_POTION | lambda$static$13 | 9600 | 0 | MobEffects.GLOWING |
| [alexscaves:long_haste](potions/long-haste.md) | LONG_HASTE_POTION | lambda$static$15 | 9600 | 0 | MobEffects.DIG_SPEED |
| [alexscaves:long_magnetizing](potions/long-magnetizing.md) | LONG_MAGNETIZING_POTION | lambda$static$9 | 9600 | 0 | ACEffectRegistry.MAGNETIZING |
| [alexscaves:long_sugar_rush](potions/long-sugar-rush.md) | LONG_SUGAR_RUSH_POTION | lambda$static$19 | 3600 | 0 | ACEffectRegistry.SUGAR_RUSH |
| [alexscaves:magnetizing](potions/magnetizing.md) | MAGNETIZING_POTION | lambda$static$8 | 3600 | 0 | ACEffectRegistry.MAGNETIZING |
| [alexscaves:strong_haste](potions/strong-haste.md) | STRONG_HASTE_POTION | lambda$static$16 | 1800 | 1 | MobEffects.DIG_SPEED |
| [alexscaves:strong_hunger](potions/strong-hunger.md) | STRONG_HUNGER_POTION | lambda$static$17 | 1800 | 4 | MobEffects.HUNGER |
| [alexscaves:sugar_rush](potions/sugar-rush.md) | SUGAR_RUSH_POTION | lambda$static$18 | 1800 | 0 | ACEffectRegistry.SUGAR_RUSH |

MobEffectInstance(Holder,int) Code 06a69552697053160dd15a4a46255187e61416a95e4cb00e7229ec8849852e06 passa amplifier zero @3/4 para (Holder,int,int). Construtor final grava duration @29, clamp amplifier 0..255 @34–41, ambient/visible/showIcon @47/53/59, hiddenEffect @65, fillEffectCures @85. Duração nominal, não garantia sob reaplicação, splash, lingering, flecha ou TPS variável.

## Brewing

AlexsCaves.registerBrewingRecipes(Lnet/neoforged/neoforge/event/brewing/RegisterBrewingRecipesEvent;)V Code d8ebce1d1a630e56bb95b07fc7f4a825410c037f7c826840cd1077cc3fe5e354: getBuilder @1, requireNonNull @5, bootstrap @9 vincula PotionBrewing$Builder.addRecipe(IBrewingRecipe)V, ACEffectRegistry.registerBrewing @14. registerBrewing(Ljava/util/function/Consumer;)V Code `57299bc5aa4454ad9e5c8bfac1108e9ab44af97024b673f3fa219273abfc0184`, 474 bytes, 11 Consumer.accept. createPotion(Supplier)ItemStack @1/9 resolve Supplier e chama createPotion(Potion)ItemStack @0/4 (Items.POTION, ACCompat.potionStack). ACCompat.potionStack(Item,Potion)ItemStack @2/5 usa potionHolder (BuiltInRegistries.POTION.wrapAsHolder @0/4) e PotionContents.createItemStack.

| Entrada | Ingrediente (campo) | Saída | getstatic entrada/ingrediente/saída → accept |
|---|---|---|---|
| AWKWARD | FERROUSLIME_BALL | MAGNETIZING_POTION | @5/20/35 → @44 |
| MAGNETIZING_POTION | REDSTONE | LONG_MAGNETIZING_POTION | @54/66/73 → @82 |
| AWKWARD | LANTERNFISH | DEEPSIGHT_POTION | @92/107/122 → @131 |
| DEEPSIGHT_POTION | REDSTONE | LONG_DEEPSIGHT_POTION | @141/153/160 → @169 |
| AWKWARD | BIOLUMINESSCENCE | GLOWING_POTION | @179/194/209 → @218 |
| GLOWING_POTION | REDSTONE | LONG_GLOWING_POTION | @228/240/247 → @256 |
| AWKWARD | CORRODENT_TEETH | HASTE_POTION | @266/281/296 → @305 |
| HASTE_POTION | REDSTONE | LONG_HASTE_POTION | @315/327/334 → @343 |
| HASTE_POTION | GLOWSTONE_DUST | STRONG_HASTE_POTION | @353/365/372 → @381 |
| STRONG_SWIFTNESS | SWEET_TOOTH | SUGAR_RUSH_POTION | @391/406/421 → @430 |
| SUGAR_RUSH_POTION | REDSTONE | LONG_SUGAR_RUSH_POTION | @440/452/459 → @468 |

Strong Hunger não aparece em registerBrewing. Ausência de receita nesta rota não prova inacessibilidade, outros produtores/recursos pendentes.

ProperBrewingRecipe SHA-256 e10fb81be98d1089bd41166840bb7e87e226931b514f85b5d0d09f38b8682420. Construtor (ItemStack,Ingredient,ItemStack)V @8–22 passa Ingredient.of(item), ingrediente e saída para BrewingRecipe; salva template. isInput(ItemStack)Z @1/5/9/12–20 rejeita null e exige ACCompat.sameItemSameData, que delega ItemStack.isSameItemSameComponents @2. BrewingRecipe.getOutput(ItemStack,ItemStack)ItemStack @2/10/17/20/26 exige isInput e isIngredient (Ingredient.test); cópia de saída ou EMPTY. BrewingRecipeRegistry.getOutput @1–26 exige entrada não vazia count 1, ingrediente não vazio; @31–85 primeira saída não vazia. PotionBrewing.mix @10–26 consulta registry antes do fallback vanilla; hasMix @1–13 consulta hasOutput.

BrewingStandBlockEntity.serverTick(Level,BlockPos,BlockState,BrewingStandBlockEntity)V: fuel<=0 e BLAZE_POWDER no slot 4 → fuel=20 @32–34 e shrink(1) @39–40; ciclo elegível fuel>0 decrementa @185–190, brewTime=400 @194–197 e guarda ingrediente. isBrewable(PotionBrewing,NonNullList)Z valida slot 3 e até três frascos. doBrew(Level,BlockPos,NonNullList)V @1–8 permite cancelamento EventHooks.onPotionAttemptBrew; mix slots 0..2 @23–57, onPotionBrewed @61, shrink(1) ingrediente @79 ou @121, restante/drop @65–127. Custo por ciclo; cancelamento não prova reembolso de fuel. Sem mana/cooldown próprio. 400 ticks=20s a 20 TPS nominal.

## Aplicação e fronteiras

Relatório Jelly Bean: PotionItem.getUseDuration(ItemStack,LivingEntity)I retorna 32 ticks; use delega startUsingInstantly; finishUsingItem(ItemStack,Level,LivingEntity)ItemStack Code 84ced975bbc503379e20acba957580ce0f79bfc920177ed60e34a3cf9b1e8c74 @38–69 lê POTION_CONTENTS no servidor, forEachEffect; @79–93 estatística e consume(1); @103–147 tratamento de frasco/material infinito/inventário; @152–155 DRINK. Lambda de settlement de PotionItem não projetada neste recorte; não homologar deliverys externos. [Jelly Bean](items/jelly-bean.md) consome componentes de poção, não comprova aquisição específica. Targeting, owner, colisão, persistência e políticas externas pertencem ao aplicador/efeito; payload não cria AOE ou projétil.

Seis efeitos próprios já têm contratos de consumidores/fórmulas: [Deepsight](effects/deepsight.md), [Magnetizing](effects/magnetizing.md), [Sugar Rush](effects/sugar-rush.md). Seis payloads vanilla: falta comprovação downstream exata de GLOWING, DIG_SPEED, HUNGER; não presumir coeficientes. Strong Hunger também requer censo limitado dos produtores/recursos.

## Alteração do universo observado

12 campos prévios reconciliados com 12 IDs independentes POTION. Variantes selecionáveis por ID com duração/amp/receita distintos são objetos úteis para integração, não novos efeitos/casts. +12 fichas, +6 certificados, +0 raízes semânticas. Recorte 184/184 preservado; novo recorte 190/196. Provider OPEN. Não reabrir os efeitos certificados. Próximo: seis payloads vanilla parciais em ordem alfabética.
