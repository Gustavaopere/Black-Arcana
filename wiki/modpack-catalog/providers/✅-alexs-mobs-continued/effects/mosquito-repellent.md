# Mosquito Repellent

**✅ Contrato técnico estático certificado — publisher primário 2.1.13; evidência 2.3.0 preservada.** MobEffect independente, não novo cast.

## Identidade

`alexsmobs:mosquito_repellent`; AMEffectRegistry.<clinit> @330–341; factory $18; `com.github.alexthe666.alexsmobs.effect.EffectMosquitoRepellent`, classfile SHA-256 `49a9863cd8c23a981a8a10c11946bf1ef7d3c49f3ca518cfc21d99c3ffa2ecb8`.

## Comportamento, parâmetros, targeting e produtores

Tick próprio no-op. EntityCrimsonMosquito.lambda$static$0 retorna presença do efeito OU EntityTriops; $1 retorna ausência. AMItemRegistry factory $147: nutrition4, saturation0.3, alwaysEdible, retorna BOWL, stack1, efeito 24000 ticks amp0 chance1.

## Lacuna material histórica (tratada na revisão abaixo)

Vincular factory ao ID do alimento e predicates aos goals; sem promessa de repelir todo mosquito em todo contexto. Custos/consumo de produtor não equiparados a custo do status.

## Proveniência e validação

Publisher 2.3.0, Minecraft 1.21.1 / NeoForge / Java 21, alexsmobs-2.3.0-neoforge-1.21.1.jar, 27476475 bytes, SHA-1 `334e83466ebbe1f9261cbe0a313066142c283472`, SHA-256 `6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898`. Modlist 2.1.13 diverge do fingerprint físico histórico 2.3.0; não transferir contrato entre versões. [CI 47588917226/job 145890435767](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/job/145890435767) SUCCESS, [artifact 15962321343](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/artifacts/15962321343), independent.json SHA-256 `e8e176a3a2c93c816615a1257cba25022b1c1ee377201fbb33a4f8f6371f4d27`, ZIP SHA-256 `697cdb1a99c9516107608014d2d653e799659363730f731e3aa39d9f44d5b230`, conferidos. [Reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md).

## Autoridade e integração

Provider/host mantêm lifecycle, estado, consumo e execução; parâmetros são observáveis para futura interoperabilidade, não hooks homologados. Não duplicar efeito/dano, não inferir aceitação, configuração efetiva ou custos externos. NO_MUTATION / fail-closed.

static_technical_contract=COMPLETE; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; perk_certification=NOT_CERTIFIED; provider_universe_closed=false.

## Revisão N2 primária 2.1.13 — 06/12/2026

Publisher `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`.

### Identidade

alexsmobs:mosquito_repellent; registry @330–341 factory $18; EffectMosquitoRepellent SHA-256 49a9863cd8c23a981a8a10c11946bf1ef7d3c49f3ca518cfc21d99c3ffa2ecb8; EntityCrimsonMosquito d88f2fb4652969695bfd573e4e2e05e31daa60ca2d513af33860298fb1aceb9c.

### Comportamento nativo

BENEFICIAL cor13401712; tick no-op, duração>0. REPELLENT = hasEffect OU EntityTriops; NO_REPELLENT = !hasEffect. tick servidor, sem fleeing ID e target nulo, tickCount-repellentCheckTime>50, atualiza tempo, AABB inflate(30) com REPELLENT, menor distância, guarda ID. Target existente REPELLENT a distância<20 também seta ID. Resolve ID; LivingEntity REPELLENT e distância<20 limpa target/lastHurtByMob, stopRiding se passageiro. Se fleePos nulo, distância<3 ou nextInt(40)==0, LandRandomPos.getPosAway(this,8,4,entity.position), guarda só se não nula; senão setFlying(true), MoveControl.setWantedPosition(x,y+1,z,1.2000000476837158). Inválido/fora do alcance limpa ID.

### Parâmetros

mosquito_repellent_stew: registry @2696–2707 bootstrap #242 -> factory $147, nutrition4 saturation0.3 alwaysEdible retorna BOWL stack1, efeito 24000 ticks amp0 chance1. Distâncias 30 (AABB), 20 e 3; cadência >50; não equivalem a imunidade geral.

### Targeting

registerGoals @117–140: prioridade2 EntityAINearestTarget3D Player, 20,true,false,NO_REPELLENT; construtor encaminha por AMCompat.selector ao NearestAttackableTargetGoal. @143–169 rota separada LivingEntity, 50,false,true, predicate tag CRIMSON_MOSQUITO_TARGETS. FlyAwayFromTarget.canUse: voo, (bloodLevel>0 ou drinkTime<0), ID==-1, não passageiro, target. FlyTowardsTarget: voo, bloodLevel<=0, drinkTime>=0, ID==-1, não passageiro, target não mordido. Contrato de status/fuga direta, não toda AI/algoritmo host.

### Custos

Comida declarativa e conversão em bowl; consumo/settlement host separado. Sem custo mana ou débito autônomo demonstrado.

### Boundary de integração

Observar predicate, status, pedidos de fuga; não duplicar alimentação, movimento, status, ID ou limpeza de alvo. Pathfinding e metas concorrentes não homologados.

### Validação

tick()V code SHA-256 1806b35104e0bbf3057f9e8eb7150154c5428558424af5f076e77b1439d475e0, 658/658 instruções; registry, lambdas, alimento, registerGoals, canUse e construtor EntityAINearestTarget3D (class SHA-256 e104ca21414fa496d677389348c093a7fb0842faf25a85fc8b79d9220ed222e6) inspecionados.

CI 47598868027 (artifact 15967068079) e 47685366215 / job 146195559160 SUCCESS (artifact 16003330039); remaining.json SHA-256 72bceacf9317f80363812fe5a131b4de74ac1efcc325d155f361de781e0a46ee, old-independent.json 5a4c6bfa4b0e5c80105f90a333090cba8e02fadb1ebb57dba16b59798b6f7b0b, last-gaps.json f25fcb8029d911e42b20779623481c0dc8e1f4ddb20f8010830ac3f7fa2e9e9c, old-consumers.json 6e56efa56259039599dccd392d5619a23cfb0a7f9776c85d4e7fce2f9e3a73c6. SHA recalculados. Prova independente 2.3.0 preservada.

NO_MUTATION / fail-closed; universe não fechado.
