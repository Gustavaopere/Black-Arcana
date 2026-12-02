# Identity Vessel

**⚠️ Receita identificada** · Alshanex’s Familiars 5.1

O publisher 5.1 declara a receita `alshanex_familiars:ritual_recipes/identity_vessel` com tipo `alshanex_familiars:ritual_recipe`. O recurso tem central `alshanex_familiars:pet_soul` e aponta para `familiarslib:identity_vessel`. O recurso omite a contagem explícita de saída. [Inventário 5.1](../PUBLISHER-5.1-INVENTORY.md)

| Periférico | Contagem declarada | `consume` |
|---|---:|---|
| `irons_spellbooks:timeless_slurry` | 1 | `true` |
| `irons_spellbooks:shriving_stone` | 1 | `true` |
| `irons_spellbooks:arcane_rune` | 1 | `false` |
| `minecraft:brewer_pottery_sherd` | 1 | `false` |

Partícula declarada `minecraft:enchant`. O caminho do recurso é `data/alshanex_familiars/recipe/ritual_recipes/identity_vessel.json`. A prova do JSON distingue os requisitos de seleção das flags de consumo. A aplicação efetiva do consumo e dos components da saída depende do altar 5.1.

A duração, liquidação, persistência e o consumidor da saída aguardam auditoria própria da versão. `installed_artifact_identity=NOT_VERIFIED`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `NO_MUTATION`. [Selo publisher](../EXACT-5.1-FIRE-FIST.json)
