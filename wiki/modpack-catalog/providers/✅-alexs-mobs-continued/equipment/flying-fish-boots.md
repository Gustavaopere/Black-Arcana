# Flying Fish Boots

**Estado:** ✅ contrato técnico estático N2 certificado — publisher 2.1.13; NO_MUTATION.

## Identidade e versão

- Provider: Alex's Mobs Continued 2.1.13, NeoForge 1.21.1.
- Registro item: `alexsmobs:flying_fish_boots`.
- Registro binário: AMItemRegistry.<clinit> @2402–2413; factory $126.
- Classes/declaracões relevantes: FlyingFishBootsUtil ba79c05db0de930ea9b9e4a5b277e640f30d162a5ef1306cecceacabb53d6e39; setBoostTicks, getBoostTicks, isWearing, tickFlyingFishBoots.

## Comportamento e escopo

Dossiê §6.4: salto/mobilidade aquática. A descrição do dossiê não substitui o corpo dos métodos do artefato. Objeto relevante à interoperabilidade ampla; não acrescenta uma raiz de magia estrita nem certifica componentes auxiliares.

## Parâmetros, targeting, custos e integração

Resolver tick, gatilho aquático, boost, contador e desgaste. Nenhum valor ausente foi presumido. Provider mantém autoridade da mecânica; `NO_MUTATION`, hook `NOT_VERIFIED`, QA físico `NOT_TESTED`. Pontos de integração são candidatos observáveis, não hooks homologados.

## Evidência e próxima validação

CI 47713944491, job 146285763329, artifact 16015359633; residual.json SHA-256 d1f6f06918fcf5a62c5a347d3a286ffcf82d40a339d63d827a7938eacc61f2cd; ZIP SHA-256 d3b6ba427c2f02ad9ad917ff24a2bc372b2faa88847212f69ca550761747df61. Hashes conferidos. Publisher 2.1.13 SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Modlist documentada; instalação atual não revalidada.

[Dossiê de modlist 2.1.13](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/55d8baa166cc3660f529f912d7a735623ab40a32/PROJECT-INSTRUCTIONS/modlist/Mobs/%E2%9C%85-alexs-mobs-continued%20v2.1.13.md). [Proveniência e checkpoints](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md). A prova de registro e declarações não demonstra integralmente comportamento. Não inserir no ledger de certificados antes do fechamento causal.


## Complemento SHA-exato — consumidor de equipamento

Reutilização de old-consumers.json (artifact 16003330039, CI 47685366215/job 146195559160 SUCCESS, ZIP SHA-256 432055a1c20d8f55283d50faa91d06533abd33703f7b74d911d7c34e902d52aa, JSON SHA-256 6e56efa56259039599dccd392d5619a23cfb0a7f9776c85d4e7fce2f9e3a73c6, recalculados), publisher 2.1.13. ServerEvents class SHA-256 4f13bb5d1a6cadf465a549e674c9899a059986a5bbf5555cef3809eed954e634, onLivingUpdate(Lnet/minecraft/world/entity/LivingEntity;)V, 446/446 instruções retidas, instruction_sha256 5a182fbd1dbc07d760785969e0a7aede7b8777cb475bc62429e8f009c2ab63fd (digest da projeção de instruções, não Code cru). Reproduzir --old-consumer-output.

onLivingUpdate @1013–1024 invoca FlyingFishBootsUtil.isWearing(LivingEntity)Z e somente se true chama tickFlyingFishBoots(LivingEntity)V. Passa o mesmo portador, não um alvo de área; não há guarda de lado nessa janela. Não inferir impulso, limite, gasto ou periodicidade física pela declaração. Falta corpo dos dois métodos e cadeia de boost/duração/dano do item; PARTIAL.

Sem novo certificado neste complemento. NO_MUTATION.

### Consumidor integral de impulso observado

Factory `$126` Code `f3410b31ff2fb43a5b080512f1a58525a310fd3ffbf51cca3878ec68445d70c0`: ItemModArmor FLYING_FISH_MATERIAL, BOOTS. `isWearing` Code `dc0427e7a7a7cc14e8e7ec63d33efcb164b4982fff2abd1ebb39813c5268d5c6` compara item exato no slot FEET. `getBoostTicks` Code `8eec334182ec8ab3a6f2659118e57afe6aaea353ad32c4cede80512700ceb93d` lê tag Citadel FlyingFishBoostAlexsMobs, default 0. `setBoostTicks` Code `1a6d693f94393940f5ba01bfb4ab861dc3b5333401c2586f4561eaac888e2548` escreve inteiro na entidade, publica PropertiesMessage(CitadelPatreonConfig,tag,id) para todos se servidor ou para servidor se cliente.

