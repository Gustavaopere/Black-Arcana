# Max Spawn Delay · Atraso Máx. de Geração

**Apothic Spawners 1.4.0** · `apothic_spawners:max_delay` · estatística inteira de `apothic_spawners:spawner_stat` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21

`ApothicSpawners-1.21.1-1.4.0.jar` · SHA-1 `b3be29751daea738e691db8949cce079e5aae3be`

Os nomes vêm de `stat.apothic_spawners.max_delay` em `assets/apothic_spawners/lang/{en_us,pt_br}.json`. **Interpretação técnica** — Limite superior exclusivo do atraso aleatório. A espera efetiva pode exceder o parâmetro por pausas, bloqueios e pelo ramo de mínimo dominante.

## Efeito e limites

O construtor de `BaseSpawner` inicializa `maxSpawnDelay` em **800 ticks** antes de NBT ou modificadores. [ApothSpawnerTile.SpawnerLogicExt][consumer] usa esse campo no [ciclo de geração](../systems/spawn-cycle.md).

Em `SpawnerLogicExt.delay(Level,BlockPos)` os campos `M = maxSpawnDelay` e `m = minSpawnDelay` são comparados em @1–8. Com `M > m`, `nextInt(M − m)` em @40 e soma com m dão inteiros de `m` até `M−1`. Com `M ≤ m`, a escrita em @16 fixa o contador em [m](min-delay.md). Assim 800 → 780 por um relógio muda o último valor padrão de 799 para 779. M=20 com m=200 fixa 200. Elevar apenas M nessa região não altera a cadência até ultrapassar m. Não recalcula o `spawnDelay` em curso, inicialmente 20 na construção do host antes de NBT.

Em `serverTick(ServerLevel,BlockPos)` a instabilidade desvia o fluxo em @4 e `isActivated` em @40 exige presença ou dispensa de jogador e eventual sinal. Só o ciclo normal ativo processa `Delay`. Com −1 chama `delay` em @57. Se o contador agora é positivo, decrementa uma vez e encerra o ramo, inclusive na transição 1 → 0. Uma reposição positiva D no fim de um lote, em condições contínuas, permite a próxima tentativa D+1 ticks ativos depois.

Também há reposição por `setEntityId` com mundo disponível, tipo ausente, criação nula, excesso de vizinhos, falha reportada por `tryAddFreshEntityWithPassengers` ou conclusão de lote com algum retorno positivo. Se todas as tentativas apenas falham em colisão, regras ou posição, o laço termina sem reposição. Há nova oportunidade no próximo tick ativo. `delay` ainda consulta os potenciais ponderados e emite o evento de bloco 1 em @75. `BaseSpawner.onEventTriggered` usa no cliente o mínimo para animar, sem revelar por esse evento o sorteio do servidor.

## Como o valor muda

[SpawnerStats.MAX_DELAY][stat] é um `VanillaStat`. `<clinit>` @68 registra a referência no campo estático. `lambda$static$2` @4 lê `tile.spawner.maxSpawnDelay` e `lambda$static$3` @8 escreve o inteiro. O provedor expõe o campo do host por `META-INF/accesstransformer.cfg` e instala `SpawnerLogicExt` em `ApothSpawnerTile.<init>` @36.

| Receita original sobre x | Ingrediente na mão de uso | Resultado pedido |
|---|---|---|
| [Direta](../modifiers/max-delay.md) | `minecraft:clock` | `max(20, x − 20)` |
| [Inversa](../modifiers/max-delay-inverse.md) | Mesmo item com `minecraft:quartz` na outra mão | `min(1600, x + 20)` |

`ApothSpawnerBlock.useItemOn` procura o modificador da tile em @52, aplica em @66 e separa a previsão cliente em @73. Entre as duas receitas originais, a inversa tem preferência e conserva o quartzo. No servidor, êxito fora do criativo consome uma unidade do item de uso. O êxito aciona o critério, solicita atualização e marca `modified`. Sem receita ou sem êxito, devolve `PASS_TO_DEFAULT_BLOCK_INTERACTION`. Mana, projétil, dano direto, nível e taxa por tick são N/A para este campo de configuração.

[VanillaStat.applyModifier][apply] soma em `int`, limita pelo mínimo e depois máximo opcionais e escreve. Os getters chamam `Integer.valueOf` em @7. Em @39, `applyModifier` compara por referência os `Integer` lidos antes e depois. Em 1600, fora do cache usual de `Integer`, a inversa saturada pode sinalizar sucesso e cobrar sem alteração numérica. `StatModifier.apply` em modo `set` compara referências em @81 e escreve diretamente, sem esses limites. A [seleção de receitas](../systems/modifier-application.md) depende do reload. Se os recursos do Apotheosis 8.8.0 prevalecerem, podem desativar o par original. Se carregadas, as receitas externas `tier/{frontier,ascent,summit,pinnacle}` atribuem a este campo, por `set`, respectivamente 600, 400, 200, 20 junto a outros quatro campos.

## Estado e interoperabilidade

[Persistência](../systems/persistence.md) por bloco e dimensão. `SpawnerLogicExt.getOwner()` aponta para a tile. O jogador que paga não ganha autoria dos futuros spawns. A API `SpawnerStat<Integer>.getValue(ApothSpawnerTile)` lê o valor corrente. O codec de entrada aceita −32768…32767. `BaseSpawner.save` grava `MaxSpawnDelay` como `short` na raiz, fora do mapa `stats`. `load` lê esse campo no grupo condicionado à presença numérica de `MinSpawnDelay`. A conversão na gravação pode truncar um valor externo fora da faixa. `SpawnerBlockEntity.getUpdateTag` remove `SpawnPotentials` e conserva o campo. Não há mensagem exclusiva desta estatística.

Uma perk de redução da variância poderia estreitar M em relação a m. Interpretar M como teto inclusivo ou multiplicar também o decremento alteraria o contrato. O ponto de leitura é observável. A intervenção por perk permanece hipotética. Apothic controla o ciclo. Black Arcana exigiria um contrato validado no servidor. RPG Skill Tree deveria deduplicar Mastery por resultado confirmado e Enshrouded apenas apresentar o estado.

## Verificação

[Reprodução e comandos](../EXACT-1.4.0-N2-SCOPE.md) · [Selo binário](../EXACT-1.4.0-N2-EVIDENCE.json). Conferir `javap -classpath "$JAR" -p -c -s 'dev.shadowsoffire.apothic_spawners.block.ApothSpawnerTile$SpawnerLogicExt'` e os acessos em `stats.SpawnerStats`. Os offsets acima foram conferidos no JAR. **NÃO VERIFICADO** no pack ativo — conferir a precedência após reload, confrontar M=m+1, M=m, M<m e cronômetro pausado, medir o máximo sorteado e repetir a inversa em 1600 com o cache JVM efetivo. Comparar os valores antes e depois de recarregar o chunk.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`

[stat]: https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/stats/SpawnerStats.java#L18
[consumer]: https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/block/ApothSpawnerTile.java#L256-L268
[apply]: https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/stats/VanillaStat.java
