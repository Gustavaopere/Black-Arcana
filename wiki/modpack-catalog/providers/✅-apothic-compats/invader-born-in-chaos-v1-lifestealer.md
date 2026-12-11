# Invader Born In Chaos V1 Lifestealer

**Estado:** ✅ N2 estático — perfil regular; Ancient condicionado; bases, consumidores, transformação, descarte e alteração de bloco delimitados. NO_MUTATION; hook/QA não verificados.

## Identidade e proveniência

Apothic Compats 0.2.4.2, `apothic_compats-0.2.4.2.jar`, CF 8483936, SHA-1 declarado `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; MC 1.21.1, NeoForge 21.1.250, Java 21. SHA-256 publisher `a03cabe9638a810f214865d1c4ab22651895fb14a2b408bf6f49008af8875930`, SHA-1 correspondente à modlist e 1107/1107 recursos data idênticos à revisão pinada (artefato 16452016617); execução local não observada. Born in Chaos 1.7.6, SHA-1 `73704f38ac368c03716f9cc8f537470d3b352fa2`, SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7`, [artefato 11190708455](https://github.com/Gustavaopere/Black-Arcana/actions/runs/36919074090/artifacts/11190708455). javap-registries.txt: BornInChaosV1ModEntities.<clinit> offset 3566 ID `lifestealer`, MobCategory.MONSTER; registerAttributes offset 1378 chamada `LifestealerEntity.createAttributes()Lnet/minecraft/world/entity/ai/attributes/AttributeSupplier$Builder;`, seguida de EntityAttributeCreationEvent.put. Builder e consumidores comprovados abaixo.

## Perfis e parâmetros

### Regular

ID `apothic_compats:born_in_chaos_v1/lifestealer`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/born_in_chaos_v1/lifestealer.json) blob `a3d40c4ad22563d64d1cfde68d71214b9657e66c`; codec `apotheosis:invader`, alvo `born_in_chaos_v1:lifestealer`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"born_in_chaos_v1"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"dimensions":["minecraft:overworld"]},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]},"weights":{"summit":{"quality":0.1,"weight":100},"pinnacle":{"quality":0.1,"weight":100}}}`.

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

ID `apothic_compats:born_in_chaos_v1/ancient/lifestealer`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/born_in_chaos_v1/ancient/lifestealer.json) blob `b89d81ecd627d6f34be92074ac020ec07366271f`; codec `apotheosis:invader`, alvo `born_in_chaos_v1:lifestealer`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"born_in_chaos_v1"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"dimensions":["minecraft:overworld"]},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]},"weights":{"pinnacle":{"quality":0.1,"weight":10}}}`.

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

ApothMobEvents.trySpawnInvader → InvaderRegistry/Constraints/TieredWeights → Invader.createBoss/initBoss → ChancedEffectInstance.create/RandomAttributeModifier.apply → BasicBossData.applyGearSet → LootController/NBT/bonus loot. NATURAL/CHUNK_GENERATION de Monster original, jogador, cooldown, chance/superfície por dimensão e checks spawn do host; seleção por ID, createBoss converte para Mob. Peso max(0,weight+Math.round(luck*quality)), tier omitido zero, raridade restrita às chaves stats. AABB declarada não é hitbox real. StepFunction default .01, modificador permanente apenas se atributo presente, chance de efeito default 1, amplifier zero-based, duração 6000 para Creeper e Integer.MAX_VALUE demais. Marcas apoth.boss/raridade, saúde max, gear/bonus loot host; sem mana/charges próprios. Bases e consumidores delimitados abaixo; dano/loot/spawn final em execução não inferido.

## Interoperabilidade e validação

[Evidência compartilhada](EVIDENCE-INVADERS-0.2.4.2.md) fixa host/Placebo e consumidores. Registry exato comprovado; bytecode do createAttributes e fronteiras causais internas documentados abaixo. Ancient Reforging ausente. NO_MUTATION, fail-closed, sem hook ou QA físico.

## Evidência residual — bases do target e fronteiras de procedures (10/12/2026)

