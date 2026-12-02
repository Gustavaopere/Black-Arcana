# Strong Haste — payload de poção

**Estado:** ✅ contrato técnico estático concluído — payload, receita e consumidores de mineração/atributo comprovados. NO_MUTATION, mutating_hook=NOT_VERIFIED, physical_qa=NOT_TESTED. Não é cast nem novo MobEffect. Nome funcional derivado do ID.

## Identidade e proveniência

Alex's Caves Continued, alexscaves, versão física 1.0.10; Minecraft 1.21.1, Java 21, NeoForge 21.1.250 documental. Registries.POTION ID `alexscaves:strong_haste`, Supplier `ACEffectRegistry.STRONG_HASTE_POTION`. JAR alexscaves-1.1.3-neoforge+1.21.1.jar, 75,290,877 bytes, SHA-1 `830099d350b8e80860a952e8491714ff7d78d957`, SHA-256 `3e1eba33454e93e862c47b4f4cc21873fde54806bebd09f4e240f4b7670f443d`. [Evidência compartilhada](../EXACT-POTION-REGISTRY-BREWING-1.1.3.md).

com/github/alexmodguy/alexscaves/server/potion/ACEffectRegistry.<clinit>()V @282–295: nome @285, bootstrap @287 vincula `lambda$static$16()Lnet/minecraft/world/item/alchemy/Potion;`, putstatic @295. Factory Code SHA-256 `cbd4a0e179b0f26d68b64ca3a557f4d8b13b697560c4c308aa990b2022222113`.

## Ativação, efeitos e parâmetros

Factory cria uma MobEffectInstance do holder `MobEffects.DIG_SPEED` @16, duração **1800 ticks (90 s a 20 TPS)** @19, amplifier **1** (nível 2). Sobrecarga (Holder,int,int) amplifier explícito @22. Constrói Potion(String,MobEffectInstance[]) sem executar efeito.

`MobEffects.<clinit>()V` @74–108 registra haste como benéfico, modificador `effect.haste` de ATTACK_SPEED, base double `0.10000000149011612`, `ADD_MULTIPLIED_TOTAL` @88–102. `MobEffectUtil.hasDigSpeed(LivingEntity)Z` retorna DIG_SPEED ou CONDUIT_POWER @1–25; `getDigSpeedAmplification(LivingEntity)I` usa máximo dos amplifiers @48, inicializando ausentes com zero. `Player.getDestroySpeed(BlockState)F` delega getDigSpeed @3. Fórmulas e consumidores comprovados na coleta residual abaixo.

## Aquisição, condições e custo

HASTE_POTION + GLOWSTONE_DUST → STRONG_HASTE_POTION; getstatic @353/365/372 e Consumer.accept @381. ProperBrewingRecipe.isInput(ItemStack)Z exige não nulo e ItemStack.isSameItemSameComponents; ingrediente via Ingredient.test; registry exige entrada count=1 não vazia e ingrediente não vazio. Saída Items.POTION com PotionContents. Ciclo elegível 400 ticks, uma unidade fuel (20 por blaze powder), um ingrediente para até três frascos; onPotionAttemptBrew pode cancelar liquidação. [Descritores e âncoras](../EXACT-POTION-REGISTRY-BREWING-1.1.3.md). Mana, cargas, cooldown próprio, durabilidade, spell power: N/A na factory.

## Targeting, ownership e persistência

Payload não adquire alvo, range, AOE, projétil, owner, tipo de dano ou agendamento próprios. Aplicador usa ItemStack/PotionContents. PotionItem usa 32 ticks e solicita forEachEffect no servidor, consume(1) e tratamento de frasco; não inferir parâmetros de splash/lingering/flecha, soma de instâncias, duração efetiva ou owner. Estado da instância e lifecycle pertencem à engine/aplicador/efeito. Save/reload físico, listeners externos e config efetiva não observados. [Jelly Bean](../items/jelly-bean.md) usa componentes, não comprova obtenção desta variante.

## Interoperabilidade e validação

ID e parâmetros nominais distinguem variante do efeito compartilhado. Candidatos documentais: duração, amplifier, aquisição; não mutar registry global, reaplicar efeito/custo ou creditar Mastery por factory. Consumidores vanilla comprovados; não presumir resultado final de eventos externos. Fail-closed.

[Run 46346260774/job 141609142583](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46346260774/job/141609142583), HEAD `f8f8aceba4e9f2b4f1195b4ff91b4ec95a9c6d53`, dois relatórios idênticos SHA-256 `6f7a33defaa06d459f16bb04883d0564ae7b360f9b0d6d78f1391484a5f885cf`, 504.457 bytes. Checkpoint inicial parcial, superado pela coleta residual abaixo.

### Evidência complementar — 30/11/2026

