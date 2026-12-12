# Transmutation Table — Item Transmutation

> **Estado histórico:** contrato revalidado em publisher 2.3.0 na última seção. O dossiê histórico 2.1.13 permanece abaixo, incluindo suas pendências intermediárias superadas.

- Provider: **Alex's Mobs Continued** (`alexsmobs`)
- Version: `2.1.13`
- Publisher SHA-1 (modlist atual do sibling registra 2.1.13 no commit `55d8baa`): `50ddafdf3d12b33331e4eecb4ab514ae451baadd`
- Owner surface: `alexsmobs:transmutation_table`
- Semantic type: deliberate supernatural item-transmutation action
- State: `COUNTED_EXACT`
- Static contract certificate (2026-11-29): ✅ `STATIC_TECHNICAL_CATALOG_ONLY` / `SHA_EXACT_BINARY_BEHAVIOR` for the publisher 2.1.13 artifact registered in the sibling modlist.
- Physical artifact divergence: local installed JAR is `2.3.0`; see [divergence dossier](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md). No value is transported between versions.

## Identity and trigger

The publisher JAR 2.1.13, previously matched to a physical modlist, exposes a direct player-driven Transmutation Table path:

- player opens the provider table/menu;
- an eligible input item is inserted;
- the provider exposes three current transmutation possibilities;
- the player selects one possibility;
- the selection reaches the server-side transmutation settlement.

This is one parameterized **Item Transmutation** identity. Inputs, three displayed candidates, rarity pools, XP amounts, rerolls and result items are parameters of this root rather than separate spell identities.

## Server settlement

Exact artifact evidence closes that the provider:

- replaces the input with the selected transmuted result;
- removes the configured XP-level cost;
- records the provider transmutation state;
- agenda o reroll para o próximo processamento de tick da tabela, condicionado à presença do jogador, como detalhado na auditoria de ciclo de vida.

Black Arcana must not replay the result replacement or charge a second cost.

## Exact acquisition

The exact artifact contains the provider's shaped Transmutation Table recipe. The audited acquisition surface is sufficient for catalog-level owner reachability and does not inherit the Void Worm summon gate.

## Disposition

- exact action identity: closed;
- exact owner acquisition: closed at catalog level;
- strict state: `COUNTED_EXACT`;
- strict contribution from this root: **+1**.

## Evidence boundary

The provider remains authority for candidate generation, rarity pools, effective XP cost, reroll behavior, table state and result settlement. This card does not invent current tuning values.

Source: `../EXACT-2.1.13-ARTIFACT-AUDIT.md`.

## Matriz de execução e progressão (2026-10-29)

Contrato JAR exato: seleção no menu, settlement server-owned de input/output, débito de XP e reroll são **um único evento causal**. O custo numérico e a autorização de `MessageTransmuteFromMenu` por slot/jogador/sessão **não** estão certificados por teste de modpack; validar `AMC-T01..T03` antes de reduzir XP, aumentar escolhas ou alterar candidatos. Não transformar as três opções em três spells. Mutadores **⛔ fail-closed** sem hook real. Veja [matriz de QA](../EXACT-ARTIFACT-PERK-QA-GATES-2.1.13.md) e [desvio de versão-fonte](../PUBLIC-SOURCE-VERSION-DRIFT-2026-10-29.md).

## Operandos de controle confirmados no JAR 2.1.13 (2026-10-31)

- `MenuTransmutationTable.clickMenuButton` envia `MessageTransmuteFromMenu(playerId, choice)` pelo cliente; a validação do **handler servidor** e do vínculo sessão/jogador não está certificada.
- `TileEntityTransmutationTable.getPossibility(int)` aplica **`Mth.clamp(choice, 0, 2)`**; `hasPossibilities` exige os três elementos presentes e não vazios. Não confundir clamp com rejeição de índice inválido.
- `MenuTransmutationTable.transmute` só entra no settlement se estiver server-side, houver tabela, input não vazio, possibilidades presentes, ratio de tamanhos >0 e XP suficiente **ou** `Abilities.instabuild`.
- Fórmula observada: `ratio = inputMaxStackSize / outputMaxStackSize`; `outputCount = max(1, floor(inputCount / ratio))`. Depois o provider chama `Slot.set(output)`, `giveExperienceLevels(-AMConfig.transmutingExperienceCost)` e `postTransmute`.
- `postTransmute` registra dados por UUID, soma a quantidade de entrada ao contador de transmutação, possui advancement em **1000** itens e define o UUID para reroll. XP efetivo, autorização C2S, concorrência e persistência não passaram por QA físico.

