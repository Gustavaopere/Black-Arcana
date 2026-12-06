# Equilibrium — Apokinetics 1.0.6

**Estado:** ⚠️ contrato estático parcial, sem certificação. 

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

## Lacunas para fechamento

KineticBlockEntityMixin e KineticNetworkMixin: confirmar pontos de aplicação e composição com Pylon. Confirmar limites e defaults relevantes, consumidor final, estado/persistência e validação estática de toda a cadeia. `NO_MUTATION`; hook mutador não homologado; QA física não executada. 
