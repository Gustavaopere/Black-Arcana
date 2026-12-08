# Ghostly Pickaxe

**Estado:** ⚠️ PARTIAL — identidade observada; N2 não certificado.

## Identidade e versão

- Provider: Alex's Mobs Continued 2.1.13, NeoForge 1.21.1.
- Registro item: `alexsmobs:ghostly_pickaxe`.
- Registro binário: AMItemRegistry.<clinit> @2542–2553; factory $136.
- Classes/declaracões relevantes: ItemGhostlyPickaxe 1733e94f0987f7b0d911c5489be54d5abb9bd9baac550db199797d8f520f77bf; shouldStoreInGhost, mineBlock, putItemInGhostInventoryOrDrop, inventoryTick, dropAllContents, onDestroyed, damageItem.

## Comportamento e escopo

Superfície própria de mineração e armazenamento, confirmada por declarações; efeito preciso ainda não demonstrado. A descrição do dossiê não substitui o corpo dos métodos do artefato. Objeto relevante à interoperabilidade ampla; não acrescenta uma raiz de magia estrita nem certifica componentes auxiliares.

## Parâmetros, targeting, custos e integração

Resolver gates, capacidade, persistência, drop, dano de item e interação com loot vanilla. Nenhum valor ausente foi presumido. Provider mantém autoridade da mecânica; `NO_MUTATION`, hook `NOT_VERIFIED`, QA físico `NOT_TESTED`. Pontos de integração são candidatos observáveis, não hooks homologados.

## Evidência e próxima validação

CI 47713944491, job 146285763329, artifact 16015359633; residual.json SHA-256 d1f6f06918fcf5a62c5a347d3a286ffcf82d40a339d63d827a7938eacc61f2cd; ZIP SHA-256 d3b6ba427c2f02ad9ad917ff24a2bc372b2faa88847212f69ca550761747df61. Hashes conferidos. Publisher 2.1.13 SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Modlist documentada; instalação atual não revalidada.

[Dossiê de modlist 2.1.13](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/55d8baa166cc3660f529f912d7a735623ab40a32/PROJECT-INSTRUCTIONS/modlist/Mobs/%E2%9C%85-alexs-mobs-continued%20v2.1.13.md). [Proveniência e checkpoints](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md). A prova de registro e declarações não demonstra integralmente comportamento. Não inserir no ledger de certificados antes do fechamento causal.

### Contrato observado no binário — armazenamento de mineração

`shouldStoreInGhost` Code `6f6c010611ec2829659721dda5eb90fb253b07f09752d1d75fcb02e620c7e20d`: Player com `Inventory.getFreeSlot()==-1`; não testa espaço agregável. `mineBlock` Code `1e3cd226b6c2cbad1d2207224db762a1c8dbffefe57aa834194483d617c63cf7`: ramo de armazenamento atribui BLOCK_MINED e exaustão 0.005; servidor obtém drops de bloco com estado/BE/ator/ferramenta, encaminha stacks e chama spawnAfterBreak e popExperience quando getExpDrop >0; delega também a super.mineBlock. `putItemInGhostInventoryOrDrop` Code `65872ce12fff75b98ff9250851d70e6f2697f5faa07813cbf1ac7197b5ccf0c1`: lê tag `Items` em SimpleContainer(9), tenta inventário do jogador primeiro, depois container interno e drop de sobra; persiste `Items`. `inventoryTick` Code `a1370bc943687656744d99944ff3133c57164d9fd711b519c350a9efa9e9deb9`: a cada 3 ticks do Player, percorre os 9 slots, tenta `Player.addItem`, após sucesso solicita `removeItem(slot, countDaPicareta)` @122–133 e encerra a varredura; não interpretar esse operando como quantidade original armazenada, nem presumir ausência de efeitos de mutação de stack pelo host. `getDestroySpeed` Code `254db2adb446b8a158f2652fcc5a90cc69a7934c3a57720738d0d6fb10fd4777`: 20 se tag MINEABLE_WITH_PICKAXE, senão 1; `getMaxDamage` Code `65d245410095279f47bfc51a03d1df5f18fef542dcc4e0dc03039090dd803489`: 700. `damageItem` Code `312805c22fb2c8c538f018c17133da51722a3a683ffeec5b97bfee7bdc32bb07`: usa resultado do super, se dano acumulado >= max e ator != null, chama dropAllContents; `onDestroyed` também chama esse método. Restam supressão de drops do host, semântica de inserção/remoção e fluxo completo de descarte. Não inferir duplicação nem perda de loot.

