# Dragon Warrior Egg

**⚠️ Receita identificada** · Alshanex’s Familiars 5.1

O publisher 5.1 declara a receita `alshanex_familiars:ritual_recipes/dragon_warrior_shard` com tipo `alshanex_familiars:ritual_recipe`. O recurso tem central `minecraft:sniffer_egg` e aponta para `familiarslib:familiar_egg` com componente `familiarslib:familiar_type=alshanex_familiars:dragon_warrior_pet`. O recurso omite a contagem explícita de saída. [Inventário 5.1](../PUBLISHER-5.1-INVENTORY.md)

| Periférico | Contagem declarada | `consume` |
|---|---:|---|
| `irons_spellbooks:dragonskin` | 1 | `true` |
| `alshanex_familiars:pet_soul` | 1 | `true` |
| `irons_spellbooks:ender_rune` | 1 | `true` |
| `minecraft:dragon_breath` | 1 | `true` |

Partícula declarada `irons_spellbooks:unstable_ender`. O caminho do recurso é `data/alshanex_familiars/recipe/ritual_recipes/dragon_warrior_shard.json`. A prova do JSON distingue os requisitos de seleção das flags de consumo. A aplicação efetiva do consumo e dos components da saída depende do altar 5.1.

A duração, liquidação, persistência e o consumidor da saída aguardam auditoria própria da versão. `installed_artifact_identity=NOT_VERIFIED`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `NO_MUTATION`. [Selo publisher](../EXACT-5.1-FIRE-FIST.json)
