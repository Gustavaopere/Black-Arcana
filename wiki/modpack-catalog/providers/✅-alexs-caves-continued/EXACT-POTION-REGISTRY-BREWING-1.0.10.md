# Alex's Caves Continued 1.0.10 — poções: registro e brewing

**Estado:** 12 identidades e payloads comprovados; oito contratos individuais estáticos completos, quatro parciais. Provider OPEN, NO_MUTATION, mutating_hook=NOT_VERIFIED, physical_qa=NOT_TESTED. Nenhuma nova raiz semântica.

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

Relatório Jelly Bean: PotionItem.getUseDuration(ItemStack,LivingEntity)I retorna 32 ticks; use delega startUsingInstantly; finishUsingItem(ItemStack,Level,LivingEntity)ItemStack Code 84ced975bbc503379e20acba957580ce0f79bfc920177ed60e34a3cf9b1e8c74 @38–69 lê POTION_CONTENTS no servidor, forEachEffect; @79–93 estatística e consume(1); @103–147 tratamento de frasco/material infinito/inventário; @152–155 DRINK. Lambda de settlement projetada na coleta complementar; não homologar entregas externas. [Jelly Bean](items/jelly-bean.md) consome componentes de poção, não comprova aquisição específica. Targeting, owner, colisão, persistência e políticas externas pertencem ao aplicador/efeito; payload não cria AOE ou projétil.

Seis efeitos próprios já têm contratos de consumidores/fórmulas: [Deepsight](effects/deepsight.md), [Magnetizing](effects/magnetizing.md), [Sugar Rush](effects/sugar-rush.md). Checkpoint inicial de seis payloads vanilla parciais; a coleta complementar fecha dois e delimita quatro pendências.

## Alteração do universo observado

12 campos prévios reconciliados com 12 IDs independentes POTION. Variantes selecionáveis por ID com duração/amp/receita distintos são objetos úteis para integração, não novos efeitos/casts. +12 fichas, +6 certificados, +0 raízes semânticas. Recorte 184/184 preservado; novo recorte 190/196. Provider OPEN. Não reabrir os efeitos certificados. Checkpoint inicial preservado; novo recorte 192/196 após os dois certificados adicionais.

## Consumidores vanilla — coleta complementar de 30/11/2026

[Run 46451900094/job 141964372407](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46451900094/job/141964372407), HEAD `4c2550cbb612311d8e22ec7968fece2eb27d83e7`, modo `--potion-vanilla-boundaries`, relatório `vanilla-boundaries.json` SHA-256 `0bdc53a89ed63270fd75db044b47bbeabdc54d4fc61c0a3bf4e5c76151dfc28b`. Job concluído com sucesso. [Artefato 15394443146](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46451900094/artifacts/15394443146), ZIP SHA-256 `4498f19dde98219597e2cdd8d2e46648024cd214d6f87e29a8d2e1f29cb1f015`. Projeções SEMANTIC/PUBLISHER_CONSUMERS no log; Minecraft SRG/overlay NeoForge 21.1.250, sem jogo executado.

`MobEffects.<clinit>()V` @633–652 registra `minecraft:glowing` como `MobEffect` neutro, sem modificador de atributo nessa janela. `LivingEntity.isCurrentlyGlowing()Z` no overlay NeoForge 21.1.250: no servidor, presença de GLOWING @11/14/17 retorna true; caso contrário ou no cliente, delega `Entity.isCurrentlyGlowing()` @21. `updateGlowingStatus()V` consulta o predicado @1 e shared flag 6 @6–8, escrevendo flag 6 @16–19 apenas se divergente @12. Efeito: sinalização do contorno brilhante da entidade, não iluminação de blocos, dano ou cura; amplifier não é lido pelos dois consumidores.

`MobEffects.<clinit>()V` @74–108 registra haste como benéfico, modificador `effect.haste` de ATTACK_SPEED, base double `0.10000000149011612`, `ADD_MULTIPLIED_TOTAL` @88–102. `MobEffectUtil.hasDigSpeed(LivingEntity)Z` retorna DIG_SPEED ou CONDUIT_POWER @1–25; `getDigSpeedAmplification(LivingEntity)I` usa máximo dos amplifiers @48, inicializando ausentes com zero. `Player.getDestroySpeed(BlockState)F` delega getDigSpeed @3. Pendente: fórmula do delegate de mineração e escala final do modificador de atributo.

`MobEffects.<clinit>()V` @426–445 registra HungerMobEffect nocivo. `shouldApplyEffectTickThisTick(II)Z` retorna true; `applyEffectTick(LivingEntity,int)Z` verifica Player @1–4, solicita `causeFoodExhaustion(F)V` @20 com `0.005F × (amplifier+1)` @13–19; amplifier 4 ≈ 0,025 unidade de exaustão por tick elegível. `Player.causeFoodExhaustion(F)V` rejeita invulnerabilidade @4–7 e cliente @14–17, chama FoodData.addExhaustion @25; `FoodData.addExhaustion(F)V` grava min(exhaustionLevel + quantidade,40F) @2–12. Não é perda direta de foodLevel. Conversão em saturação/fome ainda pendente.

