# Escolha da criatura do gerador

**Apothic Spawners 1.4.0** · `apothic_spawners` · filtro de tipos e substituição de `SpawnData` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21
`ApothicSpawners-1.21.1-1.4.0.jar` · SHA-1 `b3be29751daea738e691db8949cce079e5aae3be`

Título e interpretação editoriais. Ao usar um ovo aceito, o jogador troca o tipo a ser gerado por um bloco. A ação reprograma o próximo ciclo. A criação de criaturas depende do [processamento posterior](spawn-cycle.md).

## O que o filtro alcança

[ASObjects.BLACKLISTED_FROM_SPAWNERS][objects] é uma `TagKey<EntityType<?>>` em `Registries.ENTITY_TYPE`. O [arquivo fornecido][tag] em `data/apothic_spawners/tags/entity_type/blacklisted_from_spawners.json` acrescenta `minecraft:warden`, `minecraft:elder_guardian` e `#c:bosses`, com `replace=false`. O recurso `data/c/tags/entity_type/bosses.json` do host 21.1.250 traz `minecraft:ender_dragon`, `minecraft:wither` e a referência opcional `#forge:bosses`. O conjunto resultante de `#apothic_spawners:blacklisted_from_spawners` depende da resolução das tags após reload.

| Consumidor | Tipo consultado e consequência |
|---|---|
| [ASEvents.handleUseItem(PlayerInteractEvent.RightClickBlock)][events] | Exige `ApothSpawnerTile` no bloco clicado e item da mão do evento que seja `SpawnEggItem`. Se `egg.getType(stack).is(tag)`, chama `setCanceled(true)`. Os demais casos saem sem veto próprio. |
| `ASEvents.handleTooltips(ItemTooltipEvent)` | Mesmo teste do ovo, independente do bloco. Acrescenta a mensagem cinza `misc.apothic_spawners.banned`. É uma indicação de interface. |
| [Captura](../enchantments/capturing.md) | `handleCapturing` exclui o tipo da vítima antes do sorteio do ovo. |
| [Occult Ender Lead](../../✅-apothic-enchanting/systems/ender-lead.md) | Em Apothic Enchanting 1.6.2, `EnderLeadItem.useOn` testa a mesma tag no tipo transportado para o ramo `REINFORCED` + `Spawner`. O item externo implementa seu próprio veto. |

No host, `SpawnEggItem.getType(ItemStack)` lê o campo `id` de `DataComponents.ENTITY_DATA` pelo registry. Se os dados estiverem vazios ou o codec não retornar resultado, usa `getDefaultType()`. Uma verificação baseada apenas no ID do item pode errar o tipo. O listener do provider não limita mão, modo criativo, dono ou lado lógico. O evento ocorre nos dois lados. Ao cancelar, o host define `useBlock` e `useItem` como `FALSE`. Em `ServerPlayerGameMode.useItemOn`, se o cancelamento persistir, retorna o resultado do evento (padrão `PASS`) antes da interação normal. A tentativa com outra mão pode ser distinta.

## Conversão, custo e estado resultante

O recebimento de um evento sem veto não garante a alteração. Permissões do host, interações anteriores que consumam a ação, cooldown do item e outros listeners podem interrompê-la. Quando o fluxo chega a `SpawnEggItem.useOn(UseOnContext)`, o cliente devolve `SUCCESS`. No `ServerLevel`, se a entidade de bloco implementar `Spawner`, ocorre o seguinte.

