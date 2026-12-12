# Invader Alexsmobs Crimson Mosquito

**Estado:** ✅ contrato técnico estático certificado (N2), perfil regular. NO_MUTATION; hook/QA físico não verificados.

## Identidade e proveniência

Apothic Compats 0.2.4.2, `apothic_compats-0.2.4.2.jar`, CF 8483936, SHA-1 declarado `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; MC 1.21.1, NeoForge 21.1.250, Java 21. SHA-256 publisher `a03cabe9638a810f214865d1c4ab22651895fb14a2b408bf6f49008af8875930`; sem paridade local presumida. Target Alex's Mobs Continued 2.1.13, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. [Artefato](https://github.com/Gustavaopere/Black-Arcana/actions/runs/36949047824/artifacts/11202548934) jar-entries.txt: `com/github/alexthe666/alexsmobs/entity/EntityCrimsonMosquito.class`, loot `data/alexsmobs/loot_table/entities/crimson_mosquito.json`. Não prova registro ou atributos. Source de outra versão não promovida.

## Perfis e parâmetros

### Regular

ID `apothic_compats:alexsmobs/crimson_mosquito`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/alexsmobs/crimson_mosquito.json) blob `06c271ae5641c06b248cab8def08506db252c417`; codec `apotheosis:invader`, alvo `alexsmobs:crimson_mosquito`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"alexsmobs"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"dimensions":["minecraft:the_nether"]},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_ranged"],"frontier":["#frontier_ranged"],"ascent":["#ascent_ranged"],"summit":["#summit_ranged"],"pinnacle":["#pinnacle_ranged"]},"weights":{"summit":{"quality":0.1,"weight":100},"pinnacle":{"quality":0.1,"weight":100}}}`.

#### apotheosis:uncommon

Chance de encantamento 0.25; níveis `{"primary":20,"secondary":12}`; efeitos `[{"amplifier":1,"effect":"minecraft:fire_resistance"}]`.

| Atributo | Operação | Valor |
|---|---|---|
| `minecraft:generic.max_health` | `add_value` | `{"min":20,"max":50}` |
| `minecraft:generic.movement_speed` | `add_multiplied_base` | `{"min":0.05,"max":0.1}` |
| `apothic_attributes:projectile_damage` | `add_multiplied_base` | `{"min":0.2,"max":0.4}` |
| `minecraft:generic.knockback_resistance` | `add_value` | `0.25` |
| `minecraft:generic.scale` | `add_multiplied_total` | `{"min":-0.15,"max":0.25}` |

#### apotheosis:rare

Chance de encantamento 0.35; níveis `{"primary":23,"secondary":15}`; efeitos `[{"amplifier":1,"effect":"minecraft:fire_resistance"}]`.

| Atributo | Operação | Valor |
|---|---|---|
| `minecraft:generic.max_health` | `add_value` | `{"min":45,"max":70}` |
| `minecraft:generic.movement_speed` | `add_multiplied_base` | `{"min":0.15,"max":0.25}` |
| `apothic_attributes:projectile_damage` | `add_multiplied_base` | `{"min":0.3,"max":0.55}` |
| `minecraft:generic.knockback_resistance` | `add_value` | `0.4` |
| `minecraft:generic.scale` | `add_multiplied_total` | `{"min":-0.15,"max":0.25}` |

#### apotheosis:epic

Chance de encantamento 0.6; níveis `{"primary":35,"secondary":25}`; efeitos `[{"amplifier":1,"effect":"minecraft:fire_resistance"}]`.

| Atributo | Operação | Valor |
|---|---|---|
| `minecraft:generic.max_health` | `add_value` | `{"min":95,"max":120}` |
| `minecraft:generic.movement_speed` | `add_multiplied_base` | `{"min":0.25,"max":0.4}` |
| `apothic_attributes:projectile_damage` | `add_multiplied_base` | `{"min":0.45,"max":0.65}` |
| `minecraft:generic.knockback_resistance` | `add_value` | `0.5` |
| `minecraft:generic.armor` | `add_value` | `4` |
| `minecraft:generic.armor_toughness` | `add_value` | `10` |
| `minecraft:generic.scale` | `add_multiplied_total` | `{"min":-0.15,"max":0.25}` |

#### apotheosis:mythic

Chance de encantamento 0.75; níveis `{"primary":35,"secondary":25}`; efeitos `[{"amplifier":1,"effect":"minecraft:fire_resistance"}]`.

| Atributo | Operação | Valor |
|---|---|---|
| `minecraft:generic.max_health` | `add_value` | `{"min":125,"max":150}` |
| `minecraft:generic.movement_speed` | `add_multiplied_base` | `{"min":0.3,"max":0.65}` |
| `apothic_attributes:projectile_damage` | `add_multiplied_base` | `{"min":0.75,"max":1.2}` |
| `minecraft:generic.knockback_resistance` | `add_value` | `0.8` |
| `minecraft:generic.armor` | `add_value` | `10` |
| `minecraft:generic.armor_toughness` | `add_value` | `20` |
| `minecraft:generic.scale` | `add_multiplied_total` | `{"min":-0.15,"max":0.25}` |