[Run 46451900094/job 141964372407](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46451900094/job/141964372407), HEAD `4c2550cbb612311d8e22ec7968fece2eb27d83e7`, modo `--potion-vanilla-boundaries`, relatório `vanilla-boundaries.json` SHA-256 `0bdc53a89ed63270fd75db044b47bbeabdc54d4fc61c0a3bf4e5c76151dfc28b`. [Âncoras e limites](../EXACT-POTION-REGISTRY-BREWING-1.1.3.md). `PotionItem.lambda$finishUsingItem$0(Player,LivingEntity,MobEffectInstance)V` (Code SHA-256 `49c8f642f8d0a7fb72d49200bf94900c9db78f5f5c9ddbab426cb87f2c1bf435`) distingue efeito instantâneo @12–38; não instantâneo solicita `LivingEntity.addEffect(MobEffectInstance)Z` @46 e descarta o retorno @49. Solicitação não comprova aceitação. NO_MUTATION; QA física não executada.

### Consumidor adicional do provider

Consumidor nativo adicional comprovado no mesmo JAR: `MagneticWeaponEntity.getDigSpeed(Player,BlockState,BlockPos)` consulta `MobEffectUtil.hasDigSpeed` @32–36 e `getDigSpeedAmplification` @39–55, multiplicando a velocidade intermediária por `1 + 0.2F × (amplifier efetivo + 1)`. Com Haste I isolado, fator nominal 1,2; com Haste II isolado, 1,4. Conduit Power mais forte pode prevalecer. Depois há DIG_SLOWDOWN, condições da entidade-armamento (água/chão) e `EventHooks.getBreakSpeed` @178–190, portanto não é garantia de velocidade final nem substituto da prova do Player. [Prova já certificada](../EXACT-GALENA-GAUNTLET-DAMAGE-DIGSPEED-1.1.3.md), §5. Não reabrir o contrato Galena; reutilização estritamente limitada a este consumidor. O delegate geral do jogador e a escala de atributo foram comprovados na coleta residual abaixo.

### Fechamento técnico — 01/12/2026

`Player.getDigSpeed(BlockState,BlockPos)F` (overlay NeoForge) parte de `Inventory.getDestroySpeed` @5; se S>1, soma `MINING_EFFICIENCY` @17–24. Com `MobEffectUtil.hasDigSpeed` @27 verdadeiro, aplica S×[1+0.2F×(A+1)] @34–47, A=max dos amplifiers DIG_SPEED e CONDUIT_POWER (ausentes zero). Depois DIG_SLOWDOWN @50–117 (fatores literais 0.3F, 0.09F, 0.0027F, 0.00081F; não atribuir amplifiers específicos sem a tabela de salto); `BLOCK_BREAK_SPEED` @121–128; se olhos em água, `SUBMERGED_MINING_SPEED` @131–152; se fora do chão, divisão por 5 @155–165; retorno `EventHooks.getBreakSpeed(Player,BlockState,float,BlockPos)F` @171. Assim o fator da poção não é a velocidade efetiva garantida nem o tempo de quebra.

`MobEffect.AttributeTemplate.create(I)AttributeModifier` @1–38 usa curve quando não nula; ramo sem curve @47–63 calcula amount×(amplifier+1) @51–58. Para a sobrecarga de registro de Haste (base double `0.10000000149011612`), o modificador nominal é esse valor multiplicado pelo amplifier+1, operação `ADD_MULTIPLIED_TOTAL`, ID `effect.haste`. `MobEffect.addAttributeModifiers(AttributeMap,int)V` @46–91 ignora instância ausente, remove modifier pelo ID @71 e adiciona o novo @88–91; `createModifiers`/lambda @4–7 cria o mesmo modifier para o BiConsumer. `AttributeInstance.calculateValue()D` calcula aditivos @44, multiplicadores da base @94–95, e multiplica sequencialmente por (1+amount) para ADD_MULTIPLIED_TOTAL @143–144; sanitizeValue @162. Fator de ataque isolado aproximadamente 1,1 para Haste I e 1,2 para Haste II, sujeito a outros modificadores e limites. Não é bônus de dano por ataque.

Neste payload amplifier 1: mineração intermediária 1,4× (se A=1), ATTACK_SPEED isolado ≈1,2×. [Run 46728082884/job 142931540289](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46728082884/job/142931540289), HEAD `1b4350aa378dc7dda748f3858e50567e3f29e72a`, `final-consumers.json` SHA-256 `3b691eb67adc7f3db1ba748c6058021f8670c54320d4c386c35ff69976d29b04`, 482.119 bytes, 9 owners; [artefato 15533421265](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46728082884/artifacts/15533421265), ZIP SHA-256 `e63bf1d7b5142dc0a088924b79ce0c172543ff91bf6dcd5a27d8cca66968dd8f`. Job, sintaxe e self-test aprovados nesse HEAD. [Hashes e âncoras](../EXACT-POTION-REGISTRY-BREWING-1.1.3.md). Contrato estático de payload concluído; não homologa runtime transformado, entrega externa, mutadores ou QA física.


## Revalidação 1.1.3
- **Status:** Reancorado para 1.1.3 (SHA-exato verificado para classes/recursos equivalentes).
- **Evidência:** JAR 1.1.3 (`830099d350b8e80860a952e8491714ff7d78d957`). Equivalência funcional comprovada.
