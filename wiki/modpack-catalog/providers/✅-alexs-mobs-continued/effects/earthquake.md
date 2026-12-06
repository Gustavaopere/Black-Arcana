# Earthquake

**✅ Contrato técnico estático certificado — publisher primário 2.1.13; prova 2.3.0 preservada.** MobEffect independente, não novo cast.

## Identidade

`alexsmobs:earthquake`; AMEffectRegistry.<clinit> @279–290; factory $15; `com.github.alexthe666.alexsmobs.effect.EffectEarthquake`, classfile SHA-256 `77acf98aad3e8e88d618e68358f2375d76aec69a347d6225ebc2952ebcf5b31a`.

## Comportamento, parâmetros, targeting e produtores

HARMFUL; tick próprio sem efeito. EntityRockyRoller.earthquake()V @2–109 seleciona living entities vivas exceto RockyRoller em AABB inflate(6,8,6), solicita 20 ticks amplifier 0, flags false,false,true. @110–510 contém ramo ambiental separado !canSeeSky e MOB_GRIEFING, não dano produzido pelo status. ClientEvents.applyEarthquakeShake(Camera): jogador local com status e jogo não pausado; s=(min(10,duration)+partialTick)×0.1f×screenEffectScale; camera.move(r1×0.1×s,r2×0.2×s,r3×0.4×s). Não confundir deslocamento de câmera e de entidade.

## Lacuna material histórica

Complementada na seção de fechamento N2 abaixo. Limites de host e QA continuam explícitos.

## Proveniência e validação

Publisher 2.3.0, Minecraft 1.21.1 / NeoForge / Java 21, alexsmobs-2.3.0-neoforge-1.21.1.jar, 27476475 bytes, SHA-1 `334e83466ebbe1f9261cbe0a313066142c283472`, SHA-256 `6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898`. Modlist 2.1.13 diverge do fingerprint físico histórico 2.3.0; não transferir contrato entre versões. [CI 47588917226/job 145890435767](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/job/145890435767) SUCCESS, [artifact 15962321343](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/artifacts/15962321343), independent.json SHA-256 `e8e176a3a2c93c816615a1257cba25022b1c1ee377201fbb33a4f8f6371f4d27`, ZIP SHA-256 `697cdb1a99c9516107608014d2d653e799659363730f731e3aa39d9f44d5b230`, conferidos. [Reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md).

## Autoridade e integração

Provider/host mantêm lifecycle, estado, consumo e execução; parâmetros são observáveis para futura interoperabilidade, não hooks homologados. Não duplicar efeito/dano, não inferir aceitação, configuração efetiva ou custos externos. NO_MUTATION / fail-closed.

static_technical_contract=COMPLETE; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; perk_certification=NOT_CERTIFIED; provider_universe_closed=false.

## Fechamento N2 — 06/12/2026

Publisher primário da modlist 2.1.13, alexsmobs-2.1.13-neoforge+1.21.1.jar, 27452738 bytes, SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Minecraft 1.21.1 / NeoForge 21.1.250 (modlist) / Java 21. Publisher 2.3.0 anterior permanece evidência separada; não afirmar estado físico atual.

### Identidade

AMEffectRegistry.<clinit> @279–290, factory $15, EffectEarthquake SHA-256 77acf98aad3e8e88d618e68358f2375d76aec69a347d6225ebc2952ebcf5b31a, HARMFUL, cor 15788513. Classfile idêntico nos dois publishers.

### Comportamento e cadeia causal

