# Precision — Apokinetics 1.0.6

**Estado:** ⚠️ contrato estático parcial, sem certificação. 

## Identidade e proveniência

- ID `apokinetics:precision`; membro `MachineGem.PRECISION`; tipo `apotheosis:gem`; bônus/classe `apokinetics:machine`.
- Função: Preservação probabilística de insumos. Gema de máquina, não identidade de magia, ritual ou habilidade de jogador.
- JAR SHA-exato: [evidência causal](EXACT-1.0.6-CAUSAL-EVIDENCE.md). JSON `data/apokinetics/gems/precision.json`, SHA-256 `65814dec23a249e0d6c4f9eb66ad76fec5ffeda876f543939dea0175b915bc93`.
- Valores declarativos Cracked / Chipped / Flawed / Normal / Flawless / Perfect: 0.15 / 0.21 / 0.255 / 0.3 / 0.36 / 0.45. DefaultStrength de código: 0,2. Os valores JSON não substituem o valor efetivo de configuração.

## Ativação, parâmetros e efeitos

Máquina compatível, socket ativo e gema correspondente. Valor B = bônus efetivo da gema, não o valor cru do JSON. [Settlement compartilhado e limites](MACHINE-GEMS-1.0.6.md); Rotation [documentada separadamente](rotation.md). Não há custo de mana, cast, cooldown de spell ou targeting mágico: a ativação é passiva pelo caminho da máquina. 

`GemChanceMath.combineContributions(Iterable,DDD)D` (`@0–167`) limita máximo M a [0,1], mínimo m a [0,M], expoente e positivo finito (fallback 1); ignora contribuições não positivas/não finitas; sem contribuição ou M≤0 retorna 0, senão `max(m,min(M,M×(1−produto((1−min(1,b_i/M))^e))))`. `MachineGemRuntime.shouldPreserveInput` requer ALLOW_BONUS_OUTPUTS e insumo preservável. `isPreservableInput` (`@0–30`) rejeita null, vazio, item com crafting remaining item ou damageable. `rollChance` (`@0–32`) rejeita RNG nulo, aceita B≥1, senão B>0 e random.nextDouble()<B. `preservedInputRemainder(D,ItemStack,I,RandomSource)` (`@0–94`) faz uma tentativa por unidade de min(count,requested), retorna EMPTY ou cópia com count preservado. Preservação é retorno de insumo, não criação indiscriminada de outputs.

## Contrato técnico e fronteiras

Namespace de classes: `com.fishguy129.apokinetics`; os helpers de máquina citados ficam em `content.socket`, o config em `config.AKConfig`. Os offsets referem-se ao bytecode SHA-exato do job 145887135337. Authority da máquina e do consumo/produção permanece no provider/host Create; alterações futuras do RPG Skill Tree não estão autorizadas por esta ficha. Não atribuir o efeito automaticamente a jogador, Mastery ou perk de combate.

## Lacunas para fechamento

BasinRecipeMixin, ProcessingRecipeMixin, BeltDeployerCallbacksMixin, GenericItemFillingMixin, CrushingWheelControllerBlockEntityMixin: confirmar settlement, conservação e fronteiras anti-dupe. Confirmar limites e defaults relevantes, consumidor final, estado/persistência e validação estática de toda a cadeia. `NO_MUTATION`; hook mutador não homologado; QA física não executada. 
