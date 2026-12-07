# Yielding — Apokinetics 1.0.6

**Estado:** ✅ contrato técnico estático certificado; hook mutador não verificado; QA físico não testado.

## Identidade e proveniência

- ID `apokinetics:yielding`; membro `MachineGem.YIELDING`; tipo `apotheosis:gem`; bônus/classe `apokinetics:machine`.
- Função: Produção adicional de itens. Gema de máquina, não identidade de magia, ritual ou habilidade de jogador.
- JAR SHA-exato: [evidência causal](EXACT-1.0.6-CAUSAL-EVIDENCE.md). JSON `data/apokinetics/gems/yielding.json`, SHA-256 `d65e9babf5f255501b2340e7296cb11f8d9999282b0d2cb27cf36fd9a7f63447`.
- Valores declarativos Cracked / Chipped / Flawed / Normal / Flawless / Perfect: 0.2 / 0.28 / 0.34 / 0.4 / 0.48 / 0.6. DefaultStrength de código: 0,26666666666666666. Os valores JSON não substituem o valor efetivo de configuração.

## Ativação, parâmetros e efeitos

Máquina compatível, socket ativo e gema correspondente. Valor B = bônus efetivo da gema, não o valor cru do JSON. [Settlement compartilhado e limites](MACHINE-GEMS-1.0.6.md); Rotation [documentada separadamente](rotation.md). Não há custo de mana, cast, cooldown de spell ou targeting mágico: a ativação é passiva pelo caminho da máquina.

`MachineGemRuntime.addYieldingBonus(List,ItemStack,RandomSource,double)` (`@0–170`) rejeita bônus≤0, stack vazio e, se YIELDING_STACKABLE_OUTPUTS_ONLY, maxStackSize≤1. `rollBonusCount(I,D,RandomSource)` (`@0–49`) calcula n×trunc(B)+n tentativas Bernoulli(B−trunc(B)); para B≥0 finito é n×floor(B)+Binomial(n,frac(B)). Copia item e componentes, preenche pilhas equivalentes até maxStackSize e distribui saldo por `addSplitStacks`. `addYieldingToBlockDrops`, `addDrillYieldingToBlockDrops`, `addMovingDrillYieldingToBlockDrops`, `addMovingYieldingToBlockDrops`, `addCrusherYieldingToBlockDrops` e `addContextYieldingToOutputs` são caminhos distintos observados; não assumir que compartilham a mesma política de drops sem fechar consumidores.

## Contrato técnico e fronteiras

Namespace de classes: `com.fishguy129.apokinetics`; os helpers de máquina citados ficam em `content.socket`, o config em `config.AKConfig`. Os offsets referem-se ao bytecode SHA-exato do job 145887135337. Authority da máquina e do consumo/produção permanece no provider/host Create; alterações futuras do RPG Skill Tree não estão autorizadas por esta ficha. Não atribuir o efeito automaticamente a jogador, Mastery ou perk de combate.

## Lacunas para fechamento

BlockDropsMixin, ProcessingRecipeMixin, BlockBreakingKineticBlockEntityMixin, BlockBreakingMovementBehaviourMixin e CrushingWheelControllerBlockEntityMixin: conferir os gates, paths Fortune-like e prevenção de duplicação. Confirmar limites e defaults relevantes, consumidor final, estado/persistência e validação estática de toda a cadeia. `NO_MUTATION`; hook mutador não homologado; QA física não executada.

## Produção e drops — quarta passagem

Job 145887135337: addContextYieldingToOutputs @0–32 usa ALLOW_BONUS_OUTPUTS ? contextBonus(YIELDING) : 0. addYieldingToBlockDrops @0–33 usa mesmo gate e bonus de BE; addMovingYieldingToBlockDrops @0–39 preserva lista se contexto null e, senão, usa movingContextBonus. addYieldingToDrops @0–95 devolve lista original quando B≤0 ou vazia; percorre somente entradas originais não vazias, copia, separa em pilhas e aplica addYieldingBonus a cada base. Não reprocessa a lista de bônus. addDrillYieldingToBlockDrops @0–36 e addMovingDrillYieldingToBlockDrops @0–40 têm gate e usam addFortuneLikeYieldingToDrops @0–129: copiam base; excluem do bônus tanto item igual ao bloco quebrado quanto qualquer BlockItem. A rota geral de árvore não possui essa exclusão específica. Ambos caminhos ainda respeitam YIELDING_STACKABLE_OUTPUTS_ONLY no helper de bônus.

