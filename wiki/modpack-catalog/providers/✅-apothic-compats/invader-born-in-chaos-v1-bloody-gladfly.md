# Invader Born In Chaos V1 Bloody Gladfly

**Estado:** ✅ contrato técnico estático N2 — perfil regular, melee, seleção, efeitos e fronteira de finalizeSpawn delimitados; Ancient condicionado. NO_MUTATION.

## Identidade e proveniência

Apothic Compats 0.2.4.2, `apothic_compats-0.2.4.2.jar`, CF 8483936, SHA-1 declarado `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; MC 1.21.1, NeoForge 21.1.250, Java 21. SHA-256 publisher `a03cabe9638a810f214865d1c4ab22651895fb14a2b408bf6f49008af8875930`; 1107 recursos data idênticos à fonte pinada; sem presumir paridade de código compilado. Born in Chaos 1.7.6, SHA-1 `73704f38ac368c03716f9cc8f537470d3b352fa2`, SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7`, [artefato 11190708455](https://github.com/Gustavaopere/Black-Arcana/actions/runs/36919074090/artifacts/11190708455). javap-registries.txt: BornInChaosV1ModEntities.<clinit> offset 2064 ID `bloody_gadfly`, MobCategory.MONSTER; registerAttributes offset 922 chamada `BloodyGadflyEntity.createAttributes()Lnet/minecraft/world/entity/ai/attributes/AttributeSupplier$Builder;`, seguida de EntityAttributeCreationEvent.put. Builder comprovado nos complementos.

## Perfis e parâmetros

### Regular

ID `apothic_compats:born_in_chaos_v1/bloody_gladfly`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/born_in_chaos_v1/bloody_gladfly.json) blob `e92a25f78d7f4b14834ac4ee9206da43d91de481`; codec `apotheosis:invader`, alvo `born_in_chaos_v1:bloody_gadfly`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"born_in_chaos_v1"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"dimensions":["minecraft:overworld"]},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]},"weights":{"frontier":{"quality":0.1,"weight":100},"ascent":{"quality":0.1,"weight":100},"summit":{"quality":0.1,"weight":100},"pinnacle":{"quality":0.1,"weight":100}}}`.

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

ZIP [16429980798](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48595759071/artifacts/16429980798), SHA-256 `028c395edb05d7747be3dc7e6598251ac20f8b44fc6d85490f12efb05788ea9a`; JAR CF 8268280 SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7` (hashes.txt). `javap -p -s -c -constants net.mcreator.borninchaosv.entity.BloodyGadflyEntity`: createAttributes inicia por Mob.createMobAttributes, depois adiciona bases explícitas (não valores efetivos):

- `MOVEMENT_SPEED` = .28
- `MAX_HEALTH` = 20
- `ARMOR` = .5
- `ATTACK_DAMAGE` = 3
- `FOLLOW_RANGE` = 20
- `STEP_HEIGHT` = 3
- `KNOCKBACK_RESISTANCE` = .4
- `ATTACK_KNOCKBACK` = .1

Callsites de `net.mcreator.borninchaosv.procedures.*Procedure.execute` observados no corpo da classe (offset por método):

- `finalizeSpawn@12` → `MaggotPriNachalnomPrizyvieSushchnostiProcedure.execute`.
- `baseTick@5` → `CorpseFlyappearanceProcedure.execute`.
- `lambda$init$0@28` → `GadflyPriProcedure.execute`.

Os nomes das procedures não provam seu comportamento. Não atribuir efeitos, dano, drops ou reset de modificadores a partir de seus nomes. Procedimentos e objetivos alcançados delimitados abaixo; o predicado de spawn natural não equivale ao caminho de criação do host. Contrato estático regular conforme fechamento abaixo; NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Fechamento N2 — Bloody Gadfly: seleção, queda e efeitos

[ZIP 16460836154](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48646622395/artifacts/16460836154), SHA-256 `9a10bea9eeef1f0db5373b05d91449d60ced8009d8faaced3c0ead82e9ef488b`, hashes.txt target conforme identidade, conferidos. Nome de ficha preservado; classe alvo é BloodyGadflyEntity, não GladflyEntity. Registry/ID conforme identidade.
- registerGoals 4–199: melee1 speed1 following=false, HurtByTarget2 alertOthers, WaterAvoidingRandomStroll3 speed.8, AvoidEntityGoal4 Spider e 5 CaveSpider ambos range12 speed1/1.2, Float6, Player target7, Cow8 e Horse9; todos os NearestAttackableTargetGoal locais usam mustSee=false/mustReach=false. $1.canPerformAttack 0–59 exige isTimeToAttack, distanceToSqr<selfWidth²+targetWidth e LoS; literal dimensional misto. Sem override doHurtTarget: rota efetiva vanilla, não garantia de dano aceito.
- Cow/Horse $2/$3 canUse/canContinueToUse 40–60: super && GadflyAttackConditionProcedure.execute(self). Procedure 0–31 retorna false se null ou LivingEntity com REGENERATION; true nos demais. O efeito é testado no próprio Gadfly, não na vaca/cavalo. Não extrapolar a Player/retaliação.
- hurt 0–30 rejeita FALL e CACTUS; outros seguem Monster.hurt. baseTick chama super, CorpseFlyappearanceProcedure e refreshDimensions. Procedure 0–47 aplica SLOW_FALLING duração20 amp2 ambient=false visible=false em LivingEntity servidor, ignora retorno addEffect. Não se confunde com dano ou velocidade efetiva. finalizeSpawn chama super e MaggotPriNachalnomPrizyvieSushchnostiProcedure, que solicita DAMAGE_RESISTANCE20 amp5 e BLOCK_BREAK20 amp0, ambos ambient/visible false no servidor. A rota createBoss do host não chama finalizeSpawn; não presumir esses dois efeitos naturais no invader. Não se certifica consumidor independente de BLOCK_BREAK do mod alvo.
- GadflyPriProcedure: gamerule BLOODY_GADFLY_SPAWN (literal bloodyGadflySpawn, SPAWNING, default registrado true clinit345–357); céu y+1 e brilho<=4 ou sem céu e brilho<=0; OVERWORLD e uma entre tags minecraft:is_river, minecraft:has_structure/swamp_hut, minecraft:is_beach, minecraft:is_swamp, IDs beach, river, mangrove_swamp. Spawn placement ON_GROUND/MOTION_BLOCKING_NO_LEAVES REPLACE. Não confundir predicado natural com seleção do host nem presumir biomas carregados.
- NBT Texture, getDefaultDimensions super.scale(1), tickDeath==20 remove KILLED/dropExperience. Sem cópia de marks nem mutação de atributos/owner/gear no corpo causal local. Custo/tier/cooldown host; sem mana. Ancient ausente, QA NOT_TESTED, hook NOT_VERIFIED, NO_MUTATION.
