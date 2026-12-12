# Rock Shell Chestplate

**Estado:** ✅ contrato técnico estático N2 certificado — publisher 2.1.13; NO_MUTATION.

## Identidade e versão

- Provider: Alex's Mobs Continued 2.1.13, NeoForge 1.21.1.
- Registro item: `alexsmobs:rocky_chestplate`.
- Registro binário: AMItemRegistry.<clinit> @2150–2161; factory $108.
- Classes/declaracões relevantes: RockyChestplateUtil a77834a4bfa0ec2421736dd043d3130330e9b534485eecb65bfe56accc0380f1; rollFor, getRollingTicksLeft, isWearing, isRockyRolling, tickRockyRolling, canRollAgain.

## Comportamento e escopo

Dossiê §6.4: rolamento ao correr, alteração de movimento/hitbox, dano e fome. A descrição do dossiê não substitui o corpo dos métodos do artefato. Objeto relevante à interoperabilidade ampla; não acrescenta uma raiz de magia estrita nem certifica componentes auxiliares.

## Parâmetros, targeting, custos e integração

Resolver ativação e input, intervalos, dano, seleção, fome, hitbox e fim do estado. Distinto do Rocky Roller mob. Nenhum valor ausente foi presumido. Provider mantém autoridade da mecânica; `NO_MUTATION`, hook `NOT_VERIFIED`, QA físico `NOT_TESTED`. Pontos de integração são candidatos observáveis, não hooks homologados.

## Evidência e próxima validação

CI 47713944491, job 146285763329, artifact 16015359633; residual.json SHA-256 d1f6f06918fcf5a62c5a347d3a286ffcf82d40a339d63d827a7938eacc61f2cd; ZIP SHA-256 d3b6ba427c2f02ad9ad917ff24a2bc372b2faa88847212f69ca550761747df61. Hashes conferidos. Publisher 2.1.13 SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Modlist documentada; instalação atual não revalidada.

[Dossiê de modlist 2.1.13](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/55d8baa166cc3660f529f912d7a735623ab40a32/PROJECT-INSTRUCTIONS/modlist/Mobs/%E2%9C%85-alexs-mobs-continued%20v2.1.13.md). [Proveniência e checkpoints](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md). A prova de registro e declarações não demonstra integralmente comportamento. Não inserir no ledger de certificados antes do fechamento causal.


## Complemento SHA-exato — consumidor de equipamento

Reutilização de old-consumers.json (artifact 16003330039, CI 47685366215/job 146195559160 SUCCESS, ZIP SHA-256 432055a1c20d8f55283d50faa91d06533abd33703f7b74d911d7c34e902d52aa, JSON SHA-256 6e56efa56259039599dccd392d5619a23cfb0a7f9776c85d4e7fce2f9e3a73c6, recalculados), publisher 2.1.13. ServerEvents class SHA-256 4f13bb5d1a6cadf465a549e674c9899a059986a5bbf5555cef3809eed954e634, onLivingUpdate(Lnet/minecraft/world/entity/LivingEntity;)V, 446/446 instruções retidas, instruction_sha256 5a182fbd1dbc07d760785969e0a7aede7b8777cb475bc62429e8f009c2ab63fd (digest da projeção de instruções, não Code cru). Reproduzir --old-consumer-output.

onLivingUpdate @1002–1013 invoca RockyChestplateUtil.isWearing(LivingEntity)Z e, somente se true, tickRockyRolling(LivingEntity)V. @0–31, para Player, se eyeHeight < 0.5*bbHeight solicita refreshDimensions, mas não testa explicitamente o equipamento nessa janela; não atribuir esse ramo exclusivamente à rolagem. Falta corpo dos métodos de roll e acionamento, seleção, custo, dano, hitbox e saída. PARTIAL.

Sem novo certificado neste complemento. NO_MUTATION.

### Rolamento: estado, dano e movimento observados

Factory `$108` Code `d734034e921a25d5c2c700b0d7324467142b9814db23cde2dfc3750a5929e088`: ItemModArmor ROCKY chestplate. `rollFor` Code `44fad36f718f21ea978d6540083dc80edbf1041378a832ab1380a0e3c6ffc935` grava RockyRollTicksAlexsMobs em tag Citadel; quando duração==30 grava RockyRollTimestampAlexsMobs=tickCount. Sincroniza PropertiesMessage pelo lado correspondente. `canRollAgain` Code `91336d2c372a6ba318a5642de500083c646d3a7c686d968ec1882ea6cc3c1eff`: d=tickCount-timestamp; aceita d>=20 OU abs(d)>100 (não 100 ticks fixos).

