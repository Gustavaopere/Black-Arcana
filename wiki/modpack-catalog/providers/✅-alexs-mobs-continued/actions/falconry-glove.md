# Falconry Glove

**Estado:** ⚠️ PARTIAL — identidade observada; N2 não certificado.

## Identidade e versão

- Provider: Alex's Mobs Continued 2.1.13, NeoForge 1.21.1.
- Registro item: `alexsmobs:falconry_glove`.
- Registro binário: AMItemRegistry.<clinit> @1800–1811; factory $83.
- Classes/declaracões relevantes: ItemFalconryGlove 21590c421a58b9e8aa6c93ba56d0d2706a2ffa497005a42d7f1cb3d3dda66300; onLeftClick, initializeClient.

## Comportamento e escopo

Dossiê §6.4: falcoaria envolvendo Bald Eagle/Potoo. A descrição do dossiê não substitui o corpo dos métodos do artefato. Objeto relevante à interoperabilidade ampla; não acrescenta uma raiz de magia estrita nem certifica componentes auxiliares.

## Parâmetros, targeting, custos e integração

Resolver despacho de interação, condição de posse, alvo, mensagens e autoridade do servidor; não contar cada entidade auxiliar como cast. Nenhum valor ausente foi presumido. Provider mantém autoridade da mecânica; `NO_MUTATION`, hook `NOT_VERIFIED`, QA físico `NOT_TESTED`. Pontos de integração são candidatos observáveis, não hooks homologados.

## Evidência e próxima validação

CI 47713944491, job 146285763329, artifact 16015359633; residual.json SHA-256 d1f6f06918fcf5a62c5a347d3a286ffcf82d40a339d63d827a7938eacc61f2cd; ZIP SHA-256 d3b6ba427c2f02ad9ad917ff24a2bc372b2faa88847212f69ca550761747df61. Hashes conferidos. Publisher 2.1.13 SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Modlist documentada; instalação atual não revalidada.

[Dossiê de modlist 2.1.13](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/55d8baa166cc3660f529f912d7a735623ab40a32/PROJECT-INSTRUCTIONS/modlist/Mobs/%E2%9C%85-alexs-mobs-continued%20v2.1.13.md). [Proveniência e checkpoints](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md). A prova de registro e declarações não demonstra integralmente comportamento. Não inserir no ledger de certificados antes do fechamento causal.

### Contrato observado no binário — lançamento

Factory `$83` Code `6dff07e435cc5ddfa4cb66d1c0b4a7bb570f25d60b9987356bb4b304b7a820eb`: stack máximo 1. `onLeftClick(ItemStack,LivingEntity)Z` Code `f2da95172cd19dd0feb17d95d8ef678ff8b8485503a00af9eb44d17c1d094888`: confere item exato; linha de visão de 128 unidades a partir do olho, AABB expandida na direção e inflada em 1, candidatos pela interseção com AABB inflada pelo pick radius, distância e veículo comum. @286–486 procura passageiro que seja IFalconry e Animal, remove vínculo com montaria e reposiciona no X/eyeY/Z do ator; solicita `MessageSyncEntityPos` pelo canal do lado correspondente. Quando ator é Player, `IFalconry.onLaunch(player,selectedEntityOrNull)`; retorna true se lança, false sem passageiro elegível. Não há desgaste ou cooldown direto nesse corpo. Restam predicado ItemFalconryGlove$1, implementação de IFalconry, dispatch/validação de mensagens e efeitos de lançamento. Não certificar alcance de dano nem controle remoto a partir do alcance do raio.

**Reprodução:** CI 47728885449, job 146333409508 SUCCESS, artifact 16021416851, `interoperability.json` SHA-256 `8c4eeee1d60314aed97ac3f0ac859f01198d2d05a0931281be78b41aeb58f06b`, ZIP SHA-256 `c11aa32bca5f0add3086bd5af458f69310eb27b445bb22955ad4d23e42ebb9c0`, conferidos; publisher 2.1.13 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. Projeções binárias, sem executar jogo. Estado permanece PARTIAL; `NO_MUTATION`.

