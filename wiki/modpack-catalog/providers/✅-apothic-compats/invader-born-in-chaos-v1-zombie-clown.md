# Invader Born In Chaos V1 Zombie Clown

**Estado:** ✅ contrato técnico estático N2 certificado — perfil, atributos, goals, reação pré-dano, área e consumidores de STIMULATINGSURGE/STIMULATION, imunidades, morte e spawn natural demonstrados. NO_MUTATION; hook/QA não verificados.

## Identidade e proveniência

Apothic Compats 0.2.4.2, `apothic_compats-0.2.4.2.jar`, CF 8483936, SHA-1 declarado `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; MC 1.21.1, NeoForge 21.1.250, Java 21. SHA-256 publisher a03cabe9638a810f214865d1c4ab22651895fb14a2b408bf6f49008af8875930; 1107 recursos data idênticos ao source pinado (ver inventário); sem paridade binária local presumida. Born in Chaos 1.7.6, SHA-1 `73704f38ac368c03716f9cc8f537470d3b352fa2`, SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7`, [artefato 11190708455](https://github.com/Gustavaopere/Black-Arcana/actions/runs/36919074090/artifacts/11190708455). javap-registries.txt: BornInChaosV1ModEntities.<clinit> offset 1163 ID `zombie_clown`, MobCategory.MONSTER; registerAttributes offset 523 chamada `ZombieClownEntity.createAttributes()Lnet/minecraft/world/entity/ai/attributes/AttributeSupplier$Builder;`, seguida de EntityAttributeCreationEvent.put. Não comprova conteúdo do builder.

## Perfis e parâmetros

### Regular

ID `apothic_compats:born_in_chaos_v1/zombie_clown`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/born_in_chaos_v1/zombie_clown.json) blob `2792b899e0384bdb4a39f9fdbfd75d76617218a9`; codec `apotheosis:invader`, alvo `born_in_chaos_v1:zombie_clown`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"born_in_chaos_v1"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"dimensions":["minecraft:overworld"]},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]},"weights":{"frontier":{"quality":0.1,"weight":100},"ascent":{"quality":0.1,"weight":100},"summit":{"quality":0.1,"weight":100},"pinnacle":{"quality":0.1,"weight":100}}}`.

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

[Evidência compartilhada](EVIDENCE-INVADERS-0.2.4.2.md) fixa host/Placebo e consumidores. Registry, builder e cadeia causal relevante comprovados pelos complementos abaixo. Ancient Reforging ausente. NO_MUTATION, fail-closed, sem hook ou QA físico.

## Evidência residual — bases do target e fronteiras de procedures (10/12/2026)

ZIP [16429980798](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48595759071/artifacts/16429980798), SHA-256 `028c395edb05d7747be3dc7e6598251ac20f8b44fc6d85490f12efb05788ea9a`; JAR CF 8268280 SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7` (hashes.txt). `javap -p -s -c -constants net.mcreator.borninchaosv.entity.ZombieClownEntity`: createAttributes inicia por Mob.createMobAttributes, depois adiciona bases explícitas (não valores efetivos):

- `MOVEMENT_SPEED` = .21
- `MAX_HEALTH` = 35
- `ARMOR` = 4
- `ATTACK_DAMAGE` = 3
- `FOLLOW_RANGE` = 25
- `STEP_HEIGHT` = .6
- `KNOCKBACK_RESISTANCE` = .5
- `ATTACK_KNOCKBACK` = .4

Callsites de `net.mcreator.borninchaosv.procedures.*Procedure.execute` observados no corpo da classe (offset por método):

- `hurt@1` → `ZombieClownPriRanieniiSushchnostiProcedure.execute`.
- `die@9` → `ZombieClownPriGibieliSushchnostiProcedure.execute`.
- `baseTick@21` → `DecrepitSkeletonPriObnovlieniiTaktaSushchnostiProcedure.execute`.
- `tickDeath@47` → `ZombieClownDeathTimeIsReachedProcedure.execute`.
- `lambda$init$0@28` → `ZombieClownNaturalSpavnProcedure.execute`.

Os nomes das procedures não provam seu comportamento. Não atribuir efeitos, dano, drops ou reset de modificadores a partir de seus nomes. Necessário fechar procedimentos e objetivos de IA efetivamente alcançados; o predicado de spawn natural não equivale ao caminho de criação do host. Sem promoção de certificado; NO_MUTATION / NOT_VERIFIED / NOT_TESTED.


## Complemento causal — 10/12/2026

ZIP [16471256759](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48678373364/artifacts/16471256759), SHA-256 `db13402b9a0e43419c20a992c50d3242767c94a4fc44bfbce2d4c2344a7fcd42`, hashes target conferidos. javap -p -s -c -constants ZombieClownEntity, $1, $2 e procedures listadas no complemento anterior.

