# Ignition — Apokinetics 1.0.6

**Estado:** ⚠️ contrato estático parcial, sem certificação.

## Identidade e proveniência

- ID `apokinetics:ignition`; membro `MachineGem.IGNITION`; tipo `apotheosis:gem`; bônus/classe `apokinetics:machine`.
- Função: Velocidade térmica, combustível e ciclos de processamento. Gema de máquina, não identidade de magia, ritual ou habilidade de jogador.
- JAR SHA-exato: [evidência causal](EXACT-1.0.6-CAUSAL-EVIDENCE.md). JSON `data/apokinetics/gems/ignition.json`, SHA-256 `20c571ca10517390d57d69a7d5f97d7f39350c2e64f35f9b571e11a31c41cb19`.
- Valores declarativos Cracked / Chipped / Flawed / Normal / Flawless / Perfect: 0.125 / 0.175 / 0.2125 / 0.25 / 0.3 / 0.375. DefaultStrength de código: 0,25. Os valores JSON não substituem o valor efetivo de configuração.

## Ativação, parâmetros e efeitos

Máquina compatível, socket ativo e gema correspondente. Valor B = bônus efetivo da gema, não o valor cru do JSON. [Settlement compartilhado e limites](MACHINE-GEMS-1.0.6.md); Rotation [documentada separadamente](rotation.md). Não há custo de mana, cast, cooldown de spell ou targeting mágico: a ativação é passiva pelo caminho da máquina.

`combineGemValues` ordena contribuições decrescentes, soma ponderada saturante (`@143–213`); `AKConfig.ignitionSocketWeight` (`@0–115`) usa 1 para a primeira, pesos configurados para segunda/terceira/quarta e `peso4 × falloff^(i-3)` para índice zero-based i≥4. `ignitionFuelMultiplier(D)D` (`@0–22`) = soma saturante positiva de 1 e B×IGNITION_FUEL_EFFICIENCY_SCALE. `extendFuelTicks` (`@0–45`) preserva t≤0 ou B≤0; senão max(1,ceil(t×multiplicador−1e-9)), cap Integer.MAX_VALUE. `rescaleFuelTicks` (`@0–103`) troca combustível restante pela razão dos multiplicadores novo/antigo, arredondando para cima em aumento e para baixo em redução, com tolerância 1e-9. `adjustFanProcessingTime` (`@40–154`) aplica `max(piso,ceil(base/(1+max(0,finiteOrZero(V×escalaV+B×escalaI)))-1e-9))`; entrada≤1 retorna max(1,entrada), resultados não finitos ou ≥Integer.MAX_VALUE retornam max(piso,base). Também participa dos ticks extras de Flowing e velocidade cinética.

## Contrato técnico e fronteiras

Namespace de classes: `com.fishguy129.apokinetics`; os helpers de máquina citados ficam em `content.socket`, o config em `config.AKConfig`. Os offsets referem-se ao bytecode SHA-exato do job 145887135337. Authority da máquina e do consumo/produção permanece no provider/host Create; alterações futuras do RPG Skill Tree não estão autorizadas por esta ficha. Não atribuir o efeito automaticamente a jogador, Mastery ou perk de combate.

## Lacunas para fechamento

BlazeBurnerBlockEntityMixin, BlazeBurnerHandlerMixin, FanProcessingMixin, geradores e consumidores de fluido: fechar os bindings e a prevenção de dupla aplicação. Confirmar limites e defaults relevantes, consumidor final, estado/persistência e validação estática de toda a cadeia. `NO_MUTATION`; hook mutador não homologado; QA física não executada.

## Consumidores e conservação de combustível — segunda passagem

[Job 145889777709](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588713599/job/145889777709), blocos CLASS/BINDING do bytecode SHA-exato. `mixin.BlazeBurnerBlockEntityMixin.apokinetics$changeIgnitionBonus(DD)V` @0–24 retorna para creative, FuelType.NONE ou remainingBurnTime≤0. @25–55 escolhe multiplicador anterior armazenado quando finito e positivo, senão deriva do bônus anterior. @57–84 deriva multiplicador novo, aplica rescaleFuelTicks(remaining,antigo,novo), grava remainingBurnTime e apokinetics$appliedFuelMultiplier. A alteração de gema recalibra combustível restante, não concede sempre outro período inteiro. MachineSocketContainer.saveToBlockEntity captura Ignition pré/pós e invoca esse método quando BE implementa BlazeBurnerFuelExtension. BlazeBurnerHandlerMixin.apokinetics$extendEggFuel(BE,int,Operation)V @0–32 chama extendAdditionalFuel(I)I e passa o valor ao host; a rota precisa ser distinguida da inserção de combustível normal.