Job 145889777709: ProcessingRecipeMixin.rollResults RETURN chama addContextYieldingToOutputs. BlockBreakingKineticBlockEntityMixin.onBlockBroken e BlockBreakingMovementBehaviourMixin.destroyBlock envolvem BlockHelper.destroyBlock, preservando operação e substituindo Consumer por callback que passa cada drop singleton e estado do bloco a addDrillYieldingToBlockDrops/addMovingDrillYieldingToBlockDrops; em seguida chama consumer original para cada stack. SawBlockEntityMixin e SawMovementBehaviourMixin envolvem destroyBlocks de TreeCutter e AbstractBlockBreakQueue, callback BiConsumer de árvore usa rota geral, sem tratar toda árvore como receita. BlockDropsMixin serializa sockets uma vez na profundidade externa, não é fonte geral de Yielding. O contexto de crusher tem prioridade e deduplicação, conforme [Precision](precision.md) e [Velocity](velocity.md). Frostwork aplica Yielding na produção e não nas sobras Precision; Momentum não deve ser assumido equivalente. Falta reconciliar todos contextos de processamento e se callbacks nativos se cruzam em pontos relevantes; sem certificação por enquanto.

## Fechamento causal — host Create 6.0.10

AKConfig.<clinit> @281–313: antiDuplication.allowBonusOutputs=true, yieldingStackableOutputsOnly=true (defaults). @2234–2496: enabled=true, strengthMultiplier=1 [0,1e6], minimum=0; Precision máximo default 0.9 [0,1], diminishingExponent=1 [1e-6,1e6]; Yielding máximo default 1e6 [0,1e6], unidade cópias adicionais esperadas. combineFinalBonuses @0–75 usa combineFinalChances com expoente 1 para chances já combinadas entre BEs; outros bônus somam com saturação e clampCombinedEffect. Valores implantados desconhecidos.

[Job 146280055411](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47712138464/job/146280055411), classes host ProcessingRecipe, RecipeApplier, BasinRecipe, CrushingWheelControllerBlockEntity. ProcessingRecipe.rollResults(RandomSource) @0–9 delega ao overload (List,RandomSource)List; o overload @0–94 itera outputs, respeita forcedResult no índice inicial e inclui apenas stacks não vazios. O Inject RETURN do provider é no overload de dois argumentos, não nos dois: um acréscimo por chamada desse overload, condicionado a contexto e configuração. RecipeApplier.applyRecipeOn(Level,ItemStack,Recipe,Z)List @0–247 chama o overload @72 por unidade da entrada de ProcessingRecipe, agrega componentes iguais até maxStackSize e adiciona crafting remainder separadamente @222–238; fallback não ProcessingRecipe @250–275 usa multipliedOutput. BasinRecipe.apply @538–816 rola resultados na fase simulada @583 e usa mesma lista na fase de consumo/aceitação real; não há nova rolagem Yielding do mesmo output nessa segunda passagem. Crusher @45–120 rola resultados nativamente por unidade, com contexto de par; remainder nativo separado @123–135. A restituição de Precision após operação não é resultado de rollResults. Frostwork/Momentum têm rotas e limites próprios nas fichas. As rotas de block drops e Fortune-like documentadas acima são separadas de rollResults; não inferir unicidade entre todos os mods externos.

MachineCompatibility default mechanical_crafter apenas Velocity/Equilibrium; no processamento de overrides @278–334 remove Yielding para spout e Precision/Yielding para item_drain. Bônus não equivale a chance global limitada a 1. rollBonusCount usa imul e iinc de int sem saturação explícita @11–41; fórmula estatística assume ausência de overflow e RNG válido. Config extrema pode produzir pilhas excessivas ou overflow, não é garantia de segurança física. O limite de slots do crusher @138–194 pode descartar resultados além da capacidade; não equiparar bônus calculado ao recebido. Persistência dos sockets pelo attachment, contexto e RNG transitórios, sem owner pessoal/mana. NO_MUTATION, QA não testada; contrato estático fechado.