`tickFlyingFishBoots` Code `0480779321e4fafa57c11e2652cf798213b7be6b40dacb0ae76fae4c59fb9456`: se boost<=15, água/bolha, !onGround, altura do fluido WATER <0.4000000059604645, jumping e não Player em voo de abilities, define contador local 35. Vetor impulso inicial (0,0,0.5+randomFloat*1.2), rotacionado por -pitch e -headYaw em radianos (0.017453292f); soma ao delta atual, mas escreve somente X/Z resultantes e Y novo =0.3+randomFloat*0.3. Alinha yaw do corpo ao headYaw. Se contador>0, fora de água/bolha e fora do solo: se vy<0 multiplica Y por 0.75 e solicita Pose.FALL_FLYING. Em qualquer estado com contador>0 decrementa em 1, inclusive no tick de impulso; não equiparar pose a flag de voo real do host. Não há desgaste, dano ou consumo de item explícito nesse utilitário. Restam material/atributos, dispatch e sincronização/validadores de mensagem e comportamento da pose do host.

**Reprodução:** CI 47728885449, job 146333409508 SUCCESS, artifact 16021416851, `interoperability.json` SHA-256 `8c4eeee1d60314aed97ac3f0ac859f01198d2d05a0931281be78b41aeb58f06b`, ZIP SHA-256 `c11aa32bca5f0add3086bd5af458f69310eb27b445bb22955ad4d23e42ebb9c0`, conferidos; publisher 2.1.13 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. Não executar mutação; PARTIAL / NO_MUTATION.

### Fronteiras de estado, atributos e voo
CitadelEntityData.setCitadelTag Code `8f7d61cc51fded5045ba43811e7cdc34f38e1ecb1eb1c161c91c9176ee10af62` escreve somente em ICitadelDataEntity; getOrCreateCitadelTag Code `5698e0730e28334331565b88659c00bea47c9793ff8ae57802e801f3914653de` cria compound quando nulo. PropertiesMessage$Handler.lambda Code `abfa971943c2825f4b8223d9385dc17c1a47ce27931f1b9a5802789edfa5661b`: no servidor resolve entityId no nível do sender; para LivingEntity e identificador CitadelPatreonConfig ou CitadelTagUpdate escreve compound inteiro, sem teste explícito de identidade sender/target ou calçado. Não afirmar rota C2S efetiva nem autorizar esse boundary. Host LivingEntity.updateFallFlying Code `37b50119e33a1975a83a3afafdd3c77628b9cf9cb36371d61d8ab783eb03f000`: usa shared flag 7, exige fora do solo, não passageiro, sem levitação, item CHEST com canElytraFly e elytraFlightTick; servidor atualiza flag. Portanto solicitação de pose pelo calçado não é prova de voo efetivo. Material FLYING_FISH @504–541 fator 9, defesa [1,1,1,1], encantabilidade 8, toughness/knockback 0. ItemModArmor.buildAMModifiers Code `167209d56e486b9ace389842c884ab64646a49f11d59e7db1046c542e3f83f18` adiciona 0.5 ao holder swimSpeed quando não nulo, ADD_VALUE, grupo do slot; armadura/toughness ADD_VALUE. Receita 2 flying_fish, 2 c:strings, SHA `6ab807acac509fe58abeb3753a4c64f536340242430a48e0249b33a37f25bf74`. Restam binding de AMPlatform, persistência e dispatch de estado. PARTIAL.

**Evidência complementar SHA-exata:** CI 47890804971, jobs 146880210628/146880211227 SUCCESS em a99c547f5705900ff2a629f631192102b716fd6b; artifact 16091644451, interoperability-followup.json SHA-256 `dec63a77e3488cca41279513b4635f1dfcfb4043230438a13fe08e578bd6aab7`; ZIP `3e703a8869c8a81406c9aa807a9afb56322452810ee3339a4a33a77d02df0a26`; host artifact 16090294334, host-followup.json SHA-256 `5acbedddb529a15a5edee21330509b1db1baa7f9817bba4e5c9966437ecc06b0`; ZIP `b5eeda1f8b13fdf595a13743af986b60199a25918e337033a1a08f15f50d5745`. Ambos conferidos novamente. Publisher 2.1.13; host NeoForge 21.1.250; análise estática, NO_MUTATION.

