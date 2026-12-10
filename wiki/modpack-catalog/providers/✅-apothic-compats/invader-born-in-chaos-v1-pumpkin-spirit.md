# Invader Born In Chaos V1 Pumpkin Spirit

**Estado:** ✅ N2 estático — perfil regular, bases, consumidores, interação e transformação delimitados. NO_MUTATION; hook/QA não verificados.

## Identidade e proveniência

Apothic Compats 0.2.4.2, `apothic_compats-0.2.4.2.jar`, CF 8483936, SHA-1 declarado `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; MC 1.21.1, NeoForge 21.1.250, Java 21. SHA-256 publisher `a03cabe9638a810f214865d1c4ab22651895fb14a2b408bf6f49008af8875930`, SHA-1 correspondente à modlist e 1107/1107 recursos data idênticos à revisão pinada (artefato 16452016617); execução local não observada. Born in Chaos 1.7.6, SHA-1 `73704f38ac368c03716f9cc8f537470d3b352fa2`, SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7`, [artefato 11190708455](https://github.com/Gustavaopere/Black-Arcana/actions/runs/36919074090/artifacts/11190708455). javap-registries.txt: BornInChaosV1ModEntities.<clinit> offset 519 ID `pumpkin_spirit`, MobCategory.MONSTER; registerAttributes offset 238 chamada `PumpkinSpiritEntity.createAttributes()Lnet/minecraft/world/entity/ai/attributes/AttributeSupplier$Builder;`, seguida de EntityAttributeCreationEvent.put. Builder e consumidores comprovados abaixo.

## Perfis e parâmetros

### Regular

ID `apothic_compats:born_in_chaos_v1/pumpkin_spirit`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/born_in_chaos_v1/pumpkin_spirit.json) blob `0993e51ce1761e3226e35da9d181bf146356b76c`; codec `apotheosis:invader`, alvo `born_in_chaos_v1:pumpkin_spirit`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"born_in_chaos_v1"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"dimensions":["minecraft:overworld"]},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]},"weights":{"ascent":{"quality":0.1,"weight":100},"summit":{"quality":0.1,"weight":100},"pinnacle":{"quality":0.1,"weight":100}}}`.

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

ApothMobEvents.trySpawnInvader → InvaderRegistry/Constraints/TieredWeights → Invader.createBoss/initBoss → ChancedEffectInstance.create/RandomAttributeModifier.apply → BasicBossData.applyGearSet → LootController/NBT/bonus loot. NATURAL/CHUNK_GENERATION de Monster original, jogador, cooldown, chance/superfície por dimensão e checks spawn do host; seleção por ID, createBoss converte para Mob. Peso max(0,weight+Math.round(luck*quality)), tier omitido zero, raridade restrita às chaves stats. AABB declarada não é hitbox real. StepFunction default .01, modificador permanente apenas se atributo presente, chance de efeito default 1, amplifier zero-based, duração 6000 para Creeper e Integer.MAX_VALUE demais. Marcas apoth.boss/raridade, saúde max, gear/bonus loot host; sem mana/charges próprios. Bases, IA e estado delimitados abaixo; dano/loot/spawn final em execução não inferido.

## Interoperabilidade e validação

[Evidência compartilhada](EVIDENCE-INVADERS-0.2.4.2.md) fixa host/Placebo e consumidores. Registry exato comprovado; bytecode do createAttributes e fronteiras causais internas documentados abaixo. Ancient Reforging ausente. NO_MUTATION, fail-closed, sem hook ou QA físico.

## Evidência residual — bases do target e fronteiras de procedures (10/12/2026)

ZIP [16429980798](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48595759071/artifacts/16429980798), SHA-256 `028c395edb05d7747be3dc7e6598251ac20f8b44fc6d85490f12efb05788ea9a`; JAR CF 8268280 SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7` (hashes.txt). `javap -p -s -c -constants net.mcreator.borninchaosv.entity.PumpkinSpiritEntity`: createAttributes inicia por Mob.createMobAttributes, depois adiciona bases explícitas (não valores efetivos):

- `MOVEMENT_SPEED` = .22
- `MAX_HEALTH` = 66
- `ARMOR` = 12
- `ATTACK_DAMAGE` = 13
- `FOLLOW_RANGE` = 16
- `STEP_HEIGHT` = .6
- `KNOCKBACK_RESISTANCE` = .9
- `ATTACK_KNOCKBACK` = 2

