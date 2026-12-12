# Identidade, transporte e persistência do spawner

**Nível 2 · contrato técnico estático.** Descrição própria de como Apothic Spawners (`apothic_spawners`) substitui as implementações do bloco e item `minecraft:spawner` e estende o tipo de block entity `minecraft:mob_spawner`. Destino das estatísticas do registro `apothic_spawners:spawner_stat`. ID independente de magia N/A. Minecraft 1.21.1, NeoForge 21.1.250, Java 21, `ApothicSpawners-1.21.1-1.4.0.jar`, SHA-1 `b3be29751daea738e691db8949cce079e5aae3be`.

## Instalação e identidade

- `apothic_spawners.mixins.json` declara dois mixins obrigatórios. `BlocksMixin.apoth_overrideSpawnerBlock` redireciona `NEW SpawnerBlock` em `Blocks.<clinit>` com `require=1` para `ApothSpawnerBlock(Properties)` @5. Mantém chave e propriedades recebidas. `ItemsMixin.apoth_replaceSpawnerItem` intercepta a entrada de `Items.registerBlock(Block)` e, se o argumento for `Blocks.SPAWNER`, registra `ApothSpawnerItem` pela sobrecarga de `BlockItem` e fixa o retorno @17–26. `getCreatorModId` informa o provider. O ID persistente do item permanece vanilla.
- `ApothSpawnerBlock.newBlockEntity(BlockPos, BlockState)` constrói `ApothSpawnerTile` @6. No setup comum `ApothicSpawners.setup` @6 enfileira `lambda$setup$0` que, em @12, usa `ObfuscationReflectionHelper.setPrivateValue` para substituir `factory` em `BlockEntityType.MOB_SPAWNER` por referência ao mesmo construtor. Esse é o caminho de criação pelo tipo, relevante na restauração.
- `META-INF/accesstransformer.cfg` abre o campo `SpawnerBlockEntity.spawner` e remove seu final, expõe os onze campos de `BaseSpawner` e os métodos `getOrCreateNextSpawnData` e `isNearPlayer`. O tile inicializa `customStats` como `IdentityHashMap`, `hasBeenModified=false`, `unstableTicks=−1` e instala `SpawnerLogicExt` @36. Ele é o dono do [ciclo de geração](spawn-cycle.md). Esse caminho não registra substituição de `minecraft:trial_spawner` ou de máquinas externas.

## Dados do tile e recarga

`ApothSpawnerTile.saveAdditional(CompoundTag, HolderLookup.Provider)` @9–103 e `loadAdditional` com a mesma assinatura @3–236 compõem os dados abaixo com os de `SpawnerBlockEntity` e `BaseSpawner`.

| Estado | Gravação, leitura e bordas |
|---|---|
| `stats` | Composto com uma entrada por valor presente em `customStats`, chave de recurso textual, codificação via `SpawnerStat.getValueCodec` e `NbtOps`. `lambda$saveAdditional$0` @1–61 registra erro por entrada. A leitura busca cada chave no registro e só insere se encontrou a stat e decodificou o valor. Falha de codec é registrada por entrada. O laço não limpa o mapa antes de mesclar. Em tile reutilizado uma chave omitida pode preservar o valor existente. Em tile novo, `CustomStat.getValue` fornece o padrão para ausências. |
| `modified` | Booleano sempre escrito em @38, lido só se a chave existir @143–156. O getter público `hasBeenModified()` expõe o valor atual. Não há UUID, instante ou contador de manipulações nesse campo. |
| `unstable_ticks` e `captured_spawn_data` | Inteiro gravado se ≥ 0 e `SpawnData.CODEC` se referência presente. A ausência redefine o contador para −1 ou o dado para nulo. O codec admite resultado parcial com aviso. [Instabilidade](instability.md) retoma pelo contador salvo, sem compensar tempo em outra dimensão. |
| `Delay`, `MinSpawnDelay`, `MaxSpawnDelay`, `SpawnCount`, `MaxNearbyEntities`, `RequiredPlayerRange`, `SpawnRange` | Campos do host, gravados como short assinado por conversão de inteiro, sem saturação. Valores iniciais 20, 200, 800, 4, 6, 16, 4. `BaseSpawner.load` lê `Delay` incondicionalmente, ausente vira 0. A presença numérica de `MinSpawnDelay` controla a leitura do trio mínimo/máximo/quantidade, `MaxNearbyEntities` controla máximo e proximidade e `SpawnRange` tem guarda própria. Chaves dependentes ausentes podem virar 0. |
| `SpawnData` e `SpawnPotentials` | O primeiro só é gravado se houver próximo dado, a lista ponderada é serializada sempre. Ao ler, o primeiro composto usa `SpawnData.CODEC` e `setNextSpawnData`. Sem esse composto a referência anterior não é explicitamente anulada. Lista presente usa `SpawnData.LIST_CODEC`, com fallback vazio em falha sem resultado. Lista ausente gera lista unitária do dado corrente ou de um `SpawnData` novo. A entidade de exibição é invalidada. |

### Quem altera o estado

