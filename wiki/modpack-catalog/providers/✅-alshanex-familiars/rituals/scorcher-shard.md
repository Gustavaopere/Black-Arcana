# Scorcher Shard

**✅ Contrato técnico estático do altar manual** · Alshanex’s Familiars 5.1 · `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR`

O altar usa um Sniffer Egg no núcleo e entrega um ovo com o tipo do familiar Scorcher. A colocação e a tentativa de eclosão usam a cama de familiar. [Contrato do altar 5.1](../EXACT-5.1-RITUAL-ALTAR.md)

| Campo | Declaração da receita |
|---|---|
| ID | `alshanex_familiars:ritual_recipes/scorcher_shard` |
| Recurso | `data/alshanex_familiars/recipe/ritual_recipes/scorcher_shard.json` |
| Tipo | `alshanex_familiars:ritual_recipe` |
| Núcleo | `minecraft:sniffer_egg` |
| Saída | `familiarslib:familiar_egg` com `familiarslib:familiar_type=alshanex_familiars:scorcher_pet` |
| Contagem da saída | O recurso omite `count`. O núcleo instala a pilha montada pelo codec de `ItemStack`. |
| Partícula | `irons_spellbooks:embers` |
| SHA-256 do JSON | `1815c39336455e05f4ce85c055bcee8d058a4263cd2a4e163cc3cbf2533cd78d` |

| Periférico na ordem do JSON | `count` | `consume` |
|---|---:|---|
| `irons_spellbooks:cinder_essence` | 1 | `true` |
| `alshanex_familiars:pet_soul` | 1 | `true` |
| `irons_spellbooks:fire_rune` | 1 | `true` |
| `minecraft:blaze_powder` | 1 | `true` |

## Altar manual

`RitualHelper.getSurroundingPedestals` consulta quatro estátuas no mesmo Y, a dois blocos do núcleo nas direções cardeais. Os quatro ingredientes podem trocar de posição. `RitualRecipeType.matches` testa a pilha central e as quantidades periféricas. No ramo de conclusão, `clearItemsFromPedestals` limpa as pilhas das quatro estátuas e `completeRitual` substitui o Sniffer Egg pelo ovo tipado.

`RitualCorePedestalEntity.tick` exige **100 ticks processados com a montagem válida**, cerca de 5 s a 20 TPS. A perda de validade zera o contador. O núcleo persiste a pilha, as flags e o contador em NBT. A partícula declarada pertence à apresentação do rito. [Métodos e posições](../EXACT-5.1-RITUAL-ALTAR.md)

## Ovo e autoria

`EntityRegistry.<clinit> @126–136` registra `scorcher_pet` em `SCORCHER_PET`. O bootstrap em `@128` vincula `lambda$static$7`, cuja fábrica chama `ScorcherPetEntity.<init>(EntityType, Level)` e usa `AbstractTerrestrianSpellCastingPet`. O builder declara categoria `MONSTER`, dimensões **1,0 × 1,0** e parâmetro bruto de rastreamento `64`.

`FamiliarEggItem.useOn` resolve o tipo e registra o UUID do jogador que coloca o ovo na cama. O prazo nominal é **6.000 ticks de tempo do mundo**, com verificação a cada 20 ticks processados. `FamiliarEggHatching.tick` exige dono online no mesmo nível e aplica os limites do registro de familiares. `hatchNew` define impostor falso, atribui o dono e solicita inserção no mundo. Uma rejeição posterior pelo registro pode devolver o ovo à cama. [Consumidor do ovo](../EXACT-5.1-RITUAL-ALTAR.md#autoria-integração-e-alcance-da-prova)

## Atributos e IA nativa

`CommonSetup.onAttributeCreate @134–149` vincula o builder a `SCORCHER_PET`. A entidade declara vida 40, dano de ataque 3, knockback de ataque 0, `FOLLOW_RANGE` 24, velocidade de movimento 0,25. `getPreferredPowerAttribute` devolve `FIRE_SPELL_POWER`.

A seleção comum lê as tags de ataque, defesa, movimento e suporte e encaminha as listas a `WizardAttackGoal.setSpells`. `ScorcherPetEntity.createAttackGoal @56–77` configura **Fire Fist** em `PetSpellRegistry.HIKEN` para uso único, com atraso de 400 a 500 ticks e limites derivados da qualidade do familiar convertidos de float para int. [Fire Fist no JAR 5.1](../EXACT-5.1-FIRE-FIST.md)

A autoria da colocação pertence ao fluxo do ovo. A IA e as habilidades usam seus próprios métodos, com validação em combate em aberto. O certificado cobre o altar manual e a rota nativa do ovo. Automação, recarga e aceitação da entidade em multiplayer seguem pendentes. `installed_artifact_identity=NOT_VERIFIED` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED` · `NO_MUTATION`. [Selo 5.1](../EXACT-5.1-RITUAL-ALTAR.json)
