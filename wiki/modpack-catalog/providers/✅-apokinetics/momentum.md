# Momentum — Apokinetics 1.0.6

**Estado:** ⚠️ contrato estático parcial, sem certificação.

## Identidade e proveniência

- ID `apokinetics:momentum`; membro `MachineGem.MOMENTUM`; tipo `apotheosis:gem`; bônus/classe `apokinetics:machine`.
- Função: Processamento por esteira rápida e RPM de geradores. Gema de máquina, não identidade de magia, ritual ou habilidade de jogador.
- JAR SHA-exato: [evidência causal](EXACT-1.0.6-CAUSAL-EVIDENCE.md). JSON `data/apokinetics/gems/momentum.json`, SHA-256 `eaf897725f2756505289a8b417a5113fd554f437c759b2ae0cc618232960f080`.
- Valores declarativos Cracked / Chipped / Flawed / Normal / Flawless / Perfect: 1 / 2 / 3 / 4 / 5 / 6. DefaultStrength de código: 1 (níveis de receita). Os valores JSON não substituem o valor efetivo de configuração.

## Ativação, parâmetros e efeitos

Máquina compatível, socket ativo e gema correspondente. Valor B = bônus efetivo da gema, não o valor cru do JSON. [Settlement compartilhado e limites](MACHINE-GEMS-1.0.6.md); Rotation [documentada separadamente](rotation.md). Não há custo de mana, cast, cooldown de spell ou targeting mágico: a ativação é passiva pelo caminho da máquina.

Para receitas, `recipeLevelValue`, `maxRecipeLevel` e `wholeRecipeLevel` calculam maior nível elegível após Rotation/config, com floor(x+0,0001). Para geradores, `combinedMomentumGeneratorLevel` (`@0–49`) soma contribuições com saturação e clamp, diferentemente do máximo de receita. `uncappedMomentumGeneratorBonus(D)D` multiplica nível por MOMENTUM_GENERATOR_BONUS_PER_LEVEL com `safeMultiply`; `capMomentumGeneratorBonus(D)D` retorna 0 se ≤0, senão min(config maximum,valor). `adjustGeneratedSpeed(KineticBlockEntity,float)` preserva zero e escala por 1+cachedGeneratorBonus. Não equivale a velocidade de movimento pessoal.

## Contrato técnico e fronteiras

Namespace de classes: `com.fishguy129.apokinetics`; os helpers de máquina citados ficam em `content.socket`, o config em `config.AKConfig`. Os offsets referem-se ao bytecode SHA-exato do job 145887135337. Authority da máquina e do consumo/produção permanece no provider/host Create; alterações futuras do RPG Skill Tree não estão autorizadas por esta ficha. Não atribuir o efeito automaticamente a jogador, Mastery ou perk de combate.

## Lacunas para fechamento

MomentumProcessing e mixins de esteira/gerador: conferir receita, RPM capturado, duração, raio de busca, deduplicação e cache. Confirmar limites e defaults relevantes, consumidor final, estado/persistência e validação estática de toda a cadeia. `NO_MUTATION`; hook mutador não homologado; QA física não executada.

## Ejeção, janela e execução de receitas — segunda passagem

[Job 145889777709](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588713599/job/145889777709), blocos CLASS/BINDING do bytecode SHA-exato. `content.momentum.MomentumProcessing.requiredRpm(AKProcessingRecipe)D` @0–19 = max(MOMENTUM_MIN_SPEED,recipe.requiredRpm()), default config 32 RPM; canRunRecipe(D,I,recipe)Z @0–22 exige RPM≥limiar e nível≥requiredGemLevel. BeltInventoryMixin.apokinetics$processMomentumAtBeltExit(TransportedItemStack,CallbackInfo)V @0–24 chama shouldHandleEjectedItem; somente quando aceita chama ejectForMomentumProcessing e cancela callback original. ItemEntityMixin.apokinetics$keepMomentumStacksSeparate(CallbackInfoReturnable)V retorna false para entidade marcada; binding e segunda rota de merge precisam de verificação antes de afirmar conservação integral.

spawnMomentumEntity cria ItemEntity, define deltaMovement e pickup delay, persiste ApokineticsMomentum, ApokineticsMomentumExpires (gameTime + configuração de processamento), ApokineticsMomentumSpeed e ApokineticsMomentumLevel. Config default 80 ticks. É janela de elegibilidade, não atraso obrigatório: tickMomentumItem(ItemEntity)V @0–34 exige servidor, item não vazio e marca; @35–78 limpa marca se Momentum, sockets ou gema desabilitados; @79–102 limpa quando expires<gameTime (igual ainda válido). @103–157 lê RPM capturado e nível; somente retorna por movimento baixo quando lengthSqr<0,0064 E RPM capturado abaixo do mínimo; não confundir velocidade física da entidade com RPM. @158–227 tenta receita simples primeiro; se presente aplica por item e substitui entidade, retorna; senão tenta multi-input e substitui se retorno não nulo. replaceEntityWithOutputs lê posição, movimento e level, descarta original @17, depois spawna outputs. spawnOutputs copia stacks, movimento e pickup delay e chama addFreshEntity; sucesso físico não comprovado. Sem owner de jogador inerente a esta marca.

