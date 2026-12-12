# Silent · Silencioso

**Apothic Spawners 1.4.0** · `apothic_spawners:silent` · estatística do gerador · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21

`ApothicSpawners-1.21.1-1.4.0.jar` · SHA-1 `b3be29751daea738e691db8949cce079e5aae3be`

Os nomes vêm de `stat.apothic_spawners.silent` em `assets/apothic_spawners/lang/{en_us,pt_br}.json`. **Interpretação técnica** — Marca a entidade como silenciosa para as rotinas que respeitam a flag nativa de som.

## Registro, parâmetros e custo

[SpawnerStats](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/stats/SpawnerStats.java#L27-L46) publica `SILENT` em `<clinit>` @301 no registro `apothic_spawners:spawner_stat`. `BooleanStat(false)` e `Codec.BOOL`. No modo padrão `add`, `BooleanStat.applyModifier` grava o valor solicitado e compara os booleanos primitivos (@32). A direta habilita e a inversa desabilita. Não há níveis acumulados.

A edição original usa `#minecraft:wool` na [receita direta](../modifiers/silent.md) e exige também `minecraft:quartz` na outra mão para a [inversa](../modifiers/silent-inverse.md). O quartzo é mantido. `ApothSpawnerBlock.useItemOn` aplica a receita encontrada ao bloco antes de checar o lado. No sucesso, o servidor consome uma unidade do ingrediente, salvo criativo. Se falhar, não cobra. Mana, cargas e cooldown próprios são N/A porque o stat é uma configuração do bloco, sem custo por tick ou por criatura.

A [seleção por dados](../systems/modifier-application.md) depende das receitas vencedoras após reload. Apotheosis 8.8.0 pode suprimir as originais e oferece `apotheosis:silent_spawner_rune` em modo `set` para verdadeiro na direta ou falso na inversa. Ordem efetiva do pack — NÃO VERIFICADO.

## Execução e efeito

No [ciclo normal](../systems/spawn-cycle.md), `ApothSpawnerTile$SpawnerLogicExt.serverTick(ServerLevel, BlockPos)` percorre raiz e passageiros já presentes (@558) depois da colisão, leitura da entidade e limite local. O efeito vem **antes** da validação de posição da raiz mob (@639), da finalização (@712) e da tentativa de inserção (@739). Um veto posterior pode descartar a tentativa. No host `ServerLevel.tryAddFreshEntityWithPassengers`, UUID já carregado retorna falso. O retorno verdadeiro após delegar não confirma a admissão de cada passageiro. A [instabilidade](../systems/instability.md) segue outro ciclo.

Em `lambda$serverTick$2(Entity)` @78–95, valor ligado solicita `Entity.setSilent(true)`. O destinatário pode ser a raiz ou qualquer passageiro, inclusive entidade que não seja mob. Se desligado, não desfaz um `Silent` herdado do NBT. A gravação ocorre uma vez por destinatário preparado, sem raio de silêncio, aura, multiplicador de volume, teste de distância do ouvinte nem contagem regressiva.

No host `Entity.setSilent(boolean)` atualiza `DATA_SILENT` sincronizado. Os overloads `Entity.playSound(SoundEvent)` e `playSound(SoundEvent,float,float)` só prosseguem com `!isSilent()`. O teste não engloba chamadas independentes ao nível. Depois que `tryAddFreshEntityWithPassengers` retorna true, o gerador ainda pede o evento visual de geração e chama `Mob.spawnAnim()` @774 para raiz mob. Também não há remoção de IA, de colisão, de eventos de jogo ou de alvo pelo stat. Silêncio sonoro não demonstra invisibilidade ou imunidade à detecção.

O host `Entity.saveWithoutId` escreve `Silent` quando verdadeiro e `Entity.load` restaura o booleano se presente. A cópia normal via `restoreFrom` passa pelo NBT. O gerador não reescreve a flag nas entidades já inseridas e não possui timer de restauração. Outra rotina pode alterá-la mais tarde.

## Estado e interoperabilidade

`CustomStat.getValue/setValue` usa o mapa de `ApothSpawnerTile`. [Persistência](../systems/persistence.md) por `saveAdditional/loadAdditional` em `stats` → `apothic_spawners:silent` via codec. Na ausência da entrada, o getter devolve o padrão. A leitura preenche chaves reconhecidas, sem limpar previamente o mapa. O update tag herdado de `SpawnerBlockEntity` inclui os stats. A autoridade é do servidor. `getOwner()` indica a block entity, sem registrar o jogador como dono da geração.

Uma perk que considere barulho deve distinguir a flag nativa do som realmente emitido e de um evento de vibração. O setter é um ponto de observação e não dá origem a um lançamento para cada som omitido. O registro e a interface `SpawnerStat` pertencem ao provider. Os pontos de leitura descritos não constituem hooks homologados. Black Arcana só faria a ponte após validação, RPG Skill Tree decidiria perk e Mastery uma vez por resultado autoritativo e Enshrouded exibiria o estado.

## Evidência e validação

[Consumidor no release](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/block/ApothSpawnerTile.java#L379-L432) · [manifesto SHA-exato](../EXACT-1.4.0-N2-EVIDENCE.json) · [reprodução e host](../EXACT-1.4.0-N2-SCOPE.md). Com `JAR` apontando para o artefato acima, conferir os offsets com `javap -p -c -s -classpath "$JAR" 'dev.shadowsoffire.apothic_spawners.block.ApothSpawnerTile$SpawnerLogicExt'`.

QA proposta — Confrontar som emitido por Entity.playSound e som direto do nível, raiz e passageiro, Silent preexistente com stat desligado, animação do bloco e persistência no cliente após reload.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
