# Duplicate Identity Vessel

**✅ Contrato técnico estático do altar manual** · Alshanex’s Familiars 5.1 · `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR`

O núcleo recebe um Identity Vessel vazio. O altar copia a identidade de um vaso preenchido colocado numa estátua e entrega a segunda unidade no núcleo. Essa receita foi introduzida na 5.1. A receita de fabricação do recipiente usa outro ID. [Contrato do altar 5.1](../EXACT-5.1-RITUAL-ALTAR.md) · [Identity Vessel](identity-vessel.md)

| Campo | Declaração da receita |
|---|---|
| ID | `alshanex_familiars:ritual_recipes/duplicate_identity_vessel` |
| Tipo | `alshanex_familiars:ritual_recipe` |
| Núcleo | `familiarslib:identity_vessel` sem `familiarslib:familiar_identity` na montagem válida |
| Saída | `familiarslib:identity_vessel`, `count=1`. O JSON fornece o molde sem `components`. |
| Partícula | `minecraft:enchant` |
| SHA-256 do JSON | `e291d948f0009ca1c06631341016c44592fe329d12c03a75819718f67ece746b` |

| Periférico na ordem do JSON | `count` | `consume` |
|---|---:|---|
| `familiarslib:identity_vessel` preenchido | 1 | `false` |
| `irons_spellbooks:timeless_slurry` | 1 | `true` |
| `irons_spellbooks:arcane_rune` | 1 | `false` |
| `minecraft:sculk_catalyst` | 1 | `false` |

## Execução no altar manual

As quatro estátuas ficam na altura do núcleo, a dois blocos nas direções cardeais. Os itens são distintos e podem trocar de posição. `RitualRecipeType.matches @20–54` rejeita o recipiente central com `FAMILIAR_IDENTITY` quando a receita inclui um requisito de vaso não consumível. Em `@268–302`, o mesmo método exige que o vaso periférico tenha esse componente. O Rune e o Sculk Catalyst também são obrigatórios.

`RitualCorePedestalEntity.tick` exige **100 ticks processados com a receita válida** e zera o contador se a montagem perde validade. `RitualRecipeType.assemble @4` copia o molde da saída e, em `@59–83`, transfere para essa pilha o componente do primeiro periférico que o contenha. Na montagem canônica, essa fonte é o vaso preenchido. `completeRitual @117` solicita a limpeza do único periférico consumível, Timeless Slurry. Em `@129` instala o vaso preenchido no lugar do vazio. O vaso fonte, o Rune e o Sculk Catalyst permanecem nas estátuas. A pilha central e o estado do processo são serializados em NBT. [Métodos, posições e reprodução](../EXACT-5.1-RITUAL-ALTAR.md)

## Componente e autoridade de uso

`ComponentRegistry` da FamiliarsLib 2.1 registra `familiarslib:familiar_identity` em `FAMILIAR_IDENTITY`. `FamiliarIdentity.CODEC` persiste o ID de tipo `entity` e a lista de inteiros `colors`. O codec de rede sincroniza o mesmo componente. `IdentityVesselItem` limita a pilha a uma unidade e consulta a presença da identidade para o brilho visual.

O fluxo de uso fica em `FamiliarIdentityHandler.onEntityInteract`, inscrito no game bus com prioridade `HIGHEST`. Ele verifica o alvo `AbstractSpellCastingPet`, o item `IdentityVesselItem` e o UUID do dono antes de permitir a alteração por `ServerPlayer`. `extract` exige ao menos uma cor não negativa, grava o tipo e as cinco cores e limpa as camadas do familiar. `pour` exige o mesmo tipo, pula cores negativas. Nas demais camadas, aplica a cor quando a camada está vazia ou chama `mix` quando já há cor. Ao fim remove o componente de identidade e devolve o vaso ao estado vazio. O método `mix` calcula a média inteira de cada canal RGB. Com algum canal médio positivo, ele reescala os canais pela razão entre a média dos máximos RGB das entradas e o máximo dos canais médios. Depois arredonda e limita cada canal a 255.

A atribuição de uma interação ao dono é parte dessa rotina da FamiliarsLib. O núcleo do Alshanex resolve a receita e copia o componente. Para perks, a conclusão do altar e a ação de cor têm gatilhos e autoridades próprios.

## Comparação no Automator e QA

`RitualAutomatorBlockEntity.performCollection @17–23` compara o item e os componentes da pilha no núcleo com o retorno direto de `RitualRecipeType.result()`. O molde original chega à comparação sem a identidade que `assemble` acrescenta à saída manual. Em `performCleanup @17–47`, o predicado do ingrediente central também pode aceitar o item do mesmo tipo após a falha da comparação com o resultado. A inspeção cobre essas condições do bytecode. Abastecimento, coleta, interação entre jogadores e comportamento após recarga continuam em QA.

O certificado cobre a execução manual e o consumidor nativo do vaso. `installed_artifact_identity=NOT_VERIFIED` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED` · `NO_MUTATION`. [Selo 5.1](../EXACT-5.1-RITUAL-ALTAR.json)
