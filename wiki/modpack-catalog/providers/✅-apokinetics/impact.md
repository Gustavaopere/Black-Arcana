# Impact — Apokinetics 1.0.6

**Estado:** ✅ contrato técnico estático certificado (Nível 2; NO_MUTATION). Hooks mutadores não verificados; QA física não testada.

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

## Lacunas históricas (resolvidas pelas passagens abaixo)

AirCurrentMixin, MechanicalPistonBlockEntityMixin, PistonContraptionMixin, ContraptionColliderMixin: fechar ponto de chamada e origem dos bônus em contraption. Confirmar limites e defaults relevantes, consumidor final, estado/persistência e validação estática de toda a cadeia. `NO_MUTATION`; hook mutador não homologado; QA física não executada.

## Bindings de força e deslocamento — segunda passagem

[Job 145889777709](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588713599/job/145889777709), blocos CLASS/BINDING do bytecode SHA-exato. `mixin.AirCurrentMixin.apokinetics$applyImpact(F)F` @1–5 aplica adjustFanAirSpeed ao resultado de IAirCurrentSource.getSpeed()F em tickAffectedEntities (require=0). O alvo permanece entidade afetada pelo fluxo do Create, e o helper altera velocidade do ar, não velocidade permanente da entidade. `MechanicalPistonBlockEntityMixin.apokinetics$assembleWithImpactForce(PistonContraption,Level,BlockPos,Operation)Z` envolve assemble do contraption; pushPistonForceContext @4, popPistonForceContext @42/52 em saída normal/excepcional. `PistonContraptionMixin` usa adjustPistonRangeLimit nos limites de polos (collectExtensions) e fronteira inicial (addToInitialFrontier); veja Extension para composição de bônus.

`ContraptionColliderMixin.apokinetics$applyImpactCollisionPush(Vec3,Level,AbstractContraptionEntity,Vec3,Entity):Vec3` @4 chama adjustContraptionCollisionPush e modifica o retorno de handleDamageFromTrain(...):Vec3 (RETURN, require=0, remap=false). O efeito observado é vetor de push, não prova de aumento de dano do trem. A origem do bônus e os consumidores restantes são documentados na terceira passagem. Não promover hook externo; limites do host continuam explícitos.

## Origem da força, chassis e vetor de contato — terceira passagem

Jobs 145887135337 e 145889777709. ContraptionMixin.apokinetics$applyImpactToPistonBlockLimit(I)I @0–4 chama adjustPistonForceLimit; ModifyExpressionValue em moveBlock, alvo Integer.intValue()I, require=0. Rota de força atua no limite inteiro de blocos movidos, além de alcance por polos/chassis em [Extension](extension.md). pistonContextBonus(MachineGem)D @0–126 lê deque ThreadLocal, zero quando vazia ou gema desabilitada, deduplica BEs por identidade, agrega combineFinalBonuses. Para Impact este último @20–75 soma saturante e aplica clamp, não chance Precision. Contexto depende de assembly envolvido e restauração em exceção. Sem contexto não amplia limite.

`MachineGemRuntime.contraptionImpactBonus(AbstractContraptionEntity)D` @0–39 exige ControlledContraptionEntity com PistonContraption, Level presente e Impact habilitada. @40–66 lê controllerPos por ControlledContraptionEntityAccessor.apokinetics$getControllerPos()BlockPos (Accessor controllerPos), zero quando posição nula ou chunk não carregado. @67–81 busca BE controlador e consulta MachineGemEffects.bonus(BE,IMPACT), compatibilidade/slots. Não lê sockets da entidade atingida, nem amplia todos os trens.

adjustContraptionCollisionPush(AbstractContraptionEntity,Entity,Vec3)Vec3 @0–51 mantém vetor se B<=0, entidade nula ou comprimento quadrático do movimento de contato <1e-6. Amostra de getContactPointMotion(entity.position()), não velocidade do jogador. Ramo efetivo retorna v+movimento×B; não chama hurt. Binding handleDamageFromTrain RETURN transforma vetor, não prova dano adicional. adjustFanAirSpeed(IAirCurrentSource,float)F @0–32 exige BE resolvida e preserva velocidade zero, então scaleSigned(v,1+B). Seleção permanece fluxo/colisão do host, sem alvo radial novo.

Defaults de pureza × defaultStrength 0,5: 0,25/0,35/0,425/0,5/0,6/0,75 antes de strengthMultiplier, Rotation e eficácia; min 0, max 1000000. Matriz e produtores/consumidores de socket na evidência compartilhada. Não certifica limite absoluto do Create, configuração ativa, QA ou mutação externa.
