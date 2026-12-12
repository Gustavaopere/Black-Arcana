# No AI · Sem IA

**Apothic Spawners 1.4.0** · `apothic_spawners:no_ai` · estatística do gerador · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21

`ApothicSpawners-1.21.1-1.4.0.jar` · SHA-1 `b3be29751daea738e691db8949cce079e5aae3be`

Os nomes vêm de `stat.apothic_spawners.no_ai` em `assets/apothic_spawners/lang/{en_us,pt_br}.json`. **Interpretação técnica** — Marca mobs para desativar a IA normal, conserva uma via de movimento e associa regras de teleporte e divisão à marca persistente.

## Registro, parâmetros e custo

[SpawnerStats](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/stats/SpawnerStats.java#L27-L46) publica `NO_AI` em `<clinit>` @282 no registro `apothic_spawners:spawner_stat`. `BooleanStat(false)` e `Codec.BOOL`. No modo padrão `add`, `BooleanStat.applyModifier` grava o valor solicitado e compara os booleanos primitivos (@32). A direta habilita e a inversa desabilita. Não há níveis acumulados.

A edição original usa `minecraft:chorus_fruit` na [receita direta](../modifiers/no-ai.md) e exige também `minecraft:quartz` na outra mão para a [inversa](../modifiers/no-ai-inverse.md). O quartzo é mantido. `ApothSpawnerBlock.useItemOn` aplica a receita encontrada ao bloco antes de checar o lado. No sucesso, o servidor consome uma unidade do ingrediente, salvo criativo. Se falhar, não cobra. Mana, cargas e cooldown próprios são N/A porque o stat é uma configuração do bloco, sem custo por tick ou por criatura.

A [seleção por dados](../systems/modifier-application.md) depende das receitas vencedoras após reload. Apotheosis 8.8.0 pode suprimir as originais e oferece `apotheosis:no_ai_spawner_rune` em modo `set` para verdadeiro na direta ou falso na inversa. Ordem efetiva do pack — NÃO VERIFICADO.

## Execução e efeito

No [ciclo normal](../systems/spawn-cycle.md), `ApothSpawnerTile$SpawnerLogicExt.serverTick(ServerLevel, BlockPos)` percorre raiz e passageiros já presentes (@558) depois da colisão, leitura da entidade e limite local. O efeito vem **antes** da validação de posição da raiz mob (@639), da finalização (@712) e da tentativa de inserção (@739). Um veto posterior pode descartar a tentativa. No host `ServerLevel.tryAddFreshEntityWithPassengers`, UUID já carregado retorna falso. O retorno verdadeiro após delegar não confirma a admissão de cada passageiro. A [instabilidade](../systems/instability.md) segue outro ciclo.

Em `lambda$serverTick$2(Entity)` @1–41, valor ligado e destinatário `Mob` provocam `setNoAi(true)` e `getPersistentData().putBoolean("apotheosis:movable", true)`. O valor desligado não limpa dados de um mob trazido por NBT. `Mob.setNoAi` grava o bit 0 de `DATA_MOB_FLAGS_ID` sincronizado. `isEffectiveAi` passa a exigir também `!isNoAi()`. O host salva o bit em `NoAI` e a marca no composto `NeoForgeData`. A segunda não é um pacote de movimento. Uma cópia via `Entity.restoreFrom` pode transportar ambos enquanto uma recriação por outro mod depende da cópia efetiva.

Três consumidores em [ASEvents](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/ASEvents.java#L129-L176) têm guardas distintas.

* `tickDumbMobs(EntityTickEvent.Pre)` exige mob no servidor, sem IA e com a marca. Em @49–80 desliga temporariamente o bit, solicita `travel(new Vec3(xxa, zza, yya))` e religa o bit no retorno normal. A ordem dos eixos é a compilada. Uma chamada por evento elegível, sem multiplicador de velocidade ou garantia de deslocamento. Gravidade, colisão e implementação de `travel` continuam relevantes.
* `dumbMobsCantTeleport(EntityTeleportEvent)` lê **só a marca** e solicita `setCanceled(true)` @18. Não verifica lado, IA ou classe. A intervenção depende da emissão e do respeito a esse evento. Não é uma regra universal para realocação ou mudança de dimensão.
* `split(MobSplitEvent)` exige pai sem IA e marcado. `getChildren()` @29 e `lambda$split$0` @8 copiam a marca a cada filho. O listener não escreve o bit de IA. Em `Slime.remove` o host já chama `setNoAi(flag)` em cada filho criado antes de `EventHooks.onMobSplit` @244. A inclusão depende de o evento não ser cancelado.

Não há temporizador de remoção da marca ou origem de dano associada. O dado não contém a posição do gerador. Desligar a opção no bloco não restaura entidades anteriores.

## Estado e interoperabilidade

`CustomStat.getValue/setValue` usa o mapa de `ApothSpawnerTile`. [Persistência](../systems/persistence.md) por `saveAdditional/loadAdditional` em `stats` → `apothic_spawners:no_ai` via codec. Na ausência da entrada, o getter devolve o padrão. A leitura preenche chaves reconhecidas, sem limpar previamente o mapa. O update tag herdado de `SpawnerBlockEntity` inclui os stats. A autoridade é do servidor. `getOwner()` indica a block entity, sem registrar o jogador como dono da geração.

Considerar separadamente a movimentação por tick e a marca usada no teleporte. Uma alteração apenas no bit de IA pode preservar o veto. Evitar premiar alternâncias temporárias de NoAI ou disparar progressão a cada filho como se fosse nova ativação. O registro e a interface `SpawnerStat` pertencem ao provider. Os pontos de leitura descritos não constituem hooks homologados. Black Arcana só faria a ponte após validação, RPG Skill Tree decidiria perk e Mastery uma vez por resultado autoritativo e Enshrouded exibiria o estado.

## Evidência e validação

[Consumidor no release](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/block/ApothSpawnerTile.java#L379-L432) · [manifesto SHA-exato](../EXACT-1.4.0-N2-EVIDENCE.json) · [reprodução e host](../EXACT-1.4.0-N2-SCOPE.md). Com `JAR` apontando para o artefato acima, conferir os offsets com `javap -p -c -s -classpath "$JAR" 'dev.shadowsoffire.apothic_spawners.block.ApothSpawnerTile$SpawnerLogicExt'`.

QA proposta — Comparar as quatro combinações de bit e marca, deslocamento em fluido, tentativa de teleporte com evento, divisão cancelada e permitida de slime e recarga dos filhos.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
