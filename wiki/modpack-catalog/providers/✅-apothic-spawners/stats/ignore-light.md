# Ignores Light · Ignora Luz

**Apothic Spawners 1.4.0** · `apothic_spawners:ignore_light` · estatística do gerador · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21

`ApothicSpawners-1.21.1-1.4.0.jar` · SHA-1 `b3be29751daea738e691db8949cce079e5aae3be`

Os nomes vêm de `stat.apothic_spawners.ignore_light` em `assets/apothic_spawners/lang/{en_us,pt_br}.json`. **Interpretação técnica** — Testa condições de luz usando uma visão temporária do mundo. A busca percorre níveis inteiros e pode repetir outros predicados de geração.

## Registro, parâmetros e custo

[SpawnerStats](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/stats/SpawnerStats.java#L27-L46) publica `IGNORE_LIGHT` em `<clinit>` @263 no registro `apothic_spawners:spawner_stat`. `BooleanStat(false)` e `Codec.BOOL`. No modo padrão `add`, `BooleanStat.applyModifier` grava o valor solicitado e compara os booleanos primitivos (@32). A direta habilita e a inversa desabilita. Não há níveis acumulados.

A edição original usa `minecraft:soul_lantern` na [receita direta](../modifiers/ignore-light.md) e exige também `minecraft:quartz` na outra mão para a [inversa](../modifiers/ignore-light-inverse.md). O quartzo é mantido. `ApothSpawnerBlock.useItemOn` aplica a receita encontrada ao bloco antes de checar o lado. No sucesso, o servidor consome uma unidade do ingrediente, salvo criativo. Se falhar, não cobra. Mana, cargas e cooldown próprios são N/A porque o stat é uma configuração do bloco, sem custo por tick ou por criatura.

A [seleção por dados](../systems/modifier-application.md) depende das receitas vencedoras após reload. Apotheosis 8.8.0 pode suprimir as originais e oferece `apotheosis:ignore_light_spawner_rune` em modo `set` para verdadeiro na direta ou falso na inversa. Ordem efetiva do pack — NÃO VERIFICADO.

## Execução e efeito

No [ciclo normal](../systems/spawn-cycle.md), `ApothSpawnerTile$SpawnerLogicExt.serverTick(ServerLevel, BlockPos)` avalia a posição da raiz por tentativa no servidor. A simulação visual do cliente não decide o spawn. A chamada final a `ServerLevel.tryAddFreshEntityWithPassengers` @739 pode recusar UUID carregado e não confirma a aceitação individual da árvore. A [instabilidade](../systems/instability.md) segue outro caminho.

Com [Ignore Conditions](ignore-conditions.md) ativo, este stat não é consultado. Caso contrário, após a colisão real, `serverTick` @349 lê a chave. Desligado, usa uma chamada @433 no nível real. Ligado, varre **0 a 15 inclusive**, em ordem, via `LyingLevel.setFakeLightLevel(int)` @381 e `checkSpawnRules(SpawnData, EntityType, ServerLevelAccessor, BlockPos)` @393. Para no primeiro sucesso. Se os 16 valores falharem, segue para outra tentativa de geração. O limite é por posição testada, sem criar 16 entidades.

* Com `CustomSpawnRules`, categoria não amigável em Peaceful é recusada antes do atalho @47. Nos demais casos o stat ligado aprova no primeiro teste, com luz simulada 0. Desligado, os limites de luz de bloco **e** céu precisam aceitar seus valores reais.
* Sem regras próprias, a posição passa por `SpawnPlacements.checkSpawnRules` @132 com `SPAWNER`. O [LyingLevel](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/block/LyingLevel.java#L228-L275) retorna o mesmo inteiro L para `getBrightness` e `getRawBrightness`, L/15 para magia dependente da luz e L/15 − 0,5 para custo de caminho por luz. `getRandom`, `getLevel` e `getLightEngine` delegam ao real. Testes aleatórios podem consumir novas amostras e acessos diretos ao mundo podem ver sua luz real. No host `MobSpawnType.ignoresLightRequirements` só aceita `TRIAL_SPAWNER`. O `SPAWNER` comum de `Monster.checkMonsterSpawnRules` ainda depende de dificuldade e predicados nativos.

O nível simulado vencedor segue para a posição do mob @639 e `EventHooks.finalizeMobSpawnSpawner` @712. A dificuldade local vem do nível real. Carregamento da entidade, lotação e inserção usam o mundo real. Nada ilumina blocos ou persiste L.

## Estado e interoperabilidade

`CustomStat.getValue/setValue` usa o mapa de `ApothSpawnerTile`. [Persistência](../systems/persistence.md) por `saveAdditional/loadAdditional` em `stats` → `apothic_spawners:ignore_light` via codec. Na ausência da entrada, o getter devolve o padrão. A leitura preenche chaves reconhecidas, sem limpar previamente o mapa. O update tag herdado de `SpawnerBlockEntity` inclui os stats. A autoridade é do servidor. `getOwner()` indica a block entity, sem registrar o jogador como dono da geração.

Uma restrição de luminosidade futura teria de distinguir consulta real, tentativa simulada e observação do mob já inserido. O primeiro sucesso pode refletir RNG além da luz. Evitar XP por chamada de predicado. O registro e a interface `SpawnerStat` pertencem ao provider. Os pontos de leitura descritos não constituem hooks homologados. Black Arcana só faria a ponte após validação, RPG Skill Tree decidiria perk e Mastery uma vez por resultado autoritativo e Enshrouded exibiria o estado.

## Evidência e validação

[Consumidor no release](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/block/ApothSpawnerTile.java#L342-L478) · [manifesto SHA-exato](../EXACT-1.4.0-N2-EVIDENCE.json) · [reprodução e host](../EXACT-1.4.0-N2-SCOPE.md). Com `JAR` apontando para o artefato acima, conferir os offsets com `javap -p -c -s -classpath "$JAR" 'dev.shadowsoffire.apothic_spawners.block.ApothSpawnerTile$SpawnerLogicExt'`.

QA proposta — Comparar nenhuma aprovação, êxito em 0 e em 15, regras de céu e bloco divergentes, Peaceful, combinação com Ignore Conditions e contagem de amostras aleatórias.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