## Despacho de ILeftClick observado (07/12/2026)

`ServerEvents.onPlayerLeftClick(PlayerInteractEvent$LeftClickEmpty)V` Code `b70868ee4933e8f6b7b2aa6e913e2e1906ab1a67d3fc974c68a78b2d55dd72df`: testa primeiro OFF_HAND @2–54, depois MAIN_HAND @55–92; se cada item implementar ILeftClick chama `onLeftClick(stack,player)` e ignora retorno. A presença de um implementador marca flag independentemente do sucesso do lançamento. @93–110, quando flag e level client-side, envia `MessageSwingArm.INSTANCE` ao servidor. Não confundir um callback por mão com dois lançamentos garantidos. O dispatch comum também é documentado na ficha [Tendon Whip](tendon-whip.md); as regras de IFalconry, owner e seleção do alvo continuam específicas deste item. A análise de rede necessária ao N2 limita-se às condições causais de lançamento, não QA de replay ou integração mutadora.

Evidência exata reutilizada: CI [47728885449](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47728885449), job 146333409508 SUCCESS, artifact 16021416851, ZIP SHA-256 c11aa32bca5f0add3086bd5af458f69310eb27b445bb22955ad4d23e42ebb9c0, interoperability.json SHA-256 8c4eeee1d60314aed97ac3f0ac859f01198d2d05a0931281be78b41aeb58f06b. Ambos recalculados nesta sessão. Publisher 2.1.13 SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Contrato parcial; NO_MUTATION.

### Predicado e consumidores IFalconry
ItemFalconryGlove$1.apply(Entity)Z Code `9937242863cada7cb21dd3606debb452890e084cd2a9d0d6d1e545b12e6903d1`: entidade não nula, pickable e Player ou LivingEntity. BaldEagle.onLaunch Code `f5e3c24150d58c36d428d367868dd5e82114120283c9b0e4a3013ea942537ca6` seta launched, retira sitting, command=0. Com cap, setFlying(true), moveControl wanted próprio ponto com speed 0.10000000149, solicita dismount no cliente e mudança de view via proxy. Sem cap, para navegação, pede wanted próprio ponto, e alvo vivo não aliado -> flying, setTarget se LivingEntity; sem alvo válido -> !flying, command2, sitting. Potoo.onLaunch é return imediato Code `149488d869cbef080602a371ab0d39d97af103fb726aaeb02ccd36c06f494e5d`, não transportar comportamento da águia. MessageSyncEntityPos$Handler.lambda Code `ac2f6d81f655a747041b9354b4afb2f24aa51541c37ef0666d34ef05299144c6` resolve sender/player client e entityId no level, aceita IFalconry ou EntityStraddleboard e delega setPos/teleportTo. Não homologar autoridade ou rota de rede; restam dispatch, vínculo owner/passageiro e lifecycle de ataque. PARTIAL.

