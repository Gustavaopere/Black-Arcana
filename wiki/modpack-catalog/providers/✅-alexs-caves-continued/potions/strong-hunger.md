# Strong Hunger — payload de poção

**Estado:** ✅ contrato técnico estático concluído — payload, produtor, entrega splash, duração, atribuição e liquidação alimentar comprovados. NO_MUTATION, mutating_hook=NOT_VERIFIED, physical_qa=NOT_TESTED. Não é cast nem novo MobEffect. Nome funcional derivado do ID.

## Identidade e proveniência

Alex's Caves Continued, alexscaves, versão física 1.0.10; Minecraft 1.21.1, Java 21, NeoForge 21.1.250 documental. Registries.POTION ID `alexscaves:strong_hunger`, Supplier `ACEffectRegistry.STRONG_HUNGER_POTION`. JAR alexscaves-1.1.3-neoforge+1.21.1.jar, 75,290,877 bytes, SHA-1 `830099d350b8e80860a952e8491714ff7d78d957`, SHA-256 `3e1eba33454e93e862c47b4f4cc21873fde54806bebd09f4e240f4b7670f443d`. [Evidência compartilhada](../EXACT-POTION-REGISTRY-BREWING-1.1.3.md).

com/github/alexmodguy/alexscaves/server/potion/ACEffectRegistry.<clinit>()V @298–311: nome @301, bootstrap @303 vincula `lambda$static$17()Lnet/minecraft/world/item/alchemy/Potion;`, putstatic @311. Factory Code SHA-256 `e55ff4e85f7542d91d30093bf138c11b200354fb91a7b03237a547f1eab7df68`.

## Ativação, efeitos e parâmetros

Factory cria uma MobEffectInstance do holder `MobEffects.HUNGER` @16, duração **1800 ticks (90 s a 20 TPS)** @19, amplifier **4** (nível 5). Sobrecarga (Holder,int,int) amplifier explícito @22. Constrói Potion(String,MobEffectInstance[]) sem executar efeito.

`MobEffects.<clinit>()V` @426–445 registra HungerMobEffect nocivo. `shouldApplyEffectTickThisTick(II)Z` retorna true; `applyEffectTick(LivingEntity,int)Z` verifica Player @1–4, solicita `causeFoodExhaustion(F)V` @20 com `0.005F × (amplifier+1)` @13–19; amplifier 4 ≈ 0,025 unidade de exaustão por tick elegível. `Player.causeFoodExhaustion(F)V` rejeita invulnerabilidade @4–7 e cliente @14–17, chama FoodData.addExhaustion @25; `FoodData.addExhaustion(F)V` grava min(exhaustionLevel + quantidade,40F) @2–12. Não é perda direta de foodLevel. Conversão em saturação/fome comprovada na coleta residual abaixo.

## Aquisição, condições e custo

Nenhuma receita em registerBrewing; produtor nativo localizado. `LicowitchEntity.hungerPotion()Lnet/minecraft/world/item/ItemStack;` lê STRONG_HUNGER_POTION @6, Code SHA-256 `09071125f7f27f09dcf47d4760d89b94a2b0bc019facaaa8782f18ae087ffdd0`. Censo tipado de 1.555 classes encontra esse owner e ACEffectRegistry.<clinit> @311; `RESOURCES {}` no filtro delimitado. Não prova aquisição pelo jogador ou ausência de referências externas/reflexivas; entrega nativa demonstrada abaixo. ProperBrewingRecipe.isInput(ItemStack)Z exige não nulo e ItemStack.isSameItemSameComponents; ingrediente via Ingredient.test; registry exige entrada count=1 não vazia e ingrediente não vazio. Custo e condição de receita específica NÃO VERIFICADOS; regras gerais não provam aquisição deste ID. [Descritores e âncoras](../EXACT-POTION-REGISTRY-BREWING-1.1.3.md). Mana, cargas, cooldown próprio, durabilidade, spell power: N/A na factory.

## Targeting, ownership e persistência

Payload não adquire alvo, range, AOE, projétil, owner, tipo de dano ou agendamento próprios. Aplicador usa ItemStack/PotionContents. PotionItem usa 32 ticks e solicita forEachEffect no servidor, consume(1) e tratamento de frasco; a entrega splash nativa está comprovada abaixo; não inferir parâmetros de lingering/flecha, soma de instâncias ou duração após reaplicação. Estado da instância e lifecycle pertencem à engine/aplicador/efeito. Save/reload físico, listeners externos e config efetiva não observados. [Jelly Bean](../items/jelly-bean.md) usa componentes, não comprova obtenção desta variante.

## Interoperabilidade e validação

ID e parâmetros nominais distinguem variante do efeito compartilhado. Candidatos documentais: duração, amplifier, aquisição; não mutar registry global, reaplicar efeito/custo ou creditar Mastery por factory. Consumidores relevantes comprovados; candidatos documentais adicionais: seleção da Licowitch, velocidade/inaccuracy, filtro splash, atenuação da duração e intensidade da exaustão. Não assumir um hook mutador seguro. Fail-closed.

