# Invader Alexsmobs Crimson Mosquito

**Estado:** ⚠️ parcial — perfil e presença de classe/loot comprovados; registry, atributos e consumidores do target não delimitados. NO_MUTATION; hook/QA não verificados.

## Identidade e proveniência

Apothic Compats 0.2.4.2, `apothic_compats-0.2.4.2.jar`, CF 8483936, SHA-1 declarado `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; MC 1.21.1, NeoForge 21.1.250, Java 21. SHA-256/paridade binária do addon não comprovados. Target Alex's Mobs Continued 2.1.13, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. [Artefato](https://github.com/Gustavaopere/Black-Arcana/actions/runs/36949047824/artifacts/11202548934) jar-entries.txt: `com/github/alexthe666/alexsmobs/entity/EntityCrimsonMosquito.class`, loot `data/alexsmobs/loot_table/entities/crimson_mosquito.json`. Não prova registro ou atributos. Source de outra versão não promovida.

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

[Evidência compartilhada](EVIDENCE-INVADERS-0.2.4.2.md) fixa host/Placebo e consumidores; artefato comprova existência de classes/loot, não registro e bases exatos. Ancient Reforging não localizado na modlist; nenhuma execução presumida. NO_MUTATION, fail-closed, sem hook ou QA físico.

## Evidência residual — bases e fronteiras dos consumidores (10/12/2026)

ZIP [16427748894](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48595759071/artifacts/16427748894), SHA-256 `e3762882006832149e7e0fbb89f472bcd7a56eeae8df6e3d069f3d87c82db4d6`; JAR CF 8856498 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8` (hashes.txt). `javap -p -s -c -constants com.github.alexthe666.alexsmobs.entity.EntityCrimsonMosquito`.

Bases explícitas do builder: MAX_HEALTH=10; FOLLOW_RANGE=32; ARMOR=0; ATTACK_DAMAGE=5; MOVEMENT_SPEED=.25. Valores efetivos dependem de operação, modificadores, clamps e caminho consumidor; não confundir base e resultado.

rideTick@260–278: mobAttack(this), dano solicitado 7 ou 2 segundo iload 10, AMCompat.hurt; sucesso condiciona ramo posterior. Não lê ATTACK_DAMAGE nessa chamada. Falta corpo AMCompat e EntityMosquitoSpit/FlyTowardsTarget.

O contrato do perfil permanece parcial até fechar a fronteira residual. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.


## Complemento de consumidores — 10/12/2026 (UTC 11/12)

ZIP [16473151880](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48681276491/artifacts/16473151880), SHA-256 `f51e1e37ac6b15aaaeb8cd15fb64761e62445189a96598b2daaa7930959fac55` conferido localmente; hashes.txt SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. `javap -p -s -c -constants`.

- `EntityCrimsonMosquito.rideTick()V` @207–486: lado servidor, drinkTime %20==0, mosquito vivo, tenta dano mobAttack(this) de 7 se AMConfig.warpedMoscoTransformation e vehicle EntityMungus.isWarpedMoscoReady, senão 2. AMCompat.hurt(Entity,DamageSource,F)Z delega Entity.hurt sem modificar valor. Retorno true é requisito de disableExplosion (Mungus), reação de doença e aumento do sangue em 1. `isNonMungusWarpedTrigger(Entity)Z` compara ID textual do tipo com AMConfig.warpedMoscoMobTriggers; doença se trigger ou Mungus pronto. Desmonta se bloodLevel>3; @486–546 também desmonta se drinkTime>81. O contador cresce quando passageiro, zera quando não (tick @1167–1204). Não equivale a multiplicar ATTACK_DAMAGE.
- `setupShooting()V` fixa shootingTicks=5; tick @1029–1099 decrementa no servidor, ao zero exige target não nulo e bloodLevel>0, chama `spit(LivingEntity)V`, que retorna se sick. Cria EntityMosquitoSpit, vetor dx/dz = alvo−mosquito, dy = alvo.getY(1/3)−projétil.y + .2*sqrt(dx²+dz²); shoot(DDDFF) com velocidade 1.5 e inaccuracy 10.0; decrementa sangue se positivo, tenta addFreshEntity sem usar retorno. Não presumir spawn aceito.
- `EntityMosquitoSpit.onEntityHit(EntityHitResult)V` @0–35 resolve owner, exige LivingEntity, solicita mobProjectile(this,owner) 4 de dano ao atingido, ignora retorno; @36–71 se outro EntityCrimsonMosquito e servidor aumenta sangue em 1 sem depender do dano aceito. Owner por UUID salvo/resolvido em ServerLevel, não atribuir ao jogador. Não é dano base de ataque do mosquito.
- `isInvulnerableTo(DamageSource)Z` rejeita FALL, DROWN, IN_WALL, LAVA, IS_FIRE ou superclass. NBT FlightTicks, SickTicks, MosquitoScale, Flying, Shrinking, IsFromFly, Sick; os contadores sangue, drinkTime e shootingTicks não são explicitamente salvos nesse override. `tick` @1228–1364 doença incrementa sickTicks, limpa target quando não passageiro, >100 aumenta escala .015; >160 tenta criar Warped Mosco, copiar posição e finalizeSpawn CONVERSION no servidor. Sem inferir herança de marcas/gear do invader.
- Pendente: condições integrais de targeting/repelente, Mungus.isWarpedMoscoReady/disableExplosion e consumidor da transformação. NO_MUTATION; sem promover N2.
