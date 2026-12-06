# Druid Shard

**✅ Contrato técnico estático do altar manual** · Alshanex’s Familiars 5.1 · `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR`

O altar usa um Sniffer Egg no núcleo e entrega um ovo tipado de Druid. A Spore Blossom é obrigatória durante a montagem e permanece na estátua após a conclusão. [Contrato do altar 5.1](../EXACT-5.1-RITUAL-ALTAR.md)

| Campo | Declaração da receita |
|---|---|
| ID | `alshanex_familiars:ritual_recipes/druid_shard` |
| Tipo | `alshanex_familiars:ritual_recipe` |
| Núcleo | `minecraft:sniffer_egg` |
| Saída | `familiarslib:familiar_egg` com `familiarslib:familiar_type=alshanex_familiars:druid_pet` |
| Contagem da saída | O JSON omite `count`. O núcleo instala a pilha montada com a contagem do codec de `ItemStack`. |
| Partícula | `minecraft:composter` |
| SHA-256 do JSON | `80058b3484ed6ee7938046f2649d28c89b556baf5325e046c06c21462b2f7481` |

| Periférico na ordem do JSON | `count` | `consume` |
|---|---:|---|
| `irons_spellbooks:greater_oakskin_elixir` | 1 | `true` |
| `alshanex_familiars:pet_soul` | 1 | `true` |
| `irons_spellbooks:nature_rune` | 1 | `true` |
| `minecraft:spore_blossom` | 1 | `false` |

## Execução no altar manual

`RitualHelper.getSurroundingPedestals` procura quatro estátuas à mesma altura e a dois blocos do núcleo nas direções cardeais. Os quatro ingredientes distintos podem trocar de posição entre elas. `RitualRecipeType.matches` testa o núcleo e exige as quatro unidades periféricas em cópias das pilhas. Na conclusão, `RitualHelper.clearItemsFromPedestals @143–149` pula a flor pelo flag `consume=false`. As pilhas das outras três estátuas são limpas na montagem original da receita.

`RitualCorePedestalEntity.tick` exige **100 ticks processados com a receita válida**, cerca de 5 s a 20 TPS. Retirar a flor durante o processo invalida a receita e zera o contador. `RitualRecipeType.assemble` copia a pilha declarada e `completeRitual` instala o ovo completo no núcleo, preservando o componente de tipo. O núcleo serializa a pilha, as flags e o contador em NBT. [Métodos, posições e reprodução](../EXACT-5.1-RITUAL-ALTAR.md)

## Ovo, autoria e integração

`EntityRegistry.<clinit> @94–104` registra `druid_pet` em `DRUID_PET`. O vínculo JVM em `@96` aponta para `lambda$static$5`, que usa a fábrica de `DruidPetEntity`. O construtor delega para `AbstractTerrestrianSpellCastingPet` da FamiliarsLib 2.1.

`FamiliarEggItem.useOn` resolve o tipo e grava o UUID do jogador ao colocar o ovo numa cama de familiar elegível. A cama usa um prazo nominal de **6.000 ticks de tempo do mundo** e consulta a eclosão a cada 20 ticks processados. `FamiliarEggHatching.tick` verifica o dono online no mesmo nível e os limites do registro de familiares antes de tentar inserir a entidade. A rejeição pelo registro pode devolver o ovo à cama.

Para perks, o relógio do altar, o consumo e a eclosão têm métodos próprios. O certificado cobre a execução manual e o consumidor nativo do ovo. O Automator, a retomada após recarga e o resultado em multiplayer aguardam validação em jogo. `installed_artifact_identity=NOT_VERIFIED` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED` · `NO_MUTATION`. [Selo 5.1](../EXACT-5.1-RITUAL-ALTAR.json)

## Evidência histórica

Na 4.0.3, a Familiar Soul ocupava o núcleo, a Arcane Essence era o segundo periférico e a saída era `alshanex_familiars:druid_shard`. A flor já permanecia na estátua. Nessa versão, o núcleo pausava o contador quando faltava um periférico com o item central ainda elegível. O shard usava `DruidShard.spawnFamiliar` pela interação herdada de `AbstractRuneItem` da FamiliarsLib 1.7.1. O relatório histórico registra os custos, a coleta do Automator e os localizadores desse fluxo. [Contrato 4.0.3](../EXACT-4.0.3-DRUID-RITUAL.md) · [Evidência comum 4.0.3](../EXACT-4.0.3-ARCHMAGE-RITUAL.md)
