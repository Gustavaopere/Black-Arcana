# Dispensa de condições · receita inversa

**`apothic_spawners:spawner_modifiers/_inverse/ignore_conditions`** · Apothic Spawners (`apothic_spawners`) · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21
`ApothicSpawners-1.21.1-1.4.0.jar` · SHA-1 `b3be29751daea738e691db8949cce079e5aae3be`

Nome e leitura funcional em português da equipe. A receita do tipo `apothic_spawners:spawner_modifier` modifica [`apothic_spawners:ignore_conditions`](../stats/ignore-conditions.md) em um gerador. [Sentido oposto](./ignore-conditions.md).

## Uso e cálculo

Use `minecraft:conduit` na mão da interação com `minecraft:spawner` que tenha `ApothSpawnerTile`. Use também `minecraft:quartz` na mão oposta. A inversa tem prioridade sobre a direta. Quartzo permanece na mão (`consumes_offhand=false`). A resolução considera as receitas do nível no momento do uso. A pilha chamada `mainhand` pode ser a da mão secundária se ela iniciou a interação.

| Unidade | Inicial do gerador novo | Operação sobre x | Exemplo antes → depois |
|---|---|---|---|
| estado lógico | `false` | `atribuir false` | true → false |

O único elemento de `stat_changes` omite o modo e entra em `StatModifier.apply(ApothSpawnerTile)@59` como `add`. [`BooleanStat.applyModifier`](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/stats/BooleanStat.java) executa a operação. O modo add deste tipo escreve o booleano literal e compara valores lógicos em @32. Reaplicar o mesmo valor devolve falso. Desativar retira apenas a solicitação adicional nos ciclos seguintes.

**Efeito no ciclo normal.** `ApothSpawnerTile$SpawnerLogicExt.serverTick@333`. Ativo pula a checagem preliminar e satisfaz o ramo de regras do mob em PositionCheck.DEFAULT. Preserva noCollision, teto local, obstrução no resultado padrão e veto explícito do evento. Desligar reativa a etapa, ainda sensível a Ignore Light. A alteração do bloco não reprocessa entidades já criadas. Dano imediato, projétil, mana, duração de cast e cooldown são N/A na receita, que grava estado persistente.

## Aplicação e autoridade

[`ApothSpawnerBlock.useItemOn`](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/block/ApothSpawnerBlock.java#L111-L137) seleciona o primeiro resultado de `SpawnerModifier.findMatch` e chama `apply` (@52/66) antes de verificar o lado (@73). Falha passa à interação padrão sem débito desta receita ou segunda escolha. Sucesso marca a tile alterada. Só o servidor desconta uma unidade de `minecraft:conduit` fora do criativo, dispara `ModifierTrigger` para o jogador e pede atualização com flag 3 antes de marcar `modified` (@93–137).

CustomStat no mapa do bloco, NBT `stats["apothic_spawners:ignore_conditions"]` quando gravado por ApothSpawnerTile.saveAdditional. Não grava o jogador como dono. [Persistência](../systems/persistence.md) inclui as condições de coleta e recolocação. Um reload pode mudar a receita para usos futuros.

**Modpack.** Apotheosis 8.8.0 fornece uma substituição condicionalmente descartada (`neoforge:false`) no mesmo caminho. Se prevalecer, a receita acima fica ausente. A alternativa `apotheosis:spawner_modifiers/_inverse/ignore_conditions` exige `apotheosis:ignore_conditions_spawner_rune`, modo `set`, operação `atribuir false` e quartzo preservado na outra mão. Prioridade efetiva dos packs em jogo — NÃO VERIFICADO. Ver [resolução, codecs e precedência](../systems/modifier-application.md).

**Perks.** O recurso de dados e o registro de atributos são extensões nativas. Alterar `value` para esta receita afeta todos os usuários. Uma perk individual sobre a operação seria hipótese no limite de aplicação do servidor. Validar o valor anterior e o efetivo de `ignore_conditions` antes de creditar Mastery no RPG Skill Tree. Black Arcana não deve repetir a operação e Enshrouded apenas apresenta o estado confirmado.

## Evidência e teste

[JSON da versão](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/resources/data/apothic_spawners/recipe/spawner_modifiers/_inverse/ignore_conditions.json) · SHA-256 do recurso no JAR `6dcc870fcad7a83886f2b3353dc4b94cf2ed3cf76ddbc38d213aa945132db7ff`. Reproduzir com `unzip -p "$JAR" data/apothic_spawners/recipe/spawner_modifiers/_inverse/ignore_conditions.json | sha256sum` e o [roteiro de bytecode](../EXACT-1.4.0-N2-SCOPE.md) contra o [manifesto](../EXACT-1.4.0-N2-EVIDENCE.json).

Em servidor, confirmar o ID ativo com e sem o pacote externo, comparar as duas mãos, custo em saturação e valor salvo, depois contrastar obstrução física e veto do evento.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
