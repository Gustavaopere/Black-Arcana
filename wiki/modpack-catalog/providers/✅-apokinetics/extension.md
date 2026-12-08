# Extension — Apokinetics 1.0.6

**Estado:** ✅ contrato estático individual certificado (Nível 2); NO_MUTATION.

## Identidade e proveniência

- ID `apokinetics:extension`; membro `MachineGem.EXTENSION`; tipo `apotheosis:gem`; bônus/classe `apokinetics:machine`.
- Função: Alcance de mecanismos. Gema de máquina, não identidade de magia, ritual ou habilidade de jogador.
- JAR SHA-exato: [evidência causal](EXACT-1.0.6-CAUSAL-EVIDENCE.md). JSON `data/apokinetics/gems/extension.json`, SHA-256 `6c861bbcc076b7c640aa90ca9b2f80e80a28339ea3cdb3a7f244972a5e7d4f7b`.
- Valores declarativos Cracked / Chipped / Flawed / Normal / Flawless / Perfect: 5.333333 / 7.466667 / 9.066667 / 10.666667 / 12.8 / 16. DefaultStrength de código: 10,666666666666666. Os valores JSON não substituem o valor efetivo de configuração.

## Ativação, parâmetros e efeitos

Máquina compatível, socket ativo e gema correspondente. Valor B = bônus efetivo da gema, não o valor cru do JSON. [Settlement compartilhado e limites](MACHINE-GEMS-1.0.6.md); Rotation [documentada separadamente](rotation.md). Não há custo de mana, cast, cooldown de spell ou targeting mágico: a ativação é passiva pelo caminho da máquina.

`MachineGemRuntime.adjustFanMaxDistance(IAirCurrentSource,float)` (`@0–34`) preserva base se fonte não vira BlockEntity ou base≤0; senão `saturatingFloat(max(0,base+B))`. `adjustMechanicalArmRange`, `adjustEjectorRange`, `adjustPulleyRange` delegam a `addExtensionRange` (`@0–21`), que preserva base se máquina nula ou base≤0. `addWhole` (`@0–34`) soma bônus positivo e arredonda para cima, cap Integer.MAX_VALUE. `adjustPistonRangeLimit` (`@0–41`) primeiro aplica multiplicador Impact via `scaleWhole`, depois soma Extension por `addWhole`; o contexto de pistão é necessário. São alcances mecânicos, sem targeting de spell.

## Contrato técnico e fronteiras

Namespace de classes: `com.fishguy129.apokinetics`; os helpers de máquina citados ficam em `content.socket`, o config em `config.AKConfig`. Os offsets referem-se ao bytecode SHA-exato do job 145887135337. Authority da máquina e do consumo/produção permanece no provider/host Create; alterações futuras do RPG Skill Tree não estão autorizadas por esta ficha. Não atribuir o efeito automaticamente a jogador, Mastery ou perk de combate.

## Lacunas para fechamento

AirCurrentMixin, ArmBlockEntityMixin, EjectorBlockEntityMixin, PulleyBlockEntityMixin e PistonContraptionMixin: bindings e limites próprios do host pendentes. Confirmar limites e defaults relevantes, consumidor final, estado/persistência e validação estática de toda a cadeia. `NO_MUTATION`; hook mutador não homologado; QA física não executada.

## Consumidores, geometria e fronteiras — segunda passagem

[Job 145889777709](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588713599/job/145889777709), blocos CLASS/BINDING do bytecode SHA-exato. Classes no pacote `com.fishguy129.apokinetics.mixin`.

