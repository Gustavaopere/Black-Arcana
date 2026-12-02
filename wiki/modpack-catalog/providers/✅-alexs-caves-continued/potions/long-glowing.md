# Long Glowing — payload de poção

**Estado:** ✅ contrato técnico estático concluído — payload, receita e consumidor vanilla comprovados. NO_MUTATION, mutating_hook=NOT_VERIFIED, physical_qa=NOT_TESTED. Não é cast nem novo MobEffect. Nome funcional derivado do ID.

## Identidade e proveniência

Alex's Caves Continued, alexscaves, versão física 1.0.10; Minecraft 1.21.1, Java 21, NeoForge 21.1.250 documental. Registries.POTION ID `alexscaves:long_glowing`, Supplier `ACEffectRegistry.LONG_GLOWING_POTION`. JAR alexscaves-1.1.3-neoforge+1.21.1.jar, 75,290,877 bytes, SHA-1 `830099d350b8e80860a952e8491714ff7d78d957`, SHA-256 `3e1eba33454e93e862c47b4f4cc21873fde54806bebd09f4e240f4b7670f443d`. [Evidência compartilhada](../EXACT-POTION-REGISTRY-BREWING-1.1.3.md).

com/github/alexmodguy/alexscaves/server/potion/ACEffectRegistry.<clinit>()V @234–247: nome @237, bootstrap @239 vincula `lambda$static$13()Lnet/minecraft/world/item/alchemy/Potion;`, putstatic @247. Factory Code SHA-256 `07e1d75845a707b606323247b53452bcc6f78c523b24028274da7686fedf03c2`.

## Ativação, efeitos e parâmetros

Factory cria uma MobEffectInstance do holder `MobEffects.GLOWING` @16, duração **9600 ticks (480 s a 20 TPS)** @19, amplifier **0** (nível 1). Sobrecarga (Holder,int) passa 0 @3/4 na engine. Constrói Potion(String,MobEffectInstance[]) sem executar efeito.

`MobEffects.<clinit>()V` @633–652 registra `minecraft:glowing` como `MobEffect` neutro, sem modificador de atributo nessa janela. `LivingEntity.isCurrentlyGlowing()Z` no overlay NeoForge 21.1.250: no servidor, presença de GLOWING @11/14/17 retorna true; caso contrário ou no cliente, delega `Entity.isCurrentlyGlowing()` @21. `updateGlowingStatus()V` consulta o predicado @1 e shared flag 6 @6–8, escrevendo flag 6 @16–19 apenas se divergente @12. Efeito: sinalização do contorno brilhante da entidade, não iluminação de blocos, dano ou cura; amplifier não é lido pelos dois consumidores.

## Aquisição, condições e custo

GLOWING_POTION + REDSTONE → LONG_GLOWING_POTION; getstatic @228/240/247 e Consumer.accept @256. ProperBrewingRecipe.isInput(ItemStack)Z exige não nulo e ItemStack.isSameItemSameComponents; ingrediente via Ingredient.test; registry exige entrada count=1 não vazia e ingrediente não vazio. Saída Items.POTION com PotionContents. Ciclo elegível 400 ticks, uma unidade fuel (20 por blaze powder), um ingrediente para até três frascos; onPotionAttemptBrew pode cancelar liquidação. [Descritores e âncoras](../EXACT-POTION-REGISTRY-BREWING-1.1.3.md). Mana, cargas, cooldown próprio, durabilidade, spell power: N/A na factory.

## Targeting, ownership e persistência

Payload não adquire alvo, range, AOE, projétil, owner, tipo de dano ou agendamento próprios. Aplicador usa ItemStack/PotionContents. PotionItem usa 32 ticks e solicita forEachEffect no servidor, consume(1) e tratamento de frasco; não inferir parâmetros de splash/lingering/flecha, soma de instâncias, duração efetiva ou owner. Estado da instância e lifecycle pertencem à engine/aplicador/efeito. Save/reload físico, listeners externos e config efetiva não observados. [Jelly Bean](../items/jelly-bean.md) usa componentes, não comprova obtenção desta variante.

## Interoperabilidade e validação

ID e parâmetros nominais distinguem variante do efeito compartilhado. Candidatos documentais: duração, amplifier, aquisição; não mutar registry global, reaplicar efeito/custo ou creditar Mastery por factory. Consumidor vanilla comprovado; respeitar a instância e não duplicar aplicação. Fail-closed.

[Run 46346260774/job 141609142583](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46346260774/job/141609142583), HEAD `f8f8aceba4e9f2b4f1195b4ff91b4ec95a9c6d53`, dois relatórios idênticos SHA-256 `6f7a33defaa06d459f16bb04883d0564ae7b360f9b0d6d78f1391484a5f885cf`, 504.457 bytes. Contrato estático certificado no escopo do payload, sem homologação de aplicadores externos ou QA física.

### Evidência complementar — 30/11/2026

[Run 46451900094/job 141964372407](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46451900094/job/141964372407), HEAD `4c2550cbb612311d8e22ec7968fece2eb27d83e7`, modo `--potion-vanilla-boundaries`, relatório `vanilla-boundaries.json` SHA-256 `0bdc53a89ed63270fd75db044b47bbeabdc54d4fc61c0a3bf4e5c76151dfc28b`. [Âncoras e limites](../EXACT-POTION-REGISTRY-BREWING-1.1.3.md). `PotionItem.lambda$finishUsingItem$0(Player,LivingEntity,MobEffectInstance)V` (Code SHA-256 `49c8f642f8d0a7fb72d49200bf94900c9db78f5f5c9ddbab426cb87f2c1bf435`) distingue efeito instantâneo @12–38; não instantâneo solicita `LivingEntity.addEffect(MobEffectInstance)Z` @46 e descarta o retorno @49. Solicitação não comprova aceitação. NO_MUTATION; QA física não executada.


## Revalidação 1.1.3
- **Status:** Reancorado para 1.1.3 (SHA-exato verificado para classes/recursos equivalentes).
- **Evidência:** JAR 1.1.3 (`830099d350b8e80860a952e8491714ff7d78d957`). Equivalência funcional comprovada.
