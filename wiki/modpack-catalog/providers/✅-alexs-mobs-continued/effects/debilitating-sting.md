# Debilitating Sting

**⚠️ Contrato técnico estático parcial — publisher 2.3.0.** MobEffect independente, não novo cast.

## Identidade

`alexsmobs:debilitating_sting`; AMEffectRegistry.<clinit> @245–256; factory $13; `com.github.alexthe666.alexsmobs.effect.EffectDebilitatingSting`, classfile SHA-256 `3bfe76655900657a5977a7bd65b27baeb23ae7a49a5d0d64a466e4a9fa284bbf`.

## Comportamento, parâmetros, targeting e produtores

NEUTRAL; modifier MOVEMENT_SPEED −1 ADD_MULTIPLIED_BASE. shouldApplyEffectTickThisTick grava lastDuration e retorna duration>0. applyEffectTick: não artrópode perde paralisia presente; se health>0.5×maxHealth solicita 1 magic por callback. Artrópode: dentro de bloco opaco zera movimento e ativa noPhysics; ajusta noGravity e jumping; certos Mob não passageiros com subclasse MoveControl recebem (0,−1,0). No tick terminal lastDuration==1 solicita 30×(amplifier+1) magic; se amplifier>0 cria uma Tarantula Hawk bebê, busca posição até limite literal Y=256, x/z da vítima e y+0.1f, finalizeSpawn BREEDING e addFreshEntity no servidor; restaura gravidade/noPhysics.

## Lacuna material

Tarantula Hawk AIMelee e handler de mensagem são candidatos materiais. Fechar isArthropod, isEntityInsideOpaqueBlock, produtor completo, despawn e condições de execução. lastDuration é campo da instância do efeito; não presumir isolamento por entidade. Custos/consumo de produtor não equiparados a custo do status.

## Proveniência e validação

Publisher 2.3.0, Minecraft 1.21.1 / NeoForge / Java 21, alexsmobs-2.3.0-neoforge-1.21.1.jar, 27476475 bytes, SHA-1 `334e83466ebbe1f9261cbe0a313066142c283472`, SHA-256 `6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898`. Modlist 2.1.13 diverge do fingerprint físico histórico 2.3.0; não transferir contrato entre versões. [CI 47588917226/job 145890435767](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/job/145890435767) SUCCESS, [artifact 15962321343](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/artifacts/15962321343), independent.json SHA-256 `e8e176a3a2c93c816615a1257cba25022b1c1ee377201fbb33a4f8f6371f4d27`, ZIP SHA-256 `697cdb1a99c9516107608014d2d653e799659363730f731e3aa39d9f44d5b230`, conferidos. [Reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md).

## Autoridade e integração

Provider/host mantêm lifecycle, estado, consumo e execução; parâmetros são observáveis para futura interoperabilidade, não hooks homologados. Não duplicar efeito/dano, não inferir aceitação, configuração efetiva ou custos externos. NO_MUTATION / fail-closed.

static_technical_contract=PARTIAL; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; perk_certification=NOT_CERTIFIED; provider_universe_closed=false.
