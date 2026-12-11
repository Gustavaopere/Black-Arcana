# Fear

**✅ Contrato técnico estático N2 certificado — publisher primário 2.1.13.** Prova 2.3.0 abaixo preservada como histórica. MobEffect independente, não novo cast.

## Identidade

`alexsmobs:fear`; AMEffectRegistry.<clinit> @211–222; factory $11; `com.github.alexthe666.alexsmobs.effect.EffectFear`, classfile SHA-256 `ab412fea0ccc248c10896f1e1f39aa9026812ea654160dd2282615301ada6a9d`.

## Comportamento, parâmetros, targeting e produtores

NEUTRAL; MOVEMENT_SPEED −1 ADD_MULTIPLIED_BASE, attrModId fear_speed. duration>0; vY>0 e fora de água/bolhas zera componente Y preservando X/Z. Cliente FOV=1 com Fear ou Power Down. Tiger AIMelee.tick: alvo vivo, distância<=20 e LAST_SCARED_MOB_ID diferente do ID; escreve ID e solicita 100 ticks amp0, ambient true, visible false.

## Lacuna material histórica (superada pelo fechamento 2.1.13 abaixo)

Fechar gates e reset de LAST_SCARED_MOB_ID, aplicação/remoção e escalonamento do modifier host; não prometer imobilização universal. Custos/consumo de produtor não equiparados a custo do status.

## Proveniência e validação

Publisher 2.3.0, Minecraft 1.21.1 / NeoForge / Java 21, alexsmobs-2.3.0-neoforge-1.21.1.jar, 27476475 bytes, SHA-1 `334e83466ebbe1f9261cbe0a313066142c283472`, SHA-256 `6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898`. Modlist 2.1.13 diverge do fingerprint físico histórico 2.3.0; não transferir contrato entre versões. [CI 47588917226/job 145890435767](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/job/145890435767) SUCCESS, [artifact 15962321343](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/artifacts/15962321343), independent.json SHA-256 `e8e176a3a2c93c816615a1257cba25022b1c1ee377201fbb33a4f8f6371f4d27`, ZIP SHA-256 `697cdb1a99c9516107608014d2d653e799659363730f731e3aa39d9f44d5b230`, conferidos. [Reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md).

## Autoridade e integração

Provider/host mantêm lifecycle, estado, consumo e execução; parâmetros são observáveis para futura interoperabilidade, não hooks homologados. Não duplicar efeito/dano, não inferir aceitação, configuração efetiva ou custos externos. NO_MUTATION / fail-closed.

static_technical_contract=COMPLETE_PERK_READY; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; perk_certification=NOT_CERTIFIED; provider_universe_closed=false.

## Complemento causal primário 2.1.13 — 06/12/2026 (ainda parcial)

