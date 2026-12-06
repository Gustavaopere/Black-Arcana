# Conveyance — Apokinetics 1.0.6

**Estado:** ⚠️ contrato estático parcial, sem certificação. 

## Identidade e proveniência

- ID `apokinetics:conveyance`; membro `MachineGem.CONVEYANCE`; tipo `apotheosis:gem`; bônus/classe `apokinetics:machine`.
- Função: Aceleração logística. Gema de máquina, não identidade de magia, ritual ou habilidade de jogador.
- JAR SHA-exato: [evidência causal](EXACT-1.0.6-CAUSAL-EVIDENCE.md). JSON `data/apokinetics/gems/conveyance.json`, SHA-256 `d9e9b7015c4946c9cd31bbc810b2f6d3f2b4a464223f3c85f35831a18b4b6e4e`.
- Valores declarativos Cracked / Chipped / Flawed / Normal / Flawless / Perfect: 0.125 / 0.175 / 0.2125 / 0.25 / 0.3 / 0.375. DefaultStrength de código: 0,25. Os valores JSON não substituem o valor efetivo de configuração.

## Ativação, parâmetros e efeitos

Máquina compatível, socket ativo e gema correspondente. Valor B = bônus efetivo da gema, não o valor cru do JSON. [Settlement compartilhado e limites](MACHINE-GEMS-1.0.6.md); Rotation [documentada separadamente](rotation.md). Não há custo de mana, cast, cooldown de spell ou targeting mágico: a ativação é passiva pelo caminho da máquina. 

`MachineGemRuntime.adjustBeltMovementSpeed(BlockEntity,float)` e `adjustChuteMotion(BlockEntity,float)` (`@0–23`) preservam velocidade zero, senão aplicam `scaleSigned(v,1+B)`. `adjustFunnelCooldown`, `adjustPackagerCycle` e `adjustPackagerButtonCooldown` (`@0–39`) preservam t≤1 ou B≤0; senão `max(1,ceil(t/(1+B)))` ticks. `adjustKineticSpeed` soma Conveyance a Velocity, Flowing e Ignition apenas fora de `BeltBlockEntity` (`@41–58`), evitando duplicar o caminho próprio da esteira. O efeito é sobre a máquina, não movimento do jogador.

## Contrato técnico e fronteiras

Namespace de classes: `com.fishguy129.apokinetics`; os helpers de máquina citados ficam em `content.socket`, o config em `config.AKConfig`. Os offsets referem-se ao bytecode SHA-exato do job 145887135337. Authority da máquina e do consumo/produção permanece no provider/host Create; alterações futuras do RPG Skill Tree não estão autorizadas por esta ficha. Não atribuir o efeito automaticamente a jogador, Mastery ou perk de combate.

## Lacunas para fechamento

BeltBlockEntityMixin, ChuteBlockEntityMixin, FunnelBlockEntityMixin, PackagerBlockEntityMixin e RepackagerBlockEntityMixin: bindings e calls pendentes. Confirmar limites e defaults relevantes, consumidor final, estado/persistência e validação estática de toda a cadeia. `NO_MUTATION`; hook mutador não homologado; QA física não executada. 
