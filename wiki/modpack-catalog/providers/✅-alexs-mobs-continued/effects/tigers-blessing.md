# Tigers Blessing

**✅ Contrato técnico estático certificado — publisher primário 2.1.13; evidência 2.3.0 preservada.** MobEffect independente, não novo cast.

## Identidade

`alexsmobs:tigers_blessing`; AMEffectRegistry.<clinit> @228–239; factory $12; `com.github.alexthe666.alexsmobs.effect.EffectTigersBlessing`, classfile SHA-256 `1fb8d3eefe7fed5a1e3f8086f996f443182fc314ed1e5c37b6e928e69eb090fb`.

## Comportamento, parâmetros, targeting e produtores

BENEFICIAL; tick próprio no-op; predicate target !hasEffect; Tiger.tick limpa target/lastHurtByMob se target com status; hurt aceito remove efeito do atacante. onPlayerAttackEntityEvent: portador ataca alvo não aliado, não Tiger; AABB min=(x−32,y−32,z−32), max=(z+32,y+32,z+32), inclusive uso de Z para máximo X; tigres vivos não bebês recebem setTarget(living alvo). onGetItem: edible, food não nulo, meat, !=rotten flesh, cura5; owner e nextFloat<getChanceForEffect, resolve Player UUID, aplica 12000 ticks amp0, limpa target/lastHurtByMob.

## Lacuna material histórica (tratada na revisão abaixo)

Fechar getChanceForEffect, food predicates e goal targeting; não corrigir fórmula AABB na documentação nem garantir assistência/ataque aceito. Custos/consumo de produtor não equiparados a custo do status.

## Proveniência e validação

Publisher 2.3.0, Minecraft 1.21.1 / NeoForge / Java 21, alexsmobs-2.3.0-neoforge-1.21.1.jar, 27476475 bytes, SHA-1 `334e83466ebbe1f9261cbe0a313066142c283472`, SHA-256 `6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898`. Modlist 2.1.13 diverge do fingerprint físico histórico 2.3.0; não transferir contrato entre versões. [CI 47588917226/job 145890435767](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/job/145890435767) SUCCESS, [artifact 15962321343](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/artifacts/15962321343), independent.json SHA-256 `e8e176a3a2c93c816615a1257cba25022b1c1ee377201fbb33a4f8f6371f4d27`, ZIP SHA-256 `697cdb1a99c9516107608014d2d653e799659363730f731e3aa39d9f44d5b230`, conferidos. [Reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md).

## Autoridade e integração

Provider/host mantêm lifecycle, estado, consumo e execução; parâmetros são observáveis para futura interoperabilidade, não hooks homologados. Não duplicar efeito/dano, não inferir aceitação, configuração efetiva ou custos externos. NO_MUTATION / fail-closed.

static_technical_contract=COMPLETE; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; perk_certification=NOT_CERTIFIED; provider_universe_closed=false.

## Revisão N2 primária 2.1.13 — 06/12/2026

Publisher `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`.

### Identidade

alexsmobs:tigers_blessing; registry @228–239 factory $12; EffectTigersBlessing SHA-256 1fb8d3eefe7fed5a1e3f8086f996f443182fc314ed1e5c37b6e928e69eb090fb; EntityTiger e4faf98897bf13f94b18e670354a03c275e2b9a303fb11920ed2d2c03ae4aa34.

### Comportamento nativo

BENEFICIAL; tick no-op, predicado duração>0. Tiger.tick @1093–1134 limpa target e lastHurtByMob se target possui status. hurt @0–82 remove status de source.getEntity LivingEntity quando Animal.hurt retorna true. onPlayerAttackEntityEvent pede setTarget nos tigres vivos não bebês encontrados quando Player portador ataca LivingEntity não aliada e não Tiger.

### Parâmetros

onGetItem @0–174 limpa dontSitFlag; FOOD presente, propriedades não nulas, isMeat, item != ROTTEN_FLESH; EAT/som e heal(5) no tigre. Owner não nulo, nextFloat convertido a double < chance, resolve Player por UUID, pede status 12000 ticks amp0 e limpa target/lastHurtByMob. Chance porkchop cru/cozido 0.4000000059604645, chicken cru/cozido 0.30000001192092896, outros 0.10000000149011612. AMCompat$Meats.SET: BEEF, COOKED_BEEF, PORKCHOP, COOKED_PORKCHOP, CHICKEN, COOKED_CHICKEN, MUTTON, COOKED_MUTTON, RABBIT, COOKED_RABBIT, COD, COOKED_COD, SALMON, COOKED_SALMON, TROPICAL_FISH, PUFFERFISH, ROTTEN_FLESH, SPIDER_EYE; ainda exige FOOD e exclui rotten flesh.

### Targeting

NO_BLESSING_EFFECT vinculado a lambda$static$0 (!hasEffect), <clinit> @130–135. Assistência usa AABB literal min=(x-32,y-32,z-32), max=(z+32,y+32,z+32), EntitySelector.ENTITY_STILL_ALIVE, exclui bebês. Não corrigir eixo X nem declarar raio simétrico. Contrato do status e consumidores diretos, não todas as metas AI/pathfinding.

### Custos

Sem custo autônomo; callback de alimento sem shrink próprio demonstrado; coleta/consumo externos separados. Cura do produtor não é custo do status.

### Boundary de integração

Observar status, predicates, pedido de alvo, limpeza e revogação; não replicar heal, ataque, aplicação, consumo ou setTarget. Aceitação de addEffect/assistência/ataque não garantida; não homologar AI completa.

### Validação

Corpos de onGetItem, getChanceForEffect, tick, hurt, onPlayerAttackEntityEvent; helpers AMCompat.isEdible/getFoodProperties/isMeat, conjunto AMCompat$Meats.SET e vinculação do predicado inspecionados.

CI 47598868027 (artifact 15967068079) e 47685366215 / job 146195559160 SUCCESS (artifact 16003330039); remaining.json SHA-256 72bceacf9317f80363812fe5a131b4de74ac1efcc325d155f361de781e0a46ee, old-independent.json 5a4c6bfa4b0e5c80105f90a333090cba8e02fadb1ebb57dba16b59798b6f7b0b, last-gaps.json f25fcb8029d911e42b20779623481c0dc8e1f4ddb20f8010830ac3f7fa2e9e9c, old-consumers.json 6e56efa56259039599dccd392d5619a23cfb0a7f9776c85d4e7fce2f9e3a73c6. SHA recalculados. Prova independente 2.3.0 preservada.

NO_MUTATION / fail-closed; universe não fechado.
