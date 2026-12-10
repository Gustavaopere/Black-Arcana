# Invader Born In Chaos V1 Zombie Bruiser

**Estado:** ✅ contrato técnico estático N2 certificado — perfil regular; Ancient condicionado; NO_MUTATION; hook/QA não verificados.

## Identidade e proveniência

Apothic Compats 0.2.4.2, `apothic_compats-0.2.4.2.jar`, CF 8483936, SHA-1 declarado `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; MC 1.21.1, NeoForge 21.1.250, Java 21. SHA-256 publisher do addon `a03cabe9638a810f214865d1c4ab22651895fb14a2b408bf6f49008af8875930`; dados 1107/1107 idênticos à fonte pinada. Born in Chaos 1.7.6, SHA-1 `73704f38ac368c03716f9cc8f537470d3b352fa2`, SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7`, [artefato 11190708455](https://github.com/Gustavaopere/Black-Arcana/actions/runs/36919074090/artifacts/11190708455). javap-registries.txt: BornInChaosV1ModEntities.<clinit> offset 2314 ID `zombie_bruiser`, MobCategory.MONSTER; registerAttributes offset 1036 chamada `ZombieBruiserEntity.createAttributes()Lnet/minecraft/world/entity/ai/attributes/AttributeSupplier$Builder;`, seguida de EntityAttributeCreationEvent.put. Conteúdo do builder confirmado no complemento abaixo.

## Perfis e parâmetros

### Regular

ID `apothic_compats:born_in_chaos_v1/zombie_bruiser`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/born_in_chaos_v1/zombie_bruiser.json) blob `80520ef03bb5a1c004825b53608bb92acd9c4c09`; codec `apotheosis:invader`, alvo `born_in_chaos_v1:zombie_bruiser`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"born_in_chaos_v1"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"dimensions":["minecraft:overworld"]},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]},"weights":{"ascent":{"quality":0.1,"weight":100},"summit":{"quality":0.1,"weight":100},"pinnacle":{"quality":0.1,"weight":100}}}`.

#### apotheosis:uncommon

Chance de encantamento 0.25; níveis `{"primary":20,"secondary":12}`; efeitos `[{"amplifier":1,"effect":"minecraft:fire_resistance"}]`.

| Atributo | Operação | Valor |
|---|---|---|
| `minecraft:generic.max_health` | `add_value` | `{"min":20,"max":60}` |
| `minecraft:generic.movement_speed` | `add_multiplied_base` | `{"min":0.15,"max":0.2}` |
| `minecraft:generic.attack_damage` | `add_multiplied_base` | `{"min":0.2,"max":0.4}` |
| `minecraft:generic.knockback_resistance` | `add_value` | `0.3` |
| `minecraft:generic.scale` | `add_multiplied_total` | `{"min":-0.15,"max":0.25}` |

#### apotheosis:rare

Chance de encantamento 0.35; níveis `{"primary":23,"secondary":15}`; efeitos `[{"amplifier":1,"effect":"minecraft:fire_resistance"}]`.

| Atributo | Operação | Valor |
|---|---|---|
| `minecraft:generic.max_health` | `add_value` | `{"min":40,"max":90}` |
| `minecraft:generic.movement_speed` | `add_multiplied_base` | `{"min":0.15,"max":0.25}` |
| `minecraft:generic.attack_damage` | `add_multiplied_base` | `{"min":0.25,"max":0.5}` |
| `minecraft:generic.knockback_resistance` | `add_value` | `0.4` |
| `minecraft:generic.scale` | `add_multiplied_total` | `{"min":-0.15,"max":0.25}` |

#### apotheosis:epic

Chance de encantamento 0.6; níveis `{"primary":35,"secondary":25}`; efeitos `[{"amplifier":1,"effect":"minecraft:fire_resistance"}]`.

| Atributo | Operação | Valor |
|---|---|---|
| `minecraft:generic.max_health` | `add_value` | `{"min":80,"max":150}` |
| `minecraft:generic.movement_speed` | `add_multiplied_base` | `{"min":0.25,"max":0.4}` |
| `minecraft:generic.attack_damage` | `add_multiplied_base` | `{"min":0.3,"max":0.65}` |
| `minecraft:generic.knockback_resistance` | `add_value` | `0.5` |
| `minecraft:generic.armor` | `add_value` | `4` |
| `minecraft:generic.armor_toughness` | `add_value` | `10` |
| `minecraft:generic.scale` | `add_multiplied_total` | `{"min":-0.15,"max":0.25}` |

#### apotheosis:mythic

Chance de encantamento 0.75; níveis `{"primary":35,"secondary":25}`; efeitos `[{"amplifier":1,"effect":"minecraft:fire_resistance"}]`.

| Atributo | Operação | Valor |
|---|---|---|
| `minecraft:generic.max_health` | `add_value` | `{"min":110,"max":180}` |
| `minecraft:generic.movement_speed` | `add_multiplied_base` | `{"min":0.3,"max":0.65}` |
| `minecraft:generic.attack_damage` | `add_multiplied_base` | `{"min":0.7,"max":1.05}` |
| `minecraft:generic.knockback_resistance` | `add_value` | `0.8` |
| `minecraft:generic.armor` | `add_value` | `10` |
| `minecraft:generic.armor_toughness` | `add_value` | `20` |
| `minecraft:generic.scale` | `add_multiplied_total` | `{"min":-0.15,"max":0.25}` |

### Ancient — condicionado

ID `apothic_compats:born_in_chaos_v1/ancient/zombie_bruiser`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/born_in_chaos_v1/ancient/zombie_bruiser.json) blob `f86e021e7039c973438f11170267503a2456f684`; codec `apotheosis:invader`, alvo `born_in_chaos_v1:zombie_bruiser`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"born_in_chaos_v1"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"dimensions":["minecraft:overworld"]},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]},"weights":{"pinnacle":{"quality":0.1,"weight":10}}}`.

