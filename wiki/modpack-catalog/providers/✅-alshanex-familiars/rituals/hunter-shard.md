# Hunter Shard

**✅ Contrato técnico estático do altar manual** · Alshanex’s Familiars 5.1 · `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR`

O altar usa um Sniffer Egg no núcleo e entrega um ovo tipado de Hunter. Os quatro periféricos são consumidos na montagem original. [Contrato do altar 5.1](../EXACT-5.1-RITUAL-ALTAR.md)

| Campo | Declaração da receita |
|---|---|
| ID | `alshanex_familiars:ritual_recipes/hunter_shard` |
| Recurso | `data/alshanex_familiars/recipe/ritual_recipes/hunter_shard.json` |
| Tipo | `alshanex_familiars:ritual_recipe` |
| Núcleo | `minecraft:sniffer_egg` |
| Saída | `familiarslib:familiar_egg` com `familiarslib:familiar_type=alshanex_familiars:hunter_pet` |
| Contagem da saída | O JSON omite `count`. O núcleo instala a pilha montada com a contagem do codec de `ItemStack`. |
| Partícula | `minecraft:crit` |
| SHA-256 do JSON | `2a83b281e0644926839f077215616feb113791030713bba99ad24c762d60bd5d` |

| Periférico na ordem do JSON | `count` | `consume` |
|---|---:|---|
| `irons_spellbooks:hogskin` | 1 | `true` |
| `alshanex_familiars:pet_soul` | 1 | `true` |
| `minecraft:crossbow` | 1 | `true` |
| `minecraft:rabbit_foot` | 1 | `true` |

## Execução no altar manual

`RitualHelper.getSurroundingPedestals` procura quatro estátuas à altura do núcleo, a dois blocos nas direções cardeais. Os ingredientes distintos podem trocar de posição entre as estátuas. `RitualRecipeType.matches` confere o ingrediente central e a quantidade periférica em cópias das pilhas. `RitualHelper.clearItemsFromPedestals` limpa uma pilha real por requisito consumível, cada uma com uma unidade na montagem original.

`RitualCorePedestalEntity.tick` revalida a montagem e exige **100 ticks processados com a receita válida**, aproximadamente 5 s a 20 TPS. A perda de validade zera o contador. `RitualRecipeType.assemble` copia a pilha declarada, e `completeRitual @117–129` solicita o débito periférico e instala no núcleo a saída com o tipo do familiar. O núcleo persiste a pilha central, o contador e as flags em NBT. `minecraft:crit` é a partícula declarada da receita. [Métodos, posições e reprodução](../EXACT-5.1-RITUAL-ALTAR.md)

## Ovo, autoria e integração

`EntityRegistry.<clinit> @78–88` vincula `hunter_pet` ao holder `HUNTER_PET`. O bootstrap em `@80` aponta a `lambda$static$4`, cuja fábrica chama o construtor de `HunterPetEntity`. O builder registra categoria `MONSTER`, dimensões de **1,0 × 1,25** e parâmetro bruto de rastreamento `64`. O construtor chama `setRandomImpostor @7`, e a eclosão tipada define o estado de impostor como falso em `FamiliarEggHatching.hatchNew @105–109`, antes de atribuir o dono em `@152` e solicitar a inserção em `@163`.

`FamiliarEggItem.useOn` resolve o tipo e grava o UUID do jogador que coloca o ovo na cama de familiar. A cama usa um prazo nominal de **6.000 ticks de tempo do mundo** e consulta a tentativa a cada 20 ticks processados. `FamiliarEggHatching.tick` verifica o dono online no mesmo nível e os limites do registro. Uma rejeição posterior pelo registro pode devolver o ovo à cama.

O certificado cobre o altar manual e o consumidor nativo do ovo. Custo, duração, posse e tentativa de eclosão pertencem a métodos distintos para integração. Automator, recarga do mundo, sucesso da inserção em multiplayer e combate do familiar seguem em QA. `installed_artifact_identity=NOT_VERIFIED` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED` · `NO_MUTATION`. [Selo 5.1](../EXACT-5.1-RITUAL-ALTAR.json)

## Evidência histórica

Na 4.0.3, a receita usava a Familiar Soul no núcleo e Arcane Essence no segundo requisito periférico. Entregava `alshanex_familiars:hunter_shard` e pausava o contador quando faltava um periférico com o centro elegível. O consumidor histórico usava `HunterShard.spawnFamiliar`, chamado por `AbstractRuneItem` na FamiliarsLib 1.7.1. Os relatórios preservam os localizadores daquele spawn e do Automator. [Contrato específico 4.0.3](../EXACT-4.0.3-REMAINING-RITUALS.md) · [Contrato compartilhado 4.0.3](../EXACT-4.0.3-ARCHMAGE-RITUAL.md)
