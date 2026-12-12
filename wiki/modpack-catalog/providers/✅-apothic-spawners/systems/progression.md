# Progresso por inventário e estado do gerador

**Apothic Spawners 1.4.0** · `apothic_spawners` · critérios de avanço · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21
`ApothicSpawners-1.21.1-1.4.0.jar` · SHA-1 `b3be29751daea738e691db8949cce079e5aae3be`

Descrição editorial. Os quinze arquivos de [avanços][adv] são observadores de duas operações existentes. Dois verificam a stack alterada no inventário. Treze verificam o estado do gerador após o uso de um modificador. Um único clique pode satisfazer vários critérios. Nenhum arquivo declara `rewards` ou acrescenta uma ação própria ao gerador.

## Critérios distribuídos

Cada linha corresponde a `data/apothic_spawners/advancement/<nome>.json` e ao ID `apothic_spawners:<nome>`. Todos pedem um único critério em `requirements`. Os dois primeiros usam `minecraft:inventory_changed` e os demais, `apothic_spawners:spawner_modifier`. A coluna de pai indica a árvore de apresentação. O registro de listeners por `PlayerAdvancements.registerListeners` verifica o progresso do próprio avanço e critério, sem exigir conclusão do pai.

| Nome | Pai | Condição efetiva |
|---|---|---|
| `root` | nenhum | Critério `spawner` com item `minecraft:spawner`. |
| `capturing` | `root` | Critério `egg` com subpredicado `apothic_spawners:spawn_egg`. |
| `modifier` | `root` | Critério `modifier` sem restrições adicionais. |
| `conditions` | `light` | `ignore_conditions=true`. |
| `light` | `modifier` | `ignore_light=true`. |
| `maxdelay` | `modifier` | 0 ≤ `max_delay` ≤ 20 ticks. |
| `mindelay` | `modifier` | 0 ≤ `min_delay` ≤ 20 ticks. |
| `nearbyents` | `modifier` | `max_nearby_entities` ≥ 32 entidades. |
| `noai` | `modifier` | `no_ai=true`. |
| `playerrange` | `modifier` | `req_player_range` ≥ 48 blocos. |
| `players` | `playerrange` | `ignore_players=true`. |
| `redstone` | `modifier` | `redstone_control=true`. |
| `spawncount` | `modifier` | `spawn_count` ≥ 16 tentativas por ciclo. |
| `spawnrange` | `modifier` | `spawn_range` ≥ 32 blocos. |
| `ultimate_spawner` | `conditions` | Ambos os atrasos em [0, 20] ticks **e**, simultaneamente, `ignore_players`, `ignore_conditions`, `no_ai` e `redstone_control` ativos. |

## Inventário, autoria e limites da Captura

A rota de `ServerPlayer.containerListener.slotChanged` ignora `ResultSlot` e dispara o critério para alterações em slots do inventário do jogador. Cada JSON desse grupo contém só um predicado de item. Nesse caso, depois do teste de slots, `InventoryChangeTrigger.TriggerInstance.matches` exige que a **stack recebida na alteração** não esteja vazia e satisfaça o predicado. Ter um ovo em outro slot enquanto se move um item qualquer não satisfaz esse ramo.

[ASObjects][objects] registra `spawn_egg` em `Registries.ITEM_SUB_PREDICATE_TYPE`. O [predicado][egg] usa `Codec.unit` e `matches(ItemStack)` só verifica se o item é instância de `SpawnEggItem`. O título oficial em português **Capturado!** não comprova uma morte com [Captura](../enchantments/capturing.md). Não há leitura de dano, origem do item, vítima, encantamento, dono do drop ou [tag de exclusão](entity-selection.md). O mesmo limite se aplica à origem do bloco em `root`. Quem recebe a stack pode ser diferente de quem obteve o drop inicial.

## Modificação e resolução do gatilho

