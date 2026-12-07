# Flowing — Apokinetics 1.0.6

**Estado:** ⚠️ contrato estático parcial, sem certificação.

## Identidade e proveniência

- ID `apokinetics:flowing`; membro `MachineGem.FLOWING`; tipo `apotheosis:gem`; bônus/classe `apokinetics:machine`.
- Função: Movimento e ciclos de máquinas de fluidos. Gema de máquina, não identidade de magia, ritual ou habilidade de jogador.
- JAR SHA-exato: [evidência causal](EXACT-1.0.6-CAUSAL-EVIDENCE.md). JSON `data/apokinetics/gems/flowing.json`, SHA-256 `e4fd5f5a993c35f78d6b16fe68a55090eea80497e0478776a73bca03298c1212`.
- Valores declarativos Cracked / Chipped / Flawed / Normal / Flawless / Perfect: 0.2 / 0.28 / 0.34 / 0.4 / 0.48 / 0.6. DefaultStrength de código: 0,23333333333333334. Os valores JSON não substituem o valor efetivo de configuração.

## Ativação, parâmetros e efeitos

Máquina compatível, socket ativo e gema correspondente. Valor B = bônus efetivo da gema, não o valor cru do JSON. [Settlement compartilhado e limites](MACHINE-GEMS-1.0.6.md); Rotation [documentada separadamente](rotation.md). Não há custo de mana, cast, cooldown de spell ou targeting mágico: a ativação é passiva pelo caminho da máquina.

`MachineGemRuntime.adjustFlowingMotion(BlockEntity,float)` (`@0–23`) preserva v=0; senão escala com 1+B. `adjustKineticSpeed` (`@17–40`) soma Flowing a Velocity e Ignition para máquina não fonte. `extraFluidMachineProcessingTicks(BlockEntity,RandomSource)` (`@0–47`) calcula `B×SPOUT_FLOWING_PROCESSING_SCALE + I×SPOUT_IGNITION_PROCESSING_SCALE`. `stochasticWholeTicks` (`@0–60`) retorna 0 para valor não positivo ou RNG nulo, satura em Integer.MAX_VALUE e, para x positivo finito, retorna floor(x)+Bernoulli(frac(x)). `fluidMachineMinimumProcessingTicks()` retorna max(1, config). Não confundir esse resultado com volume de fluido sem inspeção do consumidor.

## Contrato técnico e fronteiras

Namespace de classes: `com.fishguy129.apokinetics`; os helpers de máquina citados ficam em `content.socket`, o config em `config.AKConfig`. Os offsets referem-se ao bytecode SHA-exato do job 145887135337. Authority da máquina e do consumo/produção permanece no provider/host Create; alterações futuras do RPG Skill Tree não estão autorizadas por esta ficha. Não atribuir o efeito automaticamente a jogador, Mastery ou perk de combate.

## Lacunas para fechamento

SpoutBlockEntityMixin, ItemDrainBlockEntityMixin e respectivos consumidores de fluidos: confirmar se ticks adicionais são decrementos do temporizador e como respeitam o piso. Confirmar limites e defaults relevantes, consumidor final, estado/persistência e validação estática de toda a cadeia. `NO_MUTATION`; hook mutador não homologado; QA física não executada.

## Consumidores e temporização real — segunda passagem

[Job 145889777709](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588713599/job/145889777709), blocos CLASS/BINDING do bytecode SHA-exato. `mixin.SpoutBlockEntityMixin.apokinetics$accelerateProcessing(CallbackInfo)V` e equivalente em ItemDrainBlockEntityMixin são Inject em tick RETURN (require=0). @5–24 lê piso p, retorna se processingTicks≤p ou level nulo; @25–53 calcula extra E com RNG do Level e grava max(p,processingTicks−E). Default p=5 ticks; E é a variável estocástica já descrita (default escalas 1). O corpo injetado não testa isClientSide explicitamente: não deduzir que o callback só roda servidor sem verificar tick do host. O efeito é aceleração do temporizador, não alteração direta de volume/fluido. ItemDrainBlockEntityMixin também modifica itemMovementPerTick RETURN via adjustFlowingMotion (PC9), com retorno substituído no PC15.

SpoutBlockEntityMixin.apokinetics$scopeFillingRecipe envolve FillingBySpout.fillItem(Level,int,ItemStack,FluidStack):ItemStack em whenItemHeld; salva depth, instala contexto do BE e restaura depth na saída normal/excepcional (@51/61). O contexto também é usado por Precision/Yielding; não equivale a consumo novo de Flowing. KineticBlockEntityMixin.getSpeed RETURN aplica helper de velocidade; PoweredShaftBlockEntityMixin.getGeneratedSpeed RETURN chama adjustGeneratedSpeed @9. O caminho de geradores e de bônus de fluidos ainda deve ser reconciliado com os demais consumidores. Persistência e authority de socket seguem o attachment documentado na evidência compartilhada; nenhum owner pessoal implícito.

## Geração cinética — terceira passagem SHA-exata

