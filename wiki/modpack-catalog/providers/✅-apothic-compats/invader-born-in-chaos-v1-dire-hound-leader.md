# Invader Born In Chaos V1 Dire Hound Leader

**Estado:** ✅ contrato técnico estático N2 certificado — perfil regular; Ancient condicionado à dependência opcional ausente da modlist. NO_MUTATION; hook/QA não verificados.

## Identidade e proveniência

Apothic Compats 0.2.4.2, `apothic_compats-0.2.4.2.jar`, CF 8483936, SHA-1 declarado `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; MC 1.21.1, NeoForge 21.1.250, Java 21. SHA-256/paridade binária do addon não comprovados. Born in Chaos 1.7.6, SHA-1 `73704f38ac368c03716f9cc8f537470d3b352fa2`, SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7`, [artefato 11190708455](https://github.com/Gustavaopere/Black-Arcana/actions/runs/36919074090/artifacts/11190708455). javap-registries.txt: BornInChaosV1ModEntities.<clinit> offset 1938 ID `dire_hound_leader`, MobCategory.MONSTER; registerAttributes offset 865 chamada `DireHoundLeaderEntity.createAttributes()Lnet/minecraft/world/entity/ai/attributes/AttributeSupplier$Builder;`, seguida de EntityAttributeCreationEvent.put. Não comprova conteúdo do builder.

## Perfis e parâmetros

### Regular

ID `apothic_compats:born_in_chaos_v1/dire_hound_leader`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/born_in_chaos_v1/dire_hound_leader.json) blob `a62e6b711eba55a7eb03e69066d8d26bcfb33915`; codec `apotheosis:invader`, alvo `born_in_chaos_v1:dire_hound_leader`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"born_in_chaos_v1"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"dimensions":["minecraft:overworld"]},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]},"weights":{"ascent":{"quality":0.1,"weight":100},"summit":{"quality":0.1,"weight":100},"pinnacle":{"quality":0.1,"weight":100}}}`.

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

ID `apothic_compats:born_in_chaos_v1/ancient/dire_hound_leader`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/born_in_chaos_v1/ancient/dire_hound_leader.json) blob `26a85a2334288a3a501dde19dad05c7ee9f0ba2d`; codec `apotheosis:invader`, alvo `born_in_chaos_v1:dire_hound_leader`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"born_in_chaos_v1"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"dimensions":["minecraft:overworld"]},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]},"weights":{"pinnacle":{"quality":0.1,"weight":10}}}`.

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

ApothMobEvents.trySpawnInvader → InvaderRegistry/Constraints/TieredWeights → Invader.createBoss/initBoss → ChancedEffectInstance.create/RandomAttributeModifier.apply → BasicBossData.applyGearSet → LootController/NBT/bonus loot. NATURAL/CHUNK_GENERATION de Monster original, jogador, cooldown, chance/superfície por dimensão e checks spawn do host; seleção por ID, createBoss converte para Mob. Peso max(0,weight+Math.round(luck*quality)), tier omitido zero, raridade restrita às chaves stats. AABB declarada não é hitbox real. StepFunction default .01, modificador permanente apenas se atributo presente, chance de efeito default 1, amplifier zero-based, duração 6000 para Creeper e Integer.MAX_VALUE demais. Marcas apoth.boss/raridade, saúde max, gear/bonus loot host; sem mana/charges próprios. IA, owner, bases, estado persistente e dano/loot/spawn final não inferidos.

## Interoperabilidade e validação

[Evidência compartilhada](EVIDENCE-INVADERS-0.2.4.2.md) fixa host/Placebo e consumidores. Registry e bases do createAttributes comprovados; fronteiras causais internas parcialmente delimitadas abaixo. Ancient Reforging ausente. NO_MUTATION, fail-closed, sem hook ou QA físico.

## Evidência residual — bases do target e fronteiras de procedures (10/12/2026)

