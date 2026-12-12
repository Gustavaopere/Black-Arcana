# Ignores Players · Ignora Jogadores

**Apothic Spawners 1.4.0** · `apothic_spawners:ignore_players` · estatística do gerador · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21

`ApothicSpawners-1.21.1-1.4.0.jar` · SHA-1 `b3be29751daea738e691db8949cce079e5aae3be`

Os nomes vêm de `stat.apothic_spawners.ignore_players` em `assets/apothic_spawners/lang/{en_us,pt_br}.json`. **Interpretação técnica** — Dispensa a verificação de presença de jogador no ciclo normal. A ativação elétrica continua independente.

## Registro, parâmetros e custo

[SpawnerStats](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/stats/SpawnerStats.java#L27-L46) publica `IGNORE_PLAYERS` em `<clinit>` @206 no registro `apothic_spawners:spawner_stat`. `BooleanStat(false)` e `Codec.BOOL`. No modo padrão `add`, `BooleanStat.applyModifier` grava o valor solicitado e compara os booleanos primitivos (@32). A direta habilita e a inversa desabilita. Não há níveis acumulados.

A edição original usa `minecraft:nether_star` na [receita direta](../modifiers/ignore-players.md) e exige também `minecraft:quartz` na outra mão para a [inversa](../modifiers/ignore-players-inverse.md). O quartzo é mantido. `ApothSpawnerBlock.useItemOn` aplica a receita encontrada ao bloco antes de checar o lado. No sucesso, o servidor consome uma unidade do ingrediente, salvo criativo. Se falhar, não cobra. Mana, cargas e cooldown próprios são N/A porque o stat é uma configuração do bloco, sem custo por tick ou por criatura.

A [seleção por dados](../systems/modifier-application.md) depende das receitas vencedoras após reload. Apotheosis 8.8.0 pode suprimir as originais e oferece `apotheosis:ignore_players_spawner_rune` em modo `set` para verdadeiro na direta ou falso na inversa. Ordem efetiva do pack — NÃO VERIFICADO.

## Execução e efeito

A condição pertence ao próprio bloco no [ciclo normal](../systems/spawn-cycle.md). Não seleciona alvo de ataque, não altera a área de geração nem assegura que uma tentativa resulte em entidade adicionada.

A fórmula de `isActivated(Level, BlockPos)` é `(ignore_players || isNearPlayer) && (!redstone_control || hasNeighborSignal)`. Em @1 o valor ligado elimina a consulta @19 por curto-circuito. Em @36 e @59 o [controle por redstone](redstone-control.md) ainda pode bloquear o ciclo. Não há transferência de proprietário a um jogador próximo.

Com a chave desligada, o host `BaseSpawner.isNearPlayer` usa `EntityGetter.hasNearbyAlivePlayer`. Precisa de ao menos um jogador vivo, não espectador, no mesmo nível e com distância 3D ao **centro** do bloco satisfazendo `d² < R²`. A borda exata falha. R é [req_player_range](req-player-range.md), padrão 16 blocos. R zero não admite distância e R negativo, se fornecido externamente, dispensa só a comparação de distância. Não há teste de equipe ou de linha de visão. A chave ligada não altera R nem o [alcance de geração](spawn-range.md).

`clientTick(Level, BlockPos)` @173 e `serverTick(ServerLevel, BlockPos)` @40 consultam a decisão em ticks normais. Desativado, o cliente mantém o giro anterior e o servidor pausa a contagem. Ativado, o cliente move a animação e o servidor processa o atraso e eventuais tentativas. A [instabilidade](../systems/instability.md) tem prioridade antes da guarda. O stat não mantém chunk carregado.

## Estado e interoperabilidade

`CustomStat.getValue/setValue` usa o mapa de `ApothSpawnerTile`. [Persistência](../systems/persistence.md) por `saveAdditional/loadAdditional` em `stats` → `apothic_spawners:ignore_players` via codec. Na ausência da entrada, o getter devolve o padrão. A leitura preenche chaves reconhecidas, sem limpar previamente o mapa. O update tag herdado de `SpawnerBlockEntity` inclui os stats. A autoridade é do servidor. `getOwner()` indica a block entity, sem registrar o jogador como dono da geração.

Uma perk de proximidade teria de observar a decisão final junto da distância. Usar só R não captura o curto-circuito. A geração sem jogador invalida crédito automático por proximidade ou por titularidade presumida. O registro e a interface `SpawnerStat` pertencem ao provider. Os pontos de leitura descritos não constituem hooks homologados. Black Arcana só faria a ponte após validação, RPG Skill Tree decidiria perk e Mastery uma vez por resultado autoritativo e Enshrouded exibiria o estado.

## Evidência e validação

[Consumidor no release](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/block/ApothSpawnerTile.java#L251-L328) · [manifesto SHA-exato](../EXACT-1.4.0-N2-EVIDENCE.json) · [reprodução e host](../EXACT-1.4.0-N2-SCOPE.md). Com `JAR` apontando para o artefato acima, conferir os offsets com `javap -p -c -s -classpath "$JAR" 'dev.shadowsoffire.apothic_spawners.block.ApothSpawnerTile$SpawnerLogicExt'`.

QA proposta — Testar ausência de jogadores com chunk ativo e inativo, espectador, borda exata, redstone sem sinal, pausa e retomada de Delay e geração sem inventar beneficiário.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
