# Strong Hunger — payload de poção

**Estado:** ⚠️ PARCIAL — payload comprovado, consumidores vanilla pendentes. NO_MUTATION, mutating_hook=NOT_VERIFIED, physical_qa=NOT_TESTED. Não é cast nem novo MobEffect. Nome funcional derivado do ID.

## Identidade e proveniência

Alex's Caves Continued, alexscaves, versão física 1.0.10; Minecraft 1.21.1, Java 21, NeoForge 21.1.250 documental. Registries.POTION ID `alexscaves:strong_hunger`, Supplier `ACEffectRegistry.STRONG_HUNGER_POTION`. JAR alexscaves-1.0.10-neoforge+1.21.1.jar, 75.279.314 bytes, SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`, SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`. [Evidência compartilhada](../EXACT-POTION-REGISTRY-BREWING-1.0.10.md).

com/github/alexmodguy/alexscaves/server/potion/ACEffectRegistry.<clinit>()V @298–311: nome @301, bootstrap @303 vincula `lambda$static$17()Lnet/minecraft/world/item/alchemy/Potion;`, putstatic @311. Factory Code SHA-256 `e55ff4e85f7542d91d30093bf138c11b200354fb91a7b03237a547f1eab7df68`.

## Ativação, efeitos e parâmetros

Factory cria uma MobEffectInstance do holder `MobEffects.HUNGER` @16, duração **1800 ticks (90 s a 20 TPS)** @19, amplifier **4** (nível 5). Sobrecarga (Holder,int,int) amplifier explícito @22. Constrói Potion(String,MobEffectInstance[]) sem executar efeito.

`MobEffects.<clinit>()V` @426–445 registra HungerMobEffect nocivo. `shouldApplyEffectTickThisTick(II)Z` retorna true; `applyEffectTick(LivingEntity,int)Z` verifica Player @1–4, solicita `causeFoodExhaustion(F)V` @20 com `0.005F × (amplifier+1)` @13–19; amplifier 4 ≈ 0,025 unidade de exaustão por tick elegível. `Player.causeFoodExhaustion(F)V` rejeita invulnerabilidade @4–7 e cliente @14–17, chama FoodData.addExhaustion @25; `FoodData.addExhaustion(F)V` grava min(exhaustionLevel + quantidade,40F) @2–12. Não é perda direta de foodLevel. Conversão em saturação/fome ainda pendente.

## Aquisição, condições e custo

Nenhuma receita em registerBrewing; produtor nativo localizado. `LicowitchEntity.hungerPotion()Lnet/minecraft/world/item/ItemStack;` lê STRONG_HUNGER_POTION @6, Code SHA-256 `09071125f7f27f09dcf47d4760d89b94a2b0bc019facaaa8782f18ae087ffdd0`. Censo tipado de 1.555 classes encontra esse owner e ACEffectRegistry.<clinit> @311; `RESOURCES {}` no filtro delimitado. Não prova aquisição pelo jogador, entrega, chance ou ausência de referências externas/reflexivas. ProperBrewingRecipe.isInput(ItemStack)Z exige não nulo e ItemStack.isSameItemSameComponents; ingrediente via Ingredient.test; registry exige entrada count=1 não vazia e ingrediente não vazio. Custo e condição de receita específica NÃO VERIFICADOS; regras gerais não provam aquisição deste ID. [Descritores e âncoras](../EXACT-POTION-REGISTRY-BREWING-1.0.10.md). Mana, cargas, cooldown próprio, durabilidade, spell power: N/A na factory.

## Targeting, ownership e persistência

Payload não adquire alvo, range, AOE, projétil, owner, tipo de dano ou agendamento próprios. Aplicador usa ItemStack/PotionContents. PotionItem usa 32 ticks e solicita forEachEffect no servidor, consume(1) e tratamento de frasco; não inferir parâmetros de splash/lingering/flecha, soma de instâncias, duração efetiva ou owner. Estado da instância e lifecycle pertencem à engine/aplicador/efeito. Save/reload físico, listeners externos e config efetiva não observados. [Jelly Bean](../items/jelly-bean.md) usa componentes, não comprova obtenção desta variante.

## Interoperabilidade e validação

ID e parâmetros nominais distinguem variante do efeito compartilhado. Candidatos documentais: duração, amplifier, aquisição; não mutar registry global, reaplicar efeito/custo ou creditar Mastery por factory. Comprovar consumidor vanilla pertinente antes de promover o contrato; sem coeficientes presumidos. Fail-closed.

[Run 46346260774/job 141609142583](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46346260774/job/141609142583), HEAD `f8f8aceba4e9f2b4f1195b4ff91b4ec95a9c6d53`, dois relatórios idênticos SHA-256 `6f7a33defaa06d459f16bb04883d0564ae7b360f9b0d6d78f1391484a5f885cf`, 504.457 bytes. Pendente: corpo/callsites relevantes de Licowitch, entrega e liquidação alimentar. Não certificado.

### Evidência complementar — 30/11/2026

[Run 46451900094/job 141964372407](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46451900094/job/141964372407), HEAD `4c2550cbb612311d8e22ec7968fece2eb27d83e7`, modo `--potion-vanilla-boundaries`, relatório `vanilla-boundaries.json` SHA-256 `0bdc53a89ed63270fd75db044b47bbeabdc54d4fc61c0a3bf4e5c76151dfc28b`. [Âncoras e limites](../EXACT-POTION-REGISTRY-BREWING-1.0.10.md). `PotionItem.lambda$finishUsingItem$0(Player,LivingEntity,MobEffectInstance)V` (Code SHA-256 `49c8f642f8d0a7fb72d49200bf94900c9db78f5f5c9ddbab426cb87f2c1bf435`) distingue efeito instantâneo @12–38; não instantâneo solicita `LivingEntity.addEffect(MobEffectInstance)Z` @46 e descarta o retorno @49. Solicitação não comprova aceitação. NO_MUTATION; QA física não executada.

### Limite da próxima coleta

A declaração de `FoodData.tick(Lnet/minecraft/world/entity/player/Player;)V` foi recuperada na coleta 46451900094, Code SHA-256 `5bd9b901ca6c65b1db68c6f8f6fbc135da9f15ac200bdf6b2758a2d4727b9021`, sem projeção do corpo naquele relatório. Inspeção complementar restrita a esse consumidor, ao produtor `LicowitchEntity.hungerPotion()` e aos seus callsites tipados diretos; candidatos de entrega não constituem prova de entrega. Sem promover certificado antes da evidência.
