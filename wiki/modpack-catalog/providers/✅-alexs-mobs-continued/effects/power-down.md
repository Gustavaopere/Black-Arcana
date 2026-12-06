# Power Down

**✅ Contrato técnico estático certificado — publisher primário 2.1.13.** MobEffect independente, não novo cast.

## Identidade

`alexsmobs:power_down`; AMEffectRegistry.<clinit> @313–324; factory $17; `com.github.alexthe666.alexsmobs.effect.EffectPowerDown`, classfile SHA-256 `88bfbc0ba352a22bb314a3e33a77ae0006515c470a1e49cc76763898089d4394`.

## Comportamento, parâmetros, targeting e produtores

NEUTRAL; MOVEMENT_SPEED −1 ADD_MULTIPLIED_BASE. firstDuration/lastDuration inicial −1, reset em add/remove; callback duration>0, primeira duração capturada, getActiveTime=first−last. vY positivo fora de água/bolhas zera; tick inicial solicita som volume1.5 pitch1 e gameEvent. ClientEvents fog RGB0; FogType.NONE near−8, far=8+(1−t)×max(0,farOriginal−8), t=0.05×min(20,min(activeTime+partial,duration+partial)); FOV1. GrizzlyBearAIAprilFools.tick: dist<=6, LOS, flag<4/powerOutTimer==0; solicita 2×(maxMusicBoxTime+100) ticks amp0; contador60 seta flag4.

## Lacuna histórica (2.3.0; superada no recorte primário abaixo)

Fechar gate do goal, maxMusicBoxTime, star brightness e modifier host; não assumir evento habilitado, estado por portador ou render físico. Custos/consumo de produtor não equiparados a custo do status.

## Proveniência e validação

Publisher 2.3.0, Minecraft 1.21.1 / NeoForge / Java 21, alexsmobs-2.3.0-neoforge-1.21.1.jar, 27476475 bytes, SHA-1 `334e83466ebbe1f9261cbe0a313066142c283472`, SHA-256 `6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898`. Modlist 2.1.13 diverge do fingerprint físico histórico 2.3.0; não transferir contrato entre versões. [CI 47588917226/job 145890435767](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/job/145890435767) SUCCESS, [artifact 15962321343](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/artifacts/15962321343), independent.json SHA-256 `e8e176a3a2c93c816615a1257cba25022b1c1ee377201fbb33a4f8f6371f4d27`, ZIP SHA-256 `697cdb1a99c9516107608014d2d653e799659363730f731e3aa39d9f44d5b230`, conferidos. [Reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md).

## Autoridade e integração

Provider/host mantêm lifecycle, estado, consumo e execução; parâmetros são observáveis para futura interoperabilidade, não hooks homologados. Não duplicar efeito/dano, não inferir aceitação, configuração efetiva ou custos externos. NO_MUTATION / fail-closed.

static_technical_contract=COMPLETE_PERK_READY; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; perk_certification=NOT_CERTIFIED; provider_universe_closed=false.

## Contrato causal N2 — publisher 2.1.13