**Reprodução:** CI 47728885449, job 146333409508 SUCCESS, artifact 16021416851, `interoperability.json` SHA-256 `8c4eeee1d60314aed97ac3f0ac859f01198d2d05a0931281be78b41aeb58f06b`, ZIP SHA-256 `c11aa32bca5f0add3086bd5af458f69310eb27b445bb22955ad4d23e42ebb9c0`, conferidos; publisher 2.1.13 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. Projeções binárias, sem executar jogo. Estado permanece PARTIAL; `NO_MUTATION`.

## Complemento do consumidor de colheita e descarte (07/12/2026)

`ServerEvents.onHarvestCheck(PlayerEvent$HarvestCheck)V`, Code `a7a9becdc3e307c19db8c005582f213e4ed95c20dac3cba2f3e863cb814d4a12`: @0–25 exige Player não nulo e `Player.isHolding(GHOSTLY_PICKAXE)`; @28–47 chama `shouldStoreInGhost(player, player.getMainHandItem())` e, se true, `event.setCanHarvest(false)`. A checagem de segurar e o stack fornecido ao helper não são necessariamente a mesma mão. Essa é a fronteira explícita de supressão solicitada da colheita comum; ainda não prova a ordem/efeito final do hook do host. Não declarar duplicação ou exclusão garantida de loot. `dropAllContents(Level,Vec3,ItemStack)V` Code `4363fd153c4a8435fb4921c1376b4f22ccc8f8f547182e16507e34742866c4ce`: exige tag não nula e `Items` tipo 9; reidrata SimpleContainer(9) de ListTag tipo 10; para cada slot não vazio cria ItemEntity com cópia no ponto informado. Remove count do stack armazenado somente se `Level.addFreshEntity` retornar true (@113–134), e reserializa lista ao final. Não tem guarda de lado explícita no próprio método; seus produtores são quebra/destruição documentados. Construtor Code `c24e08cd396146e019405c7c605145a712dec1de718f1e3d7a43635039fa9bcf` usa Tiers.IRON e createAttributes(IRON,1.0,-2.8), não dano final; `isValidRepairItem` Code `9c330161c062b503fbbaa4dbacb60549319c38c75e6c895cd5d18f9768b42d13` testa PHANTOM_MEMBRANE. Restante: contrato host de HarvestCheck e consumo de loot, AMCompat de tag/container, aceitação de inserção/remoção. Não recontar loot como novo efeito.

Evidência exata reutilizada: CI [47728885449](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47728885449), job 146333409508 SUCCESS, artifact 16021416851, ZIP SHA-256 c11aa32bca5f0add3086bd5af458f69310eb27b445bb22955ad4d23e42ebb9c0, interoperability.json SHA-256 8c4eeee1d60314aed97ac3f0ac859f01198d2d05a0931281be78b41aeb58f06b. Ambos recalculados nesta sessão. Publisher 2.1.13 SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Contrato parcial; NO_MUTATION.

## Complemento da fronteira de inventário host

Inventory.getFreeSlot()I Code `3682806321018388ebca64c182f60ee497c55926852b06a81fa2e29dd8cb814e` percorre apenas items e retorna índice de primeiro ItemStack.isEmpty(), -1 se não achar; não mede capacidade agregável. Inventory.add(ItemStack)Z Code `88a803df4e6bc05899284392dd06a9ba323e27736f2c9c0b8b01bc762b9caf54` delega add(-1,stack); overload Code `537ef561768bbce8d07322489e48bb88172711595ab50e6f3c0ed377c0c4c0c1` @9–78: stack danificado, slot -1 busca livre; slot válido armazena copyAndClear, define popTime=5 e retorna true; sem slot, infiniteMaterials zera count e retorna true, senão false. @79–95 ramo não danificado usa addResource e o count residual. A chamada pode modificar o stack recebido; não presumir que retorno true seja inserção integral. Restam ligação Player.addItem, SimpleContainer e HarvestCheck; não declarar supressão/duplicação garantida.


**Evidência complementar:** [CI 47890804971](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47890804971), jobs 146880210628/146880211227, artifacts 16091644451 e 16090294334. SHA-256 JSON do provider `dec63a77e3488cca41279513b4635f1dfcfb4043230438a13fe08e578bd6aab7`; JSON host `5acbedddb529a15a5edee21330509b1db1baa7f9817bba4e5c9966437ecc06b0`. Publisher e NeoForge fixados na coleta; hashes recalculados. PARTIAL / NO_MUTATION.

