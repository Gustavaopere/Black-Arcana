# Yielding — Apokinetics 1.0.6

**Estado:** ⚠️ contrato estático parcial, sem certificação. 

## Identidade e proveniência

- ID `apokinetics:yielding`; membro `MachineGem.YIELDING`; tipo `apotheosis:gem`; bônus/classe `apokinetics:machine`.
- Função: Produção adicional de itens. Gema de máquina, não identidade de magia, ritual ou habilidade de jogador.
- JAR SHA-exato: [evidência causal](EXACT-1.0.6-CAUSAL-EVIDENCE.md). JSON `data/apokinetics/gems/yielding.json`, SHA-256 `d65e9babf5f255501b2340e7296cb11f8d9999282b0d2cb27cf36fd9a7f63447`.
- Valores declarativos Cracked / Chipped / Flawed / Normal / Flawless / Perfect: 0.2 / 0.28 / 0.34 / 0.4 / 0.48 / 0.6. DefaultStrength de código: 0,26666666666666666. Os valores JSON não substituem o valor efetivo de configuração.

## Ativação, parâmetros e efeitos

Máquina compatível, socket ativo e gema correspondente. Valor B = bônus efetivo da gema, não o valor cru do JSON. [Settlement compartilhado e limites](MACHINE-GEMS-1.0.6.md); Rotation [documentada separadamente](rotation.md). Não há custo de mana, cast, cooldown de spell ou targeting mágico: a ativação é passiva pelo caminho da máquina. 

`MachineGemRuntime.addYieldingBonus(List,ItemStack,RandomSource,double)` (`@0–170`) rejeita bônus≤0, stack vazio e, se YIELDING_STACKABLE_OUTPUTS_ONLY, maxStackSize≤1. `rollBonusCount(I,D,RandomSource)` (`@0–49`) calcula n×trunc(B)+n tentativas Bernoulli(B−trunc(B)); para B≥0 finito é n×floor(B)+Binomial(n,frac(B)). Copia item e componentes, preenche pilhas equivalentes até maxStackSize e distribui saldo por `addSplitStacks`. `addYieldingToBlockDrops`, `addDrillYieldingToBlockDrops`, `addMovingDrillYieldingToBlockDrops`, `addMovingYieldingToBlockDrops`, `addCrusherYieldingToBlockDrops` e `addContextYieldingToOutputs` são caminhos distintos observados; não assumir que compartilham a mesma política de drops sem fechar consumidores.

## Contrato técnico e fronteiras

Namespace de classes: `com.fishguy129.apokinetics`; os helpers de máquina citados ficam em `content.socket`, o config em `config.AKConfig`. Os offsets referem-se ao bytecode SHA-exato do job 145887135337. Authority da máquina e do consumo/produção permanece no provider/host Create; alterações futuras do RPG Skill Tree não estão autorizadas por esta ficha. Não atribuir o efeito automaticamente a jogador, Mastery ou perk de combate.

## Lacunas para fechamento

BlockDropsMixin, ProcessingRecipeMixin, BlockBreakingKineticBlockEntityMixin, BlockBreakingMovementBehaviourMixin e CrushingWheelControllerBlockEntityMixin: conferir os gates, paths Fortune-like e prevenção de duplicação. Confirmar limites e defaults relevantes, consumidor final, estado/persistência e validação estática de toda a cadeia. `NO_MUTATION`; hook mutador não homologado; QA física não executada. 
