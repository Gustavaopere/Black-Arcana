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

`SculptureBlock.onRemove` (corpo `7f0b74597cb6cb821da0f2aab1addb670c496cccf19b9c4e3fc1224020020073`) @9–16 exige troca de tipo e lado servidor; com SculptureBlockEntity e dados não nulos, devolve item com componente por toItem/popResource salvo supressão, e chama removeFillers @69. Filler remete ao centro por offset; getShape dos dois tipos delega a SculpturePlacement.shapeIn. A geometria e a limpeza foram recuperadas no replay adicional abaixo; o certificado do altar manual permanece inalterado. Sem prova física de colisão ou autorização mutadora.

## Geometria e remoção — replay delimitado

[Run 47972031659/job 147160212135](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47972031659/job/147160212135), success, HEAD `8e730e6ffd8aefa478b36ba98936b50c4ebb04af`, publisher SHA-256 `5044b0c905e73d3c986e395fa0e8c68eff509b4aba6e735c9639bb42d55d86d2`. Classe `net/alshanex/alshanex_familiars/util/sculpture/SculpturePlacement`, SHA-256 `a252f96fb0647e57bc97b99265705d3715b9bcfb3fa0bfc59d5600942cd8ccc3`.

- `bounds(BlockPos,float,float)AABB` (Code SHA-256 `53a9fa3277a629ca504503d94fd5b931cb14ac4fdce3b95f0914d64501b31539`): centro horizontal em x+0,5/z+0,5; raio horizontal w/2 nos dois eixos; y mínimo do bloco e y máximo calculado com adição float y+h. Sem rotação da caixa por yaw.
- `cells(BlockPos,float,float)List` (`34804580afd95b888f9f2856695280f92b6431262cbb901c1fc40bf518837967`): deflate de 0,0001 em @6–9, floor dos seis limites em @31–70, iteração inclusiva betweenClosed @73; inclui sempre o bloco central @22–30 e evita duplicá-lo @105–127.
- `requiredCells(BlockPos,SculptureData)List` (`f33c58b67466bf93861af06e00f413957d0755d14eba30b12dd1fa16b30737b0`): união ordenada/deduplicada das células de width/height visual e bodyWidth/bodyHeight @3–44. As dimensões visuais são baseWidth/baseHeight multiplicadas por scale; dimensões corporais consultam hitbox pela identidade da foto, com fallback às respectivas dimensões base, multiplicação por scale e teto 3,0f. Não confundir a largura visual com a colisão.
- `shapeIn(BlockGetter,BlockPos,BlockPos)VoxelShape` (`9d63ca5233c2542711b472651305ccc1e37f0b357f660712f26c2b1a928281f0`): exige SculptureBlockEntity com dados; sem dados/interseção retorna Shapes.empty. Intersecta bodyBounds com a caixa unitária da célula @34–72, translada por coordenadas negativas da célula @75–93 e cria a forma local @96.
- `removeFillers(Level,BlockPos)V` (`3cee9ea864eba1486377a7c7bb4b4da845eee9d49f501251920cd71586060a99`): varre inclusivamente offset (-1,0,-1) até (+1,+2,+1), 27 posições; só solicita removeBlock(pos,false) @79 quando o bloco é SculptureFillerBlock e seu mainPos coincide com o centro @54–70. O booleano é descartado @82; não presumir remoção efetiva nem limpeza fora da janela.

A colocação, forma e retirada pertencem ao mesmo ciclo da escultura (não um novo cast). A autoridade de mundo permanece nativa; uma futura alteração de escala deve considerar a janela de limpeza, offsets de fillers e a política de mundo. `NO_MUTATION` / `fail-closed` / sem QA física.

## Limites de escala e reserva espacial — mesmo replay 47972031659

`SculptureSizing`, classe SHA-256 `e9ef76b341933755f8cf63e7a2d0174ae3eb43ee452eb80e755a682d7bdce23a`:
- `hitbox(ResourceLocation)Optional` (Code `b477252b03f70270d17aaeb1d78038878b5a2d1beb6f63ee9b75b785d878a28a`) consulta EntityType no registro e mapeia getDimensions. `sanitize(ResourceLocation,float,float)Size` (`39456732fbe16b466a88cfa7d16bdf7b9a0151cc882f660fc5839973df6ad743`) usa fallback (1,1); saneia cada dimensão solicitada para [0,5 × dimensão registrada, 4 × dimensão registrada], NaN/inf substituídos pela dimensão de referência (clampFinite, `a5cd0467b8859e21d2e5b24a99f9485f3ca947a55bf25d000bd8297c9d2f0593`).
- Para largura w e altura h saneadas, maxScale = max(0,01,min(3/w,3/h)), minScale = max(0,5/w,0,5/h), limite inferior efetivo = min(minScale,maxScale). `clamp(Size,float)F` (`253a54a4583599bda00651b647fdd1c9dad95af95fbd9ad43fb35c9c329718c5`) arredonda com Math.round(scale/0,05f)×0,05f e aplica Mth.clamp, usando 1 se o valor arredondado não for finito. A quantização é float e precede os limites.
- `isSculptable(Level,ResourceLocation)Z` (`c445dfd29b0bd9d469a5547fbe1d8679bace34ead67aab3d53a25fbc0f912e25`) cacheia por ID em SCULPTABLE.computeIfAbsent. Lambda (`5626846aa081a1fb3b97e3f5b90cd98addb10c8abd42df0463a3fc31f375ee8d`) cria entidade de teste do tipo, exige AbstractSpellCastingPet e chama discard se não nula; tipo ausente retorna falso. Não é spawn efetivo no mundo.