`LicowitchEntity.hungerPotion()Lnet/minecraft/world/item/ItemStack;` lê STRONG_HUNGER_POTION @6, Code SHA-256 `09071125f7f27f09dcf47d4760d89b94a2b0bc019facaaa8782f18ae087ffdd0`. Censo tipado de 1.555 classes encontra esse owner e ACEffectRegistry.<clinit> @311; `RESOURCES {}` no filtro delimitado. Não prova aquisição pelo jogador, entrega, chance ou ausência de referências externas/reflexivas.

`PotionItem.lambda$finishUsingItem$0(Player,LivingEntity,MobEffectInstance)V` (Code SHA-256 `49c8f642f8d0a7fb72d49200bf94900c9db78f5f5c9ddbab426cb87f2c1bf435`) distingue efeito instantâneo @12–38; não instantâneo solicita `LivingEntity.addEffect(MobEffectInstance)Z` @46 e descarta o retorno @49. Solicitação não comprova aceitação.

| Método | Code SHA-256 |
|---|---|
| MobEffects.<clinit>()V | `9a80a4e242dd9ce9a7522771c169b4ce8c1486aed1a8ea4d1b1b7a10ddf3793b` |
| LivingEntity.isCurrentlyGlowing()Z | `64f1ffe6c84ab3b2671c50ca8aa908acdca6678aa11e14e3c20cfe83b9c9ef8e` |
| LivingEntity.updateGlowingStatus()V | `fdefd83eba58ccbb69faf1f2c3c0b67ccccc716d020f51e964febb137102f33d` |
| MobEffectUtil.hasDigSpeed(LivingEntity)Z | `fcd106ddf24a8cb73bdeed6eb0b8194181fdce12e64fbe72c404aeef691dee3e` |
| MobEffectUtil.getDigSpeedAmplification(LivingEntity)I | `7ae23308b38afb854c4ddebb7ac2741da29b91e0e3d28761589a29e566d1a504` |
| HungerMobEffect.applyEffectTick(LivingEntity,int)Z | `e1faeca62d18eedaa33e374d7f312293a0a5c4d0266aa4d6d7e73bdee5f81db7` |
| HungerMobEffect.shouldApplyEffectTickThisTick(II)Z | `95ef737cd8a13db65e3eb3c18e8816a5179dcbdf341309522ab00e95d5aae6d2` |
| Player.causeFoodExhaustion(F)V | `3f8c96de2412076b104c332e9a7017ab9182571154cade88c7ea8bde79e52dae` |
| FoodData.addExhaustion(F)V | `b0de8f094f5a96cbe6c3ef50d9e7e71dbe12570a4c38b721a91c2f6cac6d22af` |

Glowing e Long Glowing: contrato estático do payload concluído. Haste, Long Haste, Strong Haste e Strong Hunger continuam parciais. 8/12 payloads, 192/196 fichas observadas, +2 certificados, +0 IDs/raízes. Provider OPEN, NO_MUTATION, NOT_VERIFIED, NOT_TESTED.

## Reutilização causal e coleta residual — 01/12/2026

Consumidor nativo adicional comprovado no mesmo JAR: `MagneticWeaponEntity.getDigSpeed(Player,BlockState,BlockPos)` consulta `MobEffectUtil.hasDigSpeed` @32–36 e `getDigSpeedAmplification` @39–55, multiplicando a velocidade intermediária por `1 + 0.2F × (amplifier efetivo + 1)`. Com Haste I isolado, fator nominal 1,2; com Haste II isolado, 1,4. Conduit Power mais forte pode prevalecer. Depois há DIG_SLOWDOWN, condições da entidade-armamento (água/chão) e `EventHooks.getBreakSpeed` @178–190, portanto não é garantia de velocidade final nem fórmula já provada do Player. [Prova Galena](EXACT-GALENA-GAUNTLET-DAMAGE-DIGSPEED-1.0.10.md), §5. Não é necessário reexecutar seu auditor para reutilizar a prova existente.

O relatório anterior 46451900094 comprova declarações, mas não corpos de `Player.getDigSpeed(BlockState,BlockPos)F` (Code SHA-256 `1241a431083b23bd462bd1619a36a364d794721973bcf2acfc43f294056b1ba6`), `MobEffect.createModifiers(ILjava/util/function/BiConsumer;)V` (`de04765e95fc1487b9a58b4b89d00e038fa0cf3bad7fce31444ddbc156972fe0`), `MobEffect.addAttributeModifiers(AttributeMap,int)V` (`7948e0a71fa756076442917320b7df5714a9d8cea49a15602733d423ac448`) e `FoodData.tick(Player)V` (`5bd9b901ca6c65b1db68c6f8f6fbc135da9f15ac200bdf6b2758a2d4727b9021`). A sonda existente recebe modo isolado `--potion-final-consumers`, com pins das declarações e do produtor Licowitch, busca limitada de referências tipadas diretas e projeção dos consumidores residuais; os relatórios anteriores não mudam de escopo. Candidatos adicionais de atributos/entrega não são ABI confirmada sem saída. Sem resultado da nova execução, mantêm-se 8/12 poções, 192/196 fichas, NO_MUTATION, provider OPEN.
