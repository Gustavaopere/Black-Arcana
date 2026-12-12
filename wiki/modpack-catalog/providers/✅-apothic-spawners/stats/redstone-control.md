# Redstone Control · Controle de Redstone

**Apothic Spawners 1.4.0** · `apothic_spawners:redstone_control` · estatística do gerador · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21

`ApothicSpawners-1.21.1-1.4.0.jar` · SHA-1 `b3be29751daea738e691db8949cce079e5aae3be`

Os nomes vêm de `stat.apothic_spawners.redstone_control` em `assets/apothic_spawners/lang/{en_us,pt_br}.json`. **Interpretação técnica** — Exige energia adjacente para que o gerador avance no ciclo normal. Atua como condição contínua de habilitação.

## Registro, parâmetros e custo

[SpawnerStats](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/stats/SpawnerStats.java#L27-L46) publica `REDSTONE_CONTROL` em `<clinit>` @244 no registro `apothic_spawners:spawner_stat`. `BooleanStat(false)` e `Codec.BOOL`. No modo padrão `add`, `BooleanStat.applyModifier` grava o valor solicitado e compara os booleanos primitivos (@32). A direta habilita e a inversa desabilita. Não há níveis acumulados.

A edição original usa `minecraft:comparator` na [receita direta](../modifiers/redstone-control.md) e exige também `minecraft:quartz` na outra mão para a [inversa](../modifiers/redstone-control-inverse.md). O quartzo é mantido. `ApothSpawnerBlock.useItemOn` aplica a receita encontrada ao bloco antes de checar o lado. No sucesso, o servidor consome uma unidade do ingrediente, salvo criativo. Se falhar, não cobra. Mana, cargas e cooldown próprios são N/A porque o stat é uma configuração do bloco, sem custo por tick ou por criatura.

A [seleção por dados](../systems/modifier-application.md) depende das receitas vencedoras após reload. Apotheosis 8.8.0 pode suprimir as originais e oferece `apotheosis:redstone_control_spawner_rune` em modo `set` para verdadeiro na direta ou falso na inversa. Ordem efetiva do pack — NÃO VERIFICADO.

## Execução e efeito

A condição pertence ao próprio bloco no [ciclo normal](../systems/spawn-cycle.md). Não seleciona alvo de ataque, não altera a área de geração nem assegura que uma tentativa resulte em entidade adicionada.

Em `isActivated(Level, BlockPos)` @1–59, a condição é `(ignore_players || isNearPlayer) && (!redstone_control || hasNeighborSignal)`. O primeiro termo ainda depende de [Ignore Players](ignore-players.md) ou da proximidade. Se falhar, a parte elétrica nem é consultada. Em @36 o valor desligado dispensa o sinal. Ligado, usa @59 `ApothSpawnerTile.this.level.hasNeighborSignal(pos)` no nível associado ao bloco.

No host, `SignalGetter.hasNeighborSignal` consulta `getSignal` nos seis vizinhos ortogonais, em ordem baixo, cima, norte, sul, oeste e leste. Basta **uma leitura positiva**. Intensidade 1 ou 15 produz o mesmo booleano. Não há limite de tempo para manter o estado, consumo de energia, disparo por borda ou aceleração proporcional ao sinal.

`clientTick(Level, BlockPos)` @173 condiciona animação e decremento local. `serverTick(ServerLevel, BlockPos)` @40 condiciona inicialização de `Delay = -1`, decremento de espera positiva e tentativas. Cortar energia pausa o ciclo, sem zerar Delay. Um pulso com atraso positivo pode gastar um tick sem criar entidade. O caminho prioritário de [instabilidade](../systems/instability.md) retorna antes do teste. O sinal se lê novamente a cada decisão, sem armazenamento da última potência neste stat.

## Estado e interoperabilidade

`CustomStat.getValue/setValue` usa o mapa de `ApothSpawnerTile`. [Persistência](../systems/persistence.md) por `saveAdditional/loadAdditional` em `stats` → `apothic_spawners:redstone_control` via codec. Na ausência da entrada, o getter devolve o padrão. A leitura preenche chaves reconhecidas, sem limpar previamente o mapa. O update tag herdado de `SpawnerBlockEntity` inclui os stats. A autoridade é do servidor. `getOwner()` indica a block entity, sem registrar o jogador como dono da geração.

Uma condição elétrica de perk teria de considerar também o termo do jogador e os ticks em que o bloco é processado. Contabilizar flanco ou potência como geração efetiva confundiria entradas com o resultado. A trilha elétrica permanece do host. O registro e a interface `SpawnerStat` pertencem ao provider. Os pontos de leitura descritos não constituem hooks homologados. Black Arcana só faria a ponte após validação, RPG Skill Tree decidiria perk e Mastery uma vez por resultado autoritativo e Enshrouded exibiria o estado.

## Evidência e validação

[Consumidor no release](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/block/ApothSpawnerTile.java#L251-L328) · [manifesto SHA-exato](../EXACT-1.4.0-N2-EVIDENCE.json) · [reprodução e host](../EXACT-1.4.0-N2-SCOPE.md). Com `JAR` apontando para o artefato acima, conferir os offsets com `javap -p -c -s -classpath "$JAR" 'dev.shadowsoffire.apothic_spawners.block.ApothSpawnerTile$SpawnerLogicExt'`.

QA proposta — Testar 0, 1 e 15 por face, pulso único, jogador ausente nas duas configurações de Ignore Players, corte com atraso positivo, chunk recarregado e instabilidade.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