**Reprodução:** CI 47890804971, jobs 146880210628/146880211227 SUCCESS; artifact 16091644451, interoperability-followup.json SHA-256 `dec63a77e3488cca41279513b4635f1dfcfb4043230438a13fe08e578bd6aab7`, ZIP `3e703a8869c8a81406c9aa807a9afb56322452810ee3339a4a33a77d02df0a26`; host artifact 16090294334, host-followup.json SHA-256 `5acbedddb529a15a5edee21330509b1db1baa7f9817bba4e5c9966437ecc06b0`, ZIP `b5eeda1f8b13fdf595a13743af986b60199a25918e337033a1a08f15f50d5745`. Publisher 2.1.13 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`, host NeoForge 21.1.250; hashes recalculados. Reproduzir --interoperability-followup-output / --host-followup-output. NO_MUTATION; QA físico NOT_TESTED.

### Consumidor IFalconry — lançamento de águia

EntityBaldEagle.onLaunch(Player,Entity)V Code `f5e3c24150d58c36d428d367868dd5e82114120283c9b0e4a3013ea942537ca6`: escreve launched=true, orderedToSit=false, command=0. Com cap: flying=true, MoveControl.setWantedPosition(posição atual,0.10000000149011612); cliente solicita MessageMosquitoDismount(id da águia,id do player); chama proxy.setRenderViewEntity(águia). Sem cap: para navegação e solicita mesma posição/velocidade; target não nulo vivo e não aliado ativa flying, setTarget somente para LivingEntity. Se alvo inválido, flying=false, command=2 e senta. Isso é despacho de estado, não garantia de ataque, voo ou autorização de mensagem. Não confundir a luva com ataque próprio. Ainda verificar produtor/handler de controle e desmount e limite do contrato de posse.

**Proveniência complementar SHA-exata:** CI 47918608043, jobs 146975207595 e 146975206938 SUCCESS em 9983081318997e2204aa4949ca704208eb137bb5; artifact 16103377590, interoperability-followup.json SHA-256 `89a86501f1e246c94eb11ca1bbfeae2f80e71aa09a1b52898d7e60890020f52b`, ZIP `bad9c659ac0093dc8bf0ca85b47e70400bb2af7f554fb30e5e444c9a06e44418`; artifact host 16104243280, host-followup.json SHA-256 `85379e98f3231c94b4e4fe21c4202e2c00b553cce2c694f1197880f655851394`, ZIP `0c2ac50ccb03d7af4e7df628613c5b7b0c290ccf687284f3bd90451adf7c17ce`. Hashes conferidos. Publisher 2.1.13 e host NeoForge 21.1.250; reproduzir --interoperability-followup-output / --host-followup-output no HEAD citado. PARTIAL, NO_MUTATION, QA NOT_TESTED.


### Passageiros e fronteira de mensagem

IFalconry.getRidingFalcons(LivingEntity)I Code `c1435a79c24b4be12baeb419bc62de4aa449dc2776afc04901a1294a63506b1d`: conta passageiros que implementam IFalconry, sem filtro adicional de proprietário. MessageMosquitoDismount$Handler.lambda$handle$0 Code `9a4cf83615c564b41e5166ddb81688de3402302aeb3133d66e7dd4a1e0e4ee4f` resolve sender, ou player cliente conforme lado, e IDs rider/mount no level; rider deve ser CrimsonMosquito, BaldEagle ou Enderiophage e mount não nulo; chama stopRiding sem testar explicitamente identidade do mount atual. Potoo não está nesse whitelist. Não inferir autorização segura do handler. Falta fechar gates de propriedade e lifecycle completo do controle remoto; PARTIAL.

**Reprodução SHA-exata:** CI 47954261456, jobs 147100069365 e 147100069925 SUCCESS em `480dabbd09aace386169acf0d141bde3c3cad0a1`; artifact 16119989835, interoperability-followup.json SHA-256 `c2ba55a34c271805c3146e9b585a2f2c0894b3cf98093d20151ef1dcd5f32c9f`, ZIP `0a3275c218a63dcb1fb837392f1f20e854bce6c4c2f517e7fb4ead4220437e23`; host artifact 16121505312, host-followup.json SHA-256 `7ae911aee9a75715ac74ff58e01de4510f00905d675de9bacf9dd3a25218a6a0`, ZIP `7bc0325c54f64a885c56b47a29359f96a3bf19c361e3db41d34ba501b31c5ff8`. Hashes ZIP/JSON recalculados; publisher 2.1.13 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`, host NeoForge 21.1.250. Reproduzir --interoperability-followup-output / --host-followup-output. QA NOT_TESTED, hook NOT_VERIFIED, NO_MUTATION.