## Ativação, causalidade, custos e estado

ApothMobEvents.trySpawnInvader → InvaderRegistry/Constraints/TieredWeights → Invader.createBoss/initBoss → ChancedEffectInstance.create/RandomAttributeModifier.apply → BasicBossData.applyGearSet → LootController/NBT/bonus loot. NATURAL/CHUNK_GENERATION de Monster original, jogador, cooldown, chance/superfície por dimensão e checks spawn do host; seleção por ID, createBoss converte para Mob. Peso max(0,weight+Math.round(luck*quality)), tier omitido zero, raridade restrita às chaves stats. AABB declarada não é hitbox real. StepFunction default .01, modificador permanente apenas se atributo presente, chance de efeito default 1, amplifier zero-based, duração 6000 para Creeper e Integer.MAX_VALUE demais. Marcas apoth.boss/raridade, saúde max, gear/bonus loot host; sem mana/charges próprios. IA, owner, bases, estado persistente e dano/loot/spawn final não inferidos.

## Interoperabilidade e validação

[Evidência compartilhada](EVIDENCE-INVADERS-0.2.4.2.md) fixa host/Placebo e consumidores; artefato inicial comprova existência de classes/loot; os complementos abaixo documentam registro, bases e consumidores. Ancient Reforging não localizado na modlist; nenhuma execução presumida. NO_MUTATION, fail-closed, sem hook ou QA físico.

## Evidência residual — bases e fronteiras dos consumidores (10/12/2026)