FanProcessingMixin ajusta Integer.intValue()I na decrementProcessingTime de ItemEntity e em applyProcessing de TransportedItemStack, ambos usando adjustFanProcessingTime com tipo, stack e level. Contexto de fan em AirCurrentMixin guarda/restaura depth. Spout e ItemDrain descontam extra ticks respeitando piso (ver Flowing); KineticBlockEntityMixin.getSpeed RETURN usa adjustKineticSpeed. Ainda falta revisar os demais bindings de combustível (entrada regular, recarga, persistência/reload do multiplicador), geradores e consumo térmico antes de promover o contrato. Config compartilhada e slots documentados em evidência causal.

## Combustível: inserção, fallback, persistência e reconciliação — terceira passagem

Job 145889777709, BlazeBurnerBlockEntityMixin e BlazeBurnerHandlerMixin (CLASS/BINDING). As duas injeções tryUpdateFuel são HEAD e RETURN, require=0. `apokinetics$captureFuelBeforeUpdate(ItemStack,boolean,boolean,CallbackInfoReturnable)V` @0–24 reconcilia multiplicador se terceiro argumento false e captura tipo/tempo anteriores. `apokinetics$storeAndSyncExactFuelTime` mesma assinatura @0–12 retorna se terceiro argumento true ou retorno do host false. @13–38 lê B e salva multiplicador M=1+B×escala. Para B>0 e tempo positivo, @52–103, se tipo igual e tempo novo >= antigo, estende apenas delta e soma saturante ao antigo; em mudança de tipo ou redução, @106–116 estende tempo novo integral. @119–143 notifica somente com Level presente não cliente. A guarda explícita de lado cobre notifyUpdate, não o callback inteiro.

Tick HEAD captura fuel/tempo. `apokinetics$extendSpecialFuelFallback(CallbackInfo)V` em tick RETURN @0–29 recusa Level nulo, cliente ou creative; @30–68 só age na transição SPECIAL com tempo anterior <=1 para NORMAL com tempo novo exatamente 5000. Se B>0, @69–108 estende fallback, atualiza multiplicador e notifica. resetFinishedFuelMultiplier @0–22, também RETURN, grava 1 se NONE ou tempo <=0. Não é aumento a cada tick.

`apokinetics$writeFuelMultiplier(CompoundTag,HolderLookup.Provider,boolean,CallbackInfo)V` (write TAIL) @0–36 grava double ApokineticsFuelMultiplier apenas com tempo positivo e multiplicador positivo finito. readFuelMultiplier (read TAIL) @0–25 lê tag ou NaN se ausente. reconcileFuelMultiplier()V @0–24 rejeita creative/NONE/tempo<=0; @25–81 calcula novo M, rescale apenas se antigo válido, salva novo M. Ausência da tag não prova quanto combustível histórico foi escalado. Setter de bônus ao salvar sockets usa a reconciliação da passagem anterior.

BlazeBurnerHandlerMixin.apokinetics$extendEggFuel(BE,int,Operation)V é WrapOperation em thrownEggsGetEatenByBurner, PUTFIELD remainingBurnTime:I (opcode 181, require=0, expect=1). extendAdditionalFuel(I)I @0–17 calcula delta=max(0,argumento−tempoAtual), mantém argumento quando delta<=0; @17–57 lê B, reconcilia tempo atual, salva M, retorna soma saturante do tempo reconciliado e extendFuelTicks(delta,B). Wrapper entrega retorno à operação original.

Geradores usam G=Flowing×escala+Ignition×escala+Momentum, fonte/cache em [Flowing](flowing.md). Rotas fan, fluido, getSpeed e getGeneratedSpeed compõem contrato passivo; não há alteração direta da temperatura do mundo. Annotations são consumidores nativos, não aplicação física de mixins nem API mutadora externa. Configuração instalada condicional. NO_MUTATION.
