# Ativação sem jogador · receita direta

**`apothic_spawners:spawner_modifiers/ignore_players`** · Apothic Spawners (`apothic_spawners`) · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21
`ApothicSpawners-1.21.1-1.4.0.jar` · SHA-1 `b3be29751daea738e691db8949cce079e5aae3be`

Nome e leitura funcional em português da equipe. A receita do tipo `apothic_spawners:spawner_modifier` modifica [`apothic_spawners:ignore_players`](../stats/ignore-players.md) em um gerador. [Sentido oposto](./ignore-players-inverse.md).

## Uso e cálculo

Use `minecraft:nether_star` na mão da interação com `minecraft:spawner` que tenha `ApothSpawnerTile`. A outra mão é livre. Com quartzo e a inversa carregada, a inversa tem prioridade. A direta não consome a pilha oposta. A resolução considera as receitas do nível no momento do uso. A pilha chamada `mainhand` pode ser a da mão secundária se ela iniciou a interação.

| Unidade | Inicial do gerador novo | Operação sobre x | Exemplo antes → depois |
|---|---|---|---|
| estado lógico | `false` | `atribuir true` | false → true |

O único elemento de `stat_changes` omite o modo e entra em `StatModifier.apply(ApothSpawnerTile)@59` como `add`. [`BooleanStat.applyModifier`](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/stats/BooleanStat.java) executa a operação. O modo add deste tipo escreve o booleano literal e compara valores lógicos em @32. Reaplicar o mesmo valor devolve falso. Desativar retira apenas a solicitação adicional nos ciclos seguintes.

**Efeito no ciclo normal.** `ApothSpawnerTile$SpawnerLogicExt.isActivated@1`. Dispensa isNearPlayer no teste de ativação. A exigência de sinal por Redstone Control continua independente. Não carrega chunks nem concede identificação de invocador. A alteração do bloco não reprocessa entidades já criadas. Dano imediato, projétil, mana, duração de cast e cooldown são N/A na receita, que grava estado persistente.

## Aplicação e autoridade

[`ApothSpawnerBlock.useItemOn`](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/block/ApothSpawnerBlock.java#L111-L137) seleciona o primeiro resultado de `SpawnerModifier.findMatch` e chama `apply` (@52/66) antes de verificar o lado (@73). Falha passa à interação padrão sem débito desta receita ou segunda escolha. Sucesso marca a tile alterada. Só o servidor desconta uma unidade de `minecraft:nether_star` fora do criativo, dispara `ModifierTrigger` para o jogador e pede atualização com flag 3 antes de marcar `modified` (@93–137).

CustomStat no mapa do bloco, NBT `stats["apothic_spawners:ignore_players"]` quando gravado por ApothSpawnerTile.saveAdditional. Não grava o jogador como dono. [Persistência](../systems/persistence.md) inclui as condições de coleta e recolocação. Um reload pode mudar a receita para usos futuros.

**Modpack.** Apotheosis 8.8.0 fornece uma substituição condicionalmente descartada (`neoforge:false`) no mesmo caminho. Se prevalecer, a receita acima fica ausente. A alternativa `apotheosis:spawner_modifiers/ignore_players` exige `apotheosis:ignore_players_spawner_rune`, modo `set`, operação `atribuir true`. Prioridade efetiva dos packs em jogo — NÃO VERIFICADO. Ver [resolução, codecs e precedência](../systems/modifier-application.md).

**Perks.** O recurso de dados e o registro de atributos são extensões nativas. Alterar `value` para esta receita afeta todos os usuários. Uma perk individual sobre a operação seria hipótese no limite de aplicação do servidor. Validar o valor anterior e o efetivo de `ignore_players` antes de creditar Mastery no RPG Skill Tree. Black Arcana não deve repetir a operação e Enshrouded apenas apresenta o estado confirmado.

## Evidência e teste

[JSON da versão](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/resources/data/apothic_spawners/recipe/spawner_modifiers/ignore_players.json) · SHA-256 do recurso no JAR `d93bae4dc834e22c88150b669554102de3b081007bc79ae4de04d75b55c88d3f`. Reproduzir com `unzip -p "$JAR" data/apothic_spawners/recipe/spawner_modifiers/ignore_players.json | sha256sum` e o [roteiro de bytecode](../EXACT-1.4.0-N2-SCOPE.md) contra o [manifesto](../EXACT-1.4.0-N2-EVIDENCE.json).

Em servidor, confirmar o ID ativo com e sem o pacote externo, comparar as duas mãos, custo em saturação e valor salvo, depois retirar jogadores e alternar o sinal em chunk ativo.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