- registerGoals: melee prioridade 1 speed 1.1 following=false; $1.canPerformAttack exige isTimeToAttack, distância quadrática menor que largura própria ao quadrado + largura do alvo e LoS. Não elevar a soma das larguras ao quadrado. Player alvo prioridade 2 mustSee=false/mustReach=false; HurtByTarget prioridade 3 alertOthers. RestrictSunGoal prioridade 4 consulta RainPProcedure; stroll prioridade 5 speed .8, look prioridade 6.
- hurt(DamageSource,F)Z chama ZombieClownPriRanieniiSushchnostiProcedure.execute(Entity)V antes de rejeitar ThrownPotion, AreaEffectCloud, NeoForgeMod.POISON_DAMAGE ou DROWN; demais casos delegam Monster.hurt. Procedure exige entidade não nula, HP <= maxHP−10, sem STIMULATION e sem fogo, LivingEntity servidor; solicita STIMULATINGSURGE 20 ticks amplifier 0, ambient=false, visible=false; ignora retorno. Isso é avaliação pré-dano, inclusive se o hurt posterior for rejeitado. Não atribuir comportamento ou multiplicador ao efeito pelo nome; registro e consumidor faltam no ZIP.
- die chama super e procedure com DamageSource.getEntity; avanço born_in_chaos_v1:lifeturnedouttobeacomedy via critérios restantes para ServerPlayer. tickDeath em deathTime==20 remove KILLED, dropExperience e executa ZombieClownDeathTimeIsReachedProcedure.execute(LevelAccessor,DDD)V. Se MAGGOTS_APPEARANCE e Math.random()<.25, ServerLevel pede três EntityType.spawn de MAGGOT com MobSpawnType.MOB_SUMMONED, via BlockPos.containing; yaw aleatório se retorno não nulo. Não é garantia de três spawns ou transmissão de owner/gear/marcas.
- DecrepitSkeletonPriObnovlieniiTaktaSushchnostiProcedure: ramo solar com sky y+1, dia, sem chuva/trovoada, sem água/chuva/bolha e sem fogo, servidor, solicita igniteForSeconds(5); ramo de água limpa fogo. Fire resistance do perfil não permite presumir ausência de ignição. NaturalSpavnProcedure condiciona ZOMBIECLOWNSPAWN, sky y+1 e brilho <=4 ou sem sky e brilho <=0, exclui deep_dark/mushroom_fields, Overworld e tags minecraft:is_overworld ou terralith:all_terralith_biomes. NBT adicional Texture. Seleção natural não equivale à criação por Apothic.

A pendência de registro e consumidores STIMULATINGSURGE/STIMULATION foi superada pelo ZIP abaixo. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.


## Fechamento da reação de estimulação — 10/12/2026 (UTC 11/12)

[ZIP 16472466648](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48681276491/artifacts/16472466648), SHA-256 `05f554864037490ee9ab2a1a54efab7278ba2fc5db9f323b5906cd60cb4643ea` calculado localmente, hashes.txt confirma SHA-1/SHA-256 do target 1.7.6 acima. Disassembly javap -p -s -c -constants, pacote net.mcreator.borninchaosv:

- init.BornInChaosV1ModMobEffects.<clinit> @474–485 registra stimulation e @491–502 stimulatingsurge. potion.StimulatingsurgeMobEffect é NEUTRAL, sem modificador de atributo no construtor. onEffectStarted(LivingEntity,I)V @0–20 chama procedures.StimulatingsurgePriNalozhieniiEffiektaProcedure.execute(LevelAccessor,DDD,Entity)V; o gatilho é início do efeito, não um pulso periódico durante seus 20 ticks solicitados.
- A procedure do surge @95–259 busca Entity na AABB centrada em (entidade.x, y recebido, entidade.z), inflada 3.5 em cada eixo; predicado lambda sempre true, ordenação por distanceToSqr, não há filtro radial, limite de quantidade, LoS, aliado ou exclusão da própria entidade nesse corpo. Apenas Monster e LivingEntity, lado não cliente, recebem pedido de STIMULATION por 400 ticks, amplifier 0, ambient=false, visible=false (addEffect retorno ignorado). O próprio clown pode ser incluído. Sons e partículas não equivalem a dano. Nenhuma autoria de dano ou custo de mana é criada por esse caminho; efeitos podem ser recusados/mesclados pelo host.
- potion.StimulationMobEffect.<init> @9–50: BENEFICIAL, MOVEMENT_SPEED e ATTACK_SPEED recebem ADD_MULTIPLIED_BASE de 0.25, IDs born_in_chaos_v1:effect.stimulation_0 e :effect.stimulation_1; amplifier solicitado 0. O modificador soma-se ao canal multiplicado pela base segundo o pipeline host, não necessariamente +25% do valor efetivo já modificado. Não modifica ATTACK_DAMAGE diretamente; atributo ausente e aplicação/remoção efetiva dependem do host.
- onEffectStarted(LivingEntity,I)V chama StimulationPriNalozhieniiEffiektaProcedure.execute(Entity)V @17–24: remove MOVEMENT_SLOWDOWN, ignora retorno. shouldApplyEffectTickThisTick(II)Z retorna true; applyEffectTick(LivingEntity,I)Z chama StimulationKazhdyiTikVoVriemiaEffiektaProcedure.execute(LevelAccessor,DDD,Entity)V e delega super. @6–53 partículas ServerLevel; @53–251 exige LivingEntity com INTOXICATION e Player, só ServerPlayer pode receber critérios restantes de born_in_chaos_v1:shakeand_mix; isso não cria efeito adicional no Monster estimulado. Sem dano/cura nesse consumidor.
- Interoperabilidade: o limiar maxHP−10 lê valores efetivos antes do dano corrente e pode ser alterado pelo modificador permanente de HP do perfil. O efeito MOVEMENT_SPEED compartilha o atributo do invader; não inferir cadência do MeleeAttackGoal a partir de ATTACK_SPEED de jogador. Targeting, alcance, duração, amplificador, filtros e custo do evento são observáveis; não se homologam mutações nem se cria segundo pipeline. Estado de MobEffectInstance segue host, sem persistência autônoma nova demonstrada.

Contrato N2 do perfil regular encerrado com a cadeia causal acima; sem lançamento físico ou hook mutador homologado. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
