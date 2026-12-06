# Precision — Apokinetics 1.0.6

**Estado:** ⚠️ contrato estático parcial, sem certificação.

## Identidade e proveniência

- ID `apokinetics:precision`; membro `MachineGem.PRECISION`; tipo `apotheosis:gem`; bônus/classe `apokinetics:machine`.
- Função: Preservação probabilística de insumos. Gema de máquina, não identidade de magia, ritual ou habilidade de jogador.
- JAR SHA-exato: [evidência causal](EXACT-1.0.6-CAUSAL-EVIDENCE.md). JSON `data/apokinetics/gems/precision.json`, SHA-256 `65814dec23a249e0d6c4f9eb66ad76fec5ffeda876f543939dea0175b915bc93`.
- Valores declarativos Cracked / Chipped / Flawed / Normal / Flawless / Perfect: 0.15 / 0.21 / 0.255 / 0.3 / 0.36 / 0.45. DefaultStrength de código: 0,2. Os valores JSON não substituem o valor efetivo de configuração.

## Ativação, parâmetros e efeitos

Máquina compatível, socket ativo e gema correspondente. Valor B = bônus efetivo da gema, não o valor cru do JSON. [Settlement compartilhado e limites](MACHINE-GEMS-1.0.6.md); Rotation [documentada separadamente](rotation.md). Não há custo de mana, cast, cooldown de spell ou targeting mágico: a ativação é passiva pelo caminho da máquina.

`GemChanceMath.combineContributions(Iterable,DDD)D` (`@0–167`) limita máximo M a [0,1], mínimo m a [0,M], expoente e positivo finito (fallback 1); ignora contribuições não positivas/não finitas; sem contribuição ou M≤0 retorna 0, senão `max(m,min(M,M×(1−produto((1−min(1,b_i/M))^e))))`. `MachineGemRuntime.shouldPreserveInput` requer ALLOW_BONUS_OUTPUTS e insumo preservável. `isPreservableInput` (`@0–30`) rejeita null, vazio, item com crafting remaining item ou damageable. `rollChance` (`@0–32`) rejeita RNG nulo, aceita B≥1, senão B>0 e random.nextDouble()<B. `preservedInputRemainder(D,ItemStack,I,RandomSource)` (`@0–94`) faz uma tentativa por unidade de min(count,requested), retorna EMPTY ou cópia com count preservado. Preservação é retorno de insumo, não criação indiscriminada de outputs.

## Contrato técnico e fronteiras

Namespace de classes: `com.fishguy129.apokinetics`; os helpers de máquina citados ficam em `content.socket`, o config em `config.AKConfig`. Os offsets referem-se ao bytecode SHA-exato do job 145887135337. Authority da máquina e do consumo/produção permanece no provider/host Create; alterações futuras do RPG Skill Tree não estão autorizadas por esta ficha. Não atribuir o efeito automaticamente a jogador, Mastery ou perk de combate.

## Lacunas para fechamento

BasinRecipeMixin, ProcessingRecipeMixin, BeltDeployerCallbacksMixin, GenericItemFillingMixin, CrushingWheelControllerBlockEntityMixin: confirmar settlement, conservação e fronteiras anti-dupe. Confirmar limites e defaults relevantes, consumidor final, estado/persistência e validação estática de toda a cadeia. `NO_MUTATION`; hook mutador não homologado; QA física não executada.

## Settlement de contexto e consumidores verificados — quarta passagem

MachineGemRuntime.contextBonus(MachineGem)D @0–166: prioridade ao topo da pilha CRUSHER_PROCESSING_CONTEXT (par de rodas); caso contrário PROCESSING_CONTEXT, deduplicação por identidade de BE e combineFinalBonuses, zero se contexto vazio. Não somar as duas pilhas. shouldPreserveContextResource(RandomSource)Z @0–37 exige ALLOW_BONUS_OUTPUTS, RNG não nulo e rollChance(contextual Precision). Trata uma operação de fluido inteira, diferente da rolagem por unidade de item.