ZIP [16429980798](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48595759071/artifacts/16429980798), SHA-256 `028c395edb05d7747be3dc7e6598251ac20f8b44fc6d85490f12efb05788ea9a`; JAR CF 8268280 SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7` (hashes.txt). `javap -p -s -c -constants net.mcreator.borninchaosv.entity.DireHoundLeaderEntity`: createAttributes inicia por Mob.createMobAttributes, depois adiciona bases explícitas (não valores efetivos):

- `MOVEMENT_SPEED` = .34
- `MAX_HEALTH` = 100
- `ARMOR` = .5
- `ATTACK_DAMAGE` = 10
- `FOLLOW_RANGE` = 18
- `STEP_HEIGHT` = .6
- `KNOCKBACK_RESISTANCE` = .7
- `ATTACK_KNOCKBACK` = 1.4

Callsites de `net.mcreator.borninchaosv.procedures.*Procedure.execute` observados no corpo da classe (offset por método):

- `hurt@9` → `DireHoundLeadercallProcedure.execute`.
- `die@9` → `DireHoundLeaderPriGibieliSushchnostiProcedure.execute`.
- `finalizeSpawn@17` → `DirehoundleaderspawnProcedure.execute`.
- `lambda$init$0@28` → `DreadHoundSpProcedure.execute`.

Os nomes das procedures não provam seu comportamento. Não atribuir efeitos, dano, drops ou reset de modificadores a partir de seus nomes. Necessário fechar procedimentos e objetivos de IA efetivamente alcançados; o predicado de spawn natural não equivale ao caminho de criação do host. Sem promoção de certificado; NO_MUTATION / NOT_VERIFIED / NOT_TESTED.


## Complemento residual — 10/12/2026 (UTC 11/12)

ZIP [16472466648](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48681276491/artifacts/16472466648), SHA-256 `05f554864037490ee9ab2a1a54efab7278ba2fc5db9f323b5906cd60cb4643ea`; JAR alvo SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7`. `javap -p -s -c -constants`.

- `DireHoundLeaderEntity$1.canPerformAttack(LivingEntity)Z`: isTimeToAttack, distanceToSqr estritamente menor que 2.25 e hasLineOfSight. Alcance fixo desse goal, não inferir multiplicação pelo scale do invader.
- `hurt(DamageSource,F)Z` @9 invoca DireHoundLeadercallProcedure antes de Monster.hurt @20. Procedure `execute(LevelAccessor,D,Entity)V` @20–86: sem BLOCK_BREAK, fora de lava, health <= maxHealth−20; limiar usa saúde efetiva. @119–180 solicita DAMAGE_RESISTANCE e BLOCK_BREAK, ambos 140 ticks amp0, ambient/visible false, guardas LivingEntity e !isClientSide; retorno ignorado.
- @295 e @507 tenta EntityType.spawn DREAD_HOUND em BlockPos.containing(x−2,y,z+0.5) e (x+2,y,z+0.5), respectivamente, quando bloco não oclusivo ou SNOW e ServerLevel, MobSpawnType.MOB_SUMMONED. Copia orientação se retorno não nulo, sem atribuir owner, marcas ou modificadores de invader. `DirehoundleaderspawnProcedure` @119/@331 tem as duas mesmas posições, chamada de finalizeSpawn distinta da reação a dano. Não presumir finalizeSpawn na fábrica do host, nem que ambas as tentativas sejam aceitas.
- Pendente: consumidor BLOCK_BREAK, demais objetivos, predicado natural e demais efeitos relevantes. Mantém parcial; NO_MUTATION / NOT_VERIFIED / NOT_TESTED.


## Complemento — projéteis e efeitos residuais (11/12/2026 UTC)

[ZIP 16475626048](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48687505343/artifacts/16475626048), SHA-256 `a884105be776f8d76b6709347aa3662cc9f37c2f53e71f58a6e622383edbf5be`, target 1.7.6 SHA-256 conferido. `javap -p -s -c -constants`.