1. O ovo resolve seu tipo e chama `Spawner.setEntityId(EntityType, RandomSource)`. Em `SpawnerBlockEntity`, a chamada chega à lógica da entidade de bloco com nível e posição e depois chama `setChanged()`. O provider instala `SpawnerLogicExt` no construtor de `ApothSpawnerTile`, apoiado em `META-INF/accesstransformer.cfg`.
2. [SpawnerLogicExt.setEntityId][logic] substitui `nextSpawnData` por `new SpawnData()`, que começa com tag vazia, sem regras personalizadas nem equipamentos. `BaseSpawner.setEntityId` escreve só o ID. `spawnPotentials` passa a conter uma única opção, esse novo dado. Isso substitui opções e dados antigos inclusive se o tipo solicitado for igual. Não transfere UUID, atributos, passageiros ou posse do ovo.
3. Com nível presente, `delay` atribui o mínimo se máximo ≤ mínimo. Caso contrário sorteia `mínimo + random.nextInt(máximo − mínimo)`, normalmente **200 a 799 ticks** para os valores iniciais. Usa a opção única, chama `setNextSpawnData` com atualização de bloco de flags 4 e transmite evento de bloco 1. Em `BaseSpawner.onEventTriggered` o cliente coloca o atraso no mínimo. O indicador do cliente não determina o sorteio do servidor. Ver [mínimo](../stats/min-delay.md) e [máximo](../stats/max-delay.md).
4. No ramo do ovo, o servidor solicita `sendBlockUpdated(...,3)`, emite `BLOCK_CHANGE` com o jogador, reduz a stack em **1** e retorna `CONSUME`. O caminho criativo de `ServerPlayerGameMode.useItemOn` restaura a contagem. Sem `Spawner`, o ramo de criação direta do ovo é outro comportamento do host. No ramo de conversão do Occult Ender Lead, a exclusão produz `FAIL` antes da troca. Se permitido, o item externo solicita a mesma edição por tipo, atualização e evento, pede 1 ponto de desgaste e limpa os três componentes de captura. Seu componente `UNBREAKABLE` impede presumir consumo efetivo de um uso.

O estado pertence ao bloco na dimensão clicada. `BaseSpawner.save` grava `SpawnData`, `SpawnPotentials` e `Delay`. `SpawnerBlockEntity.getUpdateTag` remove `SpawnPotentials` da cópia de rede. A troca não marca por si só `hasBeenModified`, não chama o [gatilho de modificador](progression.md) e preserva as demais [estatísticas salvas](persistence.md). Havendo [instabilidade](instability.md) com `capturedSpawnData` já preenchido, a troca de referência em `setEntityId` não substitui essa captura anterior. O consumidor da detonação prioriza a captura.

## Interoperabilidade e limites

O filtro é aplicado nas entradas acima. O setter, o carregamento de NBT e o tick de geração não consultam essa tag em cada leitura. Recarregar a lista não apaga automaticamente tipos previamente armazenados. O alcance próprio, área, dano, projéteis, mana, chance de conversão e cooldown adicional são N/A para a troca determinística em um único bloco escolhido pela interação do host.

`RightClickBlock` é evento público e a tag é uma superfície de dados. A chamada de escrita é observável e retorna `void`. Uma perk de elegibilidade ou custo precisaria respeitar permissões, tag efetiva e política de mundo antes da escrita, conferir o estado autoritativo depois e evitar dupla conversão. Não há autorização implícita pelo tooltip ou pelo retorno do cliente. Black Arcana preserva `WorldEffectPolicy` e a autoridade de cada item. RPG Skill Tree só poderia creditar Mastery com autoria e mudança real deduplicadas. Enshrouded exibe o resultado.

## Evidência e ensaios

[Reprodução comum](../EXACT-1.4.0-N2-SCOPE.md) · [Selo](../EXACT-1.4.0-N2-EVIDENCE.json). No `javap -p -c -s`, conferir `ASObjects.<clinit>@83–91`, `ASEvents.handleUseItem@11/30/44/54/62`, `handleTooltips@27/37/64`, `ApothSpawnerTile$SpawnerLogicExt.setEntityId@5–39`, `delay@16/40/46/57/75` e `setNextSpawnData@4/25`. No host, `SpawnEggItem.useOn@66/79/92/105/110/113`. No JAR de Enchanting 1.6.2 do [contrato vinculado](../../✅-apothic-enchanting/systems/ender-lead.md), `EnderLeadItem.useOn@110/119/131/167/174–190`.

**NÃO VERIFICADO** no pack em execução. Ensaiar ovo com tipo substituído, veto em ambas as mãos e modos de jogo, mesmo tipo com potenciais múltiplos, claims, reload de tags, bloco em instabilidade e concorrência com o laço. `STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`.

Para conferir as chamadas, defina `JAR` com o caminho da distribuição 1.4.0 e execute o comando abaixo.

```bash
javap -p -c -s -classpath "$JAR" 'dev.shadowsoffire.apothic_spawners.ASEvents' 'dev.shadowsoffire.apothic_spawners.block.ApothSpawnerTile$SpawnerLogicExt'
```

[objects]: https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/ASObjects.java#L29-L34
[tag]: https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/resources/data/apothic_spawners/tags/entity_type/blacklisted_from_spawners.json
[events]: https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/ASEvents.java#L107-L129
[logic]: https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/block/ApothSpawnerTile.java#L223-L268
