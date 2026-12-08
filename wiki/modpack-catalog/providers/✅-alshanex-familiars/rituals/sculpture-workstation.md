# Sculpture Workstation

**✅ Contrato técnico estático do altar manual** · Alshanex’s Familiars 5.1 · `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR`

A estação transforma a aparência registrada numa foto de familiar em uma escultura. O guia atribui o entalhe ao Druid e a pintura ao Illusionist. [Contrato do altar 5.1](../EXACT-5.1-RITUAL-ALTAR.md)

| Campo | Declaração da receita |
|---|---|
| ID | `alshanex_familiars:ritual_recipes/sculpture_workstation` |
| Tipo | `alshanex_familiars:ritual_recipe` |
| Núcleo | `minecraft:lectern` |
| Saída | `alshanex_familiars:sculpture_station`. O recurso omite a contagem e o núcleo instala a pilha montada pelo codec. |
| Partícula | `minecraft:wax_on` |
| SHA-256 do JSON | `c66936d01be79b4ace091de61e2864064b4f619284477c50e58be75fb218721e` |

| Periférico na ordem do JSON | `count` | `consume` |
|---|---:|---|
| `irons_spellbooks:druidic_spell_book` | 1 | `false` |
| `irons_spellbooks:nature_rune` | 1 | `true` |
| `irons_spellbooks:arcane_rune` | 1 | `true` |
| `irons_spellbooks:evocation_rune` | 1 | `true` |

## Execução no altar manual

Os quatro pedestais ficam na mesma altura, a dois blocos do núcleo nas direções cardeais. Os ingredientes distintos podem trocar de posição. O matcher exige as quatro unidades periféricas. O débito preserva o Druidic Spell Book e limpa os pedestais das três runas. A conclusão exige **100 ticks processados com montagem válida**, reinicia a contagem se os requisitos falharem e instala a pilha da estação no lugar do atril. [Métodos, persistência e escopo](../EXACT-5.1-RITUAL-ALTAR.md)

## Trabalhadores, foto e volume

`ItemRegistry.<clinit> @1244–1255`, `BlockRegistry.<clinit> @123–133` e `BlockEntityRegistry.<clinit> @110–120` vinculam o item, o bloco e a entidade de bloco. `SculptureStationActions.stationFor @1–71` procura a entidade de bloco carregada do nível do `ServerPlayer` e verifica alcance de até **8 blocos** do centro e permissão de uso. O servidor verifica no roster os tipos Druid e Illusionist ao atribuir os trabalhadores à estação. O UUID do dono da estação governa a operação. A foto pode carregar nome do dono e do fotógrafo como metadados da aparência.

`startSculpt @20–125` valida a estação livre, os dois trabalhadores e o slot de foto no inventário. A foto permanece com o jogador. O método lê `FAMILIAR_PHOTO`, saneia a largura e altura e arredonda a escala solicitada em passos de **0,05** antes de limitá-la pelas dimensões base. A escultura usa largura e altura base multiplicadas pela escala. `SculptureData` guarda `photo`, `scale`, `wood_color`, `base_width` e `base_height`. A base fica a **2 blocos** na direção `FACING` da estação, com a escultura voltada no sentido oposto. O servidor valida as células requeridas antes de iniciar.

## Relógio, resultado e persistência

`tick` avança o trabalho por **105 ticks processados** no servidor. A falta de um trabalhador atribuído cancela a produção. Na conclusão, `finishJob @17–131` revalida as células. Se estiverem livres, solicita a colocação do bloco e seus preenchimentos. Se deixarem de comportar a escultura, deixa no mundo um item `alshanex_familiars:familiar_sculpture` com o mesmo componente. Quando colocado depois, o item passa pela própria validação de espaço e débito de inventário.

Dono, trabalhadores, trabalho, contador, escala e foto escolhida têm campos próprios de NBT. A receita, o início e o término da escultura são eventos distintos para integração. O certificado estático cobre o altar manual e o consumidor nativo da estação. Recarga, colisão real, concorrência de operações, Automator do altar e hooks mutadores permanecem em QA. `installed_artifact_identity=NOT_VERIFIED` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED` · `NO_MUTATION`. [Selo 5.1](../EXACT-5.1-RITUAL-ALTAR.json)

## Consumidor da escultura — complemento SHA-exato

[Replay 47967685831/job 147145506254](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47967685831/job/147145506254), success. `FamiliarSculptureItem.useOn(UseOnContext)InteractionResult` (corpo `01da5594bd01de16b48992f93c3edbd82e36bb4036321fb8700589c2dfe43051`): sem SCULPTURE no stack, PASS; testa substituição do bloco clicado ou desloca para face adjacente, chama requiredCells @85, canPlace @94 e anyMatch @114. Falha retorna FAIL sem consumir. No servidor chama place @219 com yaw oposto à direção horizontal do contexto, som WOOD_PLACE volume 1/pitch 0,8 e shrink(1) @257, exceto jogador com instabuild. Jogador nulo também segue shrink. O selo do altar prova que requiredCells une células das dimensões visuais e do corpo, canPlace verifica substituibilidade e place solicita alterações do bloco central e fillers sem conferir retornos de setBlock. Não confundir tentativa de colocação com confirmação de todas as mutações.

`SculptureBlock.onRemove` (corpo `7f0b74597cb6cb821da0f2aab1addb670c496cccf19b9c4e3fc1224020020073`) @9–16 exige troca de tipo e lado servidor; com SculptureBlockEntity e dados não nulos, devolve item com componente por toItem/popResource salvo supressão, e chama removeFillers @69. Filler remete ao centro por offset; getShape dos dois tipos delega a SculpturePlacement.shapeIn. A geometria exata de células e limpeza ainda requer o replay delimitado de SculpturePlacement; não reabrir o certificado do altar manual por essa extensão. Sem prova física de colisão ou autorização mutadora.