- BlockBreakMobEffect: categoria HARMFUL; onEffectStarted(LivingEntity,I)V chama BlockBreakKoghdaEffiektNachatprimienienProcedure.execute(Entity)V @1. O corpo de inicialização não foi obtido neste ZIP, portanto não confundir presença do efeito com consumidor completo. Extração acrescentada pelo callsite; busca de candidatos de campo BLOCK_BREAK e scoreboard a partir de constant pool, com limites, sem atribuir semântica só pelo nome. Mantém parcial, NO_MUTATION.


## Complemento causal — artefato exato (11/12/2026 UTC)

[ZIP 16480050762](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48695217226/artifacts/16480050762), SHA-256 `8f3e3dccb40dae6b5698ef90df9a1ea131a6a97025fff7d1cf8cbcdacc85538d`, conferido localmente; hashes.txt confirma JAR CF 8268280 SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7`. `javap -p -s -c -constants`.

- `BlockBreakKoghdaEffiektNachatprimienienProcedure.execute(Entity)V` @0–166: null retorna; testa item literal Items.SHIELD na mão secundária e, somente se não for shield, na principal; se a entidade é Player, ItemCooldowns.addCooldown(item,100). Não há alteração de bloco, dano ou destruição de escudo nesse corpo. Nenhum cooldown de item aplicado ao mob por esta procedure; BLOCK_BREAK na defesa/invocação do mob funciona também como gate de presença, não como custo de escudo. Sem side guard explícito no corpo.

- DireHoundLeaderEntity.hurt(DamageSource,F)Z @9 chama reação de invocação antes de Monster.hurt @20; não condiciona ao dano aceito. As duas tentativas de summon e os efeitos/limiares foram delimitados acima; não transferem autoria de jogador ou raridade. O corpo de hurt não cancela nem reescreve o float.
- DreadHoundMirProcedure.execute(Entity)Z retorna false para null ou LivingEntity com DOGTRUCE, true nos demais casos; DireHoundLeaderEntity$2.canUse/canContinueToUse combina super com o predicado aplicado ao próprio hound, não ao alvo. Player prioridade2 mustSee=false/mustReach=false; melee1 speed1 com isTimeToAttack, d²<2.25 e LoS; HurtByTarget prioridade3 alertOthers. Prioridades7–26 incluem BabySkeleton/Minion, BoneImp/Minion, Bonescaller, ControlledBabySkeleton, DecrepitSkeleton, SkeletonThrasher, SupremeBonescaller/Stage2, Skeleton, WitherSkeleton, SpiritGuide/Assistant, variantes NotDespawn de Bonescaller/SupremeBonescaller/SkeletonThrasher e SiameseSkeletons/left/right; filtros vanilla do goal, não um ataque universal. Nenhum dano custom no melee, consumo por atributos efetivos do Mob.
- DreadHoundSpProcedure.execute: gamerule DREADHOUNDSPAWN, céu em y+1 e brilho<=4 ou sem céu e brilho<=0, exclui deep_dark/mushroom_fields; Overworld e tags minecraft:is_overworld/terralith:all_terralith_biomes. Predicado natural não é prova da chamada no host. finalizeSpawn @17 chama DirehoundleaderspawnProcedure depois de super, distinto da reação ao dano.
- die(DamageSource)V @0–12 delega super e DireHoundLeaderPriGibieliSushchnostiProcedure.execute(source.getEntity()); para ServerPlayer, advancement born_in_chaos_v1:big_boy, concede critérios restantes. tickDeath remove KILLED e dropExperience no tick30; XP base40; NBT adicional Texture, não atribuir persistência de summons além do que o host salva. Sem custo de mana, item ou carga no produtor; cooldown indireto por efeito BLOCK_BREAK. N2 limitado ao contrato regular, sem prova de spawn/dano final físico. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
