# Impact — Apokinetics 1.0.6

**Estado:** ⚠️ contrato estático parcial, sem certificação. 

## Identidade e proveniência

- ID `apokinetics:impact`; membro `MachineGem.IMPACT`; tipo `apotheosis:gem`; bônus/classe `apokinetics:machine`.
- Função: Força mecânica e deslocamento. Gema de máquina, não identidade de magia, ritual ou habilidade de jogador.
- JAR SHA-exato: [evidência causal](EXACT-1.0.6-CAUSAL-EVIDENCE.md). JSON `data/apokinetics/gems/impact.json`, SHA-256 `687c866c5cddf134b15f8fb60f2bb0818b4f6ae9696292a5b952019472634eb3`.
- Valores declarativos Cracked / Chipped / Flawed / Normal / Flawless / Perfect: 0.375 / 0.525 / 0.6375 / 0.75 / 0.9 / 1.125. DefaultStrength de código: 0,5. Os valores JSON não substituem o valor efetivo de configuração.

## Ativação, parâmetros e efeitos

Máquina compatível, socket ativo e gema correspondente. Valor B = bônus efetivo da gema, não o valor cru do JSON. [Settlement compartilhado e limites](MACHINE-GEMS-1.0.6.md); Rotation [documentada separadamente](rotation.md). Não há custo de mana, cast, cooldown de spell ou targeting mágico: a ativação é passiva pelo caminho da máquina. 

`MachineGemRuntime.adjustFanAirSpeed(IAirCurrentSource,float)` (`@0–32`) retorna base quando fonte nula ou velocidade zero; caso contrário escala com 1+B. `adjustPistonForceLimit(I)I` (`@0–26`) preserva limite≤0 ou B≤0, senão `scaleWhole(base,1+B)`; `scaleWhole` faz ceil, mínimo 0 e cap Integer.MAX_VALUE. `adjustPistonRangeLimit` combina este efeito com Extension. `adjustContraptionCollisionPush(AbstractContraptionEntity,Entity,Vec3)` (`@0–51`) mantém vetor se bônus≤0, entidade nula ou movimento de contato com lengthSqr<1e-6; senão retorna vetor original + movimento de contato × B. Não é dano direto nem knockback de feitiço.

## Contrato técnico e fronteiras

Namespace de classes: `com.fishguy129.apokinetics`; os helpers de máquina citados ficam em `content.socket`, o config em `config.AKConfig`. Os offsets referem-se ao bytecode SHA-exato do job 145887135337. Authority da máquina e do consumo/produção permanece no provider/host Create; alterações futuras do RPG Skill Tree não estão autorizadas por esta ficha. Não atribuir o efeito automaticamente a jogador, Mastery ou perk de combate.

## Lacunas para fechamento

AirCurrentMixin, MechanicalPistonBlockEntityMixin, PistonContraptionMixin, ContraptionColliderMixin: fechar ponto de chamada e origem dos bônus em contraption. Confirmar limites e defaults relevantes, consumidor final, estado/persistência e validação estática de toda a cadeia. `NO_MUTATION`; hook mutador não homologado; QA física não executada. 
