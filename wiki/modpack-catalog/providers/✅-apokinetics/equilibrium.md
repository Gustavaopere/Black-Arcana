# Equilibrium — Apokinetics 1.0.6

**Estado:** ✅ contrato técnico estático certificado (Nível 2; NO_MUTATION). Hooks mutadores não verificados; QA física não testada.

## Identidade e proveniência

- ID `apokinetics:equilibrium`; membro `MachineGem.EQUILIBRIUM`; tipo `apotheosis:gem`; bônus/classe `apokinetics:machine`.
- Função: Redução de consumo de stress. Gema de máquina, não identidade de magia, ritual ou habilidade de jogador.
- JAR SHA-exato: [evidência causal](EXACT-1.0.6-CAUSAL-EVIDENCE.md). JSON `data/apokinetics/gems/equilibrium.json`, SHA-256 `ebfb196c1694277e7642396396f15321d0a3a8b29c5418eae9a2f54612136be6`.
- Valores declarativos Cracked / Chipped / Flawed / Normal / Flawless / Perfect: 0.09 / 0.126 / 0.153 / 0.18 / 0.216 / 0.27. DefaultStrength de código: 0,18. Os valores JSON não substituem o valor efetivo de configuração.

## Ativação, parâmetros e efeitos

Máquina compatível, socket ativo e gema correspondente. Valor B = bônus efetivo da gema, não o valor cru do JSON. [Settlement compartilhado e limites](MACHINE-GEMS-1.0.6.md); Rotation [documentada separadamente](rotation.md). Não há custo de mana, cast, cooldown de spell ou targeting mágico: a ativação é passiva pelo caminho da máquina. 

`MachineGemRuntime.adjustStressApplied(BlockEntity,float)` (`@0–88`) preserva base zero; calcula `stress × (1+V) × max(0,1-B)`, onde V é Velocity se `VELOCITY_ADDS_STRESS` estiver ativo, senão zero. Saturação em ±Float.MAX_VALUE. `adjustStressCapacity` (`@0–1`) é identidade: não atribuir aumento de geração à gema. A redução é sobre stress da máquina, não mana nem atributo pessoal.

## Contrato técnico e fronteiras

Namespace de classes: `com.fishguy129.apokinetics`; os helpers de máquina citados ficam em `content.socket`, o config em `config.AKConfig`. Os offsets referem-se ao bytecode SHA-exato do job 145887135337. Authority da máquina e do consumo/produção permanece no provider/host Create; alterações futuras do RPG Skill Tree não estão autorizadas por esta ficha. Não atribuir o efeito automaticamente a jogador, Mastery ou perk de combate.

## Consumidores confirmados na segunda passagem SHA-exata

[Job 145889777709](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588713599/job/145889777709), `com.fishguy129.apokinetics.mixin.KineticBlockEntityMixin`: apokinetics$applyEquilibrium(CallbackInfoReturnable):void é Inject cancellable RETURN em calculateStressApplied. @5–22 lê float do host, invoca adjustStressApplied, grava lastStressApplied e substitui retorno. Em calculateAddedStressCapacity RETURN, apokinetics$applyArcanaCapacity @5–22 chama adjustStressCapacity e grava lastCapacityProvided; esse helper é identidade no primeiro dump, portanto Equilibrium não aumenta capacidade.

A redução de Pylon opera em etapa diferente: KineticNetworkMixin aplica Eterna no RETURN de calculateStress (require=0), registra rawStress antes da transformação @7–12, grava appliedStressReduction @49 e chama applyEternaReduction @56. Analogamente calculateCapacity RETURN registra rawCapacity e aplica Arcana. Os HEADs respectivos descartam estado legado; o caminho é total de rede, distinto da redução individual de máquina. KineticBlockEntityMixin serializa ApokineticsPylonNetwork e totais raw separadamente, com read/write TAIL; isso é estado de Pylon, não segunda gema Equilibrium. Não reaplicar a redução da máquina sobre total já efetivo. N/A dano/targeting de entidade/mana; alvo é BE compatível da rede. A configuração de compatibilidade/eficácia e o attachment compartilhado estão documentados na evidência causal. Os bindings originais não autorizam hook externo.

O settlement comum, limites e defaults foram demonstrados na [evidência causal](EXACT-1.0.6-CAUSAL-EVIDENCE.md#settlement-de-conveyance-e-equilibrium--fechamento-estático). O contrato estático limita-se à redução no consumidor de stress e à distinção da capacidade; não promete que toda máquina da lista terá consumo de stress positivo ou que a configuração instalada mantenha os defaults.
