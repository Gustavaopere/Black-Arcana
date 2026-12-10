# Invader Born In Chaos V1 Krampus Henchman

**Estado:** ✅ contrato técnico estático N2 — perfil regular, melee, resistência, estado e fronteira de spawn delimitados; NO_MUTATION.

## Identidade e proveniência

Apothic Compats 0.2.4.2, `apothic_compats-0.2.4.2.jar`, CF 8483936, SHA-1 declarado `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; MC 1.21.1, NeoForge 21.1.250, Java 21. SHA-256 publisher a03cabe9638a810f214865d1c4ab22651895fb14a2b408bf6f49008af8875930, 1107 recursos data idênticos ao source pinado (ver [inventário](SOURCE-ROSTER-0.2.4.2.md)); sem paridade de código compilado ou arquivo instalado presumida. Born in Chaos 1.7.6, SHA-1 `73704f38ac368c03716f9cc8f537470d3b352fa2`, SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7`, [artefato 11190708455](https://github.com/Gustavaopere/Black-Arcana/actions/runs/36919074090/artifacts/11190708455). javap-registries.txt: BornInChaosV1ModEntities.<clinit> offset 4002 ID `krampus_henchman`, MobCategory.MONSTER; registerAttributes offset 1568 chamada `KrampusHenchmanEntity.createAttributes()Lnet/minecraft/world/entity/ai/attributes/AttributeSupplier$Builder;`, seguida de EntityAttributeCreationEvent.put. Não comprova conteúdo do builder.

## Perfis e parâmetros

### Regular

ID `apothic_compats:born_in_chaos_v1/krampus_henchman`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/born_in_chaos_v1/krampus_henchman.json) blob `428b8aa7e5674788e86827b37d777bc6177d0b22`; codec `apotheosis:invader`, alvo `born_in_chaos_v1:krampus_henchman`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"born_in_chaos_v1"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"dimensions":["minecraft:overworld"]},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]},"weights":{"ascent":{"quality":0.1,"weight":100},"summit":{"quality":0.1,"weight":100},"pinnacle":{"quality":0.1,"weight":100}}}`.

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

[Evidência compartilhada](EVIDENCE-INVADERS-0.2.4.2.md) fixa host/Placebo e consumidores. Registry, builder e consumidores exatos comprovados pelos complementos. Ancient Reforging ausente. NO_MUTATION, fail-closed, sem hook ou QA físico.

## Evidência residual — bases do target e fronteiras de procedures (10/12/2026)

ZIP [16429980798](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48595759071/artifacts/16429980798), SHA-256 `028c395edb05d7747be3dc7e6598251ac20f8b44fc6d85490f12efb05788ea9a`; JAR CF 8268280 SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7` (hashes.txt). `javap -p -s -c -constants net.mcreator.borninchaosv.entity.KrampusHenchmanEntity`: createAttributes inicia por Mob.createMobAttributes, depois adiciona bases explícitas (não valores efetivos):

- `MOVEMENT_SPEED` = .29
- `MAX_HEALTH` = 30
- `ARMOR` = 5
- `ATTACK_DAMAGE` = 4
- `FOLLOW_RANGE` = 32
- `STEP_HEIGHT` = .8
- `KNOCKBACK_RESISTANCE` = .2
- `ATTACK_KNOCKBACK` = .6

Callsites de `net.mcreator.borninchaosv.procedures.*Procedure.execute` observados no corpo da classe (offset por método):

- `finalizeSpawn@13` → `KrampusHenchmanPriNachalnomPrizyvieSushchnostiProcedure.execute`.
- `baseTick@5` → `KrampusHenchmanPriObnovlieniiTikaSushchnostiProcedure.execute`.
- `lambda$init$0@28` → `KrampusSpawnProProcedure.execute`.

Os corpos das procedures e objetivos foram delimitados no complemento abaixo. O predicado de spawn natural não equivale ao caminho de criação do host.

## Fechamento — ataque, aparência e spawn

[ZIP 16460329718](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48653610143/artifacts/16460329718), SHA-256 189408efa8aefa4e318da2c23fad07ceafad9690f09cbcd57e90286dd2ca71d8 recalculado; hashes.txt confirma CF8268280 acima. `javap -p -s -c -constants` das classes KrampusHenchmanEntity, KrampusHenchmanEntity$1 e três procedures listadas.

- Registry 4002–4041: MONSTER, .8 × 1.6, tracking 90/update 3. registerGoals 0–144: melee prioridade 1 speed 1.2, longMemory=false; PanicGoal 2 speed 1.2, HurtByTarget alertOthers 3, stroll 4 speed .8, look 5, float 6, Player target 7 mustSee=false/mustReach=false. $1.canPerformAttack(LivingEntity)Z exige isTimeToAttack, distância quadrática estrita <1.69 (1.3 blocos) e LoS. Ataque delegado ao Mob sem override próprio; consumo de ATTACK_DAMAGE efetivo e knockback conforme fronteira vanilla host, não dano final garantido. hurt 0–52 retorna false para FALL, DROWN, WITHER/WITHER_SKULL antes de Monster.hurt. Não equivale a invulnerabilidade universal.
- finalizeSpawn 0–18 chama super e procedure; esta solicita no servidor DAMAGE_RESISTANCE e BLOCK_BREAK (40 ticks, amp4, ambient/visible=false), mais partículas. Host Invader.createBoss não chama finalizeSpawn; não presumir esses efeitos iniciais no invader stock. baseTick 0–12 executa super, procedure, refreshDimensions. KrampusHenchmanPriObnovlieniiTikaSushchnostiProcedure.execute(Entity)V 5–25 remove BONE_CHILLING; se simultaneamente DAMAGE_RESISTANCE e BLOCK_BREAK (25–66), lê persistentData appearance (double), se zero grava 1, senão subtrai 1; quando resultado zero, setAnimation("appearance") e remove ambos os efeitos (116–185). Sem guarda de lado explícita nesse corpo. Não confundir com nova aplicação de efeito; no perfil regular a FIRE_RESISTANCE não é DAMAGE_RESISTANCE. Nenhuma promoção de comportamento downstream de BLOCK_BREAK em contextos externos; este perfil não o produz pelo caminho host. NBT adicional Texture, appearance em persistentData NeoForgeData separado; tickDeath 0–31 remove KILLED e dropExperience quando deathTime ==20, sem procedure adicional. Não inferir resultado de loot/XP.
- KrampusSpawnProProcedure.execute(LevelAccessor,DDD)Z 0–313: dayTime>=228400, sky y+1 com brilho <=4 OU sem sky com brilho <=0, exclui deep_dark/mushroom_fields, gamerule KRAMPUS_SPAWN true, dimensão Overworld, biome tag minecraft:is_overworld ou terralith:all_terralith_biomes, temperatura base ×100 <=.15 (literal, não corrigir para .15°C nem inferir configuração). Predicado da rota natural não é requisito extra presumido do host.

Escopo regular N2: modificadores, targeting, custos/chance/tier/cooldown, dano vanilla, estado e efeitos da rota autônoma delimitados; não extrapolar para efeitos de spawn externo. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