Jobs 145887135337 (corpos) e 145889777709 (bindings). `MachineGemRuntime.adjustGeneratedSpeed(KineticBlockEntity,float)F` @0–18 conserva v=0; senão usa scaleSigned(v,1+G), preservando sinal e saturação já documentados. `cachedGeneratorBonus(KineticBlockEntity)D` @0–5 devolve 0 para BE null; @6–89 consulta cache por BE e usa valor existente apenas enquanto gameTime < expiresAtGameTime; @90–165 resolve a fonte dos sockets e soma positivamente, com saturação, G = Flowing × GENERATOR_FLOWING_BONUS_SCALE + Ignition × GENERATOR_IGNITION_BONUS_SCALE + momentumGeneratorBonus(fonte). Escalas default 1; não são RPM absolutos. @167–241 guarda resultado até gameTime + GENERATOR_BONUS_CACHE_TICKS quando existe Level e TTL positivo (default 20 ticks; domínio 0–72000); sem Level não grava cache. A gravação de sockets invalida o cache compartilhado conforme evidência comum. Não aplicar novamente o multiplicador como bônus de capacidade de stress.

`generatorSocketSource(KineticBlockEntity)BlockEntity` @0–54: para PoweredShaftBlockEntity com enginePos e Level presentes, procura BE em blockPos − enginePos; se encontrada, usa-a, senão mantém a BE original. Outros geradores usam a própria BE. No job 145889777709 os mixins CreativeMotorBlockEntityMixin, HandCrankBlockEntityMixin, PoweredShaftBlockEntityMixin, WaterWheelBlockEntityMixin e WindmillBearingBlockEntityMixin leem retorno float e chamam adjustGeneratedSpeed @9, substituindo-o @15. A existência de um binding genérico não garante aceitação de Flowing em todos esses blocos; a matriz default comprova water_wheel e large_water_wheel, com overrides condicionais. Os valores/caps do host não são inferidos do helper. Ainda pendente confirmar o caminho de tick efetivo no host e os consumidores de pump/hose pulley, sem inventar mutação de volume. NO_MUTATION, QA física não testada.

## Temporizadores e movimento do host — quarta passagem

[job 146198363326](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47686267830/job/146198363326), Create 6.0.10 SHA-exato. SpoutBlockEntity.tick()V @9–98 inicia processamento de bloco quando timer=-1, virtual ou servidor, fluido presente e simulação fillBlock positiva; inicia com 20 ticks. @98–112 decrementa timer não negativo; @115–196 quando alcança 5 e customProcess presente chama fillBlock real e atualiza tanque apenas se retorno positivo. @197–229 ramo de partículas no cliente. O Inject RETURN do provider não altera diretamente volume, e piso default 5 impede pular o limiar nativo com o decremento extra; configurações abaixo de 5 exigem cautela, não declarar settlement garantido para todos os overrides. O tick não é exclusivamente servidor.

ItemDrainBlockEntity.tick()V @4–16 se heldItem ausente zera timer e retorna; @17–133 verifica cliente/virtual, decrementa timer condicionado e chama continueProcessing; em falha zera timer, notifica e retorna. @134–175 avança beltPosition pelo retorno de itemMovementPerTick; @187–202 limita posição e o caminho de exportação subsequente pertence ao host. HosePulleyBlockEntity.tick()V @4–92 soma getMovementSpeed ao offset, impede avanço com offset negativo ou bloco abaixo não substituível, verifica velocidade e atualiza LerpedFloat quando apto. Não inferir alteração direta de volume. A coleta do host não imprimiu classe MechanicalPumpBlockEntity (nome esperado não encontrado no recorte); verificar a classe efetiva e callsites de pressão antes de fechar Flowing. Estado parcial.

## Complemento host e limites — quinta passagem

Job 146280055411 SUCCESS: KineticBlockEntity.isSource()Z @0–14 equivale a getGeneratedSpeed()!=0; getSpeed()F @0–33 zera sob overstress ou tick rate frozen, senão retorna getTheoreticalSpeed, que lê speed @0–4. O Inject RETURN não ressuscita velocidade zero. PumpBlockEntity (nome efetivo do host) tick @0–88 chama super, guarda cliente salvo virtual, trata flip e atualiza lados. onSpeedChanged @5–20 compara abs(old) a abs(getSpeed()); se diferentes, @37–59 atualiza pressão no servidor/virtual. FluidNetwork.tick @89–118 calcula transferSpeed = (int)max(1, pressão.get(true)/2); @775+ usa esse limite em SIMULATE/EXECUTE, com drain @927/956 e fill @1232. Falta corpo que vincula RPM à pressão (distributePressure) e getMovementSpeed herdado do hose; não inferir proporcionalidade direta de volume. AKConfig <clinit> @394–451: processing.fluidMachines.flowingScale e ignitionScale default 1, domínio [0,1e6]; minimumTicks default 5, domínio [1,72000]. @499–510 processing.generators.flowingScale default1 [0,1e6]. Matriz default mechanical_pump e hose_pulley aceitam Velocity/Equilibrium/Flowing @421–477. Manter parcial até consumidor final.