#### ancientreforging:ancient

Chance de encantamento 0.95; níveis `{"primary":40,"secondary":30}`; efeitos `[{"amplifier":1,"effect":"minecraft:fire_resistance"}]`.

| Atributo | Operação | Valor |
|---|---|---|
| `minecraft:generic.max_health` | `add_value` | `{"min":220,"max":450}` |
| `minecraft:generic.movement_speed` | `add_multiplied_base` | `{"min":0.5,"max":0.8}` |
| `minecraft:generic.attack_damage` | `add_multiplied_base` | `{"min":0.8,"max":1.5}` |
| `minecraft:generic.knockback_resistance` | `add_value` | `1.2` |
| `minecraft:generic.armor` | `add_value` | `20` |
| `minecraft:generic.armor_toughness` | `add_value` | `25` |
| `minecraft:generic.scale` | `add_multiplied_total` | `{"min":-0.15,"max":0.25}` |

## Ativação, causalidade, custos e estado

ApothMobEvents.trySpawnInvader → InvaderRegistry/Constraints/TieredWeights → Invader.createBoss/initBoss → ChancedEffectInstance.create/RandomAttributeModifier.apply → BasicBossData.applyGearSet → LootController/NBT/bonus loot. NATURAL/CHUNK_GENERATION de Monster original, jogador, cooldown, chance/superfície por dimensão e checks spawn do host; seleção por ID, createBoss converte para Mob. Peso max(0,weight+Math.round(luck*quality)), tier omitido zero, raridade restrita às chaves stats. AABB declarada não é hitbox real. StepFunction default .01, modificador permanente apenas se atributo presente, chance de efeito default 1, amplifier zero-based, duração 6000 para Creeper e Integer.MAX_VALUE demais. Marcas apoth.boss/raridade, saúde max, gear/bonus loot host; sem mana/charges próprios. Consumo e estado delimitados abaixo; resultado final de loot/spawn sujeito ao host.

## Interoperabilidade e validação

[Evidência compartilhada](EVIDENCE-INVADERS-0.2.4.2.md) fixa host/Placebo e consumidores. Registry exato comprovado; bytecode do createAttributes e fronteiras causais internas confirmados abaixo. Ancient Reforging ausente. NO_MUTATION, fail-closed, sem hook ou QA físico.

## Evidência residual — bases do target e fronteiras de procedures (10/12/2026)

