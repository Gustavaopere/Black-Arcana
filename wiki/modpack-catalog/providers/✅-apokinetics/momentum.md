# Momentum — Apokinetics 1.0.6

**Estado:** ⚠️ contrato estático parcial, sem certificação. 

## Identidade e proveniência

- ID `apokinetics:momentum`; membro `MachineGem.MOMENTUM`; tipo `apotheosis:gem`; bônus/classe `apokinetics:machine`.
- Função: Processamento por esteira rápida e RPM de geradores. Gema de máquina, não identidade de magia, ritual ou habilidade de jogador.
- JAR SHA-exato: [evidência causal](EXACT-1.0.6-CAUSAL-EVIDENCE.md). JSON `data/apokinetics/gems/momentum.json`, SHA-256 `eaf897725f2756505289a8b417a5113fd554f437c759b2ae0cc618232960f080`.
- Valores declarativos Cracked / Chipped / Flawed / Normal / Flawless / Perfect: 1 / 2 / 3 / 4 / 5 / 6. DefaultStrength de código: 1 (níveis de receita). Os valores JSON não substituem o valor efetivo de configuração.

## Ativação, parâmetros e efeitos

Máquina compatível, socket ativo e gema correspondente. Valor B = bônus efetivo da gema, não o valor cru do JSON. [Settlement compartilhado e limites](MACHINE-GEMS-1.0.6.md); Rotation [documentada separadamente](rotation.md). Não há custo de mana, cast, cooldown de spell ou targeting mágico: a ativação é passiva pelo caminho da máquina. 

Para receitas, `recipeLevelValue`, `maxRecipeLevel` e `wholeRecipeLevel` calculam maior nível elegível após Rotation/config, com floor(x+0,0001). Para geradores, `combinedMomentumGeneratorLevel` (`@0–49`) soma contribuições com saturação e clamp, diferentemente do máximo de receita. `uncappedMomentumGeneratorBonus(D)D` multiplica nível por MOMENTUM_GENERATOR_BONUS_PER_LEVEL com `safeMultiply`; `capMomentumGeneratorBonus(D)D` retorna 0 se ≤0, senão min(config maximum,valor). `adjustGeneratedSpeed(KineticBlockEntity,float)` preserva zero e escala por 1+cachedGeneratorBonus. Não equivale a velocidade de movimento pessoal.

## Contrato técnico e fronteiras

Namespace de classes: `com.fishguy129.apokinetics`; os helpers de máquina citados ficam em `content.socket`, o config em `config.AKConfig`. Os offsets referem-se ao bytecode SHA-exato do job 145887135337. Authority da máquina e do consumo/produção permanece no provider/host Create; alterações futuras do RPG Skill Tree não estão autorizadas por esta ficha. Não atribuir o efeito automaticamente a jogador, Mastery ou perk de combate.

## Lacunas para fechamento

MomentumProcessing e mixins de esteira/gerador: conferir receita, RPM capturado, duração, raio de busca, deduplicação e cache. Confirmar limites e defaults relevantes, consumidor final, estado/persistência e validação estática de toda a cadeia. `NO_MUTATION`; hook mutador não homologado; QA física não executada. 
