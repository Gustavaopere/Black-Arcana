# Frostwork — Apokinetics 1.0.6

**Estado:** ⚠️ contrato estático parcial, sem certificação. 

## Identidade e proveniência

- ID `apokinetics:frostwork`; membro `MachineGem.FROSTWORK`; tipo `apotheosis:gem`; bônus/classe `apokinetics:machine`.
- Função: Habilitação de processamento frio por ventilador. Gema de máquina, não identidade de magia, ritual ou habilidade de jogador.
- JAR SHA-exato: [evidência causal](EXACT-1.0.6-CAUSAL-EVIDENCE.md). JSON `data/apokinetics/gems/frostwork.json`, SHA-256 `dad9b2b751aa759420fb2f3e83faad9b8f7992d4c40c85b066a1cbfbe13f9940`.
- Valores declarativos Cracked / Chipped / Flawed / Normal / Flawless / Perfect: 1 / 2 / 3 / 4 / 5 / 6. DefaultStrength de código: 1 (níveis de receita). Os valores JSON não substituem o valor efetivo de configuração.

## Ativação, parâmetros e efeitos

Máquina compatível, socket ativo e gema correspondente. Valor B = bônus efetivo da gema, não o valor cru do JSON. [Settlement compartilhado e limites](MACHINE-GEMS-1.0.6.md); Rotation [documentada separadamente](rotation.md). Não há custo de mana, cast, cooldown de spell ou targeting mágico: a ativação é passiva pelo caminho da máquina. 

`MachineGemEffects.recipeLevelValue` (`@0–29`) multiplica valor da pureza configurado pela Rotation sem Quanta. `maxRecipeLevel` (`@0–80`) escolhe maior contribuição e aplica clamp. `wholeRecipeLevel` (`@0–13`) retorna `max(0,floor(x+0,0001))`. `MachineGemRuntime.filterFanProcessingType` (`@0–81`) mantém o tipo se não for Frostwork ou se nível Frostwork>0; caso seja Frostwork sem nível, pesquisa tipos de ventilador do registro Create e retorna alternativa ou null. `adjustFanProcessingTime` (`@0–28`) substitui tempo base por `FrostworkFanProcessingType.processingTicks` quando tipo, stack e level são válidos.

## Contrato técnico e fronteiras

Namespace de classes: `com.fishguy129.apokinetics`; os helpers de máquina citados ficam em `content.socket`, o config em `config.AKConfig`. Os offsets referem-se ao bytecode SHA-exato do job 145887135337. Authority da máquina e do consumo/produção permanece no provider/host Create; alterações futuras do RPG Skill Tree não estão autorizadas por esta ficha. Não atribuir o efeito automaticamente a jogador, Mastery ou perk de combate.

## Lacunas para fechamento

FrostworkFanProcessingType, AKFanProcessingTypes e AirCurrentMixin: regras de fonte fria, receita, quantidade, ingredientes e settlement ainda precisam dos corpos. Confirmar limites e defaults relevantes, consumidor final, estado/persistência e validação estática de toda a cadeia. `NO_MUTATION`; hook mutador não homologado; QA física não executada. 
