# Necromancer Shard

**✅ Contrato técnico estático do altar manual** · Alshanex’s Familiars 5.1 · `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR`

O altar usa um Sniffer Egg no núcleo e entrega um ovo com o tipo do familiar Necromancer. A colocação e a tentativa de eclosão usam a cama de familiar. [Contrato do altar 5.1](../EXACT-5.1-RITUAL-ALTAR.md)

| Campo | Declaração da receita |
|---|---|
| ID | `alshanex_familiars:ritual_recipes/necromancer_shard` |
| Recurso | `data/alshanex_familiars/recipe/ritual_recipes/necromancer_shard.json` |
| Tipo | `alshanex_familiars:ritual_recipe` |
| Núcleo | `minecraft:sniffer_egg` |
| Saída | `familiarslib:familiar_egg` com `familiarslib:familiar_type=alshanex_familiars:necromancer_pet` |
| Contagem da saída | O recurso omite `count`. O núcleo instala a pilha montada pelo codec de `ItemStack`. |
| Partícula | `irons_spellbooks:blood` |
| SHA-256 do JSON | `17bdf224069c34b2715f98dbe28b829575da8938621ce40b76e3dae643809595` |

| Periférico na ordem do JSON | `count` | `consume` |
|---|---:|---|
| `irons_spellbooks:blood_vial` | 1 | `true` |
| `alshanex_familiars:pet_soul` | 1 | `true` |
| `irons_spellbooks:blood_rune` | 1 | `true` |
| `minecraft:wither_skeleton_skull` | 1 | `true` |

## Altar manual

`RitualHelper.getSurroundingPedestals` consulta quatro estátuas no mesmo Y, a dois blocos do núcleo nas direções cardeais. Os quatro ingredientes podem trocar de posição. `RitualRecipeType.matches` testa a pilha central e as quantidades periféricas. No ramo de conclusão, `clearItemsFromPedestals` limpa as pilhas das quatro estátuas e `completeRitual` substitui o Sniffer Egg pelo ovo tipado.

`RitualCorePedestalEntity.tick` exige **100 ticks processados com a montagem válida**, cerca de 5 s a 20 TPS. A perda de validade zera o contador. O núcleo persiste a pilha, as flags e o contador em NBT. A partícula declarada pertence à apresentação do rito. [Métodos e posições](../EXACT-5.1-RITUAL-ALTAR.md)

## Ovo e autoria

`EntityRegistry.<clinit> @62–72` registra `necromancer_pet` em `NECROMANCER_PET`. O bootstrap em `@64` vincula `lambda$static$3`, cuja fábrica chama `NecromancerPetEntity.<init>(EntityType, Level)` e usa `AbstractTerrestrianSpellCastingPet`. O builder declara categoria `MONSTER`, dimensões **1,0 × 1,0** e parâmetro bruto de rastreamento `64`.

`FamiliarEggItem.useOn` resolve o tipo e registra o UUID do jogador que coloca o ovo na cama. O prazo nominal é **6.000 ticks de tempo do mundo**, com verificação a cada 20 ticks processados. `FamiliarEggHatching.tick` exige dono online no mesmo nível e aplica os limites do registro de familiares. `hatchNew` define impostor falso, atribui o dono e solicita inserção no mundo. Uma rejeição posterior pelo registro pode devolver o ovo à cama. [Consumidor do ovo](../EXACT-5.1-RITUAL-ALTAR.md#autoria-integração-e-alcance-da-prova)

## Atributos e IA nativa

`CommonSetup.onAttributeCreate @58–73` vincula o builder a `NECROMANCER_PET`. A entidade declara vida 30, dano de ataque 3, knockback de ataque 0, `FOLLOW_RANGE` 24, velocidade de movimento 0,20. `getPreferredPowerAttribute` devolve `BLOOD_SPELL_POWER`.

A seleção comum lê as tags de ataque, defesa, movimento e suporte e encaminha as listas a `WizardAttackGoal.setSpells`. `NecromancerPetEntity.createAttackGoal @54–73` configura **Raise Dead** em `SpellRegistry.RAISE_DEAD_SPELL`, com atraso configurado de 2.000 a 3.000 ticks, nível 1 a 4 e condição de uso único. [Raise Dead no catálogo do Iron’s](../../✅-irons-spells/blood/raise-dead.md)

A autoria da colocação pertence ao fluxo do ovo. A IA e as habilidades usam seus próprios métodos, com validação em combate em aberto. O certificado cobre o altar manual e a rota nativa do ovo. Automação, recarga e aceitação da entidade em multiplayer seguem pendentes. `installed_artifact_identity=NOT_VERIFIED` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED` · `NO_MUTATION`. [Selo 5.1](../EXACT-5.1-RITUAL-ALTAR.json)