Publisher primário documentado pela modlist: `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. Prova histórica 2.3.0 preservada separadamente; não representa nova verificação física.

EffectFear class SHA-256 ab412fea0ccc248c10896f1e1f39aa9026812ea654160dd2282615301ada6a9d. Construtor @10–26 registra MOVEMENT_SPEED, -1.0d ADD_MULTIPLIED_BASE, ID alexsmobs:fear_speed por AMCompat.attrModId(String,String) (Code 8f72b44ff617ef1cc5067c8f7d05a4eb2afbe7776e99d41c9daec1e8faadf64a). shouldApplyEffectTickThisTick(II)Z retorna duration>0; applyEffectTick(LivingEntity,int)Z Code 5269afe152ecbb194286c3997c3d0346437505f6acf7cd7e2417d8a884c31274 @0–33 multiplica delta por (1,0,1) quando vY>0 e não está em água/bolha; amplifier não lido nesse callback. O modifier nominal, separado, segue escala host -1*(amplifier+1), sem promessa de imobilização universal.

EntityTiger$AIMelee SHA-256 9b2706fb7ed5333720db6392e00d989101dda72a7c2c2e49bdd91d199a251474; registerGoals()V @35–48 prioridade 3. canUse()Z Code bc15b1d656ded4a586594f841a8c0b05cf355cc236d02e140a6df0477d08ace4 exige alvo não nulo/vivo; tick()V Code efa88c4e9e54c2f2776adf8027996c581eece364eed1ef7d8f4968bd82de3a39 @25–33 repete esse gate, @112–117 compara distância <=20, @120–133 seta stealth=false e running=true; @136–212 compara o ID sincronizado, grava ID do alvo antes de solicitar Fear 100 ticks, amp0, ambient=true, visible=false; não depende do retorno de addEffect. stop()V reseta stealth/running/holding, não escreve LAST_SCARED_MOB_ID. EntityTiger SHA-256 e4faf98897bf13f94b18e670354a03c275e2b9a303fb11920ed2d2c03ae4aa34; defineSynchedData @89–101 inicia esse ID em -1; tick @914–974 detecta mudança para apresentação no cliente, @1134–1151 copia para prevScaredMobId, não reseta o ID. Não confundir o ID de entidade com UUID persistente.

CI 47598868027 (artifact 15967068079, ZIP SHA-256 e4f1b4e3fec8cd00d90f0b52b0413c1b0464927014c8313ebec5d15c40ce6532) e 47685366215/job 146195559160 SUCCESS (artifact 16003330039, ZIP SHA-256 432055a1c20d8f55283d50faa91d06533abd33703f7b74d911d7c34e902d52aa). Recalculados nesta sessão: remaining.json 72bceacf9317f80363812fe5a131b4de74ac1efcc325d155f361de781e0a46ee; old-independent.json 5a4c6bfa4b0e5c80105f90a333090cba8e02fadb1ebb57dba16b59798b6f7b0b; last-gaps.json f25fcb8029d911e42b20779623481c0dc8e1f4ddb20f8010830ac3f7fa2e9e9c. Reprodução: docs/qa/alexsmobs_230_differential.py --remaining-output, --old-independent-output e --last-gaps-output. Usar o objeto old (publisher 2.1.13), não apenas o hash de Code.

Fronteira host: NeoForge 21.1.250, relatório `vanilla-boundaries.json` SHA-256 0bdc53a89ed63270fd75db044b47bbeabdc54d4fc61c0a3bf4e5c76151dfc28b, [artifact 15394443146](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46451900094/artifacts/15394443146), ZIP SHA-256 4498f19dde98219597e2cdd8d2e46648024cd214d6f87e29a8d2e1f29cb1f015; `final-consumers.json` SHA-256 a03b06df24e8f4a8d196349b5e963eb809024a429da8de1b4d52bc725e5a47cd, [artifact 15535778983](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46738286785/artifacts/15535778983), ZIP SHA-256 699ca7eb792363f8b785abc99d7652d328302704bfed0f6ee80a96fb1945d12a. Reutilização somente dos classfiles host, não dos contratos do outro provider. MobEffect overlay SHA-256 d9378f0c0b3e34dc81dfc9bc82f8c97743e052bca900ec5c332d075a76e2ee8e: addAttributeModifier(Holder,ResourceLocation,D,Operation) Code 0df4e314dbe67a83e3d2fe2cacb82da31fcb3bcb032ef5e73ec6400d9d09be5c cria AttributeTemplate e o insere no mapa. AttributeTemplate.create(I) Code b43553f6582db0a33bcbe7642ae08de27adb4dfe35d1f04bfaf2f4be00916ada, ramo sem curva @47–63 multiplica amount por (amplifier+1); addAttributeModifiers(AttributeMap,int) Code 7948e0a71fa756076442917320b7df5714a9d8cea49a15602733d423ac448 substitui modifier pelo ID se atributo presente. AttributeInstance.calculateValue() Code 5501cb230450ff3e46b08c64dc26553474911cdbaf31188316a9ee80cb1f9e35 agrega aditivos, multiplicadores de base/total e delega sanitizeValue. Não equivale a valor final de atributo em uma entidade concreta.

Lacuna residual: demais escritores/lifecycle do ID e representação FOV exata ainda exigem disposição; não declarar frequência de reaplicação ou reset universal. PARTIAL / NO_MUTATION.

## Fechamento causal N2 — 06/12/2026

**identity:** alexsmobs:fear; AMEffectRegistry.<clinit> @211–222, factory $11. EffectFear class SHA-256 ab412fea0ccc248c10896f1e1f39aa9026812ea654160dd2282615301ada6a9d, NEUTRAL, cor 7632119.

**behavior:** EffectFear.<init> Code 2247e62be3da85bf13e6f9db8652bb9a3de9c7e3d07915febc73cea54582324e; shouldApplyEffectTickThisTick Code 48da22d507575dd3e0b196ed94fd77206c87e9fde11bede229c3370029b092ed retorna duration>0. applyEffectTick Code 5269afe152ecbb194286c3997c3d0346437505f6acf7cd7e2417d8a884c31274: se vY>0 e fora de água/bolhas, zera apenas Y. ServerEvents.onFOVUpdate Code 8ada386b013f8a4e845a871e52c66363c273bfb7f2f50665d6f8eed42f7cacd5 @0–50, Fear OU Power Down, setNewFovModifier(1f). Callback observado, não resultado visual garantido.

**parameters:** MOVEMENT_SPEED −1 ADD_MULTIPLIED_BASE, ID alexsmobs:fear_speed, template host sem curva −1*(amplifier+1); não pressupor imobilidade final. Tiger pede duração 100 ticks, amp0, ambient=true, visible=false. Nenhum dano ou raio próprio.

**targeting:** EntityTiger.registerGoals @35–48 prioridade 3; AIMelee.canUse exige alvo vivo/não nulo. tick @36–45 distanceTo, @112–117 <=20, @136–159 compara ID sincronizado, @162–179 grava antes do pedido @182–212. O retorno de addEffect é ignorado; sem garantia de aplicação ou periodicidade universal.

**costs:** Sem débito, item, mana, cooldown de cast ou custo autônomo do status no produtor/consumidor demonstrado.

**integration:** Censo de referências tipadas remaining.json para LAST_SCARED_MOB_ID do owner EntityTiger encontra EntityTiger e EntityTiger$AIMelee. EntityMimicOctopus tem campo homônimo de outro owner. EntityTiger.<clinit> @117 putstatic accessor; defineSynchedData @90 inicializa -1; tick @922/@955/@1139 lê e copia prevScaredMobId; AIMelee.tick @143 lê e @169 escreve; stop não reseta. Alvo diferente pode substituir ID; não inferir cooldown persistente/UUID. Provider e host são autoridade; NO_MUTATION.

**validation:** CI 47598868027 (artifact 15967068079, ZIP SHA-256 e4f1b4e3fec8cd00d90f0b52b0413c1b0464927014c8313ebec5d15c40ce6532) e 47685366215/job 146195559160 SUCCESS (artifact 16003330039, ZIP SHA-256 432055a1c20d8f55283d50faa91d06533abd33703f7b74d911d7c34e902d52aa). Recalculados nesta sessão: remaining.json 72bceacf9317f80363812fe5a131b4de74ac1efcc325d155f361de781e0a46ee; old-independent.json 5a4c6bfa4b0e5c80105f90a333090cba8e02fadb1ebb57dba16b59798b6f7b0b; last-gaps.json f25fcb8029d911e42b20779623481c0dc8e1f4ddb20f8010830ac3f7fa2e9e9c. Reprodução: docs/qa/alexsmobs_230_differential.py --remaining-output, --old-independent-output e --last-gaps-output. Usar o objeto old (publisher 2.1.13), não apenas o hash de Code. Fronteira host: NeoForge 21.1.250, relatório `vanilla-boundaries.json` SHA-256 0bdc53a89ed63270fd75db044b47bbeabdc54d4fc61c0a3bf4e5c76151dfc28b, [artifact 15394443146](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46451900094/artifacts/15394443146), ZIP SHA-256 4498f19dde98219597e2cdd8d2e46648024cd214d6f87e29a8d2e1f29cb1f015; `final-consumers.json` SHA-256 a03b06df24e8f4a8d196349b5e963eb809024a429da8de1b4d52bc725e5a47cd, [artifact 15535778983](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46738286785/artifacts/15535778983), ZIP SHA-256 699ca7eb792363f8b785abc99d7652d328302704bfed0f6ee80a96fb1945d12a. Reutilização somente dos classfiles host, não dos contratos do outro provider. MobEffect overlay SHA-256 d9378f0c0b3e34dc81dfc9bc82f8c97743e052bca900ec5c332d075a76e2ee8e: addAttributeModifier(Holder,ResourceLocation,D,Operation) Code 0df4e314dbe67a83e3d2fe2cacb82da31fcb3bcb032ef5e73ec6400d9d09be5c cria AttributeTemplate e o insere no mapa. AttributeTemplate.create(I) Code b43553f6582db0a33bcbe7642ae08de27adb4dfe35d1f04bfaf2f4be00916ada, ramo sem curva @47–63 multiplica amount por (amplifier+1); addAttributeModifiers(AttributeMap,int) Code 7948e0a71fa756076442917320b7df5714a9d8cea49a15602733d423ac448 substitui modifier pelo ID se atributo presente. AttributeInstance.calculateValue() Code 5501cb230450ff3e46b08c64dc26553474911cdbaf31188316a9ee80cb1f9e35 agrega aditivos, multiplicadores de base/total e delega sanitizeValue. Não equivale a valor final de atributo em uma entidade concreta.

Escopo: contrato estático individual; não certifica universo integral, runtime, mutação, hook ou QA física. `NO_MUTATION`.
