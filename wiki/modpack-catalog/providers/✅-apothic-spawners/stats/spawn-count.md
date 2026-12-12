# Spawn Count · Quantidade de Geração

**Apothic Spawners 1.4.0** · `apothic_spawners:spawn_count` · estatística inteira de `apothic_spawners:spawner_stat` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21

`ApothicSpawners-1.21.1-1.4.0.jar` · SHA-1 `b3be29751daea738e691db8949cce079e5aae3be`

Os nomes vêm de `stat.apothic_spawners.spawn_count` em `assets/apothic_spawners/lang/{en_us,pt_br}.json`. **Interpretação técnica** — Orçamento de iterações do ciclo normal. Cada tentativa trata uma raiz de SpawnData, com possível grupo de passageiros.

## Efeito e limites

O construtor de `BaseSpawner` inicializa `spawnCount` em **4 tentativas por lote** antes de NBT ou modificadores. [ApothSpawnerTile.SpawnerLogicExt][consumer] usa esse campo no [ciclo de geração](../systems/spawn-cycle.md).

Em `SpawnerLogicExt.serverTick(ServerLevel,BlockPos)` o estado instável desvia em @4 para [outro processo](../systems/instability.md), com 12 tentativas próprias. O fluxo normal exige `isActivated` em @40 e contador disponível. `spawnDelay == −1` pede reposição e contador positivo apenas decresce. Um `SpawnData` é obtido antes do laço. Em @104–107 testa `i < spawnCount` desde zero. Valores ≤0 não executam o corpo nem armam reposição por êxito.

| Resultado por tentativa | Consequência no lote |
|---|---|
| Colisão, reprovação das regras ou `checkSpawnPositionSpawner` negativo | Gasta uma iteração e segue à próxima. |
| Tipo ausente, carregamento nulo, [limite local](max-nearby-entities.md) atingido ou inserção retornando falso | Chama `delay` em @139, @469, @552 ou @748 e sai do método. |
| Inserção retornando verdadeiro | Sinaliza sucesso e continua. No fim normal com sucesso chama `delay` em @792. |
| Somente falhas que seguem o laço | Mantém vencido o contador, sujeito a novo tick ativo. |

O `PositionCheck` de mobs pode substituir a verificação padrão. `EventHooks.finalizeMobSpawnSpawner` em @712 antecede equipamento e inserção.

`ServerLevel.tryAddFreshEntityWithPassengers` em @739 rejeita o grupo se algum UUID já estiver carregado. No outro ramo, `ServerLevelAccessor.addFreshEntityWithPassengers` itera o grupo sem acumular os resultados individuais de `addFreshEntity`. Assim, o retorno positivo usado pelo gerador para partículas, animação de mob e reposição pode coexistir com rejeição de uma ou mais entidades pelo host.

## Como o valor muda

[SpawnerStats.SPAWN_COUNT][stat] é um `VanillaStat`. `<clinit>` @93 registra a referência no campo estático. `lambda$static$4` @4 lê `tile.spawner.spawnCount` e `lambda$static$5` @8 escreve o inteiro. O provedor expõe o campo do host por `META-INF/accesstransformer.cfg` e instala `SpawnerLogicExt` em `ApothSpawnerTile.<init>` @36.

| Receita original sobre x | Ingrediente na mão de uso | Resultado pedido |
|---|---|---|
| [Direta](../modifiers/spawn-count.md) | `minecraft:fermented_spider_eye` | `min(16, x + 2)` |
| [Inversa](../modifiers/spawn-count-inverse.md) | Mesmo item com `minecraft:quartz` na outra mão | `max(1, x − 2)` |

`ApothSpawnerBlock.useItemOn` procura o modificador da tile em @52, aplica em @66 e separa a previsão cliente em @73. Entre as duas receitas originais, a inversa tem preferência e conserva o quartzo. No servidor, êxito fora do criativo consome uma unidade do item de uso. O êxito aciona o critério, solicita atualização e marca `modified`. Sem receita ou sem êxito, devolve `PASS_TO_DEFAULT_BLOCK_INTERACTION`. Mana, projétil, dano direto, nível e taxa por tick são N/A para este campo de configuração.

[VanillaStat.applyModifier][apply] soma em `int`, limita pelo mínimo e depois máximo opcionais e escreve. Os getters chamam `Integer.valueOf` em @7. Em @39, `applyModifier` compara por referência os `Integer` lidos antes e depois. Os limites originais caem no intervalo de cache obrigatório de `Integer`. Reaplicar a receita no respectivo limite devolve falso para essa mudança isolada. `StatModifier.apply` em modo `set` compara referências em @81 e escreve diretamente, sem esses limites. A [seleção de receitas](../systems/modifier-application.md) depende do reload. Se os recursos do Apotheosis 8.8.0 prevalecerem, podem desativar o par original. Se carregadas, as receitas externas `tier/{frontier,ascent,summit,pinnacle}` atribuem a este campo, por `set`, respectivamente 7, 10, 13, 16 junto a outros quatro campos.

## Estado e interoperabilidade

[Persistência](../systems/persistence.md) por bloco e dimensão. `SpawnerLogicExt.getOwner()` aponta para a tile. O jogador que paga não ganha autoria dos futuros spawns. A API `SpawnerStat<Integer>.getValue(ApothSpawnerTile)` lê o valor corrente. O codec de entrada aceita −32768…32767. `BaseSpawner.save` grava `SpawnCount` como `short` na raiz, fora do mapa `stats`. `load` lê esse campo no grupo condicionado à presença numérica de `MinSpawnDelay`. A conversão na gravação pode truncar um valor externo fora da faixa. `SpawnerBlockEntity.getUpdateTag` remove `SpawnPotentials` e conserva o campo. Não há mensagem exclusiva desta estatística.

Uma perk de quantidade poderia ajustar o orçamento. Um gerador com limite local já atingido para no primeiro bloqueio. Contar laços, passageiros ou animações como invocações do jogador duplicaria crédito. O ponto de leitura é observável. A intervenção por perk permanece hipotética. Apothic controla o ciclo. Black Arcana exigiria um contrato validado no servidor. RPG Skill Tree deveria deduplicar Mastery por resultado confirmado e Enshrouded apenas apresentar o estado.

## Verificação

[Reprodução e comandos](../EXACT-1.4.0-N2-SCOPE.md) · [Selo binário](../EXACT-1.4.0-N2-EVIDENCE.json). Conferir `javap -classpath "$JAR" -p -c -s 'dev.shadowsoffire.apothic_spawners.block.ApothSpawnerTile$SpawnerLogicExt'` e os acessos em `stats.SpawnerStats`. Os offsets acima foram conferidos no JAR. **NÃO VERIFICADO** no pack ativo — conferir a precedência após reload, comparar quatro tentativas livres com colisão total, UUID repetido, veto de entrada, passageiros e vizinhança saturada na segunda tentativa. Comparar os valores antes e depois de recarregar o chunk.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`

[stat]: https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/stats/SpawnerStats.java#L20
[consumer]: https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/block/ApothSpawnerTile.java#L307-L440
[apply]: https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/stats/VanillaStat.java
