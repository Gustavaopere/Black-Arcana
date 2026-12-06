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
