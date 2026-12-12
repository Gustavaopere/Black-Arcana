# Distância de ativação · receita inversa

**`apothic_spawners:spawner_modifiers/_inverse/player_range`** · Apothic Spawners (`apothic_spawners`) · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21
`ApothicSpawners-1.21.1-1.4.0.jar` · SHA-1 `b3be29751daea738e691db8949cce079e5aae3be`

Nome e leitura funcional em português da equipe. A receita do tipo `apothic_spawners:spawner_modifier` modifica [`apothic_spawners:req_player_range`](../stats/req-player-range.md) em um gerador. [Sentido oposto](./player-range.md).

## Uso e cálculo

Use `minecraft:prismarine_crystals` na mão da interação com `minecraft:spawner` que tenha `ApothSpawnerTile`. Use também `minecraft:quartz` na mão oposta. A inversa tem prioridade sobre a direta. Quartzo permanece na mão (`consumes_offhand=false`). A resolução considera as receitas do nível no momento do uso. A pilha chamada `mainhand` pode ser a da mão secundária se ela iniciou a interação.

| Unidade | Inicial do gerador novo | Operação sobre x | Exemplo antes → depois |
|---|---|---|---|
| blocos | `16` | `max(1, x − 4)` | 20 → 16 |

O único elemento de `stat_changes` omite o modo e entra em `StatModifier.apply(ApothSpawnerTile)@59` como `add`. [`VanillaStat.applyModifier`](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/stats/VanillaStat.java) executa a operação. Comparação de referências Integer em @39 após escrever e reler. Para os valores de 1 a 48 do par nativo, o cache de boxing permite reconhecer a saturação.

**Efeito no ciclo normal.** `ApothSpawnerTile$SpawnerLogicExt.isActivated → BaseSpawner.isNearPlayer`. Para R positivo exige jogador vivo elegível a distância estritamente menor que R blocos do centro do gerador. Ignore Players dispensa a consulta. Não amplia a dispersão de entidades. A alteração do bloco não reprocessa entidades já criadas. Dano imediato, projétil, mana, duração de cast e cooldown são N/A na receita, que grava estado persistente.

## Aplicação e autoridade

[`ApothSpawnerBlock.useItemOn`](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/block/ApothSpawnerBlock.java#L111-L137) seleciona o primeiro resultado de `SpawnerModifier.findMatch` e chama `apply` (@52/66) antes de verificar o lado (@73). Falha passa à interação padrão sem débito desta receita ou segunda escolha. Sucesso marca a tile alterada. Só o servidor desconta uma unidade de `minecraft:prismarine_crystals` fora do criativo, dispara `ModifierTrigger` para o jogador e pede atualização com flag 3 antes de marcar `modified` (@93–137).

Campo de BaseSpawner, serializado como short em `RequiredPlayerRange`. O codec da receita limita os operandos ao intervalo de short. Não grava o jogador como dono. [Persistência](../systems/persistence.md) inclui as condições de coleta e recolocação. Um reload pode mudar a receita para usos futuros.

**Modpack.** Apotheosis 8.8.0 fornece uma substituição condicionalmente descartada (`neoforge:false`) no mesmo caminho. Se prevalecer, a receita acima fica ausente. O conjunto externo usa quatro receitas de tier sem inversa equivalente. Frontier, Ascent, Summit e Pinnacle atribuem respectivamente 24, 32, 40, 48 para este atributo, junto com outros quatro. Prioridade efetiva dos packs em jogo — NÃO VERIFICADO. Ver [resolução, codecs e precedência](../systems/modifier-application.md).

**Perks.** O recurso de dados e o registro de atributos são extensões nativas. Alterar `value` para esta receita afeta todos os usuários. Uma perk individual sobre a operação seria hipótese no limite de aplicação do servidor. Validar o valor anterior e o efetivo de `req_player_range` antes de creditar Mastery no RPG Skill Tree. Black Arcana não deve repetir a operação e Enshrouded apenas apresenta o estado confirmado.

## Evidência e teste

[JSON da versão](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/resources/data/apothic_spawners/recipe/spawner_modifiers/_inverse/player_range.json) · SHA-256 do recurso no JAR `7a3c1df2d1e5a9e8849e23a10911d8161bcaf082bd87fbbed2caff86873f22b0`. Reproduzir com `unzip -p "$JAR" data/apothic_spawners/recipe/spawner_modifiers/_inverse/player_range.json | sha256sum` e o [roteiro de bytecode](../EXACT-1.4.0-N2-SCOPE.md) contra o [manifesto](../EXACT-1.4.0-N2-EVIDENCE.json).

Em servidor, confirmar o ID ativo com e sem o pacote externo, comparar as duas mãos, custo em saturação e valor salvo, depois medir o limite exato e o caso Ignore Players.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