`tickRockyRolling` Code `e1d609d1c809ea184205e471f55ab8f0e382e45bcac3673e9a439fc0a0fe73f9`: aplica -0.014999999664723873 ao deltaY na água/bolha inclusive sem rolar. Se ticks==0, sprint, !shift, não Player em voo, canRollAgain e !passenger, solicita rollFor(30); limpa forcedPose SWIMMING de Player no ramo inativo. Se ativo, forcedPose SWIMMING de Player; servidor consulta LivingEntity na AABB própria inflada em 1, exclui self e alianças recíprocas, solicita hurt(mobAttack(usuário),2+randomFloat), ignora retorno. Sem deduplicação por alvo no corpo. Se fallDistance>3, subtrai 0.5; refreshDimensions. Velocidade base mantém X/Z no chão e multiplica X/Z por 0.9 no ar; soma (-sin(yawRad)*a,0,cos(yawRad)*a), a=0.05 na água/bolha ou 0.15 fora; novo vy=-0.10000000149011612 na água/shift, senão 0.27 quando ticks>=30, senão vy base. Decrementa se ticks>1 ou !sprint; pode manter ticks=1 durante sprint. Se voo Player ou shift e canRollAgain, encerra rollFor(0). Não presumir duração rígida 30 ticks. Não aparece débito de fome nesse utilitário; restam callsites que alterem exaustão/hitbox, material e segurança de mensagens. Separar o portador do chestplate da entidade Rocky Roller.

**Reprodução:** CI 47728885449, job 146333409508 SUCCESS, artifact 16021416851, `interoperability.json` SHA-256 `8c4eeee1d60314aed97ac3f0ac859f01198d2d05a0931281be78b41aeb58f06b`, ZIP SHA-256 `c11aa32bca5f0add3086bd5af458f69310eb27b445bb22955ad4d23e42ebb9c0`, conferidos; publisher 2.1.13 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. Não executar mutação; PARTIAL / NO_MUTATION.

### Material, aquisição e fronteira de sincronização
Material ROCKY, AMItemRegistry.<clinit> @461–501: fator durabilidade 20, defesa [2,5,7,3], encantabilidade 10, toughness 0.5, knockback 0. Receita 8 shells, SHA `994a9295d9abf49fb920cf5e8b71d3556d794b3ac798828ffa04dbdbb8ef6ca2`. CitadelEntityData.setCitadelTag Code `8f7d61cc51fded5045ba43811e7cdc34f38e1ecb1eb1c161c91c9176ee10af62` escreve apenas em ICitadelDataEntity; getOrCreateCitadelTag Code `5698e0730e28334331565b88659c00bea47c9793ff8ae57802e801f3914653de` cria compound se nulo. PropertiesMessage$Handler.lambda Code `abfa971943c2825f4b8223d9385dc17c1a47ce27931f1b9a5802789edfa5661b` no servidor resolve entidade no nível do sender e substitui compound para LivingEntity com CitadelPatreonConfig/CitadelTagUpdate; não há teste explícito de identidade do sender ou equipamento nesse método. Isso é fronteira observada, não hook seguro nem prova de dispatch. Restam callsites de exaustão/dimensões e persistência. PARTIAL.

**Evidência complementar SHA-exata:** CI 47890804971, jobs 146880210628/146880211227 SUCCESS em a99c547f5705900ff2a629f631192102b716fd6b; artifact 16091644451, interoperability-followup.json SHA-256 `dec63a77e3488cca41279513b4635f1dfcfb4043230438a13fe08e578bd6aab7`; ZIP `3e703a8869c8a81406c9aa807a9afb56322452810ee3339a4a33a77d02df0a26`; host artifact 16090294334, host-followup.json SHA-256 `5acbedddb529a15a5edee21330509b1db1baa7f9817bba4e5c9966437ecc06b0`; ZIP `b5eeda1f8b13fdf595a13743af986b60199a25918e337033a1a08f15f50d5745`. Ambos conferidos novamente. Publisher 2.1.13; host NeoForge 21.1.250; análise estática, NO_MUTATION.

### Estado e atribuição de material

RockyChestplateUtil.getRollingTicksLeft Code `8d379f322c2d1d78d5a3096f870bd7651c12cca8d9b1406825ba912c3141d4d8` e leitura do timestamp `a7be2346dad7063194a39d6b08bcb7ec01b612182866b6fd2e49e279e9d882aa` usam default 0. isRockyRolling Code `d0b28b60b668671c3295fccc9c696c7d98969d52f2118f5d97a0eacf6317d6f7` exige isWearing e contador>0; isWearing Code `c5c3bd3ebc68e48f1aaf95e39f298c0b70bd5b959949b9b7d0379ece7ce6313e` confere slot/identidade. AMArmorMaterial.holder Code `5eec426e32866aee1e164840f71d01fdff266405fdc6c7dd4d1ce336cb0d3578` associa defesa por ordinal; ROCKY chestplate defesa 5, toughness 0.5; fator material 20×base CHESTPLATE 16=320 no construtor padrão; não confundir valor material com dano. Fome mencionada no dossiê continua não demonstrada; censo de consumidores tipados de isRockyRolling, rollFor e tickRockyRolling é necessário antes de concluir custo/pose.

