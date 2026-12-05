# Scroll Reroll Station

**✅ Contrato técnico estático do altar manual** · Alshanex’s Familiars 5.1 · `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR`

A estação atribui a um Archmage o trabalho de recolher pergaminhos e sortear uma nova magia conforme filtros configuráveis. O altar produz o item do bloco. O sorteio começa depois, na estação colocada no mundo. [Contrato do altar 5.1](../EXACT-5.1-RITUAL-ALTAR.md)

| Campo | Declaração da receita |
|---|---|
| ID | `alshanex_familiars:ritual_recipes/scroll_reroll_station` |
| Tipo | `alshanex_familiars:ritual_recipe` |
| Núcleo | `irons_spellbooks:pedestal` |
| Saída | `alshanex_familiars:scroll_reroll_station`. O recurso omite a contagem e o núcleo instala a pilha montada pelo codec. |
| Partícula | `minecraft:wax_on` |
| SHA-256 do JSON | `d80a84950b17008136f14a2c164cdb3f38aa34a85f1aeb61a6eb4b13f2a50078` |

| Periférico na ordem do JSON | `count` | `consume` |
|---|---:|---|
| `irons_spellbooks:netherite_spell_book` | 1 | `false` |
| `irons_spellbooks:eldritch_manuscript` | 1 | `true` |
| `irons_spellbooks:arcane_rune` | 1 | `true` |
| `irons_spellbooks:evocation_rune` | 1 | `true` |

## Execução no altar manual

Os quatro pedestais ficam na mesma altura, a dois blocos do núcleo nas direções cardeais. Os ingredientes distintos podem trocar de posição. O matcher valida os quatro periféricos. O débito preserva o Netherite Spell Book e limpa os três periféricos consumíveis. A conclusão exige **100 ticks processados com montagem válida** e substitui o pedestal central pela pilha da estação. A perda de validade reinicia o relógio. [Métodos, persistência e escopo](../EXACT-5.1-RITUAL-ALTAR.md)

## Atribuição, entrada e seleção de magia

`ItemRegistry.<clinit> @1295–1306`, `BlockRegistry.<clinit> @171–181` e `BlockEntityRegistry.<clinit> @142–152` vinculam o item, o bloco e a entidade de bloco. A rota nativa de configuração exige `ServerPlayer`, posição carregada no nível atual, distância de interação de até **8 blocos** ao centro e permissão de uso da estação. Uma estação sem dono pode receber atribuição. `assignFamiliar` verifica o Archmage no roster do jogador, solicita recolhimento se estiver invocado e grava o alojamento associado ao bloco e à dimensão. A atribuição registra o UUID do dono e do familiar.

`findStorages` pesquisa blocos carregados com entidade de bloco e capacidade de inventário `IItemHandler` no cubo de **−3 a +3 em X, Y e Z**, excluindo a própria estação, e ordena por distância. `tryFetch @0–36` exige filtro de saída definido com raridade alcançável. Os filtros de escola, raridade, nível, ID e tag são aplicados por `SpellFilter`. A seleção nativa verifica o pergaminho do Iron’s no slot de magia 0, a tag impeditiva `archmage_cannot_reroll`, correspondência com a entrada, ausência de correspondência prévia com a saída e raridade alcançável. Em seguida, `tryFetch @107–118` extrai **uma unidade** do inventário.

## Relógio, resultado e preservação

A busca e a nova tentativa de entrega têm intervalo de 20 ticks. A coleta e a entrega iniciam trajetos de 20 ticks cada. Com o pergaminho na estação, `tick @267–284` chama `rerollHeld` ao chegar a **40 ticks processados** na fase de sorteio. O novo sorteio pode voltar a essa fase se o resultado ainda puder alcançar o filtro. O custo por processamento é o pergaminho recolhido e substituído pelo resultado nativo.

`ArchmageRerollHelper.reroll` usa a raridade atual, com **5% de tentativa de subir uma raridade** quando abaixo de Legendary. Em seguida, escolhe aleatoriamente uma magia compatível da lista elegível e cria a pilha com `getMinLevelForRarity`. A lista parte de magias habilitadas, exclui `none` e aplica `station_only_roll`, permissão de craft ou loot e `archmage_cannot_create`. O filtro de saída é uma condição de parada. A repetição, a disponibilidade da lista e o espaço de saída afetam a duração total. [Rota de obtenção de Ice Chamber](../EXACT-5.1-ICE-CHAMBER.md#rota-de-obtenção-e-reprodução)

A entrega simula a inserção e pode aguardar espaço. Na chegada, `depositOrDrop` tenta o inventário escolhido, outros próximos e, por fim, deixa o remanescente no mundo. O NBT da estação guarda dono, familiar, filtros, pergaminho, trajeto, fase e contadores. A parada por filtro, a substituição do pergaminho e a entrega são pontos distintos de observação para perks. O certificado estático cobre o altar manual e o consumidor nativo da estação. A coleta pelo Automator do altar, a operação física, recarga, multiplayer e hooks mutadores seguem em QA. `installed_artifact_identity=NOT_VERIFIED` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED` · `NO_MUTATION`. [Selo 5.1](../EXACT-5.1-RITUAL-ALTAR.json)
