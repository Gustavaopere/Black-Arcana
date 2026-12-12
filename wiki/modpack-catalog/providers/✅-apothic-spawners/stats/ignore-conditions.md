# Ignores Conditions · Ignora Condições

**Apothic Spawners 1.4.0** · `apothic_spawners:ignore_conditions` · estatística do gerador · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21

`ApothicSpawners-1.21.1-1.4.0.jar` · SHA-1 `b3be29751daea738e691db8949cce079e5aae3be`

Os nomes vêm de `stat.apothic_spawners.ignore_conditions` em `assets/apothic_spawners/lang/{en_us,pt_br}.json`. **Interpretação técnica** — Suprime parte das regras de criação. O gerador ainda respeita colisões, lotação, decisão do evento de posição e tentativa de inserção.

## Registro, parâmetros e custo

[SpawnerStats](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/stats/SpawnerStats.java#L27-L46) publica `IGNORE_CONDITIONS` em `<clinit>` @225 no registro `apothic_spawners:spawner_stat`. `BooleanStat(false)` e `Codec.BOOL`. No modo padrão `add`, `BooleanStat.applyModifier` grava o valor solicitado e compara os booleanos primitivos (@32). A direta habilita e a inversa desabilita. Não há níveis acumulados.

A edição original usa `minecraft:conduit` na [receita direta](../modifiers/ignore-conditions.md) e exige também `minecraft:quartz` na outra mão para a [inversa](../modifiers/ignore-conditions-inverse.md). O quartzo é mantido. `ApothSpawnerBlock.useItemOn` aplica a receita encontrada ao bloco antes de checar o lado. No sucesso, o servidor consome uma unidade do ingrediente, salvo criativo. Se falhar, não cobra. Mana, cargas e cooldown próprios são N/A porque o stat é uma configuração do bloco, sem custo por tick ou por criatura.

A [seleção por dados](../systems/modifier-application.md) depende das receitas vencedoras após reload. Apotheosis 8.8.0 pode suprimir as originais e oferece `apotheosis:ignore_conditions_spawner_rune` em modo `set` para verdadeiro na direta ou falso na inversa. Ordem efetiva do pack — NÃO VERIFICADO.

## Execução e efeito

No [ciclo normal](../systems/spawn-cycle.md), `ApothSpawnerTile$SpawnerLogicExt.serverTick(ServerLevel, BlockPos)` avalia a posição da raiz por tentativa no servidor. A simulação visual do cliente não decide o spawn. A chamada final a `ServerLevel.tryAddFreshEntityWithPassengers` @739 pode recusar UUID carregado e não confirma a aceitação individual da árvore. A [instabilidade](../systems/instability.md) segue outro caminho.

Em `serverTick(ServerLevel, BlockPos)` a colisão da caixa do tipo é testada no mundo real @302, antes de `IGNORE_CONDITIONS` @333. Em **true**, salta todo o bloco de `checkSpawnRules(SpawnData, EntityType, ServerLevelAccessor, BlockPos)`. Isso elimina a chamada a `SpawnPlacements.checkSpawnRules`, ou, no ramo com regras próprias, os testes de luz do bloco e céu e a rejeição local de categoria não amigável em Peaceful. Também pula [Ignore Light](ignore-light.md), sem simulação de luz nesse caminho. Com **false**, o ramo comum usa as regras e a luz real ou a busca simulada se habilitada. Reprovar as regras descarta a tentativa. O tipo inválido, erro de criação ou excesso de vizinhos ainda encerram o lote com reagendamento.

Depois da criação e dos atributos, para uma raiz `Mob`, `checkSpawnPositionSpawner(Mob, ServerLevelAccessor, MobSpawnType, SpawnData, BaseSpawner)` @639 publica `MobSpawnEvent.PositionCheck` inclusive com este stat ativo. Com `DEFAULT` requer `mob.checkSpawnObstruction(level)` (@38) e pelo menos uma condição entre stat ativo (@45), regra própria presente e `mob.checkSpawnRules(level, SPAWNER)` (@76). A implementação-base da obstrução exige caixa sem líquido e desimpedida. Fora de `DEFAULT`, apenas `SUCCEED` passa. A decisão afeta a raiz e sua árvore. Uma raiz de outro tipo segue direto à tentativa de inserção. Não há promessa de sobrevivência em Peaceful, ver [despawn](../systems/despawn.md).

## Estado e interoperabilidade

`CustomStat.getValue/setValue` usa o mapa de `ApothSpawnerTile`. [Persistência](../systems/persistence.md) por `saveAdditional/loadAdditional` em `stats` → `apothic_spawners:ignore_conditions` via codec. Na ausência da entrada, o getter devolve o padrão. A leitura preenche chaves reconhecidas, sem limpar previamente o mapa. O update tag herdado de `SpawnerBlockEntity` inclui os stats. A autoridade é do servidor. `getOwner()` indica a block entity, sem registrar o jogador como dono da geração.

Um filtro futuro deve preservar a colisão inicial e distinguir a regra pré-criação da decisão posterior do evento. Forçar SUCCEED muda inclusive o teste de obstrução. Uma permissão de geração não substitui WorldEffectPolicy nem proteção territorial. O registro e a interface `SpawnerStat` pertencem ao provider. Os pontos de leitura descritos não constituem hooks homologados. Black Arcana só faria a ponte após validação, RPG Skill Tree decidiria perk e Mastery uma vez por resultado autoritativo e Enshrouded exibiria o estado.

## Evidência e validação

[Consumidor no release](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/block/ApothSpawnerTile.java#L342-L478) · [manifesto SHA-exato](../EXACT-1.4.0-N2-EVIDENCE.json) · [reprodução e host](../EXACT-1.4.0-N2-SCOPE.md). Com `JAR` apontando para o artefato acima, conferir os offsets com `javap -p -c -s -classpath "$JAR" 'dev.shadowsoffire.apothic_spawners.block.ApothSpawnerTile$SpawnerLogicExt'`.

QA proposta — Confrontar as quatro combinações com Ignore Light, regras próprias, Peaceful, caixa obstruída, lotação e resultados DEFAULT, FAIL e SUCCEED em PositionCheck.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
