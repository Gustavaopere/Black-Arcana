# Velocity — Apokinetics 1.0.6

**Estado:** ✅ contrato técnico estático certificado — Nível 2.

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

Consumidores nativos e limites fechados abaixo; configuração implantada e QA física seguem distintos da certificação estática. `NO_MUTATION`; hook mutador não homologado; QA física não executada.

## Consumidores finais e limites — quarta passagem

Job 145889777709: KineticBlockEntityMixin.apokinetics$applySpeedGems(CallbackInfoReturnable)V Inject getSpeed RETURN cancellable, @9 chama adjustKineticSpeed e @15 setReturnValue. calculateStressApplied RETURN @8–25 chama adjustStressApplied, grava lastStressApplied e substitui retorno. A velocidade zero e isSource=true ficam intactos; não confundir geração (Flowing/Momentum) com velocidade lida pelo processamento. Default socketSystem.velocityAddsStress=false; fórmula de stress S×(1+B_V se flag, senão 1)×max(0,1−B_E), saturação float. Para fan, FanProcessingMixin modifica Integer.intValue() em decrementProcessingTime(ItemEntity,FanProcessingType)I e applyProcessing(TransportedItemStack,Level,FanProcessingType)TransportedResult, require=0. Helpers @0–154 substituem base por processingTicks de Frostwork quando tipo/stack/level válidos, retornam max(1,base) se base≤1, senão ceil(base/(1+max(0,finiteOrZero(V×scaleV+I×scaleI)))−1e-9) limitado pelo piso; resultado não finito ou ≥Integer.MAX_VALUE usa max(piso,base). Defaults e matriz de máquinas: [evidência causal](EXACT-1.0.6-CAUSAL-EVIDENCE.md). O contexto de fan vem de AirCurrentMixin e não é uma nova fonte de velocidade global.

CrushingWheelControllerBlockEntityMixin modifica leitura ordinal 1 de crushingspeed:F em tick (require=0, expect=1), chama adjustCrusherCrushingSpeed @5. Primeiro par oposto de rodas do controller, eixos iguais e perpendiculares à separação (crusherWheels @0–194); roda overstressed zera processamento, senão maior abs(theoreticalSpeed)/50, fallback base se não positivo, fator 1+crusherBonus(Velocity)+crusherBonus(Rupture). crusherBonus(List,MachineGem) @0–127 deduplica resolved socket targets por identidade, aplica combineFinalBonuses × CRUSHER_PAIR_EFFECTIVENESS e clamp. Não multiplicar cada roda nem usar getSpeed já modificado como base. Sem gasto de mana/cast; o stress adicional pode existir por flag. Persistência de sockets/Rotation e filtros compartilhados documentados no ledger e na evidência. Não se afirma aceleração de máquinas cujo caminho não usa o retorno modificado, nem homologação de hook/QA física. NO_MUTATION.
