# Max Entities · Máx. de Entidades

**Apothic Spawners 1.4.0** · `apothic_spawners:max_nearby_entities` · estatística inteira de `apothic_spawners:spawner_stat` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21

`ApothicSpawners-1.21.1-1.4.0.jar` · SHA-1 `b3be29751daea738e691db8949cce079e5aae3be`

Os nomes vêm de `stat.apothic_spawners.max_nearby_entities` em `assets/apothic_spawners/lang/{en_us,pt_br}.json`. **Interpretação técnica** — Limiar local por classe da entidade candidata. Atingi-lo encerra todo o lote e reprograma o gerador.

## Efeito e limites

O construtor de `BaseSpawner` inicializa `maxNearbyEntities` em **6 entidades** antes de NBT ou modificadores. [ApothSpawnerTile.SpawnerLogicExt][consumer] usa esse campo no [ciclo de geração](../systems/spawn-cycle.md).

Em `SpawnerLogicExt.serverTick(ServerLevel,BlockPos)`, após ativação, espera, geometria, regras e construção da raiz, é criada a caixa do bloco de P até P+(1,1,1), inflada em todos os eixos por [spawnRange](spawn-range.md) em @523–527. Para R≥0 o lado é `1+2R`, nove blocos por padrão. A caixa permanece centrada no gerador mesmo se `Pos` deslocar a tentativa.

A consulta `getEntitiesOfClass(entity.getClass(), caixa)` em @530 usa no host `EntityGetter` com `NO_SPECTATORS` e `EntityTypeTest.forClass` com `Class.isInstance`. Inclui subclasses compatíveis, sem exigir a mesma chave de tipo, relação com este gerador, equipe ou linha de visão. Na busca por seções, `EntitySection.getEntities` verifica a interseção da caixa da entidade. `Level.getEntities` no NeoForge também examina partes de entidades compostas que interceptam a área e passam no filtro.

`List.size` em @533 é comparado ao campo em @543–546. Com `n ≥ limite`, `delay` em @552 e retorno imediato antes dos efeitos nos passageiros e do evento de posição. Com `n < limite` prossegue, ainda sujeito a posição, finalização e inserção. Exemplo padrão com cinco elegíveis permite avançar, com seis interrompe. Um valor ≤0 bloqueia sempre ao chegar ao teste. A consulta se repete por candidato e não reserva vagas para passageiros. Transferir entidades ou aceitar um grupo pode ultrapassar o limiar sem remoção retroativa.

## Como o valor muda

[SpawnerStats.MAX_NEARBY_ENTITIES][stat] é um `VanillaStat`. `<clinit>` @118 registra a referência no campo estático. `lambda$static$6` @4 lê `tile.spawner.maxNearbyEntities` e `lambda$static$7` @8 escreve o inteiro. O provedor expõe o campo do host por `META-INF/accesstransformer.cfg` e instala `SpawnerLogicExt` em `ApothSpawnerTile.<init>` @36.

| Receita original sobre x | Ingrediente na mão de uso | Resultado pedido |
|---|---|---|
| [Direta](../modifiers/max-nearby.md) | `minecraft:ghast_tear` | `min(32, x + 2)` |
| [Inversa](../modifiers/max-nearby-inverse.md) | Mesmo item com `minecraft:quartz` na outra mão | `max(1, x − 2)` |

`ApothSpawnerBlock.useItemOn` procura o modificador da tile em @52, aplica em @66 e separa a previsão cliente em @73. Entre as duas receitas originais, a inversa tem preferência e conserva o quartzo. No servidor, êxito fora do criativo consome uma unidade do item de uso. O êxito aciona o critério, solicita atualização e marca `modified`. Sem receita ou sem êxito, devolve `PASS_TO_DEFAULT_BLOCK_INTERACTION`. Mana, projétil, dano direto, nível e taxa por tick são N/A para este campo de configuração.

[VanillaStat.applyModifier][apply] soma em `int`, limita pelo mínimo e depois máximo opcionais e escreve. Os getters chamam `Integer.valueOf` em @7. Em @39, `applyModifier` compara por referência os `Integer` lidos antes e depois. Os limites originais caem no intervalo de cache obrigatório de `Integer`. Reaplicar a receita no respectivo limite devolve falso para essa mudança isolada. `StatModifier.apply` em modo `set` compara referências em @81 e escreve diretamente, sem esses limites. A [seleção de receitas](../systems/modifier-application.md) depende do reload. Se os recursos do Apotheosis 8.8.0 prevalecerem, podem desativar o par original. Se carregadas, as receitas externas `tier/{frontier,ascent,summit,pinnacle}` atribuem a este campo, por `set`, respectivamente 12, 18, 24, 32 junto a outros quatro campos.

## Estado e interoperabilidade

[Persistência](../systems/persistence.md) por bloco e dimensão. `SpawnerLogicExt.getOwner()` aponta para a tile. O jogador que paga não ganha autoria dos futuros spawns. A API `SpawnerStat<Integer>.getValue(ApothSpawnerTile)` lê o valor corrente. O codec de entrada aceita −32768…32767. `BaseSpawner.save` grava `MaxNearbyEntities` como `short` na raiz, fora do mapa `stats`. `load` lê esse campo no grupo condicionado à presença numérica de `MaxNearbyEntities`. A conversão na gravação pode truncar um valor externo fora da faixa. `SpawnerBlockEntity.getUpdateTag` remove `SpawnPotentials` e conserva o campo. Não há mensagem exclusiva desta estatística.

Uma perk de densidade poderia atuar no limiar. Aumentar também a caixa pode anular o ganho. Geradores próximos compartilham candidatos da busca e a estatística não identifica o invocador. O ponto de leitura é observável. A intervenção por perk permanece hipotética. Apothic controla o ciclo. Black Arcana exigiria um contrato validado no servidor. RPG Skill Tree deveria deduplicar Mastery por resultado confirmado e Enshrouded apenas apresentar o estado.

## Verificação

[Reprodução e comandos](../EXACT-1.4.0-N2-SCOPE.md) · [Selo binário](../EXACT-1.4.0-N2-EVIDENCE.json). Conferir `javap -classpath "$JAR" -p -c -s 'dev.shadowsoffire.apothic_spawners.block.ApothSpawnerTile$SpawnerLogicExt'` e os acessos em `stats.SpawnerStats`. Os offsets acima foram conferidos no JAR. **NÃO VERIFICADO** no pack ativo — conferir a precedência após reload, comparar n=5/6, subclasses nos dois sentidos, origem em gerador vizinho, hitbox na borda e grupo com passageiros. Comparar os valores antes e depois de recarregar o chunk.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`

[stat]: https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/stats/SpawnerStats.java#L22
[consumer]: https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/block/ApothSpawnerTile.java#L363-L379
[apply]: https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/stats/VanillaStat.java