[Run 46346260774/job 141609142583](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46346260774/job/141609142583), HEAD `f8f8aceba4e9f2b4f1195b4ff91b4ec95a9c6d53`, dois relatórios idênticos SHA-256 `6f7a33defaa06d459f16bb04883d0564ae7b360f9b0d6d78f1391484a5f885cf`, 504.457 bytes. Checkpoint inicial parcial, superado pelas coletas abaixo.

### Evidência complementar — 30/11/2026

[Run 46451900094/job 141964372407](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46451900094/job/141964372407), HEAD `4c2550cbb612311d8e22ec7968fece2eb27d83e7`, modo `--potion-vanilla-boundaries`, relatório `vanilla-boundaries.json` SHA-256 `0bdc53a89ed63270fd75db044b47bbeabdc54d4fc61c0a3bf4e5c76151dfc28b`. [Âncoras e limites](../EXACT-POTION-REGISTRY-BREWING-1.1.3.md). `PotionItem.lambda$finishUsingItem$0(Player,LivingEntity,MobEffectInstance)V` (Code SHA-256 `49c8f642f8d0a7fb72d49200bf94900c9db78f5f5c9ddbab426cb87f2c1bf435`) distingue efeito instantâneo @12–38; não instantâneo solicita `LivingEntity.addEffect(MobEffectInstance)Z` @46 e descarta o retorno @49. Solicitação não comprova aceitação. NO_MUTATION; QA física não executada.

### Limite histórico da coleta

A declaração de `FoodData.tick(Lnet/minecraft/world/entity/player/Player;)V` foi recuperada na coleta 46451900094, Code SHA-256 `5bd9b901ca6c65b1db68c6f8f6fbc135da9f15ac200bdf6b2758a2d4727b9021`, sem projeção do corpo naquele relatório. Inspeção complementar restrita a esse consumidor, ao produtor `LicowitchEntity.hungerPotion()` e aos seus callsites tipados diretos; candidatos de entrega não constituem prova de entrega. Sem promover certificado antes da evidência.

### Coleta residual — 01/12/2026

[Run 46728082884/job 142931540289](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46728082884/job/142931540289), HEAD `1b4350aa378dc7dda748f3858e50567e3f29e72a`, `final-consumers.json` SHA-256 `3b691eb67adc7f3db1ba748c6058021f8670c54320d4c386c35ff69976d29b04`, 482.119 bytes, 9 owners; [artefato 15533421265](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46728082884/artifacts/15533421265), ZIP SHA-256 `e63bf1d7b5142dc0a088924b79ce0c172543ff91bf6dcd5a27d8cca66968dd8f`. Job, sintaxe e self-test aprovados nesse HEAD.

`MobEffectInstance.tick(LivingEntity,Runnable)Z` @1–82 exige duração restante, usa tickCount para infinito ou duração para finito, consulta shouldApplyEffectTickThisTick @43, aplica @66, solicita remoção se false @77 e decrementa duração @82; hiddenEffect pode substituir detalhes @94–120. `FoodData.tick(Player)V` @17–34 desconta 4F quando exaustão >4F; se saturação >0 reduz saturação por 1, mínimo 0 @38–57; senão, exceto PEACEFUL, reduz foodLevel por 1, mínimo 0 @64–81. Uma liquidação por chamada, não por unidade de exaustão. Se foodLevel<=0, a rota de starvation @238–312 solicita 1F `DamageSources.starve()` a cada 80 ticks de timer elegível, com guardas de dificuldade/vida (vida>10 ou HARD ou vida>1 e NORMAL). Não atribuir esse dano diretamente ao projétil ou à Licowitch. A regeneração natural é um consumidor concorrente de exaustão @85–232, não efeito da poção.

`LicowitchEntity.hungerPotion()ItemStack` @0–23 inicializa cache estático se nulo, resolve supplier STRONG_HUNGER_POTION @6–9 e chama `ACEffectRegistry.createSplashPotion(Potion)ItemStack` @17, grava @20 e retorna cache. O censo tipado de 1.555 classes encontra `LicowitchAttackGoal.tick()V` @504 e `potionAttack(LivingEntity)V` @96. Em tick, alvo vivo e ausência de teleporte são guardas @157–178; seleção quando sem animação, sem ataque enfileirado, linha de visão, alternativas peppermint/hex não selecionadas, potionCooldown<=0, distância do alvo<10 e alvo sem HUNGER @365–481. Enfileira tipo 3 @485–486, updateHeldItems=false @494, copia cache à mão principal @504–510, cooldown 100 ticks @514–516. Tipo 3 e distância<10 inicia animação swing conforme mão dominante @583–624; em swing right/left tick 6 @714–756, chama potionAttack @761, reativa atualização de mão e limpa fila @769–774. Não inferir chance absoluta de seleção: depende dos ramos concorrentes e estado. `potionAttack` constrói ThrownPotion(Level,LivingEntity) com Licowitch @79–89, setItem com cache @96–99, ajusta XRot subtraindo -20F @106–113. Vetor solicitado dx=alvo.x+vx-licowitch.x, dz=alvo.z+vz-licowitch.z, dy=alvo.eyeY-1.100000023841858-licowitch.y+0.2×sqrt(dx²+dz²) @1–127; shoot(DDDFF)V @136 com velocidade 0.75F e inaccuracy 8F. Solicita spawn @221; retorno não é confirmação de inserção. Não há débito de mana ou consumo explícito de stack nesse corpo.

