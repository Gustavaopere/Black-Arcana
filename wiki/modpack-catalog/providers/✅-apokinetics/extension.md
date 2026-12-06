# Extension — Apokinetics 1.0.6

**Estado:** ⚠️ contrato estático parcial, sem certificação. 

## Identidade e proveniência

- ID `apokinetics:extension`; membro `MachineGem.EXTENSION`; tipo `apotheosis:gem`; bônus/classe `apokinetics:machine`.
- Função: Alcance de mecanismos. Gema de máquina, não identidade de magia, ritual ou habilidade de jogador.
- JAR SHA-exato: [evidência causal](EXACT-1.0.6-CAUSAL-EVIDENCE.md). JSON `data/apokinetics/gems/extension.json`, SHA-256 `6c861bbcc076b7c640aa90ca9b2f80e80a28339ea3cdb3a7f244972a5e7d4f7b`.
- Valores declarativos Cracked / Chipped / Flawed / Normal / Flawless / Perfect: 5.333333 / 7.466667 / 9.066667 / 10.666667 / 12.8 / 16. DefaultStrength de código: 10,666666666666666. Os valores JSON não substituem o valor efetivo de configuração.

## Ativação, parâmetros e efeitos

Máquina compatível, socket ativo e gema correspondente. Valor B = bônus efetivo da gema, não o valor cru do JSON. [Settlement compartilhado e limites](MACHINE-GEMS-1.0.6.md); Rotation [documentada separadamente](rotation.md). Não há custo de mana, cast, cooldown de spell ou targeting mágico: a ativação é passiva pelo caminho da máquina. 

`MachineGemRuntime.adjustFanMaxDistance(IAirCurrentSource,float)` (`@0–34`) preserva base se fonte não vira BlockEntity ou base≤0; senão `saturatingFloat(max(0,base+B))`. `adjustMechanicalArmRange`, `adjustEjectorRange`, `adjustPulleyRange` delegam a `addExtensionRange` (`@0–21`), que preserva base se máquina nula ou base≤0. `addWhole` (`@0–34`) soma bônus positivo e arredonda para cima, cap Integer.MAX_VALUE. `adjustPistonRangeLimit` (`@0–41`) primeiro aplica multiplicador Impact via `scaleWhole`, depois soma Extension por `addWhole`; o contexto de pistão é necessário. São alcances mecânicos, sem targeting de spell.

## Contrato técnico e fronteiras

Namespace de classes: `com.fishguy129.apokinetics`; os helpers de máquina citados ficam em `content.socket`, o config em `config.AKConfig`. Os offsets referem-se ao bytecode SHA-exato do job 145887135337. Authority da máquina e do consumo/produção permanece no provider/host Create; alterações futuras do RPG Skill Tree não estão autorizadas por esta ficha. Não atribuir o efeito automaticamente a jogador, Mastery ou perk de combate.

## Lacunas para fechamento

AirCurrentMixin, ArmBlockEntityMixin, EjectorBlockEntityMixin, PulleyBlockEntityMixin e PistonContraptionMixin: bindings e limites próprios do host pendentes. Confirmar limites e defaults relevantes, consumidor final, estado/persistência e validação estática de toda a cadeia. `NO_MUTATION`; hook mutador não homologado; QA física não executada. 