**Proveniência:** [mapa de bytecode SHA-exato](../EXACT-CONTROL-OPERANDS-2.1.13.md). Não certificar mutadores que alterem XP, pools, quantidades, ou reroll.

## Boundary C2S efetiva — auditoria SHA-exata 2.1.13

**Novas evidências:** [manifesto nativo do JAR exato](../EXACT-TRANSMUTATION-C2S-2.1.13.json) · [relatório de recepção/menu e limites](../../../../../docs/qa/alexsmobs-213-transmutation-c2s-handoff.md) · [auditor reproduzível](../../../../../docs/qa/alexsmobs_213_transmutation_c2s_probe.py). O publisher permanece `alexsmobs-2.1.13-neoforge+1.21.1.jar`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`.

A mensagem `MessageTransmuteFromMenu` é portadora de dois inteiros: **`playerId`** e **`choice`**. Seus métodos `read(FriendlyByteBuf)` e `write(Message,FriendlyByteBuf)` usam duas operações `readInt` / `writeInt`; os quatro métodos declarados da classe não contêm `handle`. O processamento real pertence à classe aninhada `MessageTransmuteFromMenu$Handler`.

**Registro candidato observado:** `AlexsMobs.setup(FMLCommonSetupEvent) @375` referencia a classe da mensagem, próxima a `registerMessage(Class,BiConsumer,Function,BiConsumer) @393`. A associação dos callbacks de registro ao tipo de payload e à direção de transporte não foi inteiramente provada via bootstrap.

**Handler:** `handle(Message,AMNetContext)` utiliza `setPacketHandled` e `enqueueWork`; o `lambda$handle$0` tem guardas compilados precisos:

- `AMNetContext.getSender @1` consulta o `ServerPlayer` disponibilizado pelo contexto; existe ramo `isClientSide @8` e, no caminho cliente, `CommonProxy.getClientSidePlayer @19`;
- `Player.getId @24`, `Message.playerId @28`, `if_icmpne @31 →61`: o ID informado **precisa coincidir com o jogador resolvido** para o caminho prosseguir;
- `Player.containerMenu @35`, `instanceof MenuTransmutationTable @38`, `ifeq @41 →61`: o menu ativo precisa ser do tipo correto;
- `Message.choice @55` é passado para `MenuTransmutationTable.transmute(Player,int) @58` apenas depois desses guardas.

**Alcance dessas checagens:** comparação de ID e verificação do tipo do menu são fatos do bytecode, não prova de autenticação final do bridge de rede, da posição da tabela, da identidade da sessão, de permissão ou da ausência de replay. A implementação concreta de `AMNetContext` ainda não foi reconstruída.

**Transmutação efetiva solicitada:** `MenuTransmutationTable.transmute` verifica lado servidor, tabela, input, possibilidades, razão de tamanho e XP suficiente ou `Abilities.instabuild`; quando os guards são satisfeitos, solicita `ItemStack.setCount @122`, `Slot.set @131`, `Player.giveExperienceLevels @138` e `postTransmute @149`. `TileEntityTransmutationTable.getPossibility @3` aplica `Mth.clamp(choice,0,2)`; a escolha fora de `0..2` pode ser **normalizada**, não necessariamente rejeitada. Nenhum resultado físico ou duplo settlement sob replay foi provado.

**Perks possíveis (conceituais somente):** custo de XP, alternativas, quantidades e reroll exigem hook real antes da transação server-owned; sem esse hook não modificar nem repetir consumo, `postTransmute`, output, XP ou Mastery. **`static_perk_contract=CERTIFIED_2.1.13`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `NO_MUTATION`.** A ficha passou a ter contrato estático certificado em 2026-11-29; Alex's Mobs alcança **3/3 contratos estáticos certificados** no recorte observado, sem fechar o universo do provider.

## Investigação complementar do contexto de rede (sem certificação)

A partir da PR #1109, a prova do handler e dos guardas `playerId`/tipo de menu é preservada. A [nova investigação read-only](../../../../../docs/qa/alexsmobs-213-context-bridge-handoff.md) rastreia **candidatos** a implementadores concretos de `AMNetContext` e entradas de `BootstrapMethods` próximas ao registro nativo de mensagens no mesmo JAR publisher SHA-exato. Um nome de interface no constant pool, uma implementação direta encontrada ou um handle de lambda isolado não demonstram autenticação de conexão nem direção do pacote.

**Ainda não confirmado:** vínculo forte entre `AMNetContext.getSender` e a conexão de origem, bootstrap exato dos callbacks, identidade da sessão/tabela, rejeição de escolhas inválidas, replay/concorrência e segurança de settlement. A conclusão requer relatório real do JAR, revisão do CFG e QA negativa dirigida. Portanto **sem alteração de contagem, índice, hooks, custos, XP, reroll ou Mastery**: `static_perk_contract=CERTIFIED_2.1.13`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `NO_MUTATION`.

### Evidência de implementação concreta do contexto — CI #44167951912

No JAR publisher 2.1.13 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`, `AMNeoNetwork$1` implementa diretamente `AMNetContext`; `getSender` consulta `IPayloadContext.player()` e só retorna `ServerPlayer` (caso contrário, `null`). `isClientSide` consulta `IPayloadContext.flow().isClientbound()`, e `enqueueWork` delega ao contexto NeoForge. `AMNeoNetwork.handle` adapta o contexto e despacha por `AMNeoNetwork$Registration.handle`; os bootstrap handles #62/#63/#64 de `AlexsMobs.setup` identificam respectivamente `write/read/Handler.handle` da mensagem de transmutação.

