# Invader Born In Chaos V1 Zombie Lumberjack

**Estado:** ✅ contrato técnico estático N2 — perfil regular, atributos, melee, clima, spawn natural e morte delimitados; Ancient condicionado. NO_MUTATION.

## Identidade e proveniência

Apothic Compats 0.2.4.2, `apothic_compats-0.2.4.2.jar`, CF 8483936, SHA-1 declarado `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; MC 1.21.1, NeoForge 21.1.250, Java 21. SHA-256 publisher `a03cabe9638a810f214865d1c4ab22651895fb14a2b408bf6f49008af8875930`; 1107 recursos data idênticos à fonte pinada; sem presumir paridade de código compilado. Born in Chaos 1.7.6, SHA-1 `73704f38ac368c03716f9cc8f537470d3b352fa2`, SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7`, [artefato 11190708455](https://github.com/Gustavaopere/Black-Arcana/actions/runs/36919074090/artifacts/11190708455). javap-registries.txt: BornInChaosV1ModEntities.<clinit> offset 3095 ID `zombie_lumberjack`, MobCategory.MONSTER; registerAttributes offset 1226 chamada `ZombieLumberjackEntity.createAttributes()Lnet/minecraft/world/entity/ai/attributes/AttributeSupplier$Builder;`, seguida de EntityAttributeCreationEvent.put. Não comprova conteúdo do builder.

## Perfis e parâmetros

### Regular

ID `apothic_compats:born_in_chaos_v1/zombie_lumberjack`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/born_in_chaos_v1/zombie_lumberjack.json) blob `67ed886cb60f28aaf5c3b71db4a38cd13ba0deea`; codec `apotheosis:invader`, alvo `born_in_chaos_v1:zombie_lumberjack`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"born_in_chaos_v1"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"dimensions":["minecraft:overworld"]},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]},"weights":{"ascent":{"quality":0.1,"weight":100},"summit":{"quality":0.1,"weight":100},"pinnacle":{"quality":0.1,"weight":100}}}`.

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

## Ativação, causalidade, custos e estado

ApothMobEvents.trySpawnInvader → InvaderRegistry/Constraints/TieredWeights → Invader.createBoss/initBoss → ChancedEffectInstance.create/RandomAttributeModifier.apply → BasicBossData.applyGearSet → LootController/NBT/bonus loot. NATURAL/CHUNK_GENERATION de Monster original, jogador, cooldown, chance/superfície por dimensão e checks spawn do host; seleção por ID, createBoss converte para Mob. Peso max(0,weight+Math.round(luck*quality)), tier omitido zero, raridade restrita às chaves stats. AABB declarada não é hitbox real. StepFunction default .01, modificador permanente apenas se atributo presente, chance de efeito default 1, amplifier zero-based, duração 6000 para Creeper e Integer.MAX_VALUE demais. Marcas apoth.boss/raridade, saúde max, gear/bonus loot host; sem mana/charges próprios. IA, owner, bases, estado persistente e dano/loot/spawn final não inferidos.

## Interoperabilidade e validação

[Evidência compartilhada](EVIDENCE-INVADERS-0.2.4.2.md) fixa host/Placebo e consumidores. Registry, builder e fronteiras causais comprovados nos complementos. Ancient Reforging ausente. NO_MUTATION, fail-closed, sem hook ou QA físico.

## Evidência residual — bases do target e fronteiras de procedures (10/12/2026)

ZIP [16429980798](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48595759071/artifacts/16429980798), SHA-256 `028c395edb05d7747be3dc7e6598251ac20f8b44fc6d85490f12efb05788ea9a`; JAR CF 8268280 SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7` (hashes.txt). `javap -p -s -c -constants net.mcreator.borninchaosv.entity.ZombieLumberjackEntity`: createAttributes inicia por Mob.createMobAttributes, depois adiciona bases explícitas (não valores efetivos):

- `MOVEMENT_SPEED` = .2
- `MAX_HEALTH` = 25
- `ARMOR` = 4
- `ATTACK_DAMAGE` = 9
- `FOLLOW_RANGE` = 35
- `STEP_HEIGHT` = .6
- `KNOCKBACK_RESISTANCE` = .1
- `ATTACK_KNOCKBACK` = .3