`SculptureZone`, classe SHA-256 `5ff2919a616c68d0c18172c86fe8046ea33a8c9eff5fe7b644ecdb92ec818104`:
- `reserved(BlockPos,Direction)List` (`728d7aa901e2c0309083e48cff152e3680785e0aedc57fe88877e9be8ff80bd5`): 31 posições, quatro laterais (clockwise/oposta, y=0..1) e 27 frontais (distância 1..3, lateral -1..1, y=0..2).
- `isReservedBy` (`595f6bf03979a4b1925419280680de0dc4ce2b681db91db43c571154b8e2676b`) filtra |dx| e |dz|≤4, y entre base e base+2 inclusive, depois membership da lista. `findReservingStation` (`4d5e310aa45d52b45e0abbd93d774579bdcf229a556e39ef8a0c4e0f3e0d590d`) usa SculptureStationIndex.near com argumento 4 se LevelAccessor; valida estado do bloco, FACING, exclusão da estação indicada e altura. Se a lista é nula, varre dx/dz -4..4, dy -2..0 (243 posições). A implementação interna do índice foi recuperada no replay abaixo.
- `canPlaceStation` (`2382f3594c9b736e3d4cb9fb3edf98b81ea4d9a5c497d8d4393d19e5c7f98316`) exige que o centro não esteja reservado e que todas as células reservadas sejam substituíveis, não sejam outra estação e não estejam reservadas por outra estação. `onBlockPlaced(BlockEvent$EntityPlaceEvent)V` (`b64260a80c822f9c608e723fedc48686cf8dbd67c2f67dd58cda5bc262e5c3b2`), @EventBusSubscriber(modid=alshanex_familiars), @SubscribeEvent: excetua a própria estação, cancela colocação em área reservada e informa jogador no servidor por mensagem actionbar. Não presumir proteção contra todas as formas de setBlock nem autoridade de outro mod.

A reserva espacial é parte da operação já catalogada da estação. Não promover hook mutador; observar o evento de cancelamento separadamente do resultado efetivo.

## Índice de reserva espacial — replay SHA-exato 47978802747

[Job 147182790030](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47978802747/job/147182790030) SUCCESS. SculptureStationIndex classe `40e376fad39349b3c71c45b64e03bede1fdb5cd6bcb41ad9e88501adde746309`. <clinit>()V `a242a4f9548adac26380efa04865d8772e9053ab6978d00b847fea3f54974adc` cria mapa WeakHashMap sincronizado por Level; add(Level,BlockPos)V `967836bd05eaa36b0c81fae9c65873f37bd63aef64ec5c82851af9c30ac8dcc7` computeIfAbsent para mapa ConcurrentHashMap e set concorrente por ChunkPos.asLong, grava posição immutable; remove `d78d8732426ef42f81af416269c35c63707ae4d628b7820e0f10dfa09fe91b03` remove posição e chave do chunk quando set fica vazio. onLoad e setRemoved da estação são os produtores já localizados em 47972031659. near(LevelAccessor,BlockPos,int)List `ab50df2b619149904fcd4537c5339d6cbdaa46058418fb9df11dbc0c3742eea7` retorna null somente quando accessor não é Level; se mapa ausente/vazio retorna lista vazia, não null. Enumera chunks que intersectam X/Z ±R, depois filtra |dx|≤R, |dz|≤R, sem filtro vertical próprio; SculptureZone aplica altura e estado posteriormente. Para R=4, a busca fallback de 243 blocos só ocorre quando lista null, não quando índice vazio. Sem persistência própria de STATIONS; reconstrução por lifecycle de estação, sem presumir completude durante carregamento concorrente. É consumidor de reserva da mesma escultura, não objeto novo. Sem mudança do certificado existente ou gameplay.
