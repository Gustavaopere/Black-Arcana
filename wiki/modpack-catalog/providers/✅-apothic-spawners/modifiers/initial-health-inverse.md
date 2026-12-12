# Fração de vida inicial · receita inversa

**`apothic_spawners:spawner_modifiers/_inverse/initial_health`** · Apothic Spawners (`apothic_spawners`) · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21
`ApothicSpawners-1.21.1-1.4.0.jar` · SHA-1 `b3be29751daea738e691db8949cce079e5aae3be`

Nome e leitura funcional em português da equipe. A receita do tipo `apothic_spawners:spawner_modifier` modifica [`apothic_spawners:initial_health`](../stats/initial-health.md) em um gerador. [Sentido oposto](./initial-health.md).

## Uso e cálculo

Use `minecraft:pointed_dripstone` na mão da interação com `minecraft:spawner` que tenha `ApothSpawnerTile`. Use também `minecraft:quartz` na mão oposta. A inversa tem prioridade sobre a direta. Quartzo permanece na mão (`consumes_offhand=false`). A resolução considera as receitas do nível no momento do uso. A pilha chamada `mainhand` pode ser a da mão secundária se ela iniciou a interação.

| Unidade | Inicial do gerador novo | Operação sobre x | Exemplo antes → depois |
|---|---|---|---|
| fração de vida | `1` | `min(1, x + 0.05)` | 0,95 → 1 |

O único elemento de `stat_changes` omite o modo e entra em `StatModifier.apply(ApothSpawnerTile)@59` como `add`. [`PercentageStat.applyModifier`](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/stats/PercentageStat.java) executa a operação. Usa float em [−1,1] no codec e aceita apenas |novo − anterior| > 0,0001 após escrever (@52–55). O exemplo usa aproximação decimal.

**Efeito no ciclo normal.** `ApothSpawnerTile$SpawnerLogicExt.lambda$serverTick$2@99/134`. Se a fração F difere de 1, solicita setHealth(vida atual × F) nos LivingEntity do conjunto, antes de finalizar o mob. Atributos de vida máxima e dano de ataque permanecem separados. A inicialização posterior pode redefinir a vida. A alteração do bloco não reprocessa entidades já criadas. Dano imediato, projétil, mana, duração de cast e cooldown são N/A na receita, que grava estado persistente.

## Aplicação e autoridade

[`ApothSpawnerBlock.useItemOn`](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/block/ApothSpawnerBlock.java#L111-L137) seleciona o primeiro resultado de `SpawnerModifier.findMatch` e chama `apply` (@52/66) antes de verificar o lado (@73). Falha passa à interação padrão sem débito desta receita ou segunda escolha. Sucesso marca a tile alterada. Só o servidor desconta uma unidade de `minecraft:pointed_dripstone` fora do criativo, dispara `ModifierTrigger` para o jogador e pede atualização com flag 3 antes de marcar `modified` (@93–137).

CustomStat no mapa do bloco, NBT `stats["apothic_spawners:initial_health"]` quando gravado por ApothSpawnerTile.saveAdditional. Não grava o jogador como dono. [Persistência](../systems/persistence.md) inclui as condições de coleta e recolocação. Um reload pode mudar a receita para usos futuros.

**Modpack.** Apotheosis 8.8.0 fornece uma substituição condicionalmente descartada (`neoforge:false`) no mesmo caminho. Se prevalecer, a receita acima fica ausente. A alternativa `apotheosis:spawner_modifiers/_inverse/initial_health` exige `apotheosis:initial_health_spawner_rune`, modo `add`, operação `min(1, x + 0.16)` e quartzo preservado na outra mão. Prioridade efetiva dos packs em jogo — NÃO VERIFICADO. Ver [resolução, codecs e precedência](../systems/modifier-application.md).

**Perks.** O recurso de dados e o registro de atributos são extensões nativas. Alterar `value` para esta receita afeta todos os usuários. Uma perk individual sobre a operação seria hipótese no limite de aplicação do servidor. Validar o valor anterior e o efetivo de `initial_health` antes de creditar Mastery no RPG Skill Tree. Black Arcana não deve repetir a operação e Enshrouded apenas apresenta o estado confirmado.

## Evidência e teste

[JSON da versão](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/resources/data/apothic_spawners/recipe/spawner_modifiers/_inverse/initial_health.json) · SHA-256 do recurso no JAR `4dcd67c934db9901da10a7d92f1edd2dcf19b66ca346a3d8d3bd97aa9d2ce850`. Reproduzir com `unzip -p "$JAR" data/apothic_spawners/recipe/spawner_modifiers/_inverse/initial_health.json | sha256sum` e o [roteiro de bytecode](../EXACT-1.4.0-N2-SCOPE.md) contra o [manifesto](../EXACT-1.4.0-N2-EVIDENCE.json).

Em servidor, confirmar o ID ativo com e sem o pacote externo, comparar as duas mãos, custo em saturação e valor salvo, depois comparar vida pré e pós-finalização em slime e adulto.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