Job 145889777709: BasinOperatingBlockEntityMixin envolve processamento e restaura contexto em saída normal/excepcional; BasinRecipeMixin.wrapAvailableItems delega a BasinPrecision.wrapItems (corpo ainda requerido); preserveConsumedFluid envolve FluidStack.shrink, não chama shrink quando roll bem-sucedido, sem Level executa shrink normal. GenericItemFillingMixin e FillingBySpoutMixin envolvem shrink de fluido via shouldPreserveContextResource. FanProcessingMixin retorna resto preservado junto aos outputs, em Frostwork solto delega diretamente à rota específica para não reaplicar a preservação; transportado usa wrapper do processamento simples. CrushingWheelControllerBlockEntityMixin.applyRecipe WrapMethod require=0 expect=1 calcula preservedCrusherInputRemainder antes da operação e armazena depois, restaura pilha em finally; par deduplicado e eficácia conforme [Velocity](velocity.md). Millstone, SawBlockEntity, MechanicalPress e BeltDeployerCallbacks têm wrappers e flags próprios, ainda não presumir equivalência de settlement entre eles. Mechanical Crafter não aceita Precision na matriz default (não equivale a bloqueio de todo override configurável).

Próxima evidência necessária: corpo de BasinPrecision, settlement específico das quatro máquinas acima, limites efetivos e interação com Yielding. O risco de duplicação é documentado, não foi testado fisicamente.

## Basin: extração simulada versus consumo real — quinta passagem

[job 146198363326](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47686267830/job/146198363326), CLASS content.recipe.BasinPrecision e BasinPrecision$PrecisionItemHandler. wrapItems(IItemHandler,BasinBlockEntity,boolean)IItemHandler @0–32 retorna delegate se basin null, boolean true, Level null ou ausência de contexto; caso contrário cria wrapper. extractItem(IIZ)ItemStack @0–26 delega diretamente se simulate=true ou Level null. @27–39 simula extração com o mesmo slot e quantidade; @41–77 se resultado não vazio, sem crafting remaining item e shouldPreserveContextInput(stack,level.random) retorna true, devolve a stack simulada sem extrair realmente. Caso contrário @78–90 chama extração real. Portanto nesta rota há uma rolagem por chamada de extração/stack, não a distribuição por unidade usada por preservedInputRemainder. O resultado do delegate limita quantidade; getSlots, getStackInSlot, insertItem, getSlotLimit e isItemValid são delegados sem alteração. O boolean de wrapItems precisa ser associado ao argumento do host (não confundir automaticamente com simulate de extractItem). O wrapper não insere uma segunda stack de bônus. Consumidores de Millstone/Saw/Press/Deployer e interação completa com Yielding ainda pendentes; manter parcial.

## Settlement específico — sexta passagem

Job 145889777709. MillstoneBlockEntityMixin salva depth, instala BE, rola shouldPreserveInput no slot 0 se Level presente @0–49; chama operação e limpa flag/restaura depth normal/exceção @52–89. skipRemainderForPreservedInput chama getCraftingRemainingItem e devolve EMPTY se flag; preserveInput passa shrink(0) se preservado. SawBlockEntityMixin.withProcessingContext @0–187 exclui PackageItem e Level nulo, calcula sobra por unidade antes da operação; depois, se sobra não vazia E slot 0 vazio, insere no primeiro slot vazio. Sem slot disponível não há restituição adicional; limpa sobra e contexto inclusive em exceção. MechanicalPressBlockEntityMixin envolve tryProcessInBasin/World/OnBelt e restaura depth. withBeltContext @51–153 acrescenta sobra a outputs somente se retorno true, simulate=false, lista/Level presentes, servidor. Unidade solicitada = count em bulk ou count=1, senão 1. preserveBulkWorldInput @0–109 copia entrada, posição e movimento, chama RecipeApplier.applyRecipeOn original, calcula sobra servidor e passa ao helper de spawn. BeltDeployerCallbacksMixin.activate instala frame boolean[1] e contexto BE; remove frame exato e ThreadLocal vazio e restaura depth normal/exceção. shrink ordinal 0 rola preservação do transportado; prepareHeldInputRemainder rola para item na mão e registra frame, chama remainder original e devolve EMPTY se preservado; shrink ordinal 1 consulta frame e passa 0 se true. Rolagens são distintas. Ainda verificar wrapper de durabilidade e settlement host, sem presumir equivalência ou conservação física.