## Fechamento N2 — evidência causal SHA-exata (07/12/2026)

Estados PARTIAL anteriores são históricos no escopo fechado.

- **identity:** alexsmobs:flying_fish_boots, AMItemRegistry.<clinit> @2402–2413 factory $126 f3410b31ff2fb43a5b080512f1a58525a310fd3ffbf51cca3878ec68445d70c0, ItemModArmor FLYING_FISH_MATERIAL BOOTS; slot FEET.
- **behavior:** ServerEvents.onLivingUpdate @1013–1024 chama util se isWearing; tickFlyingFishBoots Code 0480779321e4fafa57c11e2652cf798213b7be6b40dacb0ae76fae4c59fb9456: condição boost<=15, água/bolha, !onGround, fluidHeight(WATER)<0.4000000059604645, jumping, não Player com Abilities.flying. Contador=35, impulso XZ e Y substituído conforme fórmula; desaceleração vertical/pose fora de água/chão; decremento todo callback com contador positivo. Sem guarda de lado explícita no util.
- **parameters:** Impulso (0,0,0.5+randomFloat*1.2) rotacionado por -pitch e -headYaw×0.017453292f, soma XZ ao delta original, Y novo 0.3d+randomFloat*0.3f; se vy<0 no ar multiplica 0.75, setPose FALL_FLYING não equivale a flag host de elytra. AMPlatform.swimSpeed e41eb41a6a81f8cb73298d9f1dbcce415094c16cb3902a91fab16b06aa8f904e retorna NeoForgeMod.SWIM_SPEED; ItemModArmor.getDefaultAttributeModifiers ecc022e65acf77af02f9e993436c2b7f995bff84f113cd972816c20ec006bced seleciona buildAMModifiers para FLYING_FISH, +0.5 ADD_VALUE no slot, ARMOR +1, toughness0. Fator durabilidade9×BOOTS base13=117 declarada, ctor efaa50886e939ab516b91f6b31a441191d56b6fe47f9aae2ee8a66ff8748a331 e host getDurability 64d873df9f8a7c9f229241c6d6a2f1951f528f249abf63c1d6ed7333e29d2ca7; encantabilidade8.
- **targeting:** Portador LivingEntity com item exato FEET, sem alvo externo ou AOE. Tag Citadel FlyingFishBoostAlexsMobs default0; setBoostTicks escreve e solicita PropertiesMessage(CitadelPatreonConfig,tag,id) pelo lado. CitadelEntityData e handler documentados; ausência de validação de identidade explícita não homologa rota ou segurança. Persistência final do compound depende de Citadel, não afirmar contador salvo após reload.
- **costs:** Receita 2 flying_fish + 2 c:strings SHA 6ab807acac509fe58abeb3753a4c64f536340242430a48e0249b33a37f25bf74, sem consumo/desgaste próprio no util, contador e gate de fluido/jump. Não equiparar duração do contador a voo físico, nem durabilidade a mana.
- **integration:** Observáveis: gate, contador, vetor, pose, holder de swimSpeed. Provider conserva autoridade sobre movimento e estado; não replicar impulsos, tag completa ou mensagens. Persistência/rede efetiva e física não homologadas, NO_MUTATION.
- **validation:** CI 47918608043 em 9983081318997e2204aa4949ca704208eb137bb5, jobs 146975207595/146975206938 SUCCESS; artifact 16103377590 ZIP bad9c659ac0093dc8bf0ca85b47e70400bb2af7f554fb30e5e444c9a06e44418, interoperability-followup.json SHA-256 89a86501f1e246c94eb11ca1bbfeae2f80e71aa09a1b52898d7e60890020f52b; host artifact 16104243280 ZIP 0c2ac50ccb03d7af4e7df628613c5b7b0c290ccf687284f3bd90451adf7c17ce, host-followup.json SHA-256 85379e98f3231c94b4e4fe21c4202e2c00b553cce2c694f1197880f655851394. Hashes conferidos; reproduzir auditor docs/qa/alexsmobs_230_differential.py --interoperability-followup-output / --host-followup-output; publisher 2.1.13, NeoForge 21.1.250. Evidências anteriores vinculadas na ficha permanecem aplicáveis. Sem QA física.
