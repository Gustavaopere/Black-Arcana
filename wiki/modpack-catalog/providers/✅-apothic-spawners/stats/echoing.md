# Echoing · Ecoante

**Apothic Spawners 1.4.0** · `apothic_spawners:echoing` · estatística do gerador · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21

`ApothicSpawners-1.21.1-1.4.0.jar` · SHA-1 `b3be29751daea738e691db8949cce079e5aae3be`

Os nomes vêm de `stat.apothic_spawners.echoing` em `assets/apothic_spawners/lang/{en_us,pt_br}.json`. **Interpretação técnica** — Grava um nível na entidade gerada. Na morte, esse valor controla novas rolagens de loot e uma multiplicação separada de experiência.

## Registro, parâmetros e custo

[SpawnerStats](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/stats/SpawnerStats.java#L27-L46) publica `ECHOING` em `<clinit>` @358 no registro `apothic_spawners:spawner_stat`. `LevelStat(0)` e `Codec.INT`. Na direta, soma 1 com teto 3. Na inversa, subtrai 1 com piso 0. Estes limites vêm dos JSONs. Não existe teto adicional de três no consumidor. `LevelStat.applyModifier` @42 compara referências de Integer após escrever. Fora da faixa em cache, igualdade numérica não garante recusa.

A edição original usa `minecraft:echo_shard` na [receita direta](../modifiers/echoing.md) e exige também `minecraft:quartz` na outra mão para a [inversa](../modifiers/echoing-inverse.md). O quartzo é mantido. `ApothSpawnerBlock.useItemOn` aplica a receita encontrada ao bloco antes de checar o lado. No sucesso, o servidor consome uma unidade do ingrediente, salvo criativo. Se falhar, não cobra. Mana, cargas e cooldown próprios são N/A porque o stat é uma configuração do bloco, sem custo por tick ou por criatura.

A [seleção por dados](../systems/modifier-application.md) depende das receitas vencedoras após reload. Apotheosis 8.8.0 pode suprimir as originais e oferece `apotheosis:echoing_spawner_rune` com os mesmos deltas e limites da edição original. Ordem efetiva do pack — NÃO VERIFICADO.

## Execução e efeito

No [ciclo normal](../systems/spawn-cycle.md), `ApothSpawnerTile$SpawnerLogicExt.serverTick(ServerLevel, BlockPos)` percorre raiz e passageiros já presentes (@558) depois da colisão, leitura da entidade e limite local. O efeito vem **antes** da validação de posição da raiz mob (@639), da finalização (@712) e da tentativa de inserção (@739). Um veto posterior pode descartar a tentativa. No host `ServerLevel.tryAddFreshEntityWithPassengers`, UUID já carregado retorna falso. O retorno verdadeiro após delegar não confirma a admissão de cada passageiro. A [instabilidade](../systems/instability.md) segue outro ciclo.

Em `lambda$serverTick$2(Entity)` @181–224, apenas `E > 0` grava o inteiro em `getPersistentData()["apothic_spawners:echoing"]` de cada entidade. Zero ou negativo não limpa um dado preexistente. `Entity.saveWithoutId/load` preserva `NeoForgeData`, inclusive quando copiada por `restoreFrom`. A chave não contém UUID do instalador. Os consumidores, em [ASEvents](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/ASEvents.java#L88-L108), exigem os eventos de entidade viva, leem o inteiro no morto e não conferem o gerador, a origem da marca ou o tipo do atacante. Não há expiração por tempo.

**Experiência primeiro no fluxo padrão.** `LivingEntity.dropAllDeathLoot(ServerLevel, DamageSource)` chama `dropExperience` @67 antes de `CommonHooks.onLivingDrops` @93. O primeiro requer servidor e XP ainda não consumida, mais `isAlwaysExperienceDropper()` ou a combinação de crédito recente de jogador, `shouldDropExperience()` e `doMobLoot`. Em `LivingExperienceDropEvent`, `handleEchoingXp` (prioridade `HIGH`, @18–35) solicita **XP atual × (1 + E)** se E positivo. Níveis I, II e III pedem 2×, 3× e 4×. Aritmética inteira sem saturação própria. Outros listeners podem alterar o valor e `EventHooks.getExperienceDrop` devolve zero em cancelamento.

**Itens.** Em `LivingDropsEvent`, `handleEchoing` @18–78, E positivo abre uma captura temporária da entidade. Repete E vezes `LivingEntity.dropFromLootTable(DamageSource, boolean)` por `MethodHandle` resolvido em `ASEvents.<clinit>`, cada vez com a fonte do evento e `true`. Reúne as entradas em `getDrops()` após retirar a captura. Não repete o fluxo de morte, equipamento, XP ou o evento de [Capturing](../enchantments/capturing.md). O booleano só habilita os campos de jogador e sorte se houver `lastHurtByPlayer`. A tabela, a semente, as condições e o cancelamento de drops determinam a entrega. Em `Mob.dropFromLootTable` a tabela especial é limpa após delegar, então as rolagens adicionais podem usar a tabela padrão.

No host, o bloco que chama a tabela original @48 exige `shouldDropLoot()` e `doMobLoot`. A postagem de drops está fora desse bloco. O handler não repete essas guardas. Pode haver pedido de rolagem extra até sem rolagem inicial, sem garantia de itens. Ausência da marca ou E ≤ 0 deixa ambos os eventos intactos.

## Estado e interoperabilidade

`CustomStat.getValue/setValue` usa o mapa de `ApothSpawnerTile`. [Persistência](../systems/persistence.md) por `saveAdditional/loadAdditional` em `stats` → `apothic_spawners:echoing` via codec. Na ausência da entrada, o getter devolve o padrão. A leitura preenche chaves reconhecidas, sem limpar previamente o mapa. O update tag herdado de `SpawnerBlockEntity` inclui os stats. A autoridade é do servidor. `getOwner()` indica a block entity, sem registrar o jogador como dono da geração.

Uma perk poderia observar o nível gravado ou limitar a bonificação por morte. Um crédito por item, por nova rolagem e por XP multiplicada empilharia o mesmo fato. Preservar autoria do dano nativo e confirmar o resultado final de cada evento. O registro e a interface `SpawnerStat` pertencem ao provider. Os pontos de leitura descritos não constituem hooks homologados. Black Arcana só faria a ponte após validação, RPG Skill Tree decidiria perk e Mastery uma vez por resultado autoritativo e Enshrouded exibiria o estado.

## Evidência e validação

[Consumidor no release](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/block/ApothSpawnerTile.java#L379-L432) · [manifesto SHA-exato](../EXACT-1.4.0-N2-EVIDENCE.json) · [reprodução e host](../EXACT-1.4.0-N2-SCOPE.md). Com `JAR` apontando para o artefato acima, conferir os offsets com `javap -p -c -s -classpath "$JAR" 'dev.shadowsoffire.apothic_spawners.block.ApothSpawnerTile$SpawnerLogicExt'`.

QA proposta — Exercitar E de 0 a 3, morte ambiental e por jogador, tabela customizada, doMobLoot desligado, cancelamentos dos dois eventos, recarga e troca de dimensão.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