**Proveniência complementar SHA-exata:** CI 47918608043, jobs 146975207595 e 146975206938 SUCCESS em 9983081318997e2204aa4949ca704208eb137bb5; artifact 16103377590, interoperability-followup.json SHA-256 `89a86501f1e246c94eb11ca1bbfeae2f80e71aa09a1b52898d7e60890020f52b`, ZIP `bad9c659ac0093dc8bf0ca85b47e70400bb2af7f554fb30e5e444c9a06e44418`; artifact host 16104243280, host-followup.json SHA-256 `85379e98f3231c94b4e4fe21c4202e2c00b553cce2c694f1197880f655851394`, ZIP `0c2ac50ccb03d7af4e7df628613c5b7b0c290ccf687284f3bd90451adf7c17ce`. Hashes conferidos. Publisher 2.1.13 e host NeoForge 21.1.250; reproduzir --interoperability-followup-output / --host-followup-output no HEAD citado. PARTIAL, NO_MUTATION, QA NOT_TESTED.


### Censo de consumidores e ordem de material

ArmorItem$Type.<clinit> host Code `cf1119d399347f5cc4b26e2e98ad654463d80aa453713278e4f86ef3fd2a6c3b` @20–37 confirma CHESTPLATE ordinal 1, base 16; AMArmorMaterial.getDefenseForType Code `b5eff3d2956124628fb7b13ff97688386252b666d943cfc17b2f4488fbc2a610` consulta índice ordinal; defesa ROCKY=5 confirmada, não 7. Censo rocky_rolling_consumers: ClientEvents.onPreRenderEntity/onPostRenderEntity (render), EntityRockyRoller$AIMelee.tick e AIRollIdle.start (rollFor do mob, distinto), RockyChestplateUtil.tickRockyRolling e ServerEvents.onLivingUpdate. Nesse recorte não aparece débito direto de fome; não excluir custos vanilla de sprint. ServerEvents.onLivingUpdate @1003–1010 é a fronteira de tick condicionada ao equipamento. Pose solicitada SWIMMING e refreshDimensions não equivalem à dimensão física final. Ainda PARTIAL até fechar dimensões/armazenamento Citadel no host.

