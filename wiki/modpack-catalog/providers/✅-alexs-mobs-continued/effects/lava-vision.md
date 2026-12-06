# Lava Vision

**⚠️ Contrato técnico estático parcial — publisher 2.3.0.** MobEffect independente, não novo cast.

## Identidade

`alexsmobs:lava_vision`; AMEffectRegistry.<clinit> @44–55; factory $1; `com.github.alexthe666.alexsmobs.effect.EffectLavaVision`, classfile SHA-256 `307f364c180db57a1d426e3abcf93ccab2704f8c93622c182e1e4ff85c9e22e1`.

## Comportamento, parâmetros, targeting e produtores

BENEFICIAL, tick próprio no-op. ClientEvents.onFogDensity: efeito + FogType.LAVA, near −8, far 50, cancela evento. onGetFluidRenderType LAVA/FLOWING_LAVA: translucent e handled=true. doWorldLastFrame !shadersCompat alterna renderer, guarda/restaura anterior e atualiza chunks nas transições. Poções 3600/9600 ticks amp0: LAVA_BOTTLE+BONE_SERPENT_TOOTH; extensão REDSTONE.

## Lacuna material

Fechar renderer e dispatch cliente; não é resistência a fogo, imunidade ou alteração física de fluido. Custos/consumo de produtor não equiparados a custo do status.

## Proveniência e validação

Publisher 2.3.0, Minecraft 1.21.1 / NeoForge / Java 21, alexsmobs-2.3.0-neoforge-1.21.1.jar, 27476475 bytes, SHA-1 `334e83466ebbe1f9261cbe0a313066142c283472`, SHA-256 `6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898`. Modlist 2.1.13 diverge do fingerprint físico histórico 2.3.0; não transferir contrato entre versões. [CI 47588917226/job 145890435767](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/job/145890435767) SUCCESS, [artifact 15962321343](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/artifacts/15962321343), independent.json SHA-256 `e8e176a3a2c93c816615a1257cba25022b1c1ee377201fbb33a4f8f6371f4d27`, ZIP SHA-256 `697cdb1a99c9516107608014d2d653e799659363730f731e3aa39d9f44d5b230`, conferidos. [Reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md).

## Autoridade e integração

Provider/host mantêm lifecycle, estado, consumo e execução; parâmetros são observáveis para futura interoperabilidade, não hooks homologados. Não duplicar efeito/dano, não inferir aceitação, configuração efetiva ou custos externos. NO_MUTATION / fail-closed.

static_technical_contract=PARTIAL; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; perk_certification=NOT_CERTIFIED; provider_universe_closed=false.