**Importante:** `AMNeoSend.registerPlay` utiliza `PayloadRegistrar.playBidirectional`; a registration do envelope é bidirecional, não C2S-only. `AMNeoNetwork.decodePayload` valida o índice do **tipo de mensagem** (faixa `0 <= index < REGISTRATIONS.size()`), enquanto `choice` é outro inteiro, usado na seleção de saída e submetido a clamp pelo menu/tile. A [auditoria e seus limites](../../../../../docs/qa/alexsmobs-213-context-bridge-handoff.md) contêm offsets JVM, hashes de classfiles e caminho de reprodução.

Essa evidência não demonstra vínculo de mesa/sessão, impossibilidade de replay, idempotência do settlement, proteção contra concorrência ou QA física em modpack. Permanece `static_perk_contract=CERTIFIED_2.1.13`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `NO_MUTATION`; nenhuma promoção de índice ou perk.

## Settlement e ciclo de vida — auditoria do JAR 2.1.13 (PR #1111)

**Manifesto reexecutável:** [EXACT-TRANSMUTATION-SETTLEMENT-2.1.13.json](../EXACT-TRANSMUTATION-SETTLEMENT-2.1.13.json) · [handoff com offsets e limitações](../../../../../docs/qa/alexsmobs-213-transmutation-settlement-handoff.md) · [auditor read-only](../../../../../docs/qa/alexsmobs_213_transmutation_settlement_probe.py). Escopo: **3 classes e 21 métodos**, SHA do publisher e fingerprints de métodos comparados ao manifesto anteriormente selado. O novo relatório tem SHA-256 `ce2690b5568168b7d446e2dd9184ab8f17dbafa4784cd43bba353070f6975a62`; CI exige reexecução idêntica antes de aceitar o lock.

**Ordem de efeitos no método `MenuTransmutationTable.transmute`:** `ItemStack.setCount @122` → `Slot.set @131` → `Player.giveExperienceLevels @138` → `TileEntityTransmutationTable.postTransmute @149`. São calls nativos após os guards documentados; **não há prova de transação atômica, rollback ou proteção contra pacote repetido**. O override de `stillValid` existe, mas não é invocado diretamente por `transmute`; investigar a invalidação de menus provida pelo Minecraft/NeoForge antes de afirmar proteção ou bypass.

