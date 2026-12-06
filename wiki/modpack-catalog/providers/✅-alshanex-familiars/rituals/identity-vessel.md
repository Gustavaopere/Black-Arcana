# Identity Vessel

**✅ Contrato técnico estático do altar manual** · Alshanex’s Familiars 5.1 · `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR`

O altar transforma uma Familiar Soul em um recipiente de identidade vazio usando os insumos originais da receita. Duplicate Identity Vessel tem seu próprio ID e usa um vaso preenchido como fonte de identidade. [Contrato do altar 5.1](../EXACT-5.1-RITUAL-ALTAR.md) · [Receita de duplicação](duplicate-identity-vessel.md)

| Campo | Declaração da receita |
|---|---|
| ID | `alshanex_familiars:ritual_recipes/identity_vessel` |
| Recurso | `data/alshanex_familiars/recipe/ritual_recipes/identity_vessel.json` |
| Tipo | `alshanex_familiars:ritual_recipe` |
| Núcleo | `alshanex_familiars:pet_soul` |
| Saída | `familiarslib:identity_vessel`. O JSON declara apenas o ID, e o codec de `ItemStack` define a contagem. |
| Partícula | `minecraft:enchant` |
| SHA-256 do JSON | `21f6ef5f2ec2a58bfda2c7e1fffbc61547add8fb5e9eb5e7cfb67d48b6fc062e` |

| Periférico na ordem do JSON | `count` | `consume` |
|---|---:|---|
| `irons_spellbooks:timeless_slurry` | 1 | `true` |
| `irons_spellbooks:shriving_stone` | 1 | `true` |
| `irons_spellbooks:arcane_rune` | 1 | `false` |
| `minecraft:brewer_pottery_sherd` | 1 | `false` |

## Execução no altar manual

Os quatro ingredientes distintos são obrigatórios e podem trocar de posição entre as estátuas à altura do núcleo, a dois blocos nas direções cardeais. `RitualRecipeType.matches` testa o centro e a soma das quantidades periféricas. `RitualHelper.clearItemsFromPedestals @143–149` pula Arcane Rune e Brewer Pottery Sherd no débito. Limpa os pedestais de Timeless Slurry e Shriving Stone na montagem original.

`RitualCorePedestalEntity.tick` exige **100 ticks processados com a receita válida** e zera o contador se a montagem perde validade. As duas receitas de vaso passam pelo ramo de `RitualRecipeType.assemble` que copia o molde e procura `FAMILIAR_IDENTITY` nos periféricos. Os quatro insumos originais da criação chegam sem esse componente, então o resultado conserva o molde vazio. Com pilhas modificadas, o laço pode copiar o primeiro componente encontrado em `@24–87`. `completeRitual @117–129` solicita o consumo e substitui a Familiar Soul pela pilha montada. O núcleo persiste a pilha de saída, o contador e as flags em NBT. [Métodos, posições e reprodução](../EXACT-5.1-RITUAL-ALTAR.md)

## Armazenamento, alvo e autoridade de uso

`FItemRegistry.<clinit> @78–88` registra o item de uma unidade por pilha. O componente `familiarslib:familiar_identity` armazena o ID de tipo e as cores no record `FamiliarIdentity`, com codecs de persistência e de rede. O recipiente vazio é preenchido durante o uso em um familiar do próprio jogador, pela rotina `FamiliarIdentityHandler.onEntityInteract`.

A rotina verifica alvo `AbstractSpellCastingPet`, item `IdentityVesselItem` e UUID do dono. O ramo de alteração exige `ServerPlayer`. `extract` exige ao menos uma cor definida, grava tipo e cinco cores e limpa as camadas do familiar. `pour` exige um familiar do mesmo tipo, aplica ou mistura cores não negativas e remove o componente do vaso. Esses gates são os mesmos do item produzido pela receita de duplicação. [Consumidor nativo e fórmula de cores](duplicate-identity-vessel.md#componente-e-autoridade-de-uso)

## Comparação no Automator e integração

`RitualAutomatorBlockEntity.performCollection @17–23` compara item e componentes da pilha central com o retorno de `result()`. A criação com os insumos originais produz a pilha vazia do molde e pode satisfazer esse comparador. A identidade copiada na receita de duplicação altera a comparação. A seleção da receita, a entrega e o comportamento após recarga aguardam teste em jogo.

O certificado cobre o altar manual e o consumidor nativo do recipiente. O débito, a entrega da pilha e as operações de cor têm autoridades distintas para integração de perks. `installed_artifact_identity=NOT_VERIFIED` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED` · `NO_MUTATION`. [Selo 5.1](../EXACT-5.1-RITUAL-ALTAR.json)
