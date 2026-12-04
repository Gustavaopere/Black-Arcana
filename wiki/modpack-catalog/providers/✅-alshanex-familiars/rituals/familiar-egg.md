# Familiar Egg

**✅ Contrato técnico estático do altar manual** · Alshanex’s Familiars 5.1 · `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR`

O ritual usa Sniffer Egg no núcleo e produz um Familiar Egg genérico. O tooltip apresenta a recuperação de familiares liberados ou perdidos na dimensão. O jogador usa o ovo para selecionar uma entrada na lista de recuperação da FamiliarsLib 2.1. A seleção vincula o ovo ao familiar escolhido, e o ovo vinculado segue para a cama. [Contrato do altar 5.1](../EXACT-5.1-RITUAL-ALTAR.md)

| Campo | Declaração da receita |
|---|---|
| ID | `alshanex_familiars:ritual_recipes/familiar_egg` |
| Recurso | `data/alshanex_familiars/recipe/ritual_recipes/familiar_egg.json` |
| Tipo | `alshanex_familiars:ritual_recipe` |
| Núcleo | `minecraft:sniffer_egg` |
| Saída | `familiarslib:familiar_egg`, com somente `id` no objeto `result` |
| Contagem da saída | A contagem vem do codec de `ItemStack`. |
| Partícula | `minecraft:end_rod` |
| SHA-256 do JSON | `2fcfa6f6f5b69e55c70e12888bc904d2e3faa72fa116b98621c2ad3cd7cf5380` |

| Periférico na ordem do JSON | `count` | `consume` |
|---|---:|---|
| `alshanex_familiars:pet_soul` | 1 | `true` |
| `irons_spellbooks:timeless_slurry` | 1 | `true` |
| `irons_spellbooks:arcane_essence` | 1 | `true` |
| `minecraft:friend_pottery_sherd` | 1 | `true` |

## Execução no altar manual

`RitualHelper.getSurroundingPedestals` consulta quatro estátuas à mesma altura, a dois blocos do núcleo nas direções cardeais. Os quatro ingredientes distintos podem trocar de posição. `RitualRecipeType.matches` valida o núcleo e as quatro unidades periféricas em cópias das pilhas. Ao concluir, `clearItemsFromPedestals` limpa as pilhas participantes das quatro estátuas, e `completeRitual` instala a pilha montada no lugar do ovo de Sniffer.

`RitualCorePedestalEntity.tick` exige **100 ticks processados com a receita válida**, cerca de 5 s a 20 TPS. A perda de validade zera o contador. O núcleo serializa a pilha central, as flags e o contador em NBT. [Métodos, posições e reprodução](../EXACT-5.1-RITUAL-ALTAR.md)

## Seleção e vínculo do familiar

`FamiliarEggItem.use @61–85` abre a lista do ovo genérico no servidor via `FamiliarRecall.openRecallList`. A lista consulta o UUID do jogador no SavedData do nível. O registro conserva até 20 entradas por dono naquele armazenamento, com UUID do familiar, origem `DEAD` ou `RELEASED`, snapshot NBT e instante de registro. A idade exibida é `max(0, gameTime − time)`.

Na confirmação, `FamiliarRecall.recall` procura um `FamiliarEggItem` sem `BOUND_FAMILIAR` nas mãos do jogador e busca a entrada pelo UUID do dono e do familiar selecionado. No ramo aceito, remove a entrada em `@73`, copia o snapshot em `@81` e grava `BOUND_FAMILIAR` na mesma pilha em `@87–108`. `BoundFamiliar.recalled` usa `fresh=false`. O vínculo transforma a unidade existente. O débito de uma unidade ocorre depois, ao colocar o ovo vinculado na cama.

## Cama, retorno e integração

`FamiliarEggItem.useOn` pede um vínculo ou tipo resolvido para a colocação. Com o ovo vinculado, o ramo em `@130–143` mantém o `BoundFamiliar` existente, passa o tempo do mundo à cama em `@184–192` e reduz a pilha em `@197`. A cama usa o prazo nominal de **6.000 ticks de tempo do mundo** e verifica a eclosão a cada 20 ticks processados. A FamiliarsLib exige o dono do vínculo online no mesmo nível e menos de dez invocados. A capacidade total do roster usa `maxFamiliars`, com padrão 10 e faixa configurável de 1 a 50. Quando o UUID vinculado já consta no registro ou no nível, `popEgg` retira o ovo da cama e solicita sua devolução como item vinculado.

O ramo de retorno `FamiliarEggHatching.hatch` carrega o snapshot, restaura seu `ownerUUID` quando presente e reaplica o UUID do familiar, aplica os dados de consumíveis e ajusta a saúde à metade do máximo. O método tenta incluir o familiar no registro em `@170`. Se o registro recusar a entrada, o ovo fica na cama. No ramo aceito, retira o ovo em `@178` e solicita a inserção da entidade em `@258`. O retorno dessa chamada é descartado pelo bytecode. Altar, vínculo, colocação e retorno têm gatilhos próprios para observação por perks.

O certificado cobre a execução manual e o consumidor nativo do ovo genérico. Automação, recarga, multiplayer e aceitação efetiva da entidade continuam pendentes de QA em jogo. `installed_artifact_identity=NOT_VERIFIED` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED` · `NO_MUTATION`. [Selo 5.1](../EXACT-5.1-RITUAL-ALTAR.json)