Multi-input coleta item primário e itens próximos em AABB inflada por config (1,65 bloco); cap 64 crafts/tick. O match e consumo de ingredientes, condições de ejeção, ausência de dupla liquidação e cálculo de bônus/caches de todos geradores ainda exigem interpretação final. A documentação da janela e consumidor resolve parte material da lacuna anterior, sem promoção de certificado.

## Ejeção e liquidação — terceira passagem SHA-exata

Job 145889777709: MomentumProcessing.canRun(Level,BeltBlockEntity)Z @0–62 exige ENABLE_MOMENTUM, Level servidor, abs(getSpeed()) >= MOMENTUM_MIN_SPEED, momentumLevel>0. firstBelt(BeltBlockEntity)BeltBlockEntity @0–14 resolve controller ou a própria BE; momentumLevel usa MachineGemEffects.level(controller,MOMENTUM). shouldHandleEjectedItem(BeltBlockEntity,TransportedItemStack)Z @0–45 exige canRun, stack não vazia e canParticipateInMomentumRecipe com RPM absoluto e nível calculado. ejectForMomentumProcessing(BeltBlockEntity,TransportedItemStack)V @0–106 preserva caso vazio; movimento = beltChainDirection × max(abs(getBeltMovementSpeed()),0,125) + (x=0, y=0,125, z=0), com vetor de três coordenadas (Y=0,125). Posição = BeltHelper.getVectorForOffset(BE,beltPosition) + normalize(movimento)×0,001 + (x=0, y=0,375, z=0), Y=0,375. Spawn recebe cópia da stack, movimento, RPM absoluto e nível; não se trata de projétil ofensivo.

collectNearbyInputs(ItemEntity)List @0–125 põe primeiro a stack real da entidade primária, depois stacks de vizinhas; AABB inflada em X/Y/Z (não distância esférica). match(AKProcessingRecipe,List)Match @0–163 usa IdentityHashMap e seleção gulosa de uma unidade por Ingredient, primeiro AvailableStack apto com count>reserva. Retorna null se falha. tryApplyMultiIngredientRecipe(ItemEntity,double,int)List @0–273 aceita primeira receita multi no RecipeManager que passa RPM/nível e consome a primária; aplica Match, remove entradas esgotadas, copia/mescla resultados e repete até cap ou ausência de match. Retorna null sem craft; caso contrário somente lista de outputs. Match.apply()V percorre reservas; AvailableStack.shrink(I)V @0–47 reduz stack e descarta ItemEntity vazia ou atualiza setItem. Não há as chamadas de Precision/Yielding vistas em Frostwork. applyRecipePerItem(ItemStack,AKProcessingRecipe)List @0–70 copia resultados por unidade em toda stack, sem cap multi.

**Risco estático observado, sem alegar reprodução física:** a rota multi não acrescenta explicitamente o saldo primário à lista de outputs ao terminar (tryApplyMultiIngredientRecipe @264–273), e replaceEntityWithOutputs descarta a entidade primária antes de spawns. Se sobra não consumida persistir (por cap ou ausência de outro ingrediente), o corpo analisado não demonstra sua restituição; registrar possível perda de insumo, não declarar conservação. ItemEntityMixin.apokinetics$keepMomentumStacksSeparate(CallbackInfoReturnable)V é Inject HEAD cancellable em isMergable; marca Momentum força false, sem prova de interceptação independente de todas as rotas de merge do host. Geradores e cache conforme [Flowing](flowing.md); Momentum usa bônus de nível, default 0,08 por nível e teto 1000000 (não percentual fixo de RPM por receita).

Ainda pendente provar conteúdo dos JSONs Momentum, evento servidor que chama tickMomentumItem e settlement do host na ejeção/merge. NO_MUTATION.

## Recursos e fronteira de ejeção — quarta passagem

[job 146198363326](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47686267830/job/146198363326): [tabela de receitas SHA-exatas](EXACT-1.0.6-CAUSAL-EVIDENCE.md#receitas-nativas-de-processamento-parâmetros-declarativos). As quatro simples têm 80 ticks: cobblestone→gravel ×1 e andesite→polished_andesite ×1 nível 2; gravel→sand ×1 nível 3; sandstone→sand ×4 nível 4. Não declaram required_rpm; o limiar global continua aplicável. As multi incluem apokinetic_shard (2 unidades, 80 ticks, 64 RPM, nível 1) e seis receitas de gemas Cracked (Conveyance, Extension, Frostwork, Impact, Rupture, Velocity), com parâmetros e insumos na tabela. Não confundir processing_time declarado com espera obrigatória: o tick observado verifica janela, RPM e nível e tenta match.

MachineGemGameplayEvents.onEntityTick(EntityTickEvent.Post)V @18 chama MomentumProcessing.tickMomentumItem(ItemEntity)V; o dump ANNOTATIONS contém SubscribeEvent. O corpo de tick já documentado contém guard servidor. A coleta filtrada de annotations não mostra a inscrição da classe no bus; não inferir registro automático sem prova adicional. Create BeltInventory.eject(TransportedItemStack)V @0–141 calcula mesmo vetor/offset de ejeção, cria ItemEntity, define pickup delay, hurtMarked e solicita addFreshEntity. O wrapper Momentum cancela esse corpo quando aceita; não deve ser somado à ejeção original. Falta conferir a remoção da stack do BeltInventory.tick e binding completo de registro de evento. O risco de saldo primário continua registrado, não corrigido neste projeto.
