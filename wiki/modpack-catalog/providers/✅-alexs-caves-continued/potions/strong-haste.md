# Strong Haste — payload de poção

**Estado:** ⚠️ PARCIAL — payload, registro e utilitários comprovados; fórmula final de mineração/atributo pendente. NO_MUTATION, mutating_hook=NOT_VERIFIED, physical_qa=NOT_TESTED. Não é cast nem novo MobEffect. Nome funcional derivado do ID.

## Identidade e proveniência

Alex's Caves Continued, alexscaves, versão física 1.0.10; Minecraft 1.21.1, Java 21, NeoForge 21.1.250 documental. Registries.POTION ID `alexscaves:strong_haste`, Supplier `ACEffectRegistry.STRONG_HASTE_POTION`. JAR alexscaves-1.0.10-neoforge+1.21.1.jar, 75.279.314 bytes, SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`, SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`. [Evidência compartilhada](../EXACT-POTION-REGISTRY-BREWING-1.0.10.md).

com/github/alexmodguy/alexscaves/server/potion/ACEffectRegistry.<clinit>()V @282–295: nome @285, bootstrap @287 vincula `lambda$static$16()Lnet/minecraft/world/item/alchemy/Potion;`, putstatic @295. Factory Code SHA-256 `cbd4a0e179b0f26d68b64ca3a557f4d8b13b697560c4c308aa990b2022222113`.

## Ativação, efeitos e parâmetros

Factory cria uma MobEffectInstance do holder `MobEffects.DIG_SPEED` @16, duração **1800 ticks (90 s a 20 TPS)** @19, amplifier **1** (nível 2). Sobrecarga (Holder,int,int) amplifier explícito @22. Constrói Potion(String,MobEffectInstance[]) sem executar efeito.

`MobEffects.<clinit>()V` @74–108 registra haste como benéfico, modificador `effect.haste` de ATTACK_SPEED, base double `0.10000000149011612`, `ADD_MULTIPLIED_TOTAL` @88–102. `MobEffectUtil.hasDigSpeed(LivingEntity)Z` retorna DIG_SPEED ou CONDUIT_POWER @1–25; `getDigSpeedAmplification(LivingEntity)I` usa máximo dos amplifiers @48, inicializando ausentes com zero. `Player.getDestroySpeed(BlockState)F` delega getDigSpeed @3. Pendente: fórmula do delegate de mineração e escala final do modificador de atributo.

## Aquisição, condições e custo

HASTE_POTION + GLOWSTONE_DUST → STRONG_HASTE_POTION; getstatic @353/365/372 e Consumer.accept @381. ProperBrewingRecipe.isInput(ItemStack)Z exige não nulo e ItemStack.isSameItemSameComponents; ingrediente via Ingredient.test; registry exige entrada count=1 não vazia e ingrediente não vazio. Saída Items.POTION com PotionContents. Ciclo elegível 400 ticks, uma unidade fuel (20 por blaze powder), um ingrediente para até três frascos; onPotionAttemptBrew pode cancelar liquidação. [Descritores e âncoras](../EXACT-POTION-REGISTRY-BREWING-1.0.10.md). Mana, cargas, cooldown próprio, durabilidade, spell power: N/A na factory.

## Targeting, ownership e persistência

Payload não adquire alvo, range, AOE, projétil, owner, tipo de dano ou agendamento próprios. Aplicador usa ItemStack/PotionContents. PotionItem usa 32 ticks e solicita forEachEffect no servidor, consume(1) e tratamento de frasco; não inferir parâmetros de splash/lingering/flecha, soma de instâncias, duração efetiva ou owner. Estado da instância e lifecycle pertencem à engine/aplicador/efeito. Save/reload físico, listeners externos e config efetiva não observados. [Jelly Bean](../items/jelly-bean.md) usa componentes, não comprova obtenção desta variante.

## Interoperabilidade e validação

ID e parâmetros nominais distinguem variante do efeito compartilhado. Candidatos documentais: duração, amplifier, aquisição; não mutar registry global, reaplicar efeito/custo ou creditar Mastery por factory. Comprovar consumidor vanilla pertinente antes de promover o contrato; sem coeficientes presumidos. Fail-closed.

[Run 46346260774/job 141609142583](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46346260774/job/141609142583), HEAD `f8f8aceba4e9f2b4f1195b4ff91b4ec95a9c6d53`, dois relatórios idênticos SHA-256 `6f7a33defaa06d459f16bb04883d0564ae7b360f9b0d6d78f1391484a5f885cf`, 504.457 bytes. Pendente: delegate getDigSpeed e escala de atributo. Não certificado.

### Evidência complementar — 30/11/2026

[Run 46451900094/job 141964372407](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46451900094/job/141964372407), HEAD `4c2550cbb612311d8e22ec7968fece2eb27d83e7`, modo `--potion-vanilla-boundaries`, relatório `vanilla-boundaries.json` SHA-256 `0bdc53a89ed63270fd75db044b47bbeabdc54d4fc61c0a3bf4e5c76151dfc28b`. [Âncoras e limites](../EXACT-POTION-REGISTRY-BREWING-1.0.10.md). `PotionItem.lambda$finishUsingItem$0(Player,LivingEntity,MobEffectInstance)V` (Code SHA-256 `49c8f642f8d0a7fb72d49200bf94900c9db78f5f5c9ddbab426cb87f2c1bf435`) distingue efeito instantâneo @12–38; não instantâneo solicita `LivingEntity.addEffect(MobEffectInstance)Z` @46 e descarta o retorno @49. Solicitação não comprova aceitação. NO_MUTATION; QA física não executada.

### Consumidor adicional do provider

Consumidor nativo adicional comprovado no mesmo JAR: `MagneticWeaponEntity.getDigSpeed(Player,BlockState,BlockPos)` consulta `MobEffectUtil.hasDigSpeed` @32–36 e `getDigSpeedAmplification` @39–55, multiplicando a velocidade intermediária por `1 + 0.2F × (amplifier efetivo + 1)`. Com Haste I isolado, fator nominal 1,2; com Haste II isolado, 1,4. Conduit Power mais forte pode prevalecer. Depois há DIG_SLOWDOWN, condições da entidade-armamento (água/chão) e `EventHooks.getBreakSpeed` @178–190, portanto não é garantia de velocidade final nem fórmula já provada do Player. [Prova já certificada](../EXACT-GALENA-GAUNTLET-DAMAGE-DIGSPEED-1.0.10.md), §5. Não reabrir o contrato Galena; reutilização estritamente limitada a este consumidor. O delegate geral do jogador e a escala de atributo continuam pendentes.
