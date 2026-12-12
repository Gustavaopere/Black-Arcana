# Burning · Em Chamas

**Apothic Spawners 1.4.0** · `apothic_spawners:burning` · estatística do gerador · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21

`ApothicSpawners-1.21.1-1.4.0.jar` · SHA-1 `b3be29751daea738e691db8949cce079e5aae3be`

Os nomes vêm de `stat.apothic_spawners.burning` em `assets/apothic_spawners/lang/{en_us,pt_br}.json`. **Interpretação técnica** — Pede que a entidade já nasça em chamas. A duração efetiva depende do contador da entidade, do ambiente e da forma de salvamento.

## Registro, parâmetros e custo

[SpawnerStats](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/stats/SpawnerStats.java#L27-L46) publica `BURNING` em `<clinit>` @339 no registro `apothic_spawners:spawner_stat`. `BooleanStat(false)` e `Codec.BOOL`. No modo padrão `add`, `BooleanStat.applyModifier` grava o valor solicitado e compara os booleanos primitivos (@32). A direta habilita e a inversa desabilita. Não há níveis acumulados.

A edição original usa `minecraft:campfire` na [receita direta](../modifiers/burning.md) e exige também `minecraft:quartz` na outra mão para a [inversa](../modifiers/burning-inverse.md). O quartzo é mantido. `ApothSpawnerBlock.useItemOn` aplica a receita encontrada ao bloco antes de checar o lado. No sucesso, o servidor consome uma unidade do ingrediente, salvo criativo. Se falhar, não cobra. Mana, cargas e cooldown próprios são N/A porque o stat é uma configuração do bloco, sem custo por tick ou por criatura.

A [seleção por dados](../systems/modifier-application.md) depende das receitas vencedoras após reload. Apotheosis 8.8.0 pode suprimir as originais e oferece `apotheosis:burning_spawner_rune` em modo `set` para verdadeiro na direta ou falso na inversa. Ordem efetiva do pack — NÃO VERIFICADO.

## Execução e efeito

No [ciclo normal](../systems/spawn-cycle.md), `ApothSpawnerTile$SpawnerLogicExt.serverTick(ServerLevel, BlockPos)` percorre raiz e passageiros já presentes (@558) depois da colisão, leitura da entidade e limite local. O efeito vem **antes** da validação de posição da raiz mob (@639), da finalização (@712) e da tentativa de inserção (@739). Um veto posterior pode descartar a tentativa. No host `ServerLevel.tryAddFreshEntityWithPassengers`, UUID já carregado retorna falso. O retorno verdadeiro após delegar não confirma a admissão de cada passageiro. A [instabilidade](../systems/instability.md) segue outro ciclo.

A rotina `lambda$serverTick$2(Entity)` lê `BURNING` em @151. Se habilitado e `!fireImmune()`, escreve **2.147.483.647 ticks** diretamente com `setRemainingFireTicks(int)` em @177. A verificação inclui passageiros e entidades não vivas. Se desabilitado ou imune, preserva o estado encontrado. Não há teste de equipe, sorteio, ignição em área, projétil ou alteração de blocos.

No host, `Entity.baseTick()` reduz em 1 o contador positivo de não imunes no servidor. Antes do decremento, com contador múltiplo de 20 e fora da lava, solicita `hurt(damageSources().onFire(), 1.0F)` (@200–204), dano `minecraft:on_fire` sem atacante fornecido. Partindo do valor exato e sem interferência, o primeiro múltiplo é alcançado após sete decrementos. O retorno de `hurt` é descartado. Defesa, invulnerabilidade e eventos podem reduzir ou anular o dano. Lava tem fluxo próprio. Se a entidade se tornar imune, a base reduz em 4 e `LivingEntity.baseTick` limpa o fogo para imunes. Uma entidade viva também pode apagar em água, chuva, bolhas, neve fofa ou fluido extintor. O cliente usa o bit visual de fogo.

**Persistência com perda de precisão.** `remainingFireTicks` é um `int`. No host `Entity.saveWithoutId` @170–178 grava `Fire` com `i2s` e `putShort`. `Entity.load` @213–219 recupera `getShort` com sinal. Salvar imediatamente o máximo produziria `-1` após leitura. Para outros instantes vale a conversão com sinal dos 16 bits baixos. Isso também importa quando `restoreFrom` passa por NBT numa troca de dimensão. O stat não reaplica fogo a cada tick nem mantém vínculo com a entidade já gerada.

## Estado e interoperabilidade

`CustomStat.getValue/setValue` usa o mapa de `ApothSpawnerTile`. [Persistência](../systems/persistence.md) por `saveAdditional/loadAdditional` em `stats` → `apothic_spawners:burning` via codec. Na ausência da entrada, o getter devolve o padrão. A leitura preenche chaves reconhecidas, sem limpar previamente o mapa. O update tag herdado de `SpawnerBlockEntity` inclui os stats. A autoridade é do servidor. `getOwner()` indica a block entity, sem registrar o jogador como dono da geração.

Uma duração alternativa seria hipótese no argumento de @177. Distinguir incêndio inicial do evento de dano periódico evita duplicar dano ou crédito de morte. O contador por si só não identifica o gerador ou seu modificador. O registro e a interface `SpawnerStat` pertencem ao provider. Os pontos de leitura descritos não constituem hooks homologados. Black Arcana só faria a ponte após validação, RPG Skill Tree decidiria perk e Mastery uma vez por resultado autoritativo e Enshrouded exibiria o estado.

## Evidência e validação

[Consumidor no release](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/block/ApothSpawnerTile.java#L379-L432) · [manifesto SHA-exato](../EXACT-1.4.0-N2-EVIDENCE.json) · [reprodução e host](../EXACT-1.4.0-N2-SCOPE.md). Com `JAR` apontando para o artefato acima, conferir os offsets com `javap -p -c -s -classpath "$JAR" 'dev.shadowsoffire.apothic_spawners.block.ApothSpawnerTile$SpawnerLogicExt'`.

QA proposta — Comparar imune e não imune, passageiro, primeira solicitação de dano, extinção, salvamento e recarga com valores em lados opostos de 32.767 e uma troca de dimensão.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
