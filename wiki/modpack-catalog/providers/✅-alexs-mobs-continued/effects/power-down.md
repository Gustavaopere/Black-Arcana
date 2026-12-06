# Power Down

**⚠️ Contrato técnico estático parcial — publisher 2.3.0.** MobEffect independente, não novo cast.

## Identidade

`alexsmobs:power_down`; AMEffectRegistry.<clinit> @313–324; factory $17; `com.github.alexthe666.alexsmobs.effect.EffectPowerDown`, classfile SHA-256 `88bfbc0ba352a22bb314a3e33a77ae0006515c470a1e49cc76763898089d4394`.

## Comportamento, parâmetros, targeting e produtores

NEUTRAL; MOVEMENT_SPEED −1 ADD_MULTIPLIED_BASE. firstDuration/lastDuration inicial −1, reset em add/remove; callback duration>0, primeira duração capturada, getActiveTime=first−last. vY positivo fora de água/bolhas zera; tick inicial solicita som volume1.5 pitch1 e gameEvent. ClientEvents fog RGB0; FogType.NONE near−8, far=8+(1−t)×max(0,farOriginal−8), t=0.05×min(20,min(activeTime+partial,duration+partial)); FOV1. GrizzlyBearAIAprilFools.tick: dist<=6, LOS, flag<4/powerOutTimer==0; solicita 2×(maxMusicBoxTime+100) ticks amp0; contador60 seta flag4.

## Lacuna material

Fechar gate do goal, maxMusicBoxTime, star brightness e modifier host; não assumir evento habilitado, estado por portador ou render físico. Custos/consumo de produtor não equiparados a custo do status.

## Proveniência e validação

Publisher 2.3.0, Minecraft 1.21.1 / NeoForge / Java 21, alexsmobs-2.3.0-neoforge-1.21.1.jar, 27476475 bytes, SHA-1 `334e83466ebbe1f9261cbe0a313066142c283472`, SHA-256 `6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898`. Modlist 2.1.13 diverge do fingerprint físico histórico 2.3.0; não transferir contrato entre versões. [CI 47588917226/job 145890435767](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/job/145890435767) SUCCESS, [artifact 15962321343](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/artifacts/15962321343), independent.json SHA-256 `e8e176a3a2c93c816615a1257cba25022b1c1ee377201fbb33a4f8f6371f4d27`, ZIP SHA-256 `697cdb1a99c9516107608014d2d653e799659363730f731e3aa39d9f44d5b230`, conferidos. [Reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md).

## Autoridade e integração

Provider/host mantêm lifecycle, estado, consumo e execução; parâmetros são observáveis para futura interoperabilidade, não hooks homologados. Não duplicar efeito/dano, não inferir aceitação, configuração efetiva ou custos externos. NO_MUTATION / fail-closed.

static_technical_contract=PARTIAL; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; perk_certification=NOT_CERTIFIED; provider_universe_closed=false.