EntityRockyRoller.tick()V @62–110 no servidor atualiza angry quando target != null, vivo e distanceToSqr <400. @113–128 chama handleRoll se isRolling e rollCooldown<=0. handleRoll()V @0–56 incrementa rollCounter; no servidor, horizontalCollision && (earthquakeCooldown==0 & isAngry), grava earthquakeCooldown=maxRollTime e chama earthquake(). O contador positivo é decrementado no fim do tick @339–353. @59–108, rollCounter>maxRollTime encerra rolling, cooldown=10+nextInt(10), rollCounter=0 e vetor ZERO. earthquake()V @2–109 consulta LivingEntity na AABB própria inflada (6,8,6), exclui RockyRoller e mortos, solicita status 20 ticks amp0, ambient=false, visible=false, showIcon=true. Booleano addEffect descartado. EffectEarthquake.applyEffectTick retorna true sem escrever estado; predicate duration>0. O CameraMixin.alexsmobs$earthquakeShake(BlockGetter,Entity,ZZF,CallbackInfo)V @0–7 chama ClientEvents.applyEarthquakeShake(Camera)V. Este, se há LocalPlayer, status presente e jogo não pausado, lê duração e pede deslocamento apenas de câmera; método nativo do mixin está comprovado, dispatch físico não.

### Parâmetros

s=(min(10,duration)+getGameTimeDeltaPartialTick(true))*0.1f*screenEffectScale (float). Camera.move(r1*0.1f*s,r2*0.2f*s,r3*0.4f*s), r1/r2/r3 são três RandomSource.nextFloat() independentes como chamadas, sem centrar sinal. Duração pedida 20 ticks (1 s nominal a 20 TPS); sem escalonamento pelo amplifier, dano, deslocamento de entidade ou AOE autônoma do status. A AABB do produtor não é raio euclidiano. Cadência depende de maxRollTime, contador, colisão e estado angry, não cooldown fixo do MobEffect.

### Targeting

Alvos potenciais são LivingEntity vivas dentro da consulta AABB, exceto EntityRockyRoller. Consumidor visual aplica apenas à câmera do jogador local que possui status, não a todos os espectadores. Sem caster guardado ou atribuição de dano própria.

### Custos e estado

Sem custo de mana, item, charge, XP ou cooldown do MobEffect. O ciclo de rolagem mantém seus próprios rollCounter/maxRollTime/rollCooldown/earthquakeCooldown. O ramo de blocos @110–511 de earthquake, condicionado a !canSeeSky/MOB_GRIEFING, e dano/launch de rolagem em tick são mecânicas produtoras separadas, não causadas pelo status; não duplicar ou certificar seus efeitos por esta ficha.

### Integração e limites

Classe EffectEarthquake e EntityRockyRoller idênticas nos dois publishers (Roller SHA-256 37a85e81c1856978dda0f673f981c68b2c8d85baaad3655b81ac0de84e6dde84); CameraMixin idêntico (32def3a65ce7559e5913eec663596784b66381710aeb20f5aa4a87397ec97a12). ClientEvents 2.1.13 SHA-256 f54d164f81f7e1e2ff91e1d90167635f4a6a50f0b143a5f2d1bd09ad7e5c4587; o corpo applyEarthquakeShake foi retido integralmente no old-independent.json (70/70 instruções); o corpo do produtor earthquake tem 247/247; handleRoll 130/130, tick 172/172. A injeção é callback nativo observado, não autorização de novo mixin; não afirmar ponto exato de injeção/ordem efetiva ou frequência de frames sem prova. N2 limitado à mecânica do status e à chamada de câmera nativa; demais consequências da rolagem devem ter disposição própria. NO_MUTATION.

### Evidência reproduzível

CI 47598868027 / job 145922217631 SUCCESS / artifact 15967068079; ZIP SHA-256 e4f1b4e3fec8cd00d90f0b52b0413c1b0464927014c8313ebec5d15c40ce6532; remaining.json SHA-256 72bceacf9317f80363812fe5a131b4de74ac1efcc325d155f361de781e0a46ee; old-independent.json SHA-256 5a4c6bfa4b0e5c80105f90a333090cba8e02fadb1ebb57dba16b59798b6f7b0b. ZIP e membros recalculados nesta sessão; confronto com independent.json 2.3.0 (15962321343) e report.json/consumers.json (15666579488) para helpers. Reprodução no auditor existente docs/qa/alexsmobs_230_differential.py --remaining-output e --old-independent-output.