Callsites de `net.mcreator.borninchaosv.procedures.*Procedure.execute` observados no corpo da classe (offset por método):

- `mobInteract@63` → `PumpkinSpiritPriShchielchkiePKMPoSushchnostiProcedure.execute`.
- `baseTick@21` → `PumpkinSpiritPriObnovlieniiTaktaSushchnostiProcedure.execute`.

Os nomes das procedures não provam seu comportamento. Não atribuir efeitos, dano, drops ou reset de modificadores a partir de seus nomes. Corpos dos procedimentos e objetivos alcançados verificados no complemento abaixo. Certificado estático do perfil regular; NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Consumidores exatos e fronteiras (N2)

[ZIP 16451331458](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48635007187/artifacts/16451331458), SHA-256 `c3c6c35bb6f14dbc6f4f94d3011c68f782e3c2c6d26c856319b31eae0e6ea8ab`, conferido; JAR CF 8268280 acima. Disassembly `javap -p -s -c -constants`. `BornInChaosV1ModEntities.<clinit>` 519–558 registra MONSTER, .8 × 3, tracking 90/update 3, recebe velocity updates; classe `PumpkinSpiritEntity` estende Animal, não Monster, apesar da categoria. Host verifica Monster ORIGINAL e converte o target em Mob; não impor filtro de classe Monster ao target. Construtor xpReward 6, noAI=false, setPersistenceRequired; removeWhenFarAway retorna false. `registerGoals` 4–124: melee prioridade 1 speed 1.1, followingTargetEvenIfNotSeen=false; WaterAvoidingRandomStrollGoal .8 prioridade 2; HurtByTarget alertOthers prioridade 3; look aleatório 4; Float 5; NearestAttackableTargetGoal Monster prioridade 6 mustSee=false/mustReach=false (não Player indiscriminadamente). `$1.canPerformAttack(LivingEntity)Z` 0–41: isTimeToAttack, distância quadrática <4.0 e LoS. Sem override de doHurtTarget; atributo efetivo ATTACK_DAMAGE/ATTACK_KNOCKBACK consumido pela rota Mob, não pela distância fixa. `hurt` 0–30 rejeita CACTUS/DROWN; demais Animal.hurt. NBT adicional Texture, persistência herdada. tickDeath ==20 remove(KILLED) e dropExperience(this), distinto de descarte. `init` retorna sem registrar predicado próprio; não inferir spawn natural. `isFood` lista vazia, portanto não habilita reprodução vanilla por alimento; `getBreedOffspring` 0–36 cria mesmo tipo e chama finalizeSpawn BREEDING se invocado, sem cópia explícita de marcas. Não presumir reprodução espontânea.

`mobInteract(Player,InteractionHand)` 0–68 chama Animal.mobInteract, descarta resultado, invoca `PumpkinSpiritPriShchielchkiePKMPoSushchnostiProcedure.execute(LevelAccessor,DDD,Entity,Entity)V` e retorna sidedSuccess. Procedure 0–277: null retorna; Player e item MAIN HAND exatamente HAY_BLOCK; shrink(1) 57–84 sem teste creative/side explícito; cooldown do item 20 ticks 89–138, sem teste de cooldown próprio; aplica HEAL (duração 20, amplifier 0, ambient=false/visible=false) no target LivingEntity não cliente 141–187, ignora retorno addEffect, sem escala explícita por atributo; som azalea. Não prometer quantidade efetiva de cura (aceitação e efeito instantâneo vanilla), não confundir com isFood/reprodução, nem owner/tame. Custo de interação um fardo, não mana; invader spawn tem chance/tier/cooldown host.

`baseTick` chama Animal.baseTick, procedure 21, refreshDimensions. `PumpkinSpiritPriObnovlieniiTaktaSushchnostiProcedure.execute(LevelAccessor,DDD,Entity)V` 0–250: lado não cliente e isOnFire; ServerLevel tenta spawn `SEARED_SPIRIT_NOT_DESPAWN` MOB_SUMMONED na posição de bloco; se não nulo copia somente yaw/body/head/pitch; 107–123 descarta original no lado não cliente independentemente de spawn. Registry distinto 1893–1935, MONSTER fireImmune. Nenhuma cópia explícita de HP, owner, gear, marcas apoth.boss/raridade ou modificadores; não propagar certificado nem presumir loot por descarte. Som e 10 partículas LAVA. Fire Resistance do perfil não equivale a impedir isOnFire. Sem QA físico, mutação ou hook verificado.