- AirCurrentMixin.apokinetics$applyExtension(F)F @1–5: substitui resultado de IAirCurrentSource.getMaxDistance()F em rebuild (require=0), usando a fonte do fluxo; não aumenta indiscriminadamente todas as distâncias.
- ArmBlockEntityMixin.apokinetics$applyExtensionToLoadedTargetRange(I)I @5: modifica o retorno de ArmBlockEntity.getRange()I durante initInteractionPoints (require=0), logo a validação dos pontos carregados recebe o alcance ajustado.
- EjectorBlockEntityMixin.apokinetics$setExtendedTarget(I,I,CallbackInfo)V @0–11: antes do envio de dados em setTarget, aplica launcher.clamp(adjustedMaxDistance()); a base vem de CServer.kinetics.maxEjectorDistance. Em read, apokinetics$clampLoadedTargetWithExtension(I)I transforma argumento de EntityLauncher.clamp(I)V. O limite recarregado e o limite aplicado ao alvo usam o mesmo helper; não há novo projétil próprio.
- PulleyBlockEntityMixin ajusta Integer.intValue()I em assemble e getExtensionRange; ElevatorPulleyBlockEntityMixin ajusta o mesmo retorno em assemble (require=0). Base de configuração do host é acrescida pelo helper, sem inventar valor instalado.
- PistonContraptionMixin altera MechanicalPistonBlock.maxAllowedPistonPoles()I em collectExtensions e Integer.intValue()I em addToInitialFrontier; ambos invocam adjustPistonRangeLimit(I)I. MechanicalPistonBlockEntityMixin envolve PistonContraption.assemble(Level,BlockPos)Z, instala contexto com pushPistonForceContext @4 e restaura em saída normal/excepcional @42/52. Impact e Extension são compostos no mesmo limite, não multiplicadores independentes de spell.

ArmItemMixin/EjectorItemMixin vinculam updateCustomBlockEntityTag HEAD para restauração de sockets antes da colocação; isso não é habilidade separada. Os bindings acima resolvem os pontos enumerados na lacuna anterior; ainda faltam confirmar a cadeia de restauração de sockets e os limites relevantes de validação dos alvos do host. QA e hook externo continuam não certificados.

## Contexto de chassis e composição de alcance — terceira passagem

Jobs SHA-exatos 145887135337 e 145889777709, blocos CLASS/BINDING. `mixin.ChassisBlockEntityMixin.apokinetics$applyGemsToMovingChassisRange(CallbackInfoReturnable)V` é Inject em `getRange` RETURN, cancellable; @2–11 lê o inteiro retornado, chama `MachineGemRuntime.adjustPistonRangeLimit(I)I` e substitui o retorno. O chassis não constitui uma fonte independente de gemas: `pistonContextBonus(MachineGem)D` @0–27 devolve 0 quando a deque ThreadLocal está vazia ou a gema desabilitada; @28–121 deduplica BEs por identidade (IdentityHashMap), coleta o bônus de cada BE único e @121–126 delega a `MachineGemEffects.combineFinalBonuses`. A composição Impact→Extension descrita acima vale também para o chassis no contexto ativo; sem contexto a base não é aumentada. `pushPistonForceContext(BlockEntity)Z` @0–22 recusa null, senão empilha a BE e retorna true. Não presumir alcance adicional em uso isolado do chassis.

As overloads `addExtensionRange(ItemStack,BlockState,int,HolderLookup.Provider)I` @0–56 preservam base não positiva ou bônus não positivo; senão ceil(base+B), limitado a Integer.MAX_VALUE e piso 0. `addExtensionRangeFromItemBlock(ItemStack,int,HolderLookup.Provider)I` @0–38 preserva a base para item que não seja BlockItem; para BlockItem resolve defaultBlockState e delega à overload. Estes helpers são observados no JAR; nesta passagem não foi comprovado um callsite de colocação que os use. Não confundir com os callbacks ArmItem/EjectorItem de restauração de sockets. Os limites físicos/validação da colocação do host e a cadeia completa de restauração permanecem pendentes; certificado não promovido.

## Consumidores do host Create 6.0.10 — quarta passagem

