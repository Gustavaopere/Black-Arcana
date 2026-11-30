# Long Glowing — payload de poção

**Estado:** ⚠️ PARCIAL — payload comprovado, consumidores vanilla pendentes. NO_MUTATION, mutating_hook=NOT_VERIFIED, physical_qa=NOT_TESTED. Não é cast nem novo MobEffect. Nome funcional derivado do ID.

## Identidade e proveniência

Alex's Caves Continued, alexscaves, versão física 1.0.10; Minecraft 1.21.1, Java 21, NeoForge 21.1.250 documental. Registries.POTION ID `alexscaves:long_glowing`, Supplier `ACEffectRegistry.LONG_GLOWING_POTION`. JAR alexscaves-1.0.10-neoforge+1.21.1.jar, 75.279.314 bytes, SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`, SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`. [Evidência compartilhada](../EXACT-POTION-REGISTRY-BREWING-1.0.10.md).

com/github/alexmodguy/alexscaves/server/potion/ACEffectRegistry.<clinit>()V @234–247: nome @237, bootstrap @239 vincula `lambda$static$13()Lnet/minecraft/world/item/alchemy/Potion;`, putstatic @247. Factory Code SHA-256 `07e1d75845a707b606323247b53452bcc6f78c523b24028274da7686fedf03c2`.

## Ativação, efeitos e parâmetros

Factory cria uma MobEffectInstance do holder `MobEffects.GLOWING` @16, duração **9600 ticks (480 s a 20 TPS)** @19, amplifier **0** (nível 1). Sobrecarga (Holder,int) passa 0 @3/4 na engine. Constrói Potion(String,MobEffectInstance[]) sem executar efeito.

Holder vanilla comprovado; coeficientes e consumidores downstream GLOWING da engine exata ainda NÃO VERIFICADOS neste recorte. Nenhum dano, cura, movimento ou atributo adicional implementado pela factory.

## Aquisição, condições e custo

GLOWING_POTION + REDSTONE → LONG_GLOWING_POTION; getstatic @228/240/247 e Consumer.accept @256. ProperBrewingRecipe.isInput(ItemStack)Z exige não nulo e ItemStack.isSameItemSameComponents; ingrediente via Ingredient.test; registry exige entrada count=1 não vazia e ingrediente não vazio. Saída Items.POTION com PotionContents. Ciclo elegível 400 ticks, uma unidade fuel (20 por blaze powder), um ingrediente para até três frascos; onPotionAttemptBrew pode cancelar liquidação. [Descritores e âncoras](../EXACT-POTION-REGISTRY-BREWING-1.0.10.md). Mana, cargas, cooldown próprio, durabilidade, spell power: N/A na factory.

## Targeting, ownership e persistência

Payload não adquire alvo, range, AOE, projétil, owner, tipo de dano ou agendamento próprios. Aplicador usa ItemStack/PotionContents. PotionItem usa 32 ticks e solicita forEachEffect no servidor, consume(1) e tratamento de frasco; não inferir parâmetros de splash/lingering/flecha, soma de instâncias, duração efetiva ou owner. Estado da instância e lifecycle pertencem à engine/aplicador/efeito. Save/reload físico, listeners externos e config efetiva não observados. [Jelly Bean](../items/jelly-bean.md) usa componentes, não comprova obtenção desta variante.

## Interoperabilidade e validação

ID e parâmetros nominais distinguem variante do efeito compartilhado. Candidatos documentais: duração, amplifier, aquisição; não mutar registry global, reaplicar efeito/custo ou creditar Mastery por factory. Comprovar consumidor vanilla pertinente antes de promover o contrato; sem coeficientes presumidos. Fail-closed.

[Run 46346260774/job 141609142583](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46346260774/job/141609142583), HEAD `f8f8aceba4e9f2b4f1195b4ff91b4ec95a9c6d53`, dois relatórios idênticos SHA-256 `6f7a33defaa06d459f16bb04883d0564ae7b360f9b0d6d78f1391484a5f885cf`, 504.457 bytes. Pendente: efeito vanilla downstream. Não certificado.
