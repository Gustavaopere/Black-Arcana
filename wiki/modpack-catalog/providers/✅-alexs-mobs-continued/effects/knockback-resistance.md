# Knockback Resistance

**✅ Contrato técnico estático N2 certificado para publisher primário 2.1.13 — 06/12/2026.** Histórico parcial 2.3.0 preservado abaixo, sem equivalência automática entre versões. Objeto independente MobEffect, não novo cast.

## Identidade e proveniência

Provider Alex's Mobs Continued (alexsmobs), Minecraft 1.21.1 / NeoForge / Java 21. Registry ID `alexsmobs:knockback_resistance`; AMEffectRegistry.<clinit> @27–38; factory lambda$static$0()MobEffect. Implementação `com.github.alexthe666.alexsmobs.effect.EffectKnockbackResistance`, classfile SHA-256 `e8d4a8c714d88bef606ab44bf3a9a5ab19797bb22a0dd66bf1557c8c07c9bf1e`. JAR `alexsmobs-2.3.0-neoforge-1.21.1.jar`, 27476475 bytes, SHA-1 334e83466ebbe1f9261cbe0a313066142c283472, SHA-256 6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898. Publisher coincide com fingerprint físico histórico; modlist publicada registra 2.1.13. Não transferir a certificação ao outro binário.

## Comportamento e consumidores

BENEFICIAL, cor 8803127. Construtor @10–26 registra modificador de Attributes.KNOCKBACK_RESISTANCE com magnitude base +0.5, operação ADD_VALUE. Identificador passa por AMCompat.attrModId(UUID histórico 03C3C89D-7037-4B42-869F-B146BCB64D2F, knockback_resistance). Tick próprio retorna true sem alteração; duração positiva autoriza callback. Aplicação/remoção são do MobEffect host.

## Parâmetros, targeting e custos

Magnitude declarada 0.5; não é porcentagem final de resistência nem prova do clamp. O amplifier, a transformação do valor por nível e a composição com atributos existentes pertencem à implementação host de MobEffect. Sem dano, raio, mana ou cooldown próprio.

## Produtores e aquisição

Registry potion @347–392; factories $19/$20/$21: alexsmobs:knockback_resistance 3600 ticks amp 0, long_knockback_resistance 9600 amp 0, strong_knockback_resistance 1800 amp 1. Receitas registerBrewingRecipes0 @0–41 STRENGTH + BEAR_FUR; @44–77 base + REDSTONE; @80–113 base + GLOWSTONE_DUST.

## Autoria, estado e interoperabilidade

O efeito é nativo do provider; a instância e o lifecycle MobEffectInstance são geridos pelo host. Não inferir aplicação/remoção aceita, duração implantada, autoria de dano ou Mastery onde não demonstrados. Os parâmetros, gates e consumidores acima são pontos observáveis para investigar perks, não hooks mutadores homologados. Não duplicar o efeito ou o custo de um produtor. NO_MUTATION / fail-closed.

## Evidência e limites

Construtor Code SHA-256 2247e62be3da85bf13e6f9db8652bb9a3de9c7e3d07915febc73cea54582324e; tick 95ef737cd8a13db65e3eb3c18e8816a5179dcbdf341309522ab00e95d5aae6d2.

[Auditoria e reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md) · [CI 47588917226](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/job/145890435767) · [artifact 15962321343](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/artifacts/15962321343). CI 47588917226 job 145890435767 SUCCESS; artifact 15962321343; independent.json SHA-256 e8e176a3a2c93c816615a1257cba25022b1c1ee377201fbb33a4f8f6371f4d27; ZIP SHA-256 697cdb1a99c9516107608014d2d653e799659363730f731e3aa39d9f44d5b230; ambos conferidos localmente.

Falta comprovação da escala por amplifier e clamp do host exato 1.21.1, além da resolução do ID attrModId. Não declarar 50%/100% de resistência final.

static_technical_contract=PARTIAL; claim_scope=STATIC_TECHNICAL_CATALOG_ONLY; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; perk_certification=NOT_CERTIFIED; provider_universe_closed=false.

## Complemento causal primário 2.1.13 — 06/12/2026 (ainda parcial)

