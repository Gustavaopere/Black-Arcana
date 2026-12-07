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