**Reprodução SHA-exata:** CI 47954261456, jobs 147100069365 e 147100069925 SUCCESS em `480dabbd09aace386169acf0d141bde3c3cad0a1`; artifact 16119989835, interoperability-followup.json SHA-256 `c2ba55a34c271805c3146e9b585a2f2c0894b3cf98093d20151ef1dcd5f32c9f`, ZIP `0a3275c218a63dcb1fb837392f1f20e854bce6c4c2f517e7fb4ead4220437e23`; host artifact 16121505312, host-followup.json SHA-256 `7ae911aee9a75715ac74ff58e01de4510f00905d675de9bacf9dd3a25218a6a0`, ZIP `7bc0325c54f64a885c56b47a29359f96a3bf19c361e3db41d34ba501b31c5ff8`. Hashes ZIP/JSON recalculados; publisher 2.1.13 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`, host NeoForge 21.1.250. Reproduzir --interoperability-followup-output / --host-followup-output. QA NOT_TESTED, hook NOT_VERIFIED, NO_MUTATION.


## Complemento causal — coleta SHA-exata (07/12/2026)

- Host Entity.refreshDimensions Code 6213e7021049892eeb66f76bdd0ec87988d4d2655a84ce9d2a8baef821d6f4aa @0–41 obtém pose/dimensões, EventHooks.getEntitySizeForge, armazena dimensões e eyeHeight, reapplyPosition; ramo servidor, não firstTick, física, largura/altura<=4 e expansão pode corrigir posição de não Player. Player.getDefaultDimensions Code e1171191407f865cde0821df0bf84fe7de9c0815f8482dcaeb1d3e2e4c32400b usa mapa POSES com fallback STANDING_DIMENSIONS. Faltam valores efetivos de SWIMMING, updatePlayerPose/forced pose e implementação de ICitadelDataEntity em LivingEntityMixin para lifecycle; não declarar dimensões finais ou persistência de rolamento.

**Reprodução:** CI [47958176159](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47958176159), SUCCESS no HEAD c8f39c78911596980193cb7613661e11af091e64; artifact 16122608189, ZIP SHA-256 24816380e75dab51e3859ab8f9959170af95eddd25bde85cf00ca2f24bd31c42, interoperability-followup.json SHA-256 58bb2313840424cf05f6dbe55acd652557460fbcf60f93e2cf9ad67cbe770cc8; host 16123428326, ZIP SHA-256 603ae9fe7aa55c39d1e483a425f00da0a24deb8786f694d2171716d2a437460f, host-followup.json SHA-256 d900775a8de16c2c13f7b7cb256972d7a2b7bd08a559e04e9a196f385e1cb917. ZIP e JSON recalculados; publisher 2.1.13 SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8, host NeoForge 21.1.250. Reprodução --interoperability-followup-output / --host-followup-output. Estado PARTIAL, NO_MUTATION; hook NOT_VERIFIED, QA NOT_TESTED.


## Fechamento N2 — comportamento nativo e fronteiras exatas

Estados PARTIAL anteriores são históricos; QA e hook independentes.

- **identity:** alexsmobs:rocky_chestplate; factory $108 ItemModArmor ROCKY; RockyChestplateUtil class a77834a4bfa0ec2421736dd043d3130330e9b534485eecb65bfe56accc0380f1.
- **behavior:** Player.setForcedPose Code 06bc22e421370f6d11c5022b7c059f2450a755856ecfda6dd92f317b3da08b19 escreve campo; updatePlayerPose Code b7b8a57944fd0e01024c192c5a2b8319e0049e3547719850bb08874a45d9e220 @0–15 se forcedPose não nulo chama setPose e retorna antes dos gates vanilla de fit. Player.<clinit> Code 8020b8e7c036b1a996c6bffcec7424d68a5a6caf9dec472ff07051a626bc3d9e @102–120 define SWIMMING scalable(0.6f,0.6f), eyeHeight0.4f; valores nominais antes de atributos/eventos. LivingEntityMixin class ec82f7d773b13c59c1b89e5a12c882da31cfe9663631083f84f5137c9f5437bd registra CompoundTag sincronizado (Code 158497ab4bb5d05df13af9480bc009745a3dada10a65aaec82463eae0403432f), getter/setter 0c7ce70697d8734803884a87a6f35a4997ffc68385fb3e27e734fd5684e8f788/9a12f5f03d99f75282b9e88a47f9acf43d5e27eefe53c333cd0e6bc8a3a4e797; callbacks read/write CitadelData e887a498da519d7f10448317e22dea658558cbd0abcdce32c02c87341863d012/bb9100111dec4e0aae7c2d5f83febc0803286caf5930f43d074d1ac146f89e34. Estado armazenado por compound, não promessa de despacho runtime ou cleanup físico.
- **parameters:** rollFor30, timestamp, d>=20 OR abs(d)>100; sprint pode manter contador1. AABB inflate1, 2+randomFloat mobAttack, movimento e queda conforme ficha. Nominal SWIMMING 0.6×0.6 eye0.4, evento de dimensão host pode modificar. Material defesa5 toughness0.5 durabilidade nominal320.
- **targeting:** Portador no chest, sprint/!shift/!passenger e gates de voo, LivingEntity em AABB, exclui self e alianças recíprocas; servidor pede hurt, sem dedup. Damage source portador.
- **costs:** 8 rocky shells; nenhum débito de fome específico no utilitário/censo provado, custos vanilla de sprint não excluídos. Cooldown e estado próprios; sem mana.
- **integration:** Observar contador/timestamp, pose, vetor e dano; não duplicar rolagem, manipular forcedPose ou mensagens. Não inferir segurança de PropertiesMessage. NO_MUTATION.
- **validation:** CI [47965172053](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47965172053) SUCCESS no HEAD ffed02f00b3e8591e4f05ff3dce6bc245c1ff690. Artifact 16124658983 ZIP SHA-256 390694f6dc26ec72d6549fba5c66064cac8f74f87c55f197808a5a505f212d05, interoperability-followup.json SHA-256 2d0b8112e972260e410324b4ff14d7efa9aaec7386c3edec3d6ed430820728c4; host artifact 16123709821 ZIP 7adb442bae2adf0265a5489fd587fac0a64d968faec7efe092bfc60a7f2ccd0b, host-followup.json SHA-256 06db7ed7d8ce2b754ca72e3dc8ccea45c2d371af711fff32cf5a01ea471c72c1. ZIP/JSON hashes recalculados. Publisher 2.1.13 SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8; NeoForge 21.1.250. Reprodução --interoperability-followup-output / --host-followup-output no HEAD citado; evidências anteriores na ficha preservadas.