1. [ApothSpawnerBlock.useItemOn][use] exige uma entidade de bloco `ApothSpawnerTile`, uma receita encontrada e `SpawnerModifier.apply(tile)` verdadeiro. No cliente o sucesso retorna antes do gatilho. No servidor, o jogador fora do criativo já teve redução de uma unidade da mão de uso e, quando a receita determina, uma da outra mão. O criativo também chega ao gatilho. Ver [aplicação e precedência de receitas](modifier-application.md).
2. Antes de `sendBlockUpdated` e da atribuição de `hasBeenModified=true`, o código chama `ASObjects.MODIFIER_TRIGGER.trigger(ServerPlayer, ApothSpawnerTile, SpawnerModifier)`. Embora o ID coincida com o tipo de receita, este registro pertence a `Registries.TRIGGER_TYPE`. [ModifierTrigger][trigger] passa um predicado ao `SimpleCriterionTrigger` do servidor.
3. `TriggerInstance.test` lê os seis campos inteiros da lógica em ordem de atraso mínimo, máximo, quantidade, limite próximo, alcance de ativação e alcance de geração. Usa `MinMaxBounds.Ints.matches` com limites inclusivos, padrão `ANY`. Depois compara `ignore_players`, `ignore_conditions`, `redstone_control`, `ignore_light`, `no_ai`, `silent` e `youthful`. O método `check` aceita um opcional vazio ou exige identidade de referência entre o Boolean solicitado e o valor da estatística. O primeiro erro encerra o teste. O host ainda pode aplicar o predicado opcional `player` ao próprio jogador.
4. O codec não define campos para `burning`, `echoing`, `initial_health` ou `modifier`. A chave textual `conditions.modifier` dos seis avanços numéricos não é consultada. Em `playerrange`, por exemplo, o texto `player_activation_range` não altera o teste de `req_player_range`. O argumento `SpawnerModifier` não é lido em `test`. Se o gerador já tiver alcance de 48 blocos e uma alteração de outra estatística disparar o gatilho, o teste de alcance pode passar. O critério tampouco compara valores anteriores e posteriores.

## Estado e interoperabilidade

`SimpleCriterionTrigger` percorre os listeners do jogador e invoca cada um que passou. `PlayerAdvancements.award` tenta `grantProgress`, retira listeners satisfeitos e notifica progresso aceito. Na transição para concluído, pode haver anúncio segundo a apresentação e a gamerule. Os quinze JSONs pedem telemetria, cuja emissão efetiva é **NÃO VERIFICADO**. `PlayerAdvancements.save` serializa progresso em arquivo por jogador e `flushDirty` envia alterações visíveis em `ClientboundUpdateAdvancementsPacket`. Revogação pode rearmar listeners. Recarregar dados pode alterar os critérios. Não existe contador paralelo por bloco, dimensão ou stack no provider.

`AdvancementEvent.AdvancementProgressEvent` e `AdvancementEarnEvent` são eventos reais do host. O primeiro distingue concessão de revogação. O segundo pode indicar conclusão sem provar a causa de gameplay. Uma perk de marco precisaria de uma política do RPG Skill Tree para reaquisição e deduplicação por jogador e objetivo. Para Mastery por uso, Black Arcana precisaria confirmar a mudança autoritativa e a procedência na operação original, evitando somar todos os avanços, o clique e o drop como recompensas independentes. Enshrouded pode apresentar o progresso. Custos próprios, cooldown, dano, área, projétil e geração de entidades são N/A para esses observadores.

## Evidência e ensaios

[Reprodução comum](../EXACT-1.4.0-N2-SCOPE.md) · [Selo dos recursos e classes](../EXACT-1.4.0-N2-EVIDENCE.json). No `javap -p -c -s`, conferir `ASObjects.<clinit>@59–77/111–126`, `SpawnEggItemPredicate.matches@4`, `ApothSpawnerBlock.useItemOn@66/73/93/107/122/131/137`, `ModifierTrigger.trigger@10`, `lambda$trigger$0@4`, `ModifierTrigger$TriggerInstance.test@18–103/120–222` e `check@13/18`. Para conferir o conjunto declarado, `unzip -Z1 "$JAR" | grep '^data/apothic_spawners/advancement/.*\.json$'`.

Testar em servidor aquisição por terceiros, ovo de tipo excluído, passagem por 19/20/21 ticks, alteração de outra estatística com critérios já satisfeitos, limites saturados, criativo, revogação, login e datapacks alternativos. `STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`.

Para conferir as chamadas, defina `JAR` com o caminho da distribuição 1.4.0 e execute o comando abaixo.

```bash
javap -p -c -s -classpath "$JAR" 'dev.shadowsoffire.apothic_spawners.advancements.ModifierTrigger$TriggerInstance' 'dev.shadowsoffire.apothic_spawners.advancements.SpawnEggItemPredicate' 'dev.shadowsoffire.apothic_spawners.block.ApothSpawnerBlock'
```

[adv]: https://github.com/Shadows-of-Fire/Apothic-Spawners/tree/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/resources/data/apothic_spawners/advancement
[objects]: https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/ASObjects.java#L27-L45
[egg]: https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/advancements/SpawnEggItemPredicate.java#L9-L17
[use]: https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/block/ApothSpawnerBlock.java#L113-L137
[trigger]: https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/advancements/ModifierTrigger.java#L26-L74