- `ApothSpawnerBlock.useItemOn` chama [modificador](modifier-application.md) @66, com `setChanged` por mudança aceita. No servidor, após o critério @122 e a solicitação de atualização de bloco com flags 3 @131, grava `hasBeenModified=true` @137. A ordem das chamadas não prova em qual instante um destinatário recebeu a flag.
- `getDrops` em [coleta elegível](silk-touch.md) escreve a flag @96 antes da cópia, inclusive em consulta sem entrega garantida. [Trocar o tipo](entity-selection.md) por `SpawnerBlockEntity.setEntityId` marca o bloco como alterado para salvar (`setChanged`), sem escrever diretamente essa flag. Uma nova colocação pode restaurar um valor antigo.
- **Entrada externa de presets.** No [Apotheosis 8.8.0](https://cdn.modrinth.com/data/rqFWfVlz/versions/nEWTeHFF/Apotheosis-1.21.1-8.8.0.jar), SHA-256 `11848e1129595d1e9ac302679128364d2fedf2085d9539797c808a9929abf972`, `RogueSpawner.place` @9–45 pede o bloco e chama `PresetSpawnerStats.apply` se obteve um `SpawnerBlockEntity`. Em @57–84 instala potenciais e pede o próximo dado sorteado. Quando `ModList.isLoaded("apothic_spawners")` é verdadeiro, `PresetSpawnerStats.apply` @8 delega ao compat. `ApothicSpawnersCompat$Inner.applyStats` exige `ApothSpawnerTile`, busca os IDs no registro @85 e envia os conhecidos a `applyStat` @133. Havendo resultado do codec, inclusive parcial, `lambda$applyStat$1` @3 chama diretamente `SpawnerStat.setValue`. Não há passagem pela receita de jogador, seus limites, seu consumo ou sua marcação de autoria. Sem o módulo, `apply` @19 delega ao ramo vanilla. A instalação de presets é uma origem possível de valores diferentes dos defaults mesmo com `modified=false`.

## Entrada e saída como item

`getCloneItemStack` @35 usa `saveToItem` se há block entity. A coleta elegível usa o mesmo mecanismo @145. O host `BlockEntity.saveToItem` grava o estado customizado, separa componentes e usa `BlockItem.setBlockEntityData` para armazenar `DataComponents.BLOCK_ENTITY_DATA` com o ID do tipo se o composto tiver conteúdo. A cópia não usa a gravação completa com coordenadas.

Em `BlockItem.place`, após a colocação e a conferência de identidade do bloco, o host processa estado, atualização de NBT e componentes antes de chamar `setPlacedBy`. A atualização genérica considera `SpawnerBlockEntity.onlyOpCanSetNbt() = true` e a permissão do jogador no servidor. Em seguida, `ApothSpawnerBlock.setPlacedBy(Level, BlockPos, BlockState, LivingEntity, ItemStack)` @8–54 faz sua própria leitura de `BLOCK_ENTITY_DATA` não vazio sobre um `ApothSpawnerTile`, sem teste local de lado ou de operador. Preservar a autoridade do servidor e as regras de colocação no desenho de qualquer integração.

`CustomData.loadInto` mescla com `saveCustomOnly` e só recarrega o tile se o resultado diferir. Sucesso chama `setChanged`. Em exceção, tenta restaurar a cópia anterior. O provider descarta o booleano. O fluxo regular de colocação bem-sucedida pede ao host `consume(1, player)`, sujeito a materiais infinitos. Subir ou baixar o estado por si só não consome recurso. O spawner recolocado pertence à posição e dimensão de destino. A referência anterior ao bloco não acompanha o item.

## Rede, integração e verificação

`SpawnerBlockEntity.getUpdatePacket` usa `ClientboundBlockEntityDataPacket.create` e `getUpdateTag`, que serializa os dados customizados e retira `SpawnPotentials`. `SpawnerLogicExt.setNextSpawnData` @25 pede atualização com flag 4 se há nível. `setChanged` marca a alteração no mundo, sem garantir entrega imediata. O pacote de [configuração](configuration.md) é separado. A lista no cliente pode divergir daquela no servidor.

Não há conjurador, custo mágico, dano próprio, raio, duração de buff ou projétil nessa transferência. `getStatsMap()` e `hasBeenModified()` são acessos observáveis, sem contrato de transação para perks. Black Arcana deve preservar a autoridade nativa e a política de mundo. Uma hipótese de descoberta no RPG Skill Tree exigiria identidade estável de origem e registro único, pois clonar, mover e recarregar podem reproduzir o mesmo estado. Enshrouded pode exibir o marcador sem inferir titularidade. Ordem final dos mixins, dados de terceiros, salvamento após movimentação e permissões efetivas no pack **NÃO VERIFICADO**.

[Setup](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/ApothicSpawners.java#L29-L53) · [tile](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/block/ApothSpawnerTile.java#L80-L147) · [bloco](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/block/ApothSpawnerBlock.java#L49-L77) · [selo](../EXACT-1.4.0-N2-EVIDENCE.json) · [reprodução](../EXACT-1.4.0-N2-SCOPE.md). Anotações, chamadas e chaves conferidas com JDK 21.

```sh
javap -p -v -classpath "$JAR" dev.shadowsoffire.apothic_spawners.mixin.BlocksMixin dev.shadowsoffire.apothic_spawners.mixin.ItemsMixin dev.shadowsoffire.apothic_spawners.ApothicSpawners
javap -p -c -s -classpath "$JAR" dev.shadowsoffire.apothic_spawners.block.ApothSpawnerTile
javap -p -c -s -classpath "$APOTHEOSIS_880" dev.shadowsoffire.apotheosis.spawner.RogueSpawner dev.shadowsoffire.apotheosis.util.PresetSpawnerStats 'dev.shadowsoffire.apotheosis.compat.spawners.ApothicSpawnersCompat$Inner'
```

QA futura com ciclo coleta → recolocação → reinício, presets contra receitas, chunks em dimensões distintas, diferenças de `SpawnPotentials` e comparação do marcador antes e depois de ovos, coleta e clone.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`.