**A atualização de reroll é diferida:** `postTransmute @50` chama `TransmutationData.onTransmuteItem`, atualiza `totalTransmuteCount @79`, verifica advancement de 1.000 itens e apenas agenda `setRerollPlayerUUID @114`. No tick, `getPlayerByUUID @25` procura o jogador; se o retorno for `null`, `ifnull @30 → @82` salta `randomizeResults @79`, mas o UUID pendente é limpo em `@84` mesmo assim. Com jogador encontrado, a geração solicita `rollPossiblity` para índices 0, 1, 2. A **perda da solicitação de reroll por jogador ausente** é um resultado do CFG estático; comportamento em logout/unload/restart permanece não testado.

**NBT/persistência:** `loadAdditional`/`saveAdditional` movimentam `totalTransmuteCount`, `PlayerTransmutationData`, `TransmutationData` e arrays de alternativas; não referenciam diretamente `rerollPlayerUUID`. Os dados registrados por jogador e as alternativas persistidas não constituem prova de restauração do **agendamento transitório**. Necessário executar AMC-T01..T03, replay, concorrência, sessão inválida, saída fora de 0..2 e save/restart no modpack instalado.

**Integração:** impedir perks que alterem quantidade, custo de XP, choice, pools ou reroll até comprovar seam segura e idempotência, sem repetir efeitos ou alterar runtime alheio. `static_perk_contract=CERTIFIED_2.1.13`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `NO_MUTATION`. Índices permanecem 3/3 contratos integrais no recorte de Alex's Mobs; universo integral do mod não foi homologado.

## Dados por jogador, pesos, NBT e display — auditoria SHA-exata 2.1.13

