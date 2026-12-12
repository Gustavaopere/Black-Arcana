# Ciclo de geração do spawner

**Nível 2 · contrato técnico estático.** Interpretação funcional em português do agendamento de entidades por um bloco. Apothic Spawners (`apothic_spawners`) substitui o comportamento de `minecraft:spawner` em `Blocks.SPAWNER` e `BlockEntityType.MOB_SPAWNER`. ID independente de feitiço N/A. Minecraft 1.21.1, NeoForge 21.1.250, Java 21, `ApothicSpawners-1.21.1-1.4.0.jar`, SHA-1 `b3be29751daea738e691db8949cce079e5aae3be`.

## Entrada, autoridade e relógios

O [registro e a persistência](persistence.md) instalam `ApothSpawnerTile`. O host `SpawnerBlock.getTicker` exige o tipo de block entity acima. Conforme o lado, `SpawnerBlockEntity.clientTick` ou `serverTick` delega ao campo `spawner`. O construtor do tile escreve ali `ApothSpawnerTile$SpawnerLogicExt` em @36. `getOwner()` retorna o próprio tile via `Either.left`. A origem é o bloco naquela dimensão. A ativação por proximidade não atribui ao jogador os mobs ou o dano posterior deles.

1. `serverTick(ServerLevel, BlockPos)` @4–36 entrega o tick inteiro à [instabilidade](instability.md) se ativa. Fora disso, `isActivated(Level, BlockPos)` @1–59 exige **(ignorar jogadores OU proximidade) E (controle de redstone desligado OU sinal vizinho)**. Por padrão ambos os atributos são falsos. `BaseSpawner.isNearPlayer` consulta `EntityGetter.hasNearbyAlivePlayer` no centro do bloco. Exige jogador vivo, não espectador, com distância 3D ao quadrado menor que R², ou R negativo. [R inicial de 16 blocos](../stats/req-player-range.md). Geração suspensa sem ativação, sem tick do chunk ou após remoção.
2. `serverTick` @40–74 lê `spawnDelay`, inicialmente 20 ticks. O sentinela −1 chama `delay` antes do teste. Valor positivo decrementa uma vez e encerra o caminho produtivo, inclusive ao chegar a zero. Um valor não positivo nesse teste permite a rodada. Portanto um sorteio D positivo no fim de uma rodada intercala D ticks ativos de espera antes da próxima tentativa.
3. `delay(Level, BlockPos)` @1–75 escolhe [mínimo](../stats/min-delay.md) quando [máximo](../stats/max-delay.md) ≤ mínimo, senão mínimo + `nextInt(máximo − mínimo)`. Defaults 200 a 799 ticks inclusivos. Sorteia um `SpawnData` ponderado de `spawnPotentials` se disponível, chama `setNextSpawnData` e transmite evento 1. [Troca do tipo](entity-selection.md) também pode reiniciar o relógio.
4. No cliente, fora da instabilidade, `clientTick(Level, BlockPos)` @173–317 conserva o giro quando inativo. Ativo, pede partículas de fumaça e de fogo, decrementa a espera positiva e atualiza `spin = (spin + 1000 / (spawnDelay + 200)) mod 360`. O evento 1 em `BaseSpawner.onEventTriggered` ajusta a espera local ao mínimo. A animação não prova a espera sorteada no servidor.

## Uma rodada no servidor

