# Scroll Reroll Station

**⚠️ Receita identificada** · Alshanex’s Familiars 5.1

O publisher 5.1 declara a receita `alshanex_familiars:ritual_recipes/scroll_reroll_station` com tipo `alshanex_familiars:ritual_recipe`. O recurso tem central `irons_spellbooks:pedestal` e aponta para `alshanex_familiars:scroll_reroll_station`. O recurso omite a contagem explícita de saída. [Inventário 5.1](../PUBLISHER-5.1-INVENTORY.md)

| Periférico | Contagem declarada | `consume` |
|---|---:|---|
| `irons_spellbooks:netherite_spell_book` | 1 | `false` |
| `irons_spellbooks:eldritch_manuscript` | 1 | `true` |
| `irons_spellbooks:arcane_rune` | 1 | `true` |
| `irons_spellbooks:evocation_rune` | 1 | `true` |

Partícula declarada `minecraft:wax_on`. O caminho do recurso é `data/alshanex_familiars/recipe/ritual_recipes/scroll_reroll_station.json`. A prova do JSON distingue os requisitos de seleção das flags de consumo. A aplicação efetiva do consumo e dos components da saída depende do altar 5.1.

A duração, liquidação, persistência e o consumidor da saída aguardam auditoria própria da versão. `installed_artifact_identity=NOT_VERIFIED`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `NO_MUTATION`. [Selo publisher](../EXACT-5.1-FIRE-FIST.json)
