# Earthquake

**⚠️ Contrato técnico estático parcial — publisher 2.3.0.** MobEffect independente, não novo cast.

## Identidade

`alexsmobs:earthquake`; AMEffectRegistry.<clinit> @279–290; factory $15; `com.github.alexthe666.alexsmobs.effect.EffectEarthquake`, classfile SHA-256 `77acf98aad3e8e88d618e68358f2375d76aec69a347d6225ebc2952ebcf5b31a`.

## Comportamento, parâmetros, targeting e produtores

HARMFUL; tick próprio sem efeito. EntityRockyRoller.earthquake()V @2–109 seleciona living entities vivas exceto RockyRoller em AABB inflate(6,8,6), solicita 20 ticks amplifier 0, flags false,false,true. @110–510 contém ramo ambiental separado !canSeeSky e MOB_GRIEFING, não dano produzido pelo status. ClientEvents.applyEarthquakeShake(Camera): jogador local com status e jogo não pausado; s=(min(10,duration)+partialTick)×0.1f×screenEffectScale; camera.move(r1×0.1×s,r2×0.2×s,r3×0.4×s). Não confundir deslocamento de câmera e de entidade.

## Lacuna material

Fechar callsite que dispara earthquake, registro/dispatch de câmera e consumidores indiretos. Não inferir distribuição dos r sem prova. Custos/consumo de produtor não equiparados a custo do status.

## Proveniência e validação

Publisher 2.3.0, Minecraft 1.21.1 / NeoForge / Java 21, alexsmobs-2.3.0-neoforge-1.21.1.jar, 27476475 bytes, SHA-1 `334e83466ebbe1f9261cbe0a313066142c283472`, SHA-256 `6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898`. Modlist 2.1.13 diverge do fingerprint físico histórico 2.3.0; não transferir contrato entre versões. [CI 47588917226/job 145890435767](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/job/145890435767) SUCCESS, [artifact 15962321343](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/artifacts/15962321343), independent.json SHA-256 `e8e176a3a2c93c816615a1257cba25022b1c1ee377201fbb33a4f8f6371f4d27`, ZIP SHA-256 `697cdb1a99c9516107608014d2d653e799659363730f731e3aa39d9f44d5b230`, conferidos. [Reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md).

## Autoridade e integração

Provider/host mantêm lifecycle, estado, consumo e execução; parâmetros são observáveis para futura interoperabilidade, não hooks homologados. Não duplicar efeito/dano, não inferir aceitação, configuração efetiva ou custos externos. NO_MUTATION / fail-closed.

static_technical_contract=PARTIAL; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; perk_certification=NOT_CERTIFIED; provider_universe_closed=false.
