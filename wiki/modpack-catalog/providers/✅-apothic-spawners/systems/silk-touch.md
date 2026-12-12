# Coleta do spawner com Toque Suave

**Nível 2 · contrato técnico estático.** Síntese em português do comportamento de quebra, custo e transporte de `minecraft:spawner`. Apothic Spawners (`apothic_spawners`) consulta o encantamento existente `minecraft:silk_touch` no registro de encantamentos. ID de encantamento próprio para essa coleta N/A. Minecraft 1.21.1, NeoForge 21.1.250, Java 21, `ApothicSpawners-1.21.1-1.4.0.jar`, SHA-1 `b3be29751daea738e691db8949cce079e5aae3be`.

## Autorização e ordem de mineração

No caminho normal de jogador, `ServerPlayerGameMode.destroyBlock(BlockPos)` consulta `CommonHooks.fireBlockBreak` e respeita cancelamento de `BlockEvent.BreakEvent`, restrições do jogador e proteções do host. O bloco registrado exige ferramenta correta para drops. Criativo remove sem chamar `playerDestroy` nesse caminho. Fora de criativo, o servidor copia a stack da mão principal, calcula `canHarvestBlock`, processa `mineBlock` na ferramenta efetiva e tenta remover o bloco. Só chama `playerDestroy` se a colheita e a remoção forem aceitas.

`ApothSpawnerBlock.playerDestroy(Level, Player, BlockPos, BlockState, BlockEntity, ItemStack)` @10 chama a superclasse primeiro. `Block.playerDestroy` contabiliza `BLOCK_MINED`, pede 0,005 de exaustão e entra em `Block.dropResources` com a cópia da ferramenta. Só depois retorna ao teste de desgaste adicional em @17–28. A leitura de loot isolada não reproduz esse pipeline inteiro.

## Parâmetros e seleção do drop

[ASConfig.load](configuration.md) alimenta as três decisões abaixo. Valores da instalação em execução **NÃO VERIFICADO**.

| Campo e padrão solicitado | Contrato no JAR |
|---|---|
| `spawnerSilkLevel = 1`, faixa −1 a 127 | `getDrops(BlockState, LootParams.Builder)` @4–47 lê `TOOL` e consulta o holder de `Enchantments.SILK_TOUCH`. Exige holder presente, limiar diferente de −1 e nível efetivo ≥ limiar. Zero aceita nível zero, inclusive ferramenta vazia se esse contexto alcançar a consulta. |
| `spawnersDropEmpty = false` | Em drop elegível cria uma stack do bloco. Com `BLOCK_ENTITY` do tipo `ApothSpawnerTile`, marca `hasBeenModified=true` @96. Se a opção estiver ativa, substitui `spawnPotentials` por lista vazia, zera `spawnDelay` e anula `nextSpawnData` @107–131. Salva no item em @145. |
| `spawnerSilkDamage = 100`, faixa 0 a 100000 | `lambda$playerDestroy$0` @0–38 repete o teste de nível na stack recebida e, se o custo D > 1, pede D − 1 de dano sobre a **mão principal atual** com `hurtAndBreak`. Para D = 0 ou 1 não há pedido extra. |

O nível usado em `ItemStack.getEnchantmentLevel(Holder)` passa por `IItemStackExtension`, pelo item e por `EventHooks.getEnchantmentLevelSpecific` com `GetEnchantmentLevelEvent` quando há lookup. O nível impresso no item pode diferir da leitura efetiva. Cada um dos dois testes consulta o nível em seu próprio instante.