`ThrownPotion.onHit(HitResult)V` @6–12 rejeita cliente, lê POTION_CONTENTS @17–28, distingue water, lingering e splash @36–100; descarta @166. `applySplash(Iterable,Entity)V` @1–25 consulta LivingEntity na AABB do projétil expandida (4,2,4), filtra isAffectedByPotions @79 e distância²<16 @91–102. Fator 1 para entidade diretamente atingida; demais 1−sqrt(distância²)/4 @108–127. Para não instantâneos, vincula lambda$applySplash$1(DI)I @217, chama mapDuration @222, preserva amplifier/ambient/visible @237–250; descarta instâncias finitas com duração<=20 ticks (endsWithin @259; corpo já comprovado em run 46451900094); solicita addEffect(instance,effectSource) @271 e descarta retorno. O corpo do lambda de arredondamento, mapDuration e createSplashPotion não foram projetados na coleta residual; não presumir duração efetiva exata nem item produzido apenas pelo nome. Owner/effectSource e gravidade/dimensões genéricas do projétil permanecem fronteiras da engine, não parâmetros do payload. Sem QA física.

Pendências desse checkpoint resolvidas na coleta final abaixo. Não declarar 90s universais após impacto.

### Fechamento técnico — 01/12/2026

[Run 46738286785/job 142968094092](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46738286785/job/142968094092), HEAD `bc537d1ee5e3c289bece537699713e5ef6f5d227`, `final-consumers.json` SHA-256 `a03b06df24e8f4a8d196349b5e963eb809024a429da8de1b4d52bc725e5a47cd`, 542.228 bytes, 11 owners. [Artefato 15535778983](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46738286785/artifacts/15535778983), ZIP SHA-256 `699ca7eb792363f8b785abc99d7652d328302704bfed0f6ee80a96fb1945d12a`. Job concluído com sucesso.

`ACEffectRegistry.createSplashPotion(Potion)ItemStack` lê `Items.SPLASH_POTION` @0 e delega `ACCompat.potionStack(Item,Potion)ItemStack` @4; o helper já comprovado no registro usa `potionHolder` e `PotionContents.createItemStack`. Assim a produção nativa é uma splash potion com o payload `alexscaves:strong_hunger`, não uma poção comum nem lingering. `MobEffectInstance.mapDuration(Int2IntFunction)I` @1–31 preserva duração infinita ou zero e aplica a função @19 às demais. `ThrownPotion.lambda$applySplash$1(DI)I` @0–9 calcula `(int)(fator × duração + 0.5D)` (truncamento JVM após soma). Para duração nominal 1800 e fator não negativo, equivale ao arredondamento para inteiro mais próximo com meio para cima. Fator 1 no hit direto elegível; demais `1−d/4`, d=distância euclidiana do projétil, com d²<16 e filtro/AABB já documentados. Exemplos nominais (antes de aceitação/reaplicação): hit direto 1800 ticks, d=1 → 1350, d=2 → 900, d=3 → 450. Instância finita com duração ≤20 não é solicitada a addEffect. Amplifier permanece 4; distância reduz duração, não intensidade por tick. `Projectile.getEffectSource()Entity` @1–11 retorna `MoreObjects.firstNonNull(getOwner(),this)`; addEffect recebe essa fonte @271. A atribuição resolve para o owner quando presente, senão projétil; não presumir crédito de dano de starvation/Mastery. Em Hunger V, exaustão nominal solicitada é ≈0,025 por tick elegível; 1800 ticks sem interrupção corresponderiam a ≈45 unidades solicitadas, não perda garantida de foodLevel. `FoodData` limita e liquida exaustão como documentado acima. Não presumir duração após reaplicação, aceitação por eventos, transformação do runtime ou QA física.

Contrato estático concluído no escopo do payload e entrega nativa. Sem receita própria identificada, sem prova de aquisição pelo jogador, sem QA física ou homologação de runtime/hook. `NO_MUTATION`.


## Revalidação 1.1.3
- **Status:** Reancorado para 1.1.3 (SHA-exato verificado para classes/recursos equivalentes).
- **Evidência:** JAR 1.1.3 (`830099d350b8e80860a952e8491714ff7d78d957`). Equivalência funcional comprovada.
