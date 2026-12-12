# Eco de saque e XP · receita inversa

**`apothic_spawners:spawner_modifiers/_inverse/echoing`** · Apothic Spawners (`apothic_spawners`) · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21
`ApothicSpawners-1.21.1-1.4.0.jar` · SHA-1 `b3be29751daea738e691db8949cce079e5aae3be`

Nome e leitura funcional em português da equipe. A receita do tipo `apothic_spawners:spawner_modifier` modifica [`apothic_spawners:echoing`](../stats/echoing.md) em um gerador. [Sentido oposto](./echoing.md).

## Uso e cálculo

Use `minecraft:echo_shard` na mão da interação com `minecraft:spawner` que tenha `ApothSpawnerTile`. Use também `minecraft:quartz` na mão oposta. A inversa tem prioridade sobre a direta. Quartzo permanece na mão (`consumes_offhand=false`). A resolução considera as receitas do nível no momento do uso. A pilha chamada `mainhand` pode ser a da mão secundária se ela iniciou a interação.

| Unidade | Inicial do gerador novo | Operação sobre x | Exemplo antes → depois |
|---|---|---|---|
| níveis | `0` | `max(0, x − 1)` | 1 → 0 |

O único elemento de `stat_changes` omite o modo e entra em `StatModifier.apply(ApothSpawnerTile)@59` como `add`. [`LevelStat.applyModifier`](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/stats/LevelStat.java) executa a operação. Codec INT e comparação de referências Integer em @42. Os níveis padrão de 0 a 3 cabem no cache de boxing.

**Efeito no ciclo normal.** `ApothSpawnerTile$SpawnerLogicExt.lambda$serverTick$2@181–212`. Nível E positivo grava o inteiro na entidade e nos passageiros. ASEvents.handleEchoing pede E chamadas adicionais de loot e handleEchoingXp pede XP × (1 + E). Ganhos finais dependem da tabela e dos eventos. A alteração do bloco não reprocessa entidades já criadas. Dano imediato, projétil, mana, duração de cast e cooldown são N/A na receita, que grava estado persistente.

## Aplicação e autoridade

[`ApothSpawnerBlock.useItemOn`](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/block/ApothSpawnerBlock.java#L111-L137) seleciona o primeiro resultado de `SpawnerModifier.findMatch` e chama `apply` (@52/66) antes de verificar o lado (@73). Falha passa à interação padrão sem débito desta receita ou segunda escolha. Sucesso marca a tile alterada. Só o servidor desconta uma unidade de `minecraft:echo_shard` fora do criativo, dispara `ModifierTrigger` para o jogador e pede atualização com flag 3 antes de marcar `modified` (@93–137).

CustomStat no mapa do bloco, NBT `stats["apothic_spawners:echoing"]` quando gravado por ApothSpawnerTile.saveAdditional. Não grava o jogador como dono. [Persistência](../systems/persistence.md) inclui as condições de coleta e recolocação. Um reload pode mudar a receita para usos futuros.

**Modpack.** Apotheosis 8.8.0 fornece uma substituição condicionalmente descartada (`neoforge:false`) no mesmo caminho. Se prevalecer, a receita acima fica ausente. A alternativa `apotheosis:spawner_modifiers/_inverse/echoing` exige `apotheosis:echoing_spawner_rune`, modo `add`, operação `max(0, x − 1)` e quartzo preservado na outra mão. Prioridade efetiva dos packs em jogo — NÃO VERIFICADO. Ver [resolução, codecs e precedência](../systems/modifier-application.md).

**Perks.** O recurso de dados e o registro de atributos são extensões nativas. Alterar `value` para esta receita afeta todos os usuários. Uma perk individual sobre a operação seria hipótese no limite de aplicação do servidor. Validar o valor anterior e o efetivo de `echoing` antes de creditar Mastery no RPG Skill Tree. Black Arcana não deve repetir a operação e Enshrouded apenas apresenta o estado confirmado.

## Evidência e teste

[JSON da versão](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/resources/data/apothic_spawners/recipe/spawner_modifiers/_inverse/echoing.json) · SHA-256 do recurso no JAR `e4395fed299b99af6516ab7e423584dba2da2663d0ab3abbc0d7f7c870e536d1`. Reproduzir com `unzip -p "$JAR" data/apothic_spawners/recipe/spawner_modifiers/_inverse/echoing.json | sha256sum` e o [roteiro de bytecode](../EXACT-1.4.0-N2-SCOPE.md) contra o [manifesto](../EXACT-1.4.0-N2-EVIDENCE.json).

Em servidor, confirmar o ID ativo com e sem o pacote externo, comparar as duas mãos, custo em saturação e valor salvo, depois separar mortes, rolagens de saque e evento de XP.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
