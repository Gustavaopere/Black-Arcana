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

## Complemento primário 2.1.13 — targeting e opacidade

Publisher primário 2.1.13: `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. Minecraft 1.21.1, NeoForge. Modlist documentada; não afirmar fingerprint físico atual. Preservar prova 2.3.0 como histórica.

AMCompat.isArthropod(LivingEntity)Z Code 19209a2af70c8eacadbeb56c348b26751aab360251c3f1ce9cb860e2e0ca7883 consulta EntityType.builtInRegistryHolder().is(EntityTypeTags.ARTHROPOD); não é comparação por classe. EffectDebilitatingSting.isEntityInsideOpaqueBlock(Entity)Z Code d26e442b5e580ee168b25498dc02811f12c02c7c02f050f10e8309456a9f4831 cria AABB.ofSize no eyePosition com X/Z=0.8f*width(pose), Y=1e-6; Level.getBlockStates, filtro e anyMatch. Lambda Code d4f71e9ba9a047a3bde80dd0c3a0c6fca109ff161942c235031ad5ac2eeced96 verifica isSuffocating(level, AMBlockPos.fromVec3(eyePosition)), collisionShape deslocada pelas coordenadas do eyePosition (não pela origem do bloco) e Shapes.joinIsNotEmpty com BooleanOp.AND. Não substituir por teste genérico de colisão do corpo. Mantém lacunas do produtor e handler; PARTIAL.

CI 47598868027 (artifact 15967068079, ZIP SHA-256 e4f1b4e3fec8cd00d90f0b52b0413c1b0464927014c8313ebec5d15c40ce6532) e 47685366215/job 146195559160 SUCCESS (artifact 16003330039, ZIP SHA-256 432055a1c20d8f55283d50faa91d06533abd33703f7b74d911d7c34e902d52aa). Recalculados nesta sessão: remaining.json 72bceacf9317f80363812fe5a131b4de74ac1efcc325d155f361de781e0a46ee; old-independent.json 5a4c6bfa4b0e5c80105f90a333090cba8e02fadb1ebb57dba16b59798b6f7b0b; last-gaps.json f25fcb8029d911e42b20779623481c0dc8e1f4ddb20f8010830ac3f7fa2e9e9c. Reprodução: docs/qa/alexsmobs_230_differential.py --remaining-output, --old-independent-output e --last-gaps-output. Usar o objeto old (publisher 2.1.13), não apenas o hash de Code.