Publisher primário documentado pela modlist: `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. Prova histórica 2.3.0 preservada separadamente; não representa nova verificação física.

EffectKnockbackResistance SHA-256 e8d4a8c714d88bef606ab44bf3a9a5ab19797bb22a0dd66bf1557c8c07c9bf1e; <init>()V @10–26 confirma +0.5d ADD_VALUE sobre KNOCKBACK_RESISTANCE, ID alexsmobs:knockback_resistance (attrModId usa namespace e segundo argumento, ignora UUID histórico). AMEffectRegistry primário class SHA-256 caa7c7ec0234e7f7321fdaf5bdfc557498a434662d5fccf2ed5dfe15b5bac6f1; <clinit> @347–392 vincula as factories $19/$20/$21 às três identidades POTION. Factories em old-independent: 3600/9600/1800 ticks, amp0/0/1; a última usa overload (Holder,II). Modifier nominal = 0.5*(amplifier+1), respectivamente +0.5/+0.5/+1.0. Não é porcentagem final de resistência.

CI 47598868027 (artifact 15967068079, ZIP SHA-256 e4f1b4e3fec8cd00d90f0b52b0413c1b0464927014c8313ebec5d15c40ce6532) e 47685366215/job 146195559160 SUCCESS (artifact 16003330039, ZIP SHA-256 432055a1c20d8f55283d50faa91d06533abd33703f7b74d911d7c34e902d52aa). Recalculados nesta sessão: remaining.json 72bceacf9317f80363812fe5a131b4de74ac1efcc325d155f361de781e0a46ee; old-independent.json 5a4c6bfa4b0e5c80105f90a333090cba8e02fadb1ebb57dba16b59798b6f7b0b; last-gaps.json f25fcb8029d911e42b20779623481c0dc8e1f4ddb20f8010830ac3f7fa2e9e9c. Reprodução: docs/qa/alexsmobs_230_differential.py --remaining-output, --old-independent-output e --last-gaps-output. Usar o objeto old (publisher 2.1.13), não apenas o hash de Code.

Fronteira host: NeoForge 21.1.250, relatório `vanilla-boundaries.json` SHA-256 0bdc53a89ed63270fd75db044b47bbeabdc54d4fc61c0a3bf4e5c76151dfc28b, [artifact 15394443146](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46451900094/artifacts/15394443146), ZIP SHA-256 4498f19dde98219597e2cdd8d2e46648024cd214d6f87e29a8d2e1f29cb1f015; `final-consumers.json` SHA-256 a03b06df24e8f4a8d196349b5e963eb809024a429da8de1b4d52bc725e5a47cd, [artifact 15535778983](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46738286785/artifacts/15535778983), ZIP SHA-256 699ca7eb792363f8b785abc99d7652d328302704bfed0f6ee80a96fb1945d12a. Reutilização somente dos classfiles host, não dos contratos do outro provider. MobEffect overlay SHA-256 d9378f0c0b3e34dc81dfc9bc82f8c97743e052bca900ec5c332d075a76e2ee8e: addAttributeModifier(Holder,ResourceLocation,D,Operation) Code 0df4e314dbe67a83e3d2fe2cacb82da31fcb3bcb032ef5e73ec6400d9d09be5c cria AttributeTemplate e o insere no mapa. AttributeTemplate.create(I) Code b43553f6582db0a33bcbe7642ae08de27adb4dfe35d1f04bfaf2f4be00916ada, ramo sem curva @47–63 multiplica amount por (amplifier+1); addAttributeModifiers(AttributeMap,int) Code 7948e0a71fa756076442917320b7df5714a9d8cea49a15602733d423ac448 substitui modifier pelo ID se atributo presente. AttributeInstance.calculateValue() Code 5501cb230450ff3e46b08c64dc26553474911cdbaf31188316a9ee80cb1f9e35 agrega aditivos, multiplicadores de base/total e delega sanitizeValue. Não equivale a valor final de atributo em uma entidade concreta.

Lacuna residual: limites de Attributes.KNOCKBACK_RESISTANCE/sanitizeValue e consumidor físico de knockback ainda não estão projetados no relatório host reutilizado; não inferir imunidade ou clamp exato. PARTIAL / NO_MUTATION.


## Evidência residual 2.1.13 — 06/12/2026

Publisher primário 2.1.13, alexsmobs-2.1.13-neoforge+1.21.1.jar, 27452738 bytes, SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Modlist documentada; sem nova confirmação física.

Host Attributes.<clinit> Code 123b66eb8aeaa324076acefa5df822b5cdc6afca8c06e3b9537f56821e0c8763 @410–427 generic.knockback_resistance instancia PercentageAttribute(default0,min0,max1). RangedAttribute.sanitizeValue(D)D Code 1ca69ba6acadabafba6b8711c5fab5abccb9a1116645f2bc95f78222220a4735 @0–24 NaN→min, senão Mth.clamp(value,min,max). O relatório não projeta PercentageAttribute; não atribuir herança do sanitize sem verificar classe universal exata. LivingEntity.knockback(DDD)V Code ad171bbd7a4557c222725b75b5fbdd2cecd02c895eb0cf5e8fb36c1a8bc9d259 @0–19 CommonHooks.onLivingKnockBack e cancel retorna; @20–51 usa strength/ratioX/Z do evento, S=strength*(1-attributeValue). S<=0 retorna; @69–110 randomiza direção enquanto x²+z²<9.999999747378752e-6, @113–131 normaliza horizontal e multiplica S; @133–196 vx/2-dirX*S, vz/2-dirZ*S, no chão vy'=min(0.4,vy/2+S), fora vy preservado. Não equivale a knockback de explosão ou imunidade universal. Restante: PercentageAttribute exact universal classe e implementação de sanitização. PARTIAL.

CI 47713944491 no HEAD c479365f481684eea3c1b025b5ea512a9613e926: jobs 146285763329 e 146285763590 SUCCESS; artifact 16015359633 ZIP SHA-256 d3b6ba427c2f02ad9ad917ff24a2bc372b2faa88847212f69ca550761747df61, residual.json SHA-256 d1f6f06918fcf5a62c5a347d3a286ffcf82d40a339d63d827a7938eacc61f2cd; artifact 16016359009 ZIP SHA-256 19df3e951319902eb9b37b3952c069d6f0aa358aa57e5135aa55c6f549465f82, host-residual.json SHA-256 b1018baea1c466ad700fa2ef55177c405458ff6007af5ad2b38c37406ef6b7a6. ZIP e JSON recalculados. Reproduzir docs/qa/alexsmobs_230_differential.py --residual-output ou --host-residual-output com os pins registrados no workflow existente. Evidência anterior primária old-independent.json SHA-256 5a4c6bfa4b0e5c80105f90a333090cba8e02fadb1ebb57dba16b59798b6f7b0b; remaining.json 72bceacf9317f80363812fe5a131b4de74ac1efcc325d155f361de781e0a46ee.

## Fechamento da fronteira host — N2 primário 2.1.13

PercentageAttribute class SHA-256 `e2b967b41d6c5564bc488a8c83954a60bb40297fe71bce3e886b3aa8fa9538b5`, parent `net/minecraft/world/entity/ai/attributes/RangedAttribute`. O conjunto integral de declarações contém somente os dois construtores e `toValueComponent`, sem override de `sanitizeValue`. `<init>(String,DDD)` Code `4315585ce617fefe5bee7361d9ab1656763611e9b130f9ce9746ab3e810f2f3e` @7–10 passa scaleFactor=100; `<init>(String,DDDD)` Code `692f64ef9f59ef6d00c578e93f3d470a254e54daf50d36ce4c7c5d3e3876e175` @7 delega default/min/max ao RangedAttribute e @13 guarda scaleFactor. `toValueComponent` Code `8201b8dd369c45d2263f2f9288ecb2ddb6167c521587db27ee6b01c35afd3738` @18–24 usa scaleFactor para exibição, não para o cálculo runtime. A fronteira residual está fechada: herda `RangedAttribute.sanitizeValue`; default=0, min=0, max=1, NaN→min e clamp [0,1]. O modifier nominal é +0.5*(amplifier+1); a força horizontal solicitada pelo knockback nativo após o evento é S=strength*(1−atributo sanitizado). Não inferir imunidade a todo deslocamento; valores concretos dependem de outros modifiers, cancelamento do evento, estado e host. Ausência de consumo próprio do status; aquisição por brewing documentada acima. A instância do efeito/atributo é do portador sob autoridade do host. Sem caster próprio; sem novo cast.

CI 47728885449, jobs 146333409508 e 146333409967 SUCCESS, artefatos 16021416851 e 16021141883. ZIP SHA-256 c11aa32bca5f0add3086bd5af458f69310eb27b445bb22955ad4d23e42ebb9c0 e 19b5a2926248e344b26b04b1a930cb8f85e48a11ed9bb3688c4c92aa93e894ab; interoperability.json SHA-256 8c4eeee1d60314aed97ac3f0ac859f01198d2d05a0931281be78b41aeb58f06b e host-final.json SHA-256 1ca49ccbda105f104b972bcc56690e857b47a91a6dd86e9ffdf201bc06fc436c. ZIPs e JSONs lidos e hashes recalculados. Host NeoForge 21.1.250 universal.jar SHA-256 1f9cc68fe9ec0416475d34ce76e95a696b9721d5d338168563dab0632c3d2956; server overlay SHA-256 1808fab692dc44b2d474295d1cdd9f1fe8a7dceab4f594210873646fafdf1359; SRG SHA-256 26ca9c40d7e1681190b428583c38816852218e78df3f8bdb60a59a78503aec71. Reproduzir o workflow .github/workflows/alexsmobs-230-differential.yml no HEAD 3cb4bbb921600ca89b19019ea0642e78218bea7f com os mesmos pins.

[Run focal](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47728885449) · [Host artifact](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47728885449/artifacts/16021141883).

**Estado vigente:** `static_technical_contract=CERTIFIED_2.1.13`, `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `provider_universe_closed=false`, `NO_MUTATION`. As marcações PARTIAL anteriores são checkpoints históricos. Nenhuma certificação nova para o publisher 2.3.0.
