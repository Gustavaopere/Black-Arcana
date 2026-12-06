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