ZIP [16427748894](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48595759071/artifacts/16427748894), SHA-256 `e3762882006832149e7e0fbb89f472bcd7a56eeae8df6e3d069f3d87c82db4d6`; JAR CF 8856498 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8` (hashes.txt). `javap -p -s -c -constants com.github.alexthe666.alexsmobs.entity.EntityCrimsonMosquito`.

Bases explícitas do builder: MAX_HEALTH=10; FOLLOW_RANGE=32; ARMOR=0; ATTACK_DAMAGE=5; MOVEMENT_SPEED=.25. Valores efetivos dependem de operação, modificadores, clamps e caminho consumidor; não confundir base e resultado.

rideTick@260–278: mobAttack(this), dano solicitado 7 ou 2 segundo iload 10, AMCompat.hurt; sucesso condiciona ramo posterior. Não lê ATTACK_DAMAGE nessa chamada. Falta corpo AMCompat e EntityMosquitoSpit/FlyTowardsTarget.

A fronteira residual histórica é fechada na seção final. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.


## Complemento de consumidores — 10/12/2026 (UTC 11/12)

ZIP [16473151880](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48681276491/artifacts/16473151880), SHA-256 `f51e1e37ac6b15aaaeb8cd15fb64761e62445189a96598b2daaa7930959fac55` conferido localmente; hashes.txt SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. `javap -p -s -c -constants`.

- `EntityCrimsonMosquito.rideTick()V` @207–486: lado servidor, drinkTime %20==0, mosquito vivo, tenta dano mobAttack(this) de 7 se AMConfig.warpedMoscoTransformation e vehicle EntityMungus.isWarpedMoscoReady, senão 2. AMCompat.hurt(Entity,DamageSource,F)Z delega Entity.hurt sem modificar valor. Retorno true é requisito de disableExplosion (Mungus), reação de doença e aumento do sangue em 1. `isNonMungusWarpedTrigger(Entity)Z` compara ID textual do tipo com AMConfig.warpedMoscoMobTriggers; doença se trigger ou Mungus pronto. Desmonta se bloodLevel>3; @486–546 também desmonta se drinkTime>81. O contador cresce quando passageiro, zera quando não (tick @1167–1204). Não equivale a multiplicar ATTACK_DAMAGE.
- `setupShooting()V` fixa shootingTicks=5; tick @1029–1099 decrementa no servidor, ao zero exige target não nulo e bloodLevel>0, chama `spit(LivingEntity)V`, que retorna se sick. Cria EntityMosquitoSpit, vetor dx/dz = alvo−mosquito, dy = alvo.getY(1/3)−projétil.y + .2*sqrt(dx²+dz²); shoot(DDDFF) com velocidade 1.5 e inaccuracy 10.0; decrementa sangue se positivo, tenta addFreshEntity sem usar retorno. Não presumir spawn aceito.
- `EntityMosquitoSpit.onEntityHit(EntityHitResult)V` @0–35 resolve owner, exige LivingEntity, solicita mobProjectile(this,owner) 4 de dano ao atingido, ignora retorno; @36–71 se outro EntityCrimsonMosquito e servidor aumenta sangue em 1 sem depender do dano aceito. Owner por UUID salvo/resolvido em ServerLevel, não atribuir ao jogador. Não é dano base de ataque do mosquito.
- `isInvulnerableTo(DamageSource)Z` rejeita FALL, DROWN, IN_WALL, LAVA, IS_FIRE ou superclass. NBT FlightTicks, SickTicks, MosquitoScale, Flying, Shrinking, IsFromFly, Sick; os contadores sangue, drinkTime e shootingTicks não são explicitamente salvos nesse override. `tick` @1228–1364 doença incrementa sickTicks, limpa target quando não passageiro, >100 aumenta escala .015; >160 tenta criar Warped Mosco, copiar posição e finalizeSpawn CONVERSION no servidor. Sem inferir herança de marcas/gear do invader.
- Pendente: condições integrais de targeting/repelente, Mungus.isWarpedMoscoReady/disableExplosion e consumidor da transformação. NO_MUTATION; sem promover N2.


## Fechamento causal N2 — 11/12/2026 UTC

[ZIP 16476022113](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48687505343/artifacts/16476022113), SHA-256 `04ace8951cdba964f781dda835e500448627562b069295a47783188339f2a99f`, hashes target 2.1.13 conferidos. `javap -p -s -c -constants` nos consumidores abaixo.

- AMEntityRegistry: <clinit> @202–213 ID crimson_mosquito; lambda11 MONSTER, 1.25 × 1.15, fireImmune, tracking8; binding de atributos @199–213. Bases acima. Goals: HurtByTarget prioridade1 exclui classe própria e Warped Mosco; Player prioridade2 intervalo20 mustSee=true/mustReach=false com NO_REPELLENT; LivingEntity prioridade2 intervalo50 mustSee=false/mustReach=true e tag crimson_mosquito_targets; AvoidEntityGoal Triops raio16. NO_REPELLENT exige ausência de MOSQUITO_REPELLENT; REPELLENT aceita efeito ou Triops. EffectMosquitoRepellent é BENEFICIAL, applyEffectTick retorna true, sem dano direto.
- EntityCrimsonMosquito.tick @189–305 procura LivingEntity em AABB inflada30 se target ausente e diferença de tick>50, escolhe mais próximo pelo predicado; target repelente a distância<20 ativa fleeing ID. Enquanto repelente vivo aplicável e dentro de20, limpa target/lastHurtByMob, desmonta e tenta posição de fuga LandRandomPos(8,4), reavalia se sem posição, distância<3 ou nextInt(40)==0; caso contrário invalida ID. Não garante deslocamento. FlyTowardsTarget exige flying, blood<=0, drinkTime>=0, fleeing ID=-1, não passageiro, target sem outro mosquito montado; move speed1, AABB inflada .3000000119 intersectando alvo e drinkTime==0 solicita startRiding forçado, retorno ignorado; mensagem servidor. FlyAwayFromTarget exige flying, sangue>0 ou drinkTime<0, não passageiro, target e sem fuga; distância² da shootPos<2.5, cooldown0 e sangue>0 chama setupShooting e fixa cooldown20. Delay5 e gasto de um sangue acima. getBloodLevel limita superiormente a4; setter grava valor bruto.
- EntityMosquitoSpit deriva de Entity, não de Projectile/AbstractArrow. onEntityHit solicita 4 via mobProjectile(this,owner) se owner LivingEntity; o ramo de alvo Crimson Mosquito no servidor incrementa sangue sem exigir aceitação do dano. canHitEntity exclui espectador, morto, não pickable e, antes de leftOwner, entidade no mesmo veículo do owner. Impacto em bloco descarta no servidor; movimento via ProjectileUtil, drag .9900000095 e gravidade .05999999866 quando aplicável, água/bolhas descartam. UUID owner persistido; sem atribuição automática ao jogador. AttributeEvents.projDmg de Apothic Attributes 2.10.1 exige directEntity instanceof Projectile (ver contrato compartilhado); portanto o modificador projectile_damage do perfil não multiplica este hit via esse consumidor. Tampouco há AbstractArrow para consumidores de flecha. Não confundir DamageSource com hierarquia Java.
- EntityMungus.isWarpedMoscoReady compara referência getMushroomState()==WARPED_FUNGUS.defaultBlockState e mushroomCount>=5; disableExplosion grava flag sincronizada. tickDeath exige count>=5, mungusBiomeTransformationType>0, não baby, não disabled, deathTime19 e !hasExploded, então marca e chama explode. tick tem contador mosquitoAttackCooldown com teste <0 para incrementar e >200 para limpar flag; não inferir duração de 200 ticks. No mosquito, doença após mordida aceita implica flying=false, flightTicks=-150-nextInt(200); sangue>3 desmonta e fixa flightTicks=-15. tick sick>160 tenta novo Warped Mosco, copia posição, finalizeSpawn CONVERSION e addFreshEntity no servidor sem testar retorno; descarta mosquito original. Sem copiar explicitamente marcas/gear do invader. hurt com atacante no mesmo root vehicle solicita dano multiplicado por .333 antes do super; demais ramos podem resetar flightTicks negativo. Spawn natural tem roll de config, independente do host.
- Sem custo de mana/carga própria do perfil; sangue, montagem, fuga e doença pertencem ao mob nativo. Loot/gear, clamps de atributos e aplicação final dependem dos consumidores compartilhados e runtime. N2 estático, NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
