# Youthful · Jovem

**Apothic Spawners 1.4.0** · `apothic_spawners:youthful` · estatística do gerador · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21

`ApothicSpawners-1.21.1-1.4.0.jar` · SHA-1 `b3be29751daea738e691db8949cce079e5aae3be`

Os nomes vêm de `stat.apothic_spawners.youthful` em `assets/apothic_spawners/lang/{en_us,pt_br}.json`. **Interpretação técnica** — Pede a forma bebê a mobs compatíveis. A espécie define escala, idade, efeitos nos atributos e eventual amadurecimento.

## Registro, parâmetros e custo

[SpawnerStats](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/stats/SpawnerStats.java#L27-L46) publica `YOUTHFUL` em `<clinit>` @320 no registro `apothic_spawners:spawner_stat`. `BooleanStat(false)` e `Codec.BOOL`. No modo padrão `add`, `BooleanStat.applyModifier` grava o valor solicitado e compara os booleanos primitivos (@32). A direta habilita e a inversa desabilita. Não há níveis acumulados.

A edição original usa `minecraft:turtle_egg` na [receita direta](../modifiers/youthful.md) e exige também `minecraft:quartz` na outra mão para a [inversa](../modifiers/youthful-inverse.md). O quartzo é mantido. `ApothSpawnerBlock.useItemOn` aplica a receita encontrada ao bloco antes de checar o lado. No sucesso, o servidor consome uma unidade do ingrediente, salvo criativo. Se falhar, não cobra. Mana, cargas e cooldown próprios são N/A porque o stat é uma configuração do bloco, sem custo por tick ou por criatura.

A [seleção por dados](../systems/modifier-application.md) depende das receitas vencedoras após reload. Apotheosis 8.8.0 pode suprimir as originais e oferece `apotheosis:youthful_spawner_rune` em modo `set` para verdadeiro na direta ou falso na inversa. Ordem efetiva do pack — NÃO VERIFICADO.

## Execução e efeito

No [ciclo normal](../systems/spawn-cycle.md), `ApothSpawnerTile$SpawnerLogicExt.serverTick(ServerLevel, BlockPos)` percorre raiz e passageiros já presentes (@558) depois da colisão, leitura da entidade e limite local. O efeito vem **antes** da validação de posição da raiz mob (@639), da finalização (@712) e da tentativa de inserção (@739). Um veto posterior pode descartar a tentativa. No host `ServerLevel.tryAddFreshEntityWithPassengers`, UUID já carregado retorna falso. O retorno verdadeiro após delegar não confirma a admissão de cada passageiro. A [instabilidade](../systems/instability.md) segue outro ciclo.

Em `lambda$serverTick$2(Entity)` @45–74, o stat ligado exige `Mob` e pede `setBaby(true)` uma vez. A escrita é anterior à finalização e aos passageiros eventualmente gerados nessa fase posterior. A opção desligada preserva idade ou forma trazida por NBT. O método da classe-base `Mob.setBaby(boolean)` é vazio. A aceitação é polimórfica, sem chance, porcentagem universal de escala ou duração própria.

* `AgeableMob.setBaby` @5–12 pede `setAge(-24000)`. A idade negativa define bebê e a mudança sincronizada de `DATA_BABY_ID` recalcula dimensões. `aiStep` do servidor incrementa a idade negativa em 1 por chamada elegível com entidade viva até zero. São 24.000 passos sem modificadores, cerca de 20 minutos a 20 TPS contínuos. O NBT mantém `Age`. A espécie pode alterar a progressão.
* `Zombie.setBaby` atualiza `DATA_BABY_ID` e o host persiste `IsBaby`. No servidor remove o modificador `minecraft:baby` de velocidade e, para bebê, adiciona o transitório `+0,5 ADD_MULTIPLIED_BASE`. A atualização da flag também recalcula dimensões. Em `getBaseExperienceReward` o ramo bebê escreve `(int)(xpReward × 2,5)` antes de delegar. Isso não garante o valor final de XP e difere do crescimento por idade. Ver também [Echoing](echoing.md).

O teste inicial de colisão usa a caixa do tipo antes de criar o mob. A avaliação posterior de posição pode observar dimensões já alteradas. Finalização, inserção ou outra espécie influem no resultado. Não se grava uma cópia do stat na criatura nem se pede `setBaby` de novo a cada tick.

## Estado e interoperabilidade

`CustomStat.getValue/setValue` usa o mapa de `ApothSpawnerTile`. [Persistência](../systems/persistence.md) por `saveAdditional/loadAdditional` em `stats` → `apothic_spawners:youthful` via codec. Na ausência da entrada, o getter devolve o padrão. A leitura preenche chaves reconhecidas, sem limpar previamente o mapa. O update tag herdado de `SpawnerBlockEntity` inclui os stats. A autoridade é do servidor. `getOwner()` indica a block entity, sem registrar o jogador como dono da geração.

Uma condição de perk por idade precisaria verificar a forma real após finalização e em cada uso relevante. A leitura da chave do bloco não comprova a forma nem a experiência final. Cuidado com bônus de XP já aplicados pela espécie e por Echoing. O registro e a interface `SpawnerStat` pertencem ao provider. Os pontos de leitura descritos não constituem hooks homologados. Black Arcana só faria a ponte após validação, RPG Skill Tree decidiria perk e Mastery uma vez por resultado autoritativo e Enshrouded exibiria o estado.

## Evidência e validação

[Consumidor no release](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/block/ApothSpawnerTile.java#L379-L432) · [manifesto SHA-exato](../EXACT-1.4.0-N2-EVIDENCE.json) · [reprodução e host](../EXACT-1.4.0-N2-SCOPE.md). Com `JAR` apontando para o artefato acima, conferir os offsets com `javap -p -c -s -classpath "$JAR" 'dev.shadowsoffire.apothic_spawners.block.ApothSpawnerTile$SpawnerLogicExt'`.

QA proposta — Comparar mob sem override, AgeableMob e Zombie, registrar tamanho antes e depois da finalização, evolução com e sem IA, reload, XP com Echoing e NBT de idade já configurado.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
