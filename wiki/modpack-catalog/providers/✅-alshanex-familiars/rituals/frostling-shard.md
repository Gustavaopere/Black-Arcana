# Frostling Shard

**✅ Contrato técnico estático do altar manual** · Alshanex’s Familiars 5.1 · `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR`

O altar usa Sniffer Egg no núcleo e entrega um ovo tipado de Frostling. A colocação numa cama de familiar elegível inicia o ciclo nativo de eclosão da FamiliarsLib 2.1. [Contrato do altar 5.1](../EXACT-5.1-RITUAL-ALTAR.md)

| Campo | Declaração da receita |
|---|---|
| ID | `alshanex_familiars:ritual_recipes/frostling_shard` |
| Recurso | `data/alshanex_familiars/recipe/ritual_recipes/frostling_shard.json` |
| Tipo | `alshanex_familiars:ritual_recipe` |
| Núcleo | `minecraft:sniffer_egg` |
| Saída | `familiarslib:familiar_egg` com `familiarslib:familiar_type=alshanex_familiars:frostling_pet` |
| Contagem da saída | O JSON omite `count`. O núcleo instala a pilha montada com a contagem do codec de `ItemStack`. |
| Partícula | `minecraft:snowflake` |
| SHA-256 do JSON | `d9d4482c72ad50cb3508fff901d3db95172026cfb70ff1e61b89b5fe69de8a` |

| Periférico na ordem do JSON | `count` | `consume` |
|---|---:|---|
| `minecraft:blue_ice` | 1 | `true` |
| `alshanex_familiars:pet_soul` | 1 | `true` |
| `irons_spellbooks:ice_rune` | 1 | `true` |
| `irons_spellbooks:frozen_bone` | 1 | `true` |

## Execução no altar manual

`RitualHelper.getSurroundingPedestals` consulta quatro estátuas à mesma altura, a dois blocos do núcleo nas direções cardeais. Os quatro itens distintos podem trocar de posição. `RitualRecipeType.matches` valida o núcleo e a quantidade periférica em cópias das pilhas. Na conclusão, `clearItemsFromPedestals` limpa a pilha participante de cada uma das quatro estátuas.

`RitualCorePedestalEntity.tick` exige **100 ticks processados com a receita válida**, cerca de 5 s a 20 TPS. O contador zera quando a montagem perde validade. `RitualRecipeType.assemble` copia a saída declarada, e `completeRitual` substitui o ovo de Sniffer pela pilha montada com o tipo preservado. O núcleo serializa pilha central, flags e contador em NBT. A partícula de neve compõe a apresentação do ritual. [Métodos, posições e reprodução](../EXACT-5.1-RITUAL-ALTAR.md)

## Registro do ovo, autoria e integração

`EntityRegistry.<clinit> @203–213` registra `frostling_pet` no holder `FROSTLING_PET`. O vínculo JVM em `@205` passa por `lambda$static$11`, que usa a fábrica de `FrostlingPetEntity`. O builder declara dimensões de **1,0 × 1,0 bloco** e alcance de rastreamento do cliente de 64. O construtor delega a `AbstractTerrestrianSpellCastingPet` da FamiliarsLib 2.1.

`FamiliarEggItem.useOn` resolve o tipo pelo registry e grava o UUID do jogador ao colocar o ovo tipado na cama. O prazo nominal é de **6.000 ticks de tempo do mundo** e a cama verifica a eclosão a cada 20 ticks processados. `FamiliarEggHatching.tick` verifica o dono online no mesmo nível e os limites do registro de familiares. Para o ovo tipado, `hatchNew` usa o tipo resolvido, atribui o dono à entidade e solicita sua inserção. A rejeição pelo registro pode devolver o ovo à cama. O relógio do altar, a colocação e a eclosão são etapas distintas para futuras perks.

O certificado cobre a execução manual e o consumidor nativo do ovo tipado. Automação, recarga, multiplayer e aceitação efetiva da entidade continuam pendentes de QA em jogo. `installed_artifact_identity=NOT_VERIFIED` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED` · `NO_MUTATION`. [Selo 5.1](../EXACT-5.1-RITUAL-ALTAR.json)

## Evidência histórica

Na 4.0.3, a Familiar Soul ocupava o núcleo, Arcane Essence era o segundo periférico e a saída era `alshanex_familiars:frostling_shard`. A receita histórica tem SHA-256 `da170f851a13d200f6e201518d788d90ccbbd82740fe45acd0ff64f841231a4b`. O núcleo pausava o contador ao perder apenas os periféricos com o núcleo elegível e construía uma pilha do item de resultado. `FrostlingShard.spawnFamiliar` era chamado pelo uso herdado de `AbstractRuneItem` na FamiliarsLib 1.7.1 e solicitava a entidade no centro do bloco clicado mais um bloco em Y, com yaw igual ao negativo do yaw do jogador. Os relatórios mantêm a evidência da montagem, do consumidor e da automação da versão histórica. [Ritual 4.0.3](../EXACT-4.0.3-REMAINING-RITUALS.md) · [Contrato compartilhado 4.0.3](../EXACT-4.0.3-ARCHMAGE-RITUAL.md)