Publisher primário 2.1.13: `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. Minecraft 1.21.1, NeoForge. Modlist documentada; não afirmar fingerprint físico atual. Preservar prova 2.3.0 como histórica.

### identity

alexsmobs:power_down, AMEffectRegistry SHA-256 caa7c7ec0234e7f7321fdaf5bdfc557498a434662d5fccf2ed5dfe15b5bac6f1 <clinit> @313–324, factory $17 Code 22feb2c65c4cd5dcaed887e711258d4bea033fa79784f5671c95c2530275ef47; EffectPowerDown SHA-256 88bfbc0ba352a22bb314a3e33a77ae0006515c470a1e49cc76763898089d4394; NEUTRAL cor 0.

### behavior

applyEffectTick Code 5d008e60c5dfe17f293404947e1c2010f0271419b3e5c59c3439fd3cb4b8d8e8 @0–30 zera componente Y somente se vY>0 e fora de água/bolhas; @33–66 firstDuration==lastDuration solicita som APRIL_FOOLS_POWER_OUTAGE vol1.5 pitch1 e gameEvent ENTITY_ACTION, retorna true. shouldApplyEffectTickThisTick Code c46f6f79956aaf3ab31cf3cba5c98127d7825a5d2d9895ebbed0aff5329a2383 armazena duration, zera ambos a -1 se duration<=0 e preenche first se -1, retorna duration>0. getActiveTime=first−last. add/removeAttributeModifiers Code 4ff721a2f83fc6af142c701c6179d41e3156784fa3ea41788df50c78469c2c40 / 28101e6a5c3bdc1d5da338d486e2da54262cf500fa728536036a42d70f168d77 reinicializam ambos campos e delegam ao super. Campos da instância de efeito, não por portador.

### parameters

EffectPowerDown ctor Code 488c0931d1127ba1637916889dd346bddae75e0d9b1969730a9f889e9f129be2 @19–35 registra MOVEMENT_SPEED −1.0 ADD_MULTIPLIED_BASE, ID alexsmobs:power_down_speed. Host AttributeTemplate sem curva amount×(amplifier+1), nominal −1 no produtor amp0, não promessa de velocidade final zero. ClientEvents.onFogColor Code 41dd559c8b97a96b7c756f453f505b59ced488d1ae15190b8d66645bf6663c12 RGB=0; onFogDensity Code a5535a070e8ad26fb42a357cf6064c6620e7bbe0d6ffd236419dfa1b8e0599e4 @58–238 FogType.NONE, near−8, far=8+(1−t)*max(0,farOriginal−8), t=0.05*min(20,min(activeTime+partial,duration+partial)); cancel. onGetStarBrightness Code 69534c73ec55ff3d81bde0754e619da145e72ee2944a95c0967378e75ca3fff5 calcula interpolante mas escreve brightness=0 e handled=true @122–129. ServerEvents.onFOVUpdate Code 8ada386b013f8a4e845a871e52c66363c273bfb7f2f50665d6f8eed42f7cacd5 escreve FOV modifier=1 com Fear ou Power Down.

### targeting

EntityGrizzlyBear.registerGoals Code d7c7e60dcad925d46ae3f0d19e3f9cd433c927925535bcd77b75775a268b8f44 @60–73 registra goal prioridade3. GrizzlyBearAIAprilFools SHA-256 45b4e9611183edb0f8bfa4d734ee1eab17f11474b9b04d9804f0dff1864af1d9. canUse Code d96e86f9b6fde3ab91b624011f8d0dca107720c37e496fe4c60d323696eff775: adulto, AlexsMobs.isAprilFools(), runDelay pós-decremento (testa valor anterior <=0), nextInt(30)==0; redefine delay=400+nextInt(350), busca Player mais próximo a 13; lambda b79b38e13483504c67b7360ea677bcd2b392b2f7689c6ebe412e0a4d83474da1 exige LOS e ausência do status no Player. canContinue Code e943e8fe4e813e88ee8142b8f8c59e395c8cf82536b01f61f7f28196dc7feaa5 exige target!=null, distância<26. tick Code b70bff70ca2c805aec3ee2a949f95077f62ffaf8ae8dc1522c8f3d6a54dc2598 @48–67 dist<=6 e LOS; @229–288 flag<4 e powerOutTimer==0, solicita status no target com amp0, ambient=false, visible=false, showIcon=true, ignora retorno. start Code 36d269763d34e4284d02a15bb2564454a02a7fb7a628855c02be764c081eeda7 maxMusicBoxTime=100+nextInt(130); duração 2*(maxMusicBoxTime+100)=400..658 ticks. @289–332 incrementa timer, flag3 enquanto <60, flag4 e timer0 ao atingir 60. stop Code 60ae9a2b488159d9ec93c10545a4ea3d57d96a897bc338d5ceba969237d39ee2 limpa target/flag/timers, delay100..199.

### costs

Sem débito de item/mana ou custo por callback; runDelay e powerOutTimer são gates do goal, não cooldown universal por jogador. Não duplicar addEffect nem equiparar a mecânica posterior de dano Freddy Bear a dano do status.

### integration

AlexsMobs SHA-256 8601044e454d365bf8605c4dc8f94b7e1ab4dbf50b2b51b3cec36dc677279af6 ctor @267–311 usa Calendar.getInstance + Date, month+1==4 e DAY_OF_MONTH==1, grava isAprilFools no instante da construção; isAprilFools() Code af2c11f99db051b93142316b20c19c677cbd1fa03627237657650f0c436a96a5 retorna flag || AMConfig.superSecretSettings. CommonConfig ctor @5710–5725 default false; sem inferir configuração física ou data do servidor. Registro de ServerEvents no ctor @252–262; ClientProxy.clientInit @0–10 registra ClientEvents. Contrato estático do efeito, producer e handlers, sem prometer despacho físico, isolamento multiportador ou execução da AI. NO_MUTATION.

### Validação

CI 47598868027 (artifact 15967068079, ZIP SHA-256 e4f1b4e3fec8cd00d90f0b52b0413c1b0464927014c8313ebec5d15c40ce6532) e 47685366215/job 146195559160 SUCCESS (artifact 16003330039, ZIP SHA-256 432055a1c20d8f55283d50faa91d06533abd33703f7b74d911d7c34e902d52aa). Recalculados nesta sessão: remaining.json 72bceacf9317f80363812fe5a131b4de74ac1efcc325d155f361de781e0a46ee; old-independent.json 5a4c6bfa4b0e5c80105f90a333090cba8e02fadb1ebb57dba16b59798b6f7b0b; last-gaps.json f25fcb8029d911e42b20779623481c0dc8e1f4ddb20f8010830ac3f7fa2e9e9c. Reprodução: docs/qa/alexsmobs_230_differential.py --remaining-output, --old-independent-output e --last-gaps-output. Usar o objeto old (publisher 2.1.13), não apenas o hash de Code. Fronteira host: NeoForge 21.1.250, relatório `vanilla-boundaries.json` SHA-256 0bdc53a89ed63270fd75db044b47bbeabdc54d4fc61c0a3bf4e5c76151dfc28b, [artifact 15394443146](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46451900094/artifacts/15394443146), ZIP SHA-256 4498f19dde98219597e2cdd8d2e46648024cd214d6f87e29a8d2e1f29cb1f015; `final-consumers.json` SHA-256 a03b06df24e8f4a8d196349b5e963eb809024a429da8de1b4d52bc725e5a47cd, [artifact 15535778983](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46738286785/artifacts/15535778983), ZIP SHA-256 699ca7eb792363f8b785abc99d7652d328302704bfed0f6ee80a96fb1945d12a. Reutilização somente dos classfiles host, não dos contratos do outro provider. MobEffect overlay SHA-256 d9378f0c0b3e34dc81dfc9bc82f8c97743e052bca900ec5c332d075a76e2ee8e: addAttributeModifier(Holder,ResourceLocation,D,Operation) Code 0df4e314dbe67a83e3d2fe2cacb82da31fcb3bcb032ef5e73ec6400d9d09be5c cria AttributeTemplate e o insere no mapa. AttributeTemplate.create(I) Code b43553f6582db0a33bcbe7642ae08de27adb4dfe35d1f04bfaf2f4be00916ada, ramo sem curva @47–63 multiplica amount por (amplifier+1); addAttributeModifiers(AttributeMap,int) Code 7948e0a71fa756076442917320b7df5714a9d8cea49a15602733d423ac448 substitui modifier pelo ID se atributo presente. AttributeInstance.calculateValue() Code 5501cb230450ff3e46b08c64dc26553474911cdbaf31188316a9ee80cb1f9e35 agrega aditivos, multiplicadores de base/total e delega sanitizeValue. Não equivale a valor final de atributo em uma entidade concreta.