ZIP [16429980798](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48595759071/artifacts/16429980798), SHA-256 `028c395edb05d7747be3dc7e6598251ac20f8b44fc6d85490f12efb05788ea9a`; JAR CF 8268280 SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7` (hashes.txt). `javap -p -s -c -constants net.mcreator.borninchaosv.entity.LifestealerEntity`: createAttributes inicia por Mob.createMobAttributes, depois adiciona bases explícitas (não valores efetivos):

- `MOVEMENT_SPEED` = .26
- `MAX_HEALTH` = 100
- `ARMOR` = 16
- `ATTACK_DAMAGE` = 7
- `FOLLOW_RANGE` = 30
- `STEP_HEIGHT` = 2
- `KNOCKBACK_RESISTANCE` = .9
- `ATTACK_KNOCKBACK` = 1.5

Callsites de `net.mcreator.borninchaosv.procedures.*Procedure.execute` observados no corpo da classe (offset por método):

- `baseTick@21` → `LifestealerPriObnovlieniiTikaSushchnostiProcedure.execute`.
- `lambda$init$0@28` → `LifestealerSpawnProProcedure.execute`.

Os nomes das procedures não provam seu comportamento. Não atribuir efeitos, dano, drops ou reset de modificadores a partir de seus nomes. Corpos dos procedimentos e objetivos alcançados verificados no complemento abaixo; o predicado de spawn natural não equivale ao caminho de criação do host. Certificado estático do perfil regular; NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Consumidores exatos e fronteiras (N2)

[ZIP 16451331458](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48635007187/artifacts/16451331458), SHA-256 `c3c6c35bb6f14dbc6f4f94d3011c68f782e3c2c6d26c856319b31eae0e6ea8ab`, conferido com hashes.txt do JAR CF 8268280 acima. Disassembly `javap -p -s -c -constants`: `BornInChaosV1ModEntities.<clinit>` 3566–3608 registra MONSTER, .9 × 2.6, fireImmune, tracking 100/update 3; 3611–3653 registra `lifestealer_true_form` distinto. Builder 1369–1384, true form 1397–1403. Construtor Monster: xpReward 0, noAI=false. `registerGoals`: melee prioridade 1 speed 1.2, followingTargetEvenIfNotSeen=false; HurtByTarget alertOthers prioridade 2; Player prioridade 6 mustSee=false/mustReach=false; stroll .8; look Player 100 prioridade 7 (não aquisição). `LifestealerEntity$1.canPerformAttack(LivingEntity)Z` 0–41: isTimeToAttack, distância quadrática estritamente <1.96 e LoS. Sem override de doHurtTarget: atributos efetivos de ataque/knockback pela rota Mob vanilla; limite de distância não lê escala. `hurt(DamageSource,float)Z` 0–112 rejeita IN_FIRE, AbstractArrow direto, FALL, CACTUS, DROWN, LIGHTNING_BOLT, TRIDENT, WITHER e WITHER_SKULL; demais delegados a Monster.hurt. Dimensão via super escala 1. NBT adicional Texture; demais estados herdados. `tickDeath` incrementa deathTime, ==20 remove(KILLED) e dropExperience(this); não confundir com descarte da transformação.

`LifestealerPriObnovlieniiTikaSushchnostiProcedure.execute(LevelAccessor,DDD,Entity)V` 0–443: null retorna; partícula DARKMATTER no ServerLevel; 51–102 compara getHealth < getMaxHealth efetivo. 105–189, ServerLevel, tenta spawn de `LIFESTEALER_TRUE_FORM` em BlockPos.containing(x,y,z), MOB_SUMMONED; se não nulo copia somente orientação (yaw/body/head/pitch). 189–205 descarta original no lado não cliente, independentemente do sucesso do spawn; nenhum caminho explícito copia marcas apoth.boss/raridade, gear, atributos, HP ou owner. Não propagar certificado à entidade nova nem presumir loot por descarte. 296–443: AIR na posição e WATER/KELP_PLANT/SEAGRASS/TALL_SEAGRASS abaixo → setBlock do default state de DARK_ICE abaixo, flags 3, retorno descartado; sem guard de lado/gamerule explícito nesse ramo e sem escalonamento por atributo. Efeito sobre bloco e resultado de spawn são tentativas, não sucesso garantido. Nenhuma implementação de mutação pelo catálogo.

`LifestealerSpawnProProcedure.execute(LevelAccessor,DDD)Z` 0–277: dayTime >=228400; sky y+1 e raw brightness <=4 OU sem sky e raw brightness <=0; exclui deep_dark e mushroom_fields, exige gamerule LIFESTEALER_SPAWN, OVERWORLD (fallback Overworld fora Level/WorldGenLevel) e tag minecraft:is_overworld ou terralith:all_terralith_biomes. Registro ON_GROUND/MOTION_BLOCKING_NO_LEAVES/REPLACE. Predicado natural não equivale ao caminho substitutivo Invader; não afirmar que host aplica esse predicado ou finalizeSpawn. Gamerule/config efetivos não observados. Custo host chance/tier/cooldown, sem mana própria. Ancient condicionado, NO_MUTATION, hook NOT_VERIFIED, QA NOT_TESTED.
