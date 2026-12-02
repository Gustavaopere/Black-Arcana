# Sugar Rush — payload de poção

**Estado:** COMPLETE_PERK_READY / STATIC_TECHNICAL_CATALOG_ONLY. NO_MUTATION, mutating_hook=NOT_VERIFIED, physical_qa=NOT_TESTED. Não é cast nem novo MobEffect. Nome funcional derivado do ID.

## Identidade e proveniência

Alex's Caves Continued, alexscaves, versão física 1.0.10; Minecraft 1.21.1, Java 21, NeoForge 21.1.250 documental. Registries.POTION ID `alexscaves:sugar_rush`, Supplier `ACEffectRegistry.SUGAR_RUSH_POTION`. JAR alexscaves-1.1.3-neoforge+1.21.1.jar, 75,290,877 bytes, SHA-1 `830099d350b8e80860a952e8491714ff7d78d957`, SHA-256 `3e1eba33454e93e862c47b4f4cc21873fde54806bebd09f4e240f4b7670f443d`. [Evidência compartilhada](../EXACT-POTION-REGISTRY-BREWING-1.1.3.md).

com/github/alexmodguy/alexscaves/server/potion/ACEffectRegistry.<clinit>()V @314–327: nome @317, bootstrap @319 vincula `lambda$static$18()Lnet/minecraft/world/item/alchemy/Potion;`, putstatic @327. Factory Code SHA-256 `6ab3d17becb7220fbe38cf0f5572a2f35b049a0d0063d2b47c7fcc27c9313132`.

## Ativação, efeitos e parâmetros

Factory cria uma MobEffectInstance do holder `ACEffectRegistry.SUGAR_RUSH` @16, duração **1800 ticks (90 s a 20 TPS)** @30, amplifier **0** (nível 1). Sobrecarga (Holder,int) passa 0 @3/4 na engine. Constrói Potion(String,MobEffectInstance[]) sem executar efeito.

Modifier MOVEMENT_SPEED 0.699999988079071 ADD_MULTIPLIED_TOTAL; CommonEvents condiciona campo temporal a Player inserido no mundo e config sugar_rush_slows_time; ceil(duration*2F), multiplier 2F, range 10D na criação. Não garante velocidade final. [Contrato individual do efeito](../effects/sugar-rush.md) contém consumidores e fórmulas. O payload não redefine esses efeitos.

## Aquisição, condições e custo

STRONG_SWIFTNESS + SWEET_TOOTH → SUGAR_RUSH_POTION; getstatic @391/406/421 e Consumer.accept @430. ProperBrewingRecipe.isInput(ItemStack)Z exige não nulo e ItemStack.isSameItemSameComponents; ingrediente via Ingredient.test; registry exige entrada count=1 não vazia e ingrediente não vazio. Saída Items.POTION com PotionContents. Ciclo elegível 400 ticks, uma unidade fuel (20 por blaze powder), um ingrediente para até três frascos; onPotionAttemptBrew pode cancelar liquidação. [Descritores e âncoras](../EXACT-POTION-REGISTRY-BREWING-1.1.3.md). Mana, cargas, cooldown próprio, durabilidade, spell power: N/A na factory.

## Targeting, ownership e persistência

Payload não adquire alvo, range, AOE, projétil, owner, tipo de dano ou agendamento próprios. Aplicador usa ItemStack/PotionContents. PotionItem usa 32 ticks e solicita forEachEffect no servidor, consume(1) e tratamento de frasco; não inferir parâmetros de splash/lingering/flecha, soma de instâncias, duração efetiva ou owner. Estado da instância e lifecycle pertencem à engine/aplicador/efeito. Save/reload físico, listeners externos e config efetiva não observados. [Jelly Bean](../items/jelly-bean.md) usa componentes, não comprova obtenção desta variante.

## Interoperabilidade e validação

ID e parâmetros nominais distinguem variante do efeito compartilhado. Candidatos documentais: duração, amplifier, aquisição; não mutar registry global, reaplicar efeito/custo ou creditar Mastery por factory. Preservar guardas e fórmulas do efeito já certificado. Fail-closed.

[Run 46346260774/job 141609142583](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46346260774/job/141609142583), HEAD `f8f8aceba4e9f2b4f1195b4ff91b4ec95a9c6d53`, dois relatórios idênticos SHA-256 `6f7a33defaa06d459f16bb04883d0564ae7b360f9b0d6d78f1391484a5f885cf`, 504.457 bytes. Certificado restrito a identidade, receita, payload e efeito próprio previamente certificado; deliverys externos, hooks e QA pendentes.


## Revalidação 1.1.3
- **Status:** Reancorado para 1.1.3 (SHA-exato verificado para classes/recursos equivalentes).
- **Evidência:** JAR 1.1.3 (`830099d350b8e80860a952e8491714ff7d78d957`). Equivalência funcional comprovada.
