# Archmage Shard

**✅ Contrato técnico estático do altar manual** · Alshanex’s Familiars 5.1 · `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR`

A receita conserva o ID da 4.0.3. No publisher 5.1, usa um Sniffer Egg no núcleo e produz um ovo tipado de Archmage. [Contrato do altar 5.1](../EXACT-5.1-RITUAL-ALTAR.md)

| Campo | Declaração da receita |
|---|---|
| ID | `alshanex_familiars:ritual_recipes/archmage_shard` |
| Tipo | `alshanex_familiars:ritual_recipe` |
| Núcleo | `minecraft:sniffer_egg` |
| Saída | `familiarslib:familiar_egg` com `familiarslib:familiar_type=alshanex_familiars:archmage_pet` |
| Contagem da saída | O JSON omite `count`. O núcleo instala a pilha montada com a contagem do codec de `ItemStack`. |
| Partícula | `minecraft:end_rod` |
| SHA-256 do JSON | `735a4e94b0da08e49a8938d50c269ac98bc4397aacbec25e470cfbfe6a76d61d` |

| Periférico na ordem do JSON | `count` | `consume` |
|---|---:|---|
| `irons_spellbooks:legendary_ink` | 1 | `true` |
| `alshanex_familiars:pet_soul` | 1 | `true` |
| `irons_spellbooks:arcane_rune` | 1 | `true` |
| `irons_spellbooks:magic_cloth` | 1 | `true` |

## Execução no altar manual

`RitualHelper.getSurroundingPedestals` consulta quatro estátuas à mesma altura, a dois blocos do núcleo nas direções cardeais. É possível permutar os quatro ingredientes distintos dessa receita entre elas. A ordem da tabela identifica sua posição no JSON. `RitualRecipeType.matches` verifica o núcleo e testa as quantidades em cópias das pilhas periféricas. No débito, `clearItemsFromPedestals` procura uma pilha que satisfaça a quantidade de cada requisito consumível e limpa a estátua selecionada. A receita stock fecha com uma unidade em cada estátua.

`RitualCorePedestalEntity.tick` exige 100 ticks processados com a receita válida, cerca de 5 s a 20 TPS. Se a receita perde a validade, o núcleo zera o contador. `RitualRecipeType.assemble` copia a pilha declarada. `completeRitual` resolve essa saída, aciona o débito dos periféricos e substitui o ovo de Sniffer pela pilha montada, preservando o componente de tipo. O núcleo persiste a pilha, flags e contador em NBT. Partículas e onda visual têm seus próprios pontos de emissão no fluxo. [Métodos, posições e validação](../EXACT-5.1-RITUAL-ALTAR.md)

## Ovo, autoria e integração

`FamiliarEggItem.useOn` resolve o tipo do ovo e, ao colocá-lo em uma cama de familiar elegível, grava o UUID do jogador como dono do ovo tipado e reduz a pilha em uma unidade. A cama usa um prazo nominal de 6.000 ticks de tempo do mundo e consulta a tentativa a cada 20 ticks processados. `FamiliarEggHatching.tick` verifica o dono online no mesmo nível de servidor e os limites do registro de familiares antes da tentativa de spawn. A rejeição posterior pelo registro pode devolver o ovo à cama. A autoria do ovo decorre da interação com a cama. O núcleo manual mantém os itens e o estado do craft.

Para perks, o tempo do altar, o consumo dos periféricos e a eclosão têm métodos e gatilhos próprios. O certificado cobre a execução estática manual e o consumidor nativo do ovo. Abastecimento e coleta pelo Automator, reentrada após recarga, compatibilidade de proteção e resultado em multiplayer aguardam validação em jogo. `installed_artifact_identity=NOT_VERIFIED` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED` · `NO_MUTATION`. [Selo 5.1](../EXACT-5.1-RITUAL-ALTAR.json)

## Evidência histórica

Na 4.0.3, a Familiar Soul ocupava o núcleo e Arcane Essence era o segundo periférico. O resultado era `alshanex_familiars:archmage_shard`. Nessa versão, o núcleo pausava o relógio ao perder apenas os periféricos e criava uma nova pilha a partir do item de saída. O shard solicitava o spawn pelo override de `ArchmageShard` e pela ativação herdada de `AbstractRuneItem` em FamiliarsLib 1.7.1. O relatório histórico mantém a evidência desse fluxo e da automação da versão. [Contrato 4.0.3](../EXACT-4.0.3-ARCHMAGE-RITUAL.md)
