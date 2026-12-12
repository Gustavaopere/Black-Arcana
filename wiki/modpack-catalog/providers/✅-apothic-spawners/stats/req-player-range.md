# Activation Range · Alcance de Ativação

**Apothic Spawners 1.4.0** · `apothic_spawners:req_player_range` · estatística inteira de `apothic_spawners:spawner_stat` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21

`ApothicSpawners-1.21.1-1.4.0.jar` · SHA-1 `b3be29751daea738e691db8949cce079e5aae3be`

Os nomes vêm de `stat.apothic_spawners.req_player_range` em `assets/apothic_spawners/lang/{en_us,pt_br}.json`. **Interpretação técnica** — Raio de presença de jogador para ativação. Define se a contagem e as tentativas ordinárias avançam.

## Efeito e limites

O construtor de `BaseSpawner` inicializa `requiredPlayerRange` em **16 blocos** antes de NBT ou modificadores. [ApothSpawnerTile.SpawnerLogicExt][consumer] usa esse campo no [ciclo de geração](../systems/spawn-cycle.md).

`SpawnerLogicExt.isActivated(Level,BlockPos)` testa [ignore_players](ignore-players.md) em @1 antes de chamar `BaseSpawner.isNearPlayer` em @19. Sem dispensa, `EntityGetter.hasNearbyAlivePlayer` procura na lista do nível ao menos um jogador vivo e não espectador. Criativo é elegível. A distância quadrática vai da posição do jogador ao centro P + (½, ½, ½), em três eixos, sem teste de visibilidade. Com R≥0 exige `d² < R²`. Para R=16, exatamente 256 já falha. R=0 falha mesmo no centro. Com R negativo basta um jogador elegível no nível.

A expressão final é `(ignorePlayers || perto) && (!redstoneControl || sinal)`. [Redstone](redstone-control.md) em @36/@59 consulta `hasNeighborSignal` inclusive quando há dispensa de jogador. `serverTick` desvia a instabilidade antes dessa expressão e a chama em @40 no fluxo normal. Se falsa, o contador fica pausado e não há tentativa. Se verdadeira, ainda aplicam-se espera, colisão, regras, vizinhança e aceitação da entidade. `clientTick` consulta a ativação em @173 para animação e decremento visual. Aumentar o raio não mantém chunks carregados e não amplia a [área de geração](spawn-range.md).

## Como o valor muda

[SpawnerStats.REQ_PLAYER_RANGE][stat] é um `VanillaStat`. `<clinit>` @143 registra a referência no campo estático. `lambda$static$8` @4 lê `tile.spawner.requiredPlayerRange` e `lambda$static$9` @8 escreve o inteiro. O provedor expõe o campo do host por `META-INF/accesstransformer.cfg` e instala `SpawnerLogicExt` em `ApothSpawnerTile.<init>` @36.

| Receita original sobre x | Ingrediente na mão de uso | Resultado pedido |
|---|---|---|
| [Direta](../modifiers/player-range.md) | `minecraft:prismarine_crystals` | `min(48, x + 4)` |
| [Inversa](../modifiers/player-range-inverse.md) | Mesmo item com `minecraft:quartz` na outra mão | `max(1, x − 4)` |

`ApothSpawnerBlock.useItemOn` procura o modificador da tile em @52, aplica em @66 e separa a previsão cliente em @73. Entre as duas receitas originais, a inversa tem preferência e conserva o quartzo. No servidor, êxito fora do criativo consome uma unidade do item de uso. O êxito aciona o critério, solicita atualização e marca `modified`. Sem receita ou sem êxito, devolve `PASS_TO_DEFAULT_BLOCK_INTERACTION`. Mana, projétil, dano direto, nível e taxa por tick são N/A para este campo de configuração.

[VanillaStat.applyModifier][apply] soma em `int`, limita pelo mínimo e depois máximo opcionais e escreve. Os getters chamam `Integer.valueOf` em @7. Em @39, `applyModifier` compara por referência os `Integer` lidos antes e depois. Os limites originais caem no intervalo de cache obrigatório de `Integer`. Reaplicar a receita no respectivo limite devolve falso para essa mudança isolada. `StatModifier.apply` em modo `set` compara referências em @81 e escreve diretamente, sem esses limites. A [seleção de receitas](../systems/modifier-application.md) depende do reload. Se os recursos do Apotheosis 8.8.0 prevalecerem, podem desativar o par original. Se carregadas, as receitas externas `tier/{frontier,ascent,summit,pinnacle}` atribuem a este campo, por `set`, respectivamente 24, 32, 40, 48 junto a outros quatro campos.

## Estado e interoperabilidade

[Persistência](../systems/persistence.md) por bloco e dimensão. `SpawnerLogicExt.getOwner()` aponta para a tile. O jogador que paga não ganha autoria dos futuros spawns. A API `SpawnerStat<Integer>.getValue(ApothSpawnerTile)` lê o valor corrente. O codec de entrada aceita −32768…32767. `BaseSpawner.save` grava `RequiredPlayerRange` como `short` na raiz, fora do mapa `stats`. `load` lê esse campo no grupo condicionado à presença numérica de `MaxNearbyEntities`. A conversão na gravação pode truncar um valor externo fora da faixa. `SpawnerBlockEntity.getUpdateTag` remove `SpawnPotentials` e conserva o campo. Não há mensagem exclusiva desta estatística.

Uma perk de proximidade poderia ajustar o raio. O teste existencial não retorna a identidade de quem ativou o gerador. Em multiplayer um jogador extra não acrescenta ciclos nem autoriza crédito coletivo. O ponto de leitura é observável. A intervenção por perk permanece hipotética. Apothic controla o ciclo. Black Arcana exigiria um contrato validado no servidor. RPG Skill Tree deveria deduplicar Mastery por resultado confirmado e Enshrouded apenas apresentar o estado.

## Verificação

[Reprodução e comandos](../EXACT-1.4.0-N2-SCOPE.md) · [Selo binário](../EXACT-1.4.0-N2-EVIDENCE.json). Conferir `javap -classpath "$JAR" -p -c -s 'dev.shadowsoffire.apothic_spawners.block.ApothSpawnerTile$SpawnerLogicExt'` e os acessos em `stats.SpawnerStats`. Os offsets acima foram conferidos no JAR. **NÃO VERIFICADO** no pack ativo — conferir a precedência após reload, comparar distâncias abaixo, iguais e acima de 16, espectador, criativo, dois jogadores, dispensa de presença e exigência de redstone. Comparar os valores antes e depois de recarregar o chunk.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`

[stat]: https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/stats/SpawnerStats.java#L24
[consumer]: https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/block/ApothSpawnerTile.java#L251-L254
[apply]: https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/stats/VanillaStat.java