[job 146198363326](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47686267830/job/146198363326), blocos HOST (JAR Create SHA-256 ef87fe5709f1ba1f5b8bb20a2925b5afb4669e178fd6d8bf10c167759eefe37a). AirCurrent.rebuild()V @0–45 zera distância, segmentos e AABB quando velocidade=0; @84–147 lê getMaxDistance e passa o valor modificado a getFlowLimit. getFlowLimit(Level,BlockPos,float,Direction)F @8–151 percorre posições na direção, retorna ao encontrar posição não carregada, considera material Copycat e ignora ar/blocos shouldAlwaysPass/shape vazia; shape cheia limita fluxo, shape parcial aplica findMaxDepth e min. A soma Extension aumenta limite solicitado, não atravessa colisões arbitrariamente.

ArmBlockEntity.initInteractionPoints()V @20–31 usa getRange()I como argumento de isAreaActuallyLoaded e aborta se área não carregada; não é teste direto de distância de cada alvo. @32–164 limpa listas e deserializa pontos por modo. Isso corrige a interpretação anterior de validação dos pontos: o binding afeta o guard de área carregada. ChassisBlockEntity.getRange()I @0–7 lê ScrollValueBehaviour.getValue. PulleyBlockEntity.getExtensionRange()I @0–42 retorna max(0,min(maxRopeLength ajustado,worldPosition.y−1−minBuildHeight)); extensão não supera este limite vertical. ElevatorPulleyBlockEntity.assemble()V @0–49 verifica bloco e velocidade não zero, lê maxRopeLength ajustado; @50–109 percorre posições abaixo, observando shape e substituibilidade. EntityLauncher.clamp(I)V @0–32 limita distância horizontal por min e distância vertical por sign(v)×min(abs(v),limite); delega set(II). A cadeia ArmItem/EjectorItem de colocação e restauração ainda não foi fechada; manter estado parcial.

## Fechamento causal — restauração e limites

Jobs 145887135337, 145889777709 e 146198363326, mesmos hashes. ArmItemMixin/EjectorItemMixin, HEAD de updateCustomBlockEntityTag(BlockPos,Level,Player,ItemStack,BlockState)Z: @0–8 chama MachineSocketItemData.restoreToPlacedBlock(stack,level,pos), descarta boolean e não cancela colocação. Helper @0–34 exige Level não nulo, servidor e posição carregada, busca BE e registryAccess e delega a restoreToBlockEntity. Este @0–42 resolve establishedSocketOwner, exige isSocketable e attachment decodificado com gema; @43–88 se owner distinto já tem gemas, ejeta cópias no BE de origem, limpa attachment local, atualiza efeitos e retorna false. @89–139 grava cópia no owner, invalida cache de gerador, marca changed, sincroniza attachment, limpa origem se distinta e atualiza efeitos compartilhados. ejectGems @117–120 descarta boolean de addFreshEntity: não prometer conservação física. Estado vem de DataComponents.BLOCK_ENTITY_DATA / neoforge:attachments / apokinetics:machine_sockets, não de jogador. readFromStack @0–40 e readFromBlockEntityData @0–69 usam registry-aware codec, null se ausente ou sem resultado.

Host SHA-exato ArmItem/EjectorItem: ambos updateCustomBlockEntityTag @0–49 enviam ClientBoundRequest apenas servidor + ServerPlayer, antes de super BlockItem.updateCustomBlockEntityTag. HEAD do provider restaura antes do pedido. ArmItem.useOn @0–32 retorna SUCCESS para ponto interactable, senão delega; EjectorItem.useOn @0–25 retorna SUCCESS se agachado, senão delega. Não afirmar ampliação de alcance de UI, validação de pacote ou jogador. Contrato: distância alterada nos callsites documentados, guard de área carregada Arm, colisão fan, clamp de eixo ejector, altura pulley, persistência do socket. Helpers de ItemStack não comprovam callsites adicionais. Lacuna de restauração/limites resolvida para o efeito efetivamente modificado; custos/operação host preservados, sem mana/cast. Config implantada, QA e hook externo não verificados.