Callsites de `net.mcreator.borninchaosv.procedures.*Procedure.execute` observados no corpo da classe (offset por método):

- `baseTick@21` → `DecrepitSkeletonPriObnovlieniiTaktaSushchnostiProcedure.execute`.
- `tickDeath@47` → `DoorKnightDeathTimeIsReachedProcedure.execute`.
- `lambda$init$1@28` → `ZombielumberjackpriProcedure.execute`.

Os nomes das procedures não provam seu comportamento. Não atribuir efeitos, dano, drops ou reset de modificadores a partir de seus nomes. Procedimentos e objetivos alcançados delimitados nos complementos; o predicado de spawn natural não equivale ao caminho de criação do host. Contrato estático regular conforme fechamento abaixo; NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Complemento — alcance, sol, morte e predicado natural

[ZIP 16451331458](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48635007187/artifacts/16451331458), SHA-256 `c3c6c35bb6f14dbc6f4f94d3011c68f782e3c2c6d26c856319b31eae0e6ea8ab`; hashes target 1.7.6 conferidos. ZombieLumberjackEntity, inner $1/$2, DecrepitSkeletonPriObnovlieniiTaktaSushchnostiProcedure, DoorKnightDeathTimeIsReachedProcedure, ZombielumberjackpriProcedure.
- Melee prioridade1 speed1.1 following=false; Player target2 mustSee=false/mustReach=false; retaliação3 alertOthers, BreakDoor4 predicado difficulty true, RestrictSun5. $1.canPerformAttack 0–59 isTimeToAttack && distanceToSqr < selfWidth*selfWidth + targetWidth && LoS. Preservar literal de unidades mistas. Sem override direto do ataque, rota efetiva vanilla, sem garantir dano aceito. hurt rejeita DROWN, senão Monster.hurt. NBT Texture, XP9, refreshDimensions.
- baseTick chama solar procedure: null retorna; céu visível em y+1, Level daytime, !raining, !thundering, !inWaterRainOrBubble, !onFire, !client => igniteForSeconds(5). Céu visível e inWaterRainOrBubble limpa fogo (sem guard de lado explícito nesse ramo). tickDeath==20 remove KILLED, dropExperience e DoorKnightDeathTimeIsReachedProcedure; MAGGOTS_APPEARANCE e Math.random<.2 levam a duas tentativas MAGGOT MOB_SUMMONED em ServerLevel, sem copiar marcas.
- Predicado natural: ZOMBIE_LUMBERJACK_SPAWN, céu brilho<=4 ou sem céu brilho<=0; exclui deep_dark/mushroom_fields; dimensão OVERWORLD e tags minecraft:is_forest OU minecraft:is_taiga. Não equivale ao createBoss host. RestrictSun $2 ainda chama RainPProcedure.execute(LevelAccessor) em canUse/canContinue após super, corpo comprovado abaixo.

## Fechamento N2 — clima e RestrictSun

[ZIP 16460836154](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48646622395/artifacts/16460836154), SHA-256 `9a10bea9eeef1f0db5373b05d91449d60ced8009d8faaced3c0ead82e9ef488b`, hashes.txt target SHA-1 `73704f38ac368c03716f9cc8f537470d3b352fa2`, SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7` conferidos. RainPProcedure.execute(LevelAccessor)Z offsets0–31: retorna !getLevelData().isThundering() && !getLevelData().isRaining(), sem outro parâmetro. ZombieLumberjackEntity$2.canUse e canContinueToUse 40–60 fazem short-circuit super.RestrictSunGoal && RainPProcedure.execute(level) nos dois casos. Não confundir com imunidade solar; ignite/clearFire e spawn/morte seguem os consumidores já delimitados. Sem mutar clima, score, owner, loot, gear ou marks; dano efetivo vanilla não equivale a resultado aceito; host mantém autoridade de spawn/atributos/cooldown. Ancient ausente; NO_MUTATION, hook NOT_VERIFIED, QA NOT_TESTED.
