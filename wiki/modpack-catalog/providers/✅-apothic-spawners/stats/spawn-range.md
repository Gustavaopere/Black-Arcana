# Spawn Range · Alcance de Geração

**Apothic Spawners 1.4.0** · `apothic_spawners:spawn_range` · estatística inteira de `apothic_spawners:spawner_stat` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21

`ApothicSpawners-1.21.1-1.4.0.jar` · SHA-1 `b3be29751daea738e691db8949cce079e5aae3be`

Os nomes vêm de `stat.apothic_spawners.spawn_range` em `assets/apothic_spawners/lang/{en_us,pt_br}.json`. **Interpretação técnica** — Escala horizontal das posições de tentativa e margem tridimensional da busca de vizinhos. Um aumento afeta ambas.

## Efeito e limites

O construtor de `BaseSpawner` inicializa `spawnRange` em **4 blocos** antes de NBT ou modificadores. [ApothSpawnerTile.SpawnerLogicExt][consumer] usa esse campo no [ciclo de geração](../systems/spawn-cycle.md).

`SpawnerLogicExt.serverTick(ServerLevel,BlockPos)` processa apenas o ciclo normal ativo, com espera vencida. Em @156–278 lê `Pos` como lista de doubles. Um, dois ou três valores substituem respectivamente X, também Y e também Z. Para cada coordenada ausente aplica as regras abaixo.

| Eixo | Cálculo a partir da coordenada inteira P do bloco |
|---|---|
| X e Z | `P + 0,5 + (U − V) × R`, dois `nextDouble()` por eixo em [0,1). Distribuição triangular centrada em P+0,5, deslocamento entre −4 e +4 sem extremos no padrão. |
| Y | `P + nextInt(3) − 1` em @231, um entre −1, 0 e +1 de deslocamento, independente de R. |

O suporte horizontal é quadrado. Não há corte circular. `noCollision` em @302 usa a AABB da espécie na posição calculada. Falhas de espaço e de regras podem consumir a tentativa sem criação. Em @523–527 o mesmo R infla em X/Y/Z o cubo unitário do gerador para [max_nearby_entities](max-nearby-entities.md), mesmo com `Pos` completo. Com R=4 o lado é 9, com R=6 passa a 13.

A consulta `getEntitiesOfClass(entity.getClass(), caixa)` em @530 usa no host `EntityGetter` com `NO_SPECTATORS` e `EntityTypeTest.forClass` com `Class.isInstance`. Inclui subclasses compatíveis, sem exigir a mesma chave de tipo, relação com este gerador, equipe ou linha de visão. Na busca por seções, `EntitySection.getEntities` verifica a interseção da caixa da entidade. `Level.getEntities` no NeoForge também examina partes de entidades compostas que interceptam a área e passam no filtro.

Atingir o limite local repõe a espera e encerra o lote. Ainda restam a avaliação de posição dos mobs e o pedido de inserção do grupo. A ativação por [jogador](req-player-range.md) usa outra distância.

## Como o valor muda

[SpawnerStats.SPAWN_RANGE][stat] é um `VanillaStat`. `<clinit>` @168 registra a referência no campo estático. `lambda$static$10` @4 lê `tile.spawner.spawnRange` e `lambda$static$11` @8 escreve o inteiro. O provedor expõe o campo do host por `META-INF/accesstransformer.cfg` e instala `SpawnerLogicExt` em `ApothSpawnerTile.<init>` @36.

| Receita original sobre x | Ingrediente na mão de uso | Resultado pedido |
|---|---|---|
| [Direta](../modifiers/spawn-range.md) | `minecraft:piston` | `min(32, x + 2)` |
| [Inversa](../modifiers/spawn-range-inverse.md) | Mesmo item com `minecraft:quartz` na outra mão | `max(1, x − 2)` |

`ApothSpawnerBlock.useItemOn` procura o modificador da tile em @52, aplica em @66 e separa a previsão cliente em @73. Entre as duas receitas originais, a inversa tem preferência e conserva o quartzo. No servidor, êxito fora do criativo consome uma unidade do item de uso. O êxito aciona o critério, solicita atualização e marca `modified`. Sem receita ou sem êxito, devolve `PASS_TO_DEFAULT_BLOCK_INTERACTION`. Mana, projétil, dano direto, nível e taxa por tick são N/A para este campo de configuração.

[VanillaStat.applyModifier][apply] soma em `int`, limita pelo mínimo e depois máximo opcionais e escreve. Os getters chamam `Integer.valueOf` em @7. Em @39, `applyModifier` compara por referência os `Integer` lidos antes e depois. Os limites originais caem no intervalo de cache obrigatório de `Integer`. Reaplicar a receita no respectivo limite devolve falso para essa mudança isolada. `StatModifier.apply` em modo `set` compara referências em @81 e escreve diretamente, sem esses limites. A [seleção de receitas](../systems/modifier-application.md) depende do reload. Se os recursos do Apotheosis 8.8.0 prevalecerem, podem desativar o par original. O par externo usa `apotheosis:spawn_range_spawner_rune` com os mesmos passos e limites, fora das quatro receitas de tier.

## Estado e interoperabilidade

[Persistência](../systems/persistence.md) por bloco e dimensão. `SpawnerLogicExt.getOwner()` aponta para a tile. O jogador que paga não ganha autoria dos futuros spawns. A API `SpawnerStat<Integer>.getValue(ApothSpawnerTile)` lê o valor corrente. O codec de entrada aceita −32768…32767. `BaseSpawner.save` grava `SpawnRange` como `short` na raiz, fora do mapa `stats`. `load` lê esse campo no grupo condicionado à presença numérica de `SpawnRange`. A conversão na gravação pode truncar um valor externo fora da faixa. `SpawnerBlockEntity.getUpdateTag` remove `SpawnPotentials` e conserva o campo. Não há mensagem exclusiva desta estatística.

Uma perk de dispersão poderia mirar o cálculo de X/Z. Alterar o campo compartilhado ampliaria a busca de vizinhos e poderia reduzir a produção. Mesmo com posições fixas persiste esse segundo efeito. O ponto de leitura é observável. A intervenção por perk permanece hipotética. Apothic controla o ciclo. Black Arcana exigiria um contrato validado no servidor. RPG Skill Tree deveria deduplicar Mastery por resultado confirmado e Enshrouded apenas apresentar o estado.

## Verificação

[Reprodução e comandos](../EXACT-1.4.0-N2-SCOPE.md) · [Selo binário](../EXACT-1.4.0-N2-EVIDENCE.json). Conferir `javap -classpath "$JAR" -p -c -s 'dev.shadowsoffire.apothic_spawners.block.ApothSpawnerTile$SpawnerLogicExt'` e os acessos em `stats.SpawnerStats`. Os offsets acima foram conferidos no JAR. **NÃO VERIFICADO** no pack ativo — conferir a precedência após reload, medir X/Z e Y com R=4 e R=6, listas Pos de zero a três coordenadas, colisões na borda e vizinho só incluído pela expansão vertical. Comparar os valores antes e depois de recarregar o chunk.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`

[stat]: https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/stats/SpawnerStats.java#L26
[consumer]: https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/block/ApothSpawnerTile.java#L336-L376
[apply]: https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/stats/VanillaStat.java