ZIP [16429980798](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48595759071/artifacts/16429980798), SHA-256 `028c395edb05d7747be3dc7e6598251ac20f8b44fc6d85490f12efb05788ea9a`; JAR CF 8268280 SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7` (hashes.txt). `javap -p -s -c -constants net.mcreator.borninchaosv.entity.ZombieBruiserEntity`: createAttributes inicia por Mob.createMobAttributes, depois adiciona bases explícitas (não valores efetivos):

- `MOVEMENT_SPEED` = .26
- `MAX_HEALTH` = 60
- `ARMOR` = 2
- `ATTACK_DAMAGE` = 6
- `FOLLOW_RANGE` = 30
- `STEP_HEIGHT` = .6
- `KNOCKBACK_RESISTANCE` = .6
- `ATTACK_KNOCKBACK` = 3.6

Callsites de `net.mcreator.borninchaosv.procedures.*Procedure.execute` observados no corpo da classe (offset por método):

- `baseTick@21` → `DecrepitSkeletonPriObnovlieniiTaktaSushchnostiProcedure.execute`.
- `tickDeath@47` → `ZombieBruiserdedProcedure.execute`.
- `lambda$init$0@28` → `ZombieBruiserPriProcedure.execute`.

Os nomes das procedures não provam seu comportamento. Não atribuir efeitos, dano, drops ou reset de modificadores a partir de seus nomes. Procedimentos e objetivos fechados abaixo; o predicado de spawn natural não equivale ao caminho de criação do host. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Fechamento N2 — consumidor exato

Artefato [16451331458](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48635007187/artifacts/16451331458), ZIP SHA-256 `c3c6c35bb6f14dbc6f4f94d3011c68f782e3c2c6d26c856319b31eae0e6ea8ab`, JAR CF8268280 conforme acima. Registry 2314–2353, MobCategory.MONSTER, sized(.9,2.5), trackingRange 65/updateInterval 3; registerAttributes 1027–1042. Construtor xpReward 16 e NoAI=false. `registerGoals` 4–22 MeleeAttackGoal prioridade 1 speed 1.1, followingTargetEvenIfNotSeen=false; Player prioridade 2, HurtByTarget com alertOthers prioridade 3, RestrictSunGoal prioridade 4, Villager prioridade 7; Player/Villager mustSee=false/mustReach=false. `ZombieBruiserEntity$1.canPerformAttack` 0–41 exige isTimeToAttack, distância quadrática estritamente <2.56 e visão; não escala com largura. O dano do ataque padrão Mob.doHurtTarget não é sobrescrito, ATTACK_DAMAGE e ATTACK_KNOCKBACK efetivos pela rota host/vanilla com gear; base não equivale a resultado final. `hurt` 0–18 rejeita DROWN, senão Monster.hurt. `baseTick` 0–28 chama super, DecrepitSkeletonPriObnovlieniiTaktaSushchnostiProcedure e refreshDimensions; a procedure 0–118 se entidade !=null, sky desde y+1, mundo Level/isDay, sem chuva/trovão/água ou fogo, servidor, solicita igniteForSeconds(5); no ramo sky e inWaterRainOrBubble limpa fogo. Não é dano direto do perfil, resistência a fogo e imunidades continuam no host. `tickDeath` 0–50 incrementa deathTime; no ==30 remove(KILLED), dropExperience(this), `ZombieBruiserdedProcedure.execute` 0–763: Math.random()<.2 e MAGGOTS_APPEARANCE, quatro tentativas de spawn MAGGOT por EntityType.spawn MOB_SUMMONED em ServerLevel, offsets 122,244,366,490; partículas e sons. Não copia atributos, gear ou marca ao maggot. NBT adicional Texture, sem owner/contador de mana próprios. `ZombieBruiserPriProcedure` 0–265 condiciona spawn natural por ZOMBIE_BRUISER_SPAWN, sky/brilho, exclusões de bioma, tags e dimensão; não confundir com o caminho de criação Invader, que não executa automaticamente esse predicado. Valor efetivo de gamerule depende do mundo; nenhuma alegação de configuração runtime.

Não transformar a operação de atributo em alteração do range fixo, da chance de morte ou do gamerule. Hooks mutadores NOT_VERIFIED; QA físico NOT_TESTED; NO_MUTATION / fail-closed.