**Evidência reproduzível:** [manifesto SHA-exato](../EXACT-TRANSMUTATION-DATA-2.1.13.json) · [relatório técnico de estado e sincronização](../../../../../docs/qa/alexsmobs-213-transmutation-data-handoff.md) · [auditor read-only](../../../../../docs/qa/alexsmobs_213_transmutation_data_probe.py) · [CI do publisher](https://github.com/Gustavaopere/Black-Arcana/actions/runs/44182648998).

O escopo examinado inclui **8 classfiles** e **6 candidatos binários** (referências de constant pool, não grafo completo). O owner `com.github.alexthe666.alexsmobs.misc.TransmutationData` possui **10 métodos** e um mapa `Object2DoubleMap<ItemStack>` inicializado por `Object2DoubleOpenHashMap`. `getWeight` e `putWeight` comparam chaves por `ItemStack.isSameItemSameComponents`; `putWeight` aplica `Math.max(0,peso)`.

### Fórmulas de pesos — bytecode físico 2.1.13

Se `n` representa `ItemStack.getCount()`, `a = AMConfig.transmutingWeightAddStep` e `r = AMConfig.transmutingWeightRemoveStep`, com valores efetivos da config **não capturados**:

- Atualização de entrada: `w_entrada' = max(0, w_entrada + ln(pow(n,a)))` — `calculateAddWeight @5/@8`, `dadd @23`, `putWeight @24`.
- Atualização de saída: `w_saida' = max(0, w_saida - ln(pow(n,r)))` — `calculateRemoveWeight @5/@8`, `dneg @11`, `dadd @38`, `putWeight @39`.
- `getTotalWeight()`: soma `DoubleStream.sum` dos pesos armazenados.
- `getRandomItem(Random)`: avalia pesos positivos com escore `-ln(U)/peso`, `U = Random.nextDouble()`; a comparação `dcmpg @80` mantém o menor escore observado e o item selecionado é copiado. Essa é a amostragem interna do objeto; **a distribuição efetiva das três opções também depende dos gates de loot, RNG e configuração**.

`TileEntityTransmutationTable.randomizeResults` gera as três possibilidades com `rollPossiblity(player,0/1/2) @3/@9/@15`. O caminho alternativo de `TransmutationData.getRandomItem @94` envolve `limitTransmutingToLootTables` e comparação de `Random.nextFloat` com limiar `min(0.01875000074505806 × getTotalWeight(), 0.20000000298023224)`; **esse limiar isolado não é uma taxa efetiva comprovada de resultados**. Os valores numéricos são os literais double do bytecode, não valores reconfigurados pelo Black Arcana.

### Persistência e sincronização

`TransmutationData.saveAsNBT/fromNBT` usa lista `TransmutationData` cujas entradas têm chaves `Item` e `Weight`. `TileEntityTransmutationTable.saveAdditional/loadAdditional` conserva `TotalCount`, `PlayerTransmutationData` por `UUID`, `TransmutationData` e opções de output, mas não referencia diretamente o UUID transitório que agenda reroll. Não há teste físico de descarregamento/recarregamento do chunk.

`MessageUpdateTransmutablesToDisplay` serializa `playerId` e três `ItemStack`; o `$Handler` verifica o ID do jogador e chama `CommonProxy.setDisplayTransmuteResult` para índices 0, 1 e 2. **Não presumir direção S2C exclusiva**, pois o envelope NeoForge auditado na PR #1110 é bidirecional.

`MenuTransmutationTable$1.setChanged` chama `MenuTransmutationTable.slotsChanged` e `SimpleContainer.setChanged`. Não apareceu `BlockEntity.setChanged` diretamente nos métodos selecionados do tile; isso **não é prova de perda de persistência**, porque consumidores indiretos não foram exauridos.

**Boundary para perks:** peso, seleção, custo de XP, reroll e opções continuam sob autoridade do provider, sem hook mutador validado. A modlist atual do sibling registra JAR 2.1.13, mas sua configuração e execução física não foram testadas. `static_perk_contract=CERTIFIED_2.1.13`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `NO_MUTATION`; 3/3 contratos estáticos certificados no recorte observado.

## Bloco proprietário, abertura de menu e efeito de explosão (JAR SHA-exato 2.1.13)

[Manifesto de block/menu/slots/dirty](../EXACT-TABLE-BLOCK-LIFECYCLE-2.1.13.json) · [relatório com offsets, guards e limites](../../../../../docs/qa/alexsmobs-213-table-block-lifecycle-handoff.md) · [auditor read-only](../../../../../docs/qa/alexsmobs_213_table_block_lifecycle_probe.py). Esta etapa examinou **5 classfiles** e **13 classes candidatas a consumidores** (nomes binários; não é call graph fechado). `BlockTransmutationTable.class` SHA-256 `36a9a206a89bdeb43848aaa37719e9e3dc9d00d29330b1eac760b1242e0a02c1`; **18 métodos** no publisher.

**Entrada do jogador e menu:** `BlockTransmutationTable.useItemOn` encaminha a `amUse @11`. `amUse` retorna `InteractionResult.SUCCESS` no lado cliente (`Level.isClientSide @1` / `ifeq @4→11`); no servidor consulta `BlockState.getMenuProvider @16`, chama `Player.openMenu @19` e descarta seu `OptionalInt` (`pop @22`), resolve `Level.getBlockEntity @33`, exige `instanceof TileEntityTransmutationTable @40` para o envio e constrói `MessageUpdateTransmutablesToDisplay` com `playerId` e alternativas de índices 0, 1, 2 em `@53–80`. A mensagem é enviada via **`AlexsMobs.sendMSGToAll @83`**; essa chamada é broadcast no provider, e não autorização server-owned de transmutação. A classe `MessageUpdateTransmutablesToDisplay$Handler` já foi auditada quanto ao teste de `playerId`, mas não há certificação de sessão.

**Vínculo de bloco, posição e tick:** `newBlockEntity` instancia `TileEntityTransmutationTable`; `lambda$getMenuProvider$2` usa `ContainerLevelAccess.create(level,pos) @9`, testa a entidade com `instanceof @15` e passa o tile (ou `null`) a `MenuTransmutationTable.<init> @29`. `stillValid` consulta o bloco registrado `AMBlockRegistry.TRANSMUTATION_TABLE` e `ContainerLevelAccess`, mas não foi provado que um pacote repetido seja recusado após mudança de mesa/menu. `getTicker` usa `AMTileEntityRegistry.TRANSMUTATION_TABLE` e `createTickerHelper @17`.

**Entrada de itens:** `MenuTransmutationTable$2.mayPlace` verifica `ItemStack.getMaxStackSize @14` com branch `if_icmple @18→44` contra 1 e depois o identificador de registry contra `AMConfig.transmutationBlacklist @25`, `List.contains @32`, `ifne @37→44`. A configuração de blacklist carregada no pack continua desconhecida. Isso é uma restrição do slot, não nova magia.

**Efeito secundário de destruição de mundo — pertencente ao provider:** ao destruir a mesa por jogador, `BlockTransmutationTable.onDestroyedByPlayer` invoca `explodeOnDestroy @2`. Se `AMConfig.transmutingTableExplodes` estiver habilitada (`getstatic @0`, `ifeq @3→46`), a implementação chama `Level.explode @42` com potência **3,0f**, centro `(x+0,5; y+0,5; z+0,5)`, fogo `false` e `Level.ExplosionInteraction.BLOCK @39`. Dano efetivo, área, blocos destruídos, interação com proteções e config do pack são **NÃO VERIFICADOS**. Não confundir a solicitação de explosão pelo provider com efeito autorizado pelo `WorldEffectPolicy` do Black Arcana: não há interceptação comprovada.

**Mudança de estado/persistência:** `MenuTransmutationTable$1.setChanged` chama `slotsChanged @5` e `SimpleContainer.setChanged @9`. Os métodos inspecionados de bloco/tile não apresentaram `BlockEntity.setChanged` nem `Level.sendBlockUpdated` **diretamente**; isso não exclui dirty mark indireta do runtime. Manter testes de reload, chunk unload, slots, sessão, multiplayer, explode-on-destroy, claims e config pendentes.

A ficha possui **✅ contrato técnico estático certificado** no artefato 2.1.13, com `static_perk_contract=CERTIFIED_2.1.13`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `NO_MUTATION`. **3/3** contratos estáticos certificados no recorte observado de Alex's Mobs. A [modlist do sibling @55d8baa](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/55d8baa166cc3660f529f912d7a735623ab40a32/PROJECT-INSTRUCTIONS/modlist/Mobs/%E2%9C%85-alexs-mobs-continued%20v2.1.13.md) registra JAR 2.1.13 e SHA-1 coincidentes; testes físicos e captura da config vigente continuam pendentes.

## Certificação consolidada (2026-11-29)

O contrato técnico estático da raiz está certificado no artefato publisher 2.1.13 registrado na modlist (`SHA_EXACT_BINARY_BEHAVIOR`): identidade da mesa e do menu, intenção C2S, guards de jogador/menu, cálculo de `ratio`, quantidade e débito de XP, ordem de efeitos e reroll diferido. As incógnitas restantes — replay, atomicidade, sessão/mesa, config efetiva e execução física — são pendências de nível 3 e não integram o contrato estático. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `NO_MUTATION`; a instalação física 2.3.0 está registrada em [ARTIFACT-VERSION-DIVERGENCE-2.3.0.md](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md), sem transporte de valores. Ver também o certificado no [ledger canônico](../../../meta/PERK-READY-CERTIFICATIONS.json).

## Evidência causal complementar — publisher 2.3.0, 02/12/2026

Revalidação diferencial 2.3.0: Menu, Tile, Block, TransmutationData, mensagem/handler byte-idênticos. CommonConfig.<init>(CodxSettings$Builder)V @1081–1105 blacklist default ["minecraft:beacon"]; @1110–1122 limitTransmutingToLootTables=false; @1127–1139 transmutingTableExplodes=true (AMConfig.<clinit> @1265–1266 inicializa false antes de bake); @1144–1162 transmutingExperienceCost usa AMConfig.transmutingExperienceCost inicializado @1269–1270=3 níveis, limites passados 0..100000. AMConfig.bake @4647–4662 lê configurado e escreve runtime. Receita/pools common/uncommon/rare inalterados. Defaults não são config implantada. Pendência: slots e registro de menu/bloco/rede não incluídos na comparação; certificado histórico preservado.

Esta seção complementa as lacunas anteriores; preserva o estado parcial da 2.3.0. [Proveniência e reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md). NO_MUTATION; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED.

### Registro e consumidores — evidência complementar 02/12/2026

MenuTransmutationTable$1 SHA-256 35b9da506676bc1281c5f59e6d5607b7d958ac1ce61638fe1de59a4409f232bb: setChanged chama slotsChanged antes de super.setChanged. MenuTransmutationTable$2 SHA-256 3676627e617f0cb61a551f7064c7c127a86f254fe35a0acdb5aced7bc7315af7: mayPlace @0–45 exige maxStackSize>1 e ID ausente da blacklist ou ID null. AMMenuRegistry.<clinit> @0–24 registra menu alexsmobs:transmutation_table; AMBlockRegistry.<clinit> @321–349 bloco/item EPIC e fireResistant; AlexsMobs.setup @354–393 registra MessageUpdateTransmutablesToDisplay e MessageTransmuteFromMenu. Pendência: handles dos callbacks de menu/bloco/mensagens; não exigir QA de replay.

[Proveniência e reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md).

### Callbacks de mensagem vinculados

AlexsMobs.setup(FMLCommonSetupEvent)V @354–393, bootstraps #59/#60/#61 ligam write/read/Handler.handle de MessageUpdateTransmutablesToDisplay, e #62/#63/#64 ligam write/read/MessageTransmuteFromMenu$Handler.handle, respectivamente. Assim o handler C2S já comparado byte a byte tem ligação de registro confirmada na 2.3.0. AMMenuRegistry.<clinit> bootstrap #1 referencia lambda$static$0()MenuType, mas seu corpo e o factory do bloco ainda não foram incluídos; não reancorar certificado histórico automaticamente. Sem auditoria física de replay exigida para contrato estático.

[Proveniência e reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md).

## ✅ Revalidação estática 2.3.0 — fechamento diferencial

Publisher 2.3.0 SHA-1 334e83466ebbe1f9261cbe0a313066142c283472, SHA-256 6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898, 27476475 bytes, coincide com fingerprint físico anterior; modlist publicada 2.1.13. Ficha/selos históricos preservados.

AMMenuRegistry SHA-256 2823b91a42fb2134f4dcb3fdb144f37c93667c192d729ea14828d9a6131e1a3b e MenuTransmutationTable$1/$2 são byte-idênticos. <clinit> @14–24 registra transmutation_table, bootstrap #1 → lambda$static$0()MenuType (Code SHA-256 307c39f0fb2942c683c82b101e4d781fed22f0bde734b72f6114ffa9bb0d4f67); factory @4 usa bootstrap #0 REF_newInvokeSpecial MenuTransmutationTable.<init>(I,Inventory)V, @9 DEFAULT_FLAGS. AMBlockRegistry 2.3.0 SHA-256 288cb05f1551f65be1c4e15af4c7d0bcd4473c89d36ec21efbee07065e5a0629: sequência @321–349 equivalente à antiga @308–336 (+13 offsets; mesmos símbolos/operandos), bootstrap #19 liga lambda$static$18()Block, Code SHA-256 d0630d9edc0a2d05b2b1a1bba4a683f31c479fdfc5598b9a734b763e298a0891, cria BlockTransmutationTable @0–4. registerBlockAndItem(String,Supplier,Item.Properties,Z)Supplier Code SHA-256 0c458c7e6c690744d239bc0dac45367b928daf488ed0393c0f71ff4e0a1f2806 igual nas versões; bootstrap #0 cria factory lambda$registerBlockAndItem$25, ramo true usa BlockItemAMRender, sem alterar a raiz. AMNeoNetwork classe byte-idêntica f57c8ca31569238bb73574c8c4493a884cfce33c895198c4d80d1f431d6c31b8; register @0–40 associa classe ao índice da lista e guarda write/read/handler, Code SHA-256 9729482d73464855a64bbb0d76a5b834648fdb695d4aed83ce63f35ca421ec33. AlexsMobs.registerMessage delega @4, código igual; setup @354–393 e handles #59–64 da transmutação confirmados. Core menu, tile, bloco, dados e mensagem C2S byte-idênticos, defaults/bake, slots, receita e loot tables já comprovados. A identidade do menu/ação, condições, cálculo de ratio/quantidade, XP, ordem de settlement e reroll do contrato histórico estão revalidados na fronteira estática.

COUNTED_EXACT, sem duplicar ações para menu/mensagem/slots. Config efetiva, aceitação física, replay/atomicidade de integração e mutadores permanecem separados. NO_MUTATION / NOT_VERIFIED / NOT_TESTED. [Proveniência](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md).

## Autoridade vigente — seleção da modlist (05/12/2026)

O certificado N2 original do publisher 2.1.13 registrado na main `22ad1820a85924e2f662bc6a9795dbd7ca7d4f67` é a autoridade primária do ledger. A revalidação 2.3.0 acima permanece prova separada, válida para seu artefato; não é substituição automática da versão documentada. Preservam-se os dois conjuntos de evidências. NO_MUTATION; sem reabertura da cadeia previamente certificada.