- Resultado elegível em @150 é lista de **uma** stack, mesmo sem tile compatível. Nesse último caso não recebe a cópia de NBT. A opção de esvaziar não apaga atributos, `modified`, `unstable_ticks` nem `captured_spawn_data`. A [persistência](persistence.md) pode transportar uma contagem ativa com o dado já capturado.
- Se o teste falhar, @157 delega a `super.getDrops`. `BlockBehaviour.getDrops` usa a tabela carregada e `VanillaBlockLoot` define `noDrop()` para `Blocks.SPAWNER`. Datapacks e modificadores de loot podem alterar o resultado delegado.
- A função elegível escreve no próprio tile consultado antes de qualquer aprovação do drop. Um caminho como `BlockBehaviour.onExplosionHit` pode consultar loot com `ItemStack.EMPTY` e o tile antes de [iniciar instabilidade](instability.md). Com limiar zero e condições de drops por explosão satisfeitas, o fluxo pode esvaziar os dados usados na captura. Esse caminho não chama o desgaste de `playerDestroy`.

## Durabilidade, entrega e XP

`Item.mineBlock` usa `DataComponents.TOOL.damagePerBlock` quando há componente, custo positivo, velocidade de destruição não nula e lado servidor. O codec de `Tool` tem padrão 1. Para essa ferramenta e D padrão, os pedidos são 1 na mineração e 99 adicionais. O custo efetivo depende da implementação da ferramenta, stack ainda equipada, materiais infinitos, `Item.damageItem` e `EnchantmentHelper.processDurabilityChange`. `ItemStack.hurtAndBreak` resolve no servidor e pode quebrar o item. D = 0 não reembolsa o desgaste prévio. O segundo pedido independe da admissão final do drop e da presença de tile compatível.

`Block.popResource` verifica lado, stack, regra `RULE_DOBLOCKDROPS` e restauração de snapshots. `CommonHooks.handleBlockDrops` publica `BlockDropsEvent` com os itens capturados. Pode haver alteração ou cancelamento. O ramo aceito chama `addFreshEntity` por item e `popExperience` se o evento ainda fornecer XP positivo. Aprovação do loot, inserção e coleta no inventário são resultados diferentes.

O host `SpawnerBlock.getExpDrop` calcula `15 + nextInt(15) + nextInt(15)`, faixa 15–43 XP. O construtor de `BlockDropsEvent` processa esse valor por `EnchantmentHelper.processBlockExperience`. No registro vanilla de `Enchantments.SILK_TOUCH`, `BLOCK_EXPERIENCE` usa `SetValue(0)`. Logo, obter o bloco por limiar zero sem Toque Suave não aciona por si esse efeito de zerar XP. Outros encantamentos, eventos e o bloqueio de drops em `Block.popExperience` podem interferir. Não há multiplicador nativo de [Echoing](../stats/echoing.md) nesse cálculo de bloco.

## Perks e evidência

O alvo é o bloco na posição de quebra. Jogador, ferramenta e contexto de loot são dados da operação, sem vínculo permanente de dono no item. Mana, área de seleção própria, projétil, cooldown e dano a entidades N/A. `BlockEvent.BreakEvent`, `GetEnchantmentLevelEvent` e `BlockDropsEvent` são eventos reais em fases diferentes. Limiar e custo adicional são leituras específicas de `ApothSpawnerBlock`. Uma perk de conservação de durabilidade precisa separar os dois débitos e preservar a quebra nativa. Black Arcana não deve repetir a coleta, RPG Skill Tree precisaria deduplicar Mastery por operação confirmada e Enshrouded apenas mostrar o resultado do servidor.

[Bloco 1.4.0](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/block/ApothSpawnerBlock.java#L77-L113) · [selo SHA-exato](../EXACT-1.4.0-N2-EVIDENCE.json) · [reprodução e host](../EXACT-1.4.0-N2-SCOPE.md). Conferido com `javap -p -c -s -classpath "$JAR" dev.shadowsoffire.apothic_spawners.block.ApothSpawnerBlock dev.shadowsoffire.apothic_spawners.ASConfig`. QA proposta com limiares −1/0/1/2, custos 0/1/100, ferramenta no último uso, cancelamento de drops, XP observado e transporte com ou sem entidade. Compatibilidade efetiva com encantamentos externos **NÃO VERIFICADO**.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`.