### Fronteira de inventário host

Player.addItem(ItemStack)Z Code `18211861ab66f18ff7f87baa0d49679e0011b1a2287aab21602b5034c86e284f` delega Inventory.add. SimpleContainer.addItem Code `150f34c19d483ec7332b71b86752236ed0ea2cf8cf1ab2a46ba915dabc26d590`: stack vazio retorna EMPTY; copia entrada, tenta slots ocupados compatíveis, depois slots vazios, retorna EMPTY ou sobra da cópia. Não presumir mutação do argumento original nessa API. SimpleContainer.removeItem Code `87a03351f5de9be0b0fd14e9173da86bfb5e9e655e4694e2c8a39b86eb4063fa` delega ContainerHelper.removeItem e setChanged se retorno não vazio. createTag Code `eeef00bbf758c09348de5fd2bae49f7b4811b414853b320896d166e1356b6e07` salva stacks não vazios sequencialmente em ListTag, sem índice explícito; fromTag Code `fda325fad0471b983c9c8bacf994d8095984af70c1c6ebe6c7ab35a3ac8de561` limpa conteúdo e usa ItemStack.parse + Optional.ifPresent. Persistência de posições originais não demonstrada. Falta fechar callback da desserialização, merge de slots e evento de colheita efetivo; não prometer ausência de duplicação/perda.

**Proveniência complementar SHA-exata:** CI 47918608043, jobs 146975207595 e 146975206938 SUCCESS em 9983081318997e2204aa4949ca704208eb137bb5; artifact 16103377590, interoperability-followup.json SHA-256 `89a86501f1e246c94eb11ca1bbfeae2f80e71aa09a1b52898d7e60890020f52b`, ZIP `bad9c659ac0093dc8bf0ca85b47e70400bb2af7f554fb30e5e444c9a06e44418`; artifact host 16104243280, host-followup.json SHA-256 `85379e98f3231c94b4e4fe21c4202e2c00b553cce2c694f1197880f655851394`, ZIP `0c2ac50ccb03d7af4e7df628613c5b7b0c290ccf687284f3bd90451adf7c17ce`. Hashes conferidos. Publisher 2.1.13 e host NeoForge 21.1.250; reproduzir --interoperability-followup-output / --host-followup-output no HEAD citado. PARTIAL, NO_MUTATION, QA NOT_TESTED.


### Fronteira do container host

SimpleContainer.moveItemToOccupiedSlotsWithSameType Code `ae14b785654a761d038974a41a6085a8bf507570096a0ab8f46103034184baba`: varre slots, usa isSameItemSameComponents, moveItemsBetweenStacks, encerra se stack de entrada vazio. moveItemToEmptySlots Code `f8ee4b79c42efe871e3062bac1bab220440a31a4b35f7f35726a29fc53c665bd`: primeiro slot vazio recebe copyAndClear. fromTag Code `fda325fad0471b983c9c8bacf994d8095984af70c1c6ebe6c7ab35a3ac8de561`: limpa conteúdo, percorre compounds, ItemStack.parse e Optional.ifPresent. ContainerHelper.removeItem Code `39efefb9c4c8545ae16bc3ed785934ddaeea9c7ace35c8872c0cc45bfef46818`: índices inválidos, stack vazio ou quantidade não positiva retornam EMPTY; senão split(quantidade). Não extrapolar limites exatos de merge nem segurança de duplicação sem corpo moveItemsBetweenStacks e despacho host HarvestCheck. PARTIAL.

**Reprodução SHA-exata:** CI 47954261456, jobs 147100069365 e 147100069925 SUCCESS em `480dabbd09aace386169acf0d141bde3c3cad0a1`; artifact 16119989835, interoperability-followup.json SHA-256 `c2ba55a34c271805c3146e9b585a2f2c0894b3cf98093d20151ef1dcd5f32c9f`, ZIP `0a3275c218a63dcb1fb837392f1f20e854bce6c4c2f517e7fb4ead4220437e23`; host artifact 16121505312, host-followup.json SHA-256 `7ae911aee9a75715ac74ff58e01de4510f00905d675de9bacf9dd3a25218a6a0`, ZIP `7bc0325c54f64a885c56b47a29359f96a3bf19c361e3db41d34ba501b31c5ff8`. Hashes ZIP/JSON recalculados; publisher 2.1.13 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`, host NeoForge 21.1.250. Reproduzir --interoperability-followup-output / --host-followup-output. QA NOT_TESTED, hook NOT_VERIFIED, NO_MUTATION.