| Etapa em `SpawnerLogicExt.serverTick` | Parâmetros, filtros e consequência |
|---|---|
| @93–156 | Resolve `getOrCreateNextSpawnData` uma vez, com próximo valor, potencial ponderado ou dado vazio. Loop de 0 até [`spawnCount`](../stats/spawn-count.md) exclusivo, inicialmente 4. Ausência do tipo em `EntityType.by` chama `delay` e encerra a rodada. |
| @170–314 | Cada coordenada disponível na lista NBT `Pos` de doubles prevalece. Nas ausentes, X e Z usam coordenada do bloco + 0,5 + (U − V) × [`spawnRange`](../stats/spawn-range.md), inicialmente 4 blocos, com dois sorteios uniformes independentes em [0,1) por eixo. Y usa Y do bloco + `nextInt(3) − 1`. `noCollision(type.getSpawnAABB(...))` é anterior às dispensas de regras. Uma colisão passa à tentativa seguinte. |
| @324–433 | [Ignorar condições](../stats/ignore-conditions.md) pula a verificação preliminar. Caso contrário, [ignorar luz](../stats/ignore-light.md) experimenta luz fictícia 0–15 em `LyingLevel` e conserva a primeira aprovada. Sem esse atributo, testa o nível real. Falha passa à próxima tentativa. |
| @456–552 | `EntityType.loadEntityRecursive` posiciona a árvore. Raiz nula reinicia a espera e encerra. `getEntitiesOfClass` conta a classe da raiz e subclasses sem espectadores, na caixa do bloco expandida em `spawnRange` nos três eixos. Contagem ≥ [`maxNearbyEntities`](../stats/max-nearby-entities.md), inicialmente 6, também reinicia a espera e encerra. O centro dessa consulta permanece no bloco mesmo com `Pos` explícita. |
| @558–601 | [Efeitos por entidade](#efeitos-por-entidade) na raiz e passageiros antes do teste final. Reposiciona a raiz com yaw `nextFloat() × 360°` e pitch zero. |
| @639–733 | Só para raiz `Mob`, testa posição, dispara finalização com dificuldade local e permite equipamento de `SpawnData`. Falha de posição passa à próxima tentativa. |
| @739–792 | `tryAddFreshEntityWithPassengers` falso reinicia a espera e encerra. Se verdadeiro, pede evento visual 2004 no spawner, chama `spawnAnim` para raiz Mob e marca êxito da rodada. Ao sair normalmente do loop com pelo menos um êxito, chama `delay`. Se apenas esgotou as tentativas sem êxito, pode repetir no próximo tick ativo. |

### Regras de posição e finalização

`checkSpawnRules(SpawnData, EntityType, ServerLevelAccessor, BlockPos)` @1–132, com regras próprias de `SpawnData`, rejeita categoria não amigável em Pacífico antes de dispensar luz. As faixas de luz do bloco e do céu são inclusivas, padrão 0–15 em `SpawnData.CustomSpawnRules`. Sem regras próprias, usa `SpawnPlacements.checkSpawnRules` com `MobSpawnType.SPAWNER`. O predicado cadastrado para o tipo, ou true na ausência dele, fornece o resultado inicial do evento `MobSpawnEvent.SpawnPlacementCheck` via `EventHooks.checkSpawnPlacements`. Cada tentativa com luz simulada pode consultar o evento novamente.

`checkSpawnPositionSpawner(Mob, ServerLevelAccessor, MobSpawnType, SpawnData, BaseSpawner)` @19 publica `MobSpawnEvent.PositionCheck` no barramento NeoForge. `SUCCEED` aprova, `FAIL` rejeita e `DEFAULT` requer `checkSpawnObstruction` e ao menos uma entre ignorar condições, existir regra própria e `Mob.checkSpawnRules`. O teste recebe o nível fictício se essa foi a via aprovada.

`EventHooks.finalizeMobSpawnSpawner` publica `FinalizeSpawnEvent` com o owner do spawner. Chama `Mob.finalizeSpawn` apenas sem cancelamento desse evento e se a tag da entidade contém exclusivamente `id` string. O provider segue para equipamento e tentativa de inserção mesmo se a chamada de finalização for dispensada. Separadamente, `FinalizeSpawnEvent.setSpawnCancelled(true)` marca o Mob. O listener `NeoForgeEventHandler.builtinMobSpawnBlocker` em prioridade `HIGHEST` usa essa flag para cancelar `EntityJoinLevelEvent`. A existência do evento de finalização não comprova inserção.

### Efeitos por entidade

`lambda$serverTick$2` aplica na ordem [No AI](../stats/no-ai.md) e marcador `apotheosis:movable` em Mob @30–41, [Youthful](../stats/youthful.md) em Mob @74, [Silent](../stats/silent.md) @95, [vida atual × fator](../stats/initial-health.md) em `LivingEntity` se fator ≠ 1 @130–147, [fogo](../stats/burning.md) de `Integer.MAX_VALUE` ticks em não imunes @167–177 e [Echoing](../stats/echoing.md) positivo no dado persistente @197–224. Valores iniciais sem esses efeitos. Finalização, limites do alvo e eventos posteriores ainda podem alterar o resultado.

## Resultado e interoperabilidade

Em 21.1.250, `ServerLevel.tryAddFreshEntityWithPassengers` retorna falso se detectar UUID já carregado na árvore. Caso contrário, chama `ServerLevelAccessor.addFreshEntityWithPassengers`, que descarta os retornos individuais de `addFreshEntity`, e retorna verdadeiro. Uma entidade removida ou o cancelamento de `EntityJoinLevelEvent` em `PersistentEntitySectionManager.addEntity` podem impedir a admissão. A tentativa, o feedback visual e o total de entidades admitidas são métricas distintas.

Não há custo por rodada de mana, itens, XP, cargas ou durabilidade. Nível de magia, projétil e dano direto N/A para este agendamento. O custo temporal depende de tick e reativação. [Stats e NBT](persistence.md) pertencem ao bloco, enquanto a entidade criada segue seu próprio ciclo, inclusive [despawn](despawn.md).

`PositionCheck`, `FinalizeSpawnEvent` e `EntityJoinLevelEvent` são eventos reais com escopos diferentes. Ajustar quantidade ou espera via [modificadores](modifier-application.md) constitui hipótese de perk. Black Arcana teria de preservar a autoridade do provider e a política de mundo, sem repetir o loop. RPG Skill Tree só poderia atribuir Mastery com autoria demonstrada e deduplicação por dimensão, origem, rodada e UUID admitido. Enshrouded pode apresentar dados confirmados. Integridade dessa correlação **NÃO VERIFICADO**.

## Prova e validação

[Implementação 1.4.0, linhas 226–479](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/block/ApothSpawnerTile.java#L226-L479) · [selo do binário](../EXACT-1.4.0-N2-EVIDENCE.json) · [host e reprodução](../EXACT-1.4.0-N2-SCOPE.md). Conferido com `javap -p -c -s -classpath "$JAR" 'dev.shadowsoffire.apothic_spawners.block.ApothSpawnerTile$SpawnerLogicExt'`. Os offsets acima são locais a cada método.

QA futura em servidor com dois jogadores, limites do raio, alternância de sinal, obstrução total, passageiro recusado, regras de luz e chunks recarregados. Ordem de listeners no pack **NÃO VERIFICADO**.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`.
