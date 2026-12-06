# Velocity — Apokinetics 1.0.6

**Estado:** ⚠️ contrato estático parcial, sem certificação. 

## Identidade e proveniência

- ID `apokinetics:velocity`; membro `MachineGem.VELOCITY`; tipo `apotheosis:gem`; bônus/classe `apokinetics:machine`.
- Função: Aceleração cinética e processamento. Gema de máquina, não identidade de magia, ritual ou habilidade de jogador.
- JAR SHA-exato: [evidência causal](EXACT-1.0.6-CAUSAL-EVIDENCE.md). JSON `data/apokinetics/gems/velocity.json`, SHA-256 `d31a9f1b31aeb209ca859e21983dcc212c16210d221ae3ad2c977be5c295add3`.
- Valores declarativos Cracked / Chipped / Flawed / Normal / Flawless / Perfect: 0.2 / 0.28 / 0.34 / 0.4 / 0.48 / 0.6. DefaultStrength de código: 0,23333333333333334. Os valores JSON não substituem o valor efetivo de configuração.

## Ativação, parâmetros e efeitos

Máquina compatível, socket ativo e gema correspondente. Valor B = bônus efetivo da gema, não o valor cru do JSON. [Settlement compartilhado e limites](MACHINE-GEMS-1.0.6.md); Rotation [documentada separadamente](rotation.md). Não há custo de mana, cast, cooldown de spell ou targeting mágico: a ativação é passiva pelo caminho da máquina. 

`MachineGemRuntime.adjustKineticSpeed(KineticBlockEntity,float)` (`@0–65`) preserva zero e fonte cinética, senão `scaleSigned(v,1+Velocity+Flowing+Ignition+[Conveyance se não BeltBlockEntity])`. `adjustStressApplied` usa fator 1+B apenas com VELOCITY_ADDS_STRESS, multiplicado pela redução Equilibrium. `adjustFanProcessingTime` usa Velocity×FAN_VELOCITY_PROCESSING_SCALE + Ignition×FAN_IGNITION_PROCESSING_SCALE, tempo base dividido por 1+max(0,finiteOrZero(soma)), ceil com epsilon 1e-9 e piso configurado, como detalhado em Ignition. Não confundir RPM de processamento com geração.

## Contrato técnico e fronteiras

Namespace de classes: `com.fishguy129.apokinetics`; os helpers de máquina citados ficam em `content.socket`, o config em `config.AKConfig`. Os offsets referem-se ao bytecode SHA-exato do job 145887135337. Authority da máquina e do consumo/produção permanece no provider/host Create; alterações futuras do RPG Skill Tree não estão autorizadas por esta ficha. Não atribuir o efeito automaticamente a jogador, Mastery ou perk de combate.

## Lacunas para fechamento

KineticBlockEntityMixin, FanProcessingMixin e mixins das máquinas processadoras: conferir pontos de substituição e interação com o host. Confirmar limites e defaults relevantes, consumidor final, estado/persistência e validação estática de toda a cadeia. `NO_MUTATION`; hook mutador não homologado; QA física não executada. 
