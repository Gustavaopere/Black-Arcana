# Invader Born In Chaos V1 Missionary

**Estado:** ✅ contrato técnico estático N2 certificado — perfil regular; NO_MUTATION; hook/QA não verificados.

## Identidade e proveniência

Apothic Compats 0.2.4.2, `apothic_compats-0.2.4.2.jar`, CF 8483936, SHA-1 declarado `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; MC 1.21.1, NeoForge 21.1.250, Java 21. SHA-256 publisher `a03cabe9638a810f214865d1c4ab22651895fb14a2b408bf6f49008af8875930`; 1107 recursos data iguais byte a byte à fonte pinada; não equivale a identidade de todo código compilado. Born in Chaos 1.7.6, SHA-1 `73704f38ac368c03716f9cc8f537470d3b352fa2`, SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7`, [artefato 11190708455](https://github.com/Gustavaopere/Black-Arcana/actions/runs/36919074090/artifacts/11190708455). javap-registries.txt: BornInChaosV1ModEntities.<clinit> offset 3263 ID `missioner`, MobCategory.MONSTER; registerAttributes offset 1302 chamada `MissionerEntity.createAttributes()Lnet/minecraft/world/entity/ai/attributes/AttributeSupplier$Builder;`, seguida de EntityAttributeCreationEvent.put. Não comprova conteúdo do builder.

## Perfis e parâmetros

### Regular

ID `apothic_compats:born_in_chaos_v1/missionary`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/born_in_chaos_v1/missionary.json) blob `7a6703a496c444f7f7fe56be66a1febd8b7f0b7a`; codec `apotheosis:invader`, alvo `born_in_chaos_v1:missioner`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"born_in_chaos_v1"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"dimensions":["minecraft:overworld"]},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_ranged"],"frontier":["#frontier_ranged"],"ascent":["#ascent_ranged"],"summit":["#summit_ranged"],"pinnacle":["#pinnacle_ranged"]},"weights":{"summit":{"quality":0.1,"weight":100},"pinnacle":{"quality":0.1,"weight":100}}}`.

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

### Ancient — condicionado

ID `apothic_compats:born_in_chaos_v1/ancient/missionary`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/born_in_chaos_v1/ancient/missionary.json) blob `ce2eb58d27e52e40d40d1b04a8206b080da0127f`; codec `apotheosis:invader`, alvo `born_in_chaos_v1:missioner`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"born_in_chaos_v1"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"dimensions":["minecraft:overworld"]},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_ranged"],"frontier":["#frontier_ranged"],"ascent":["#ascent_ranged"],"summit":["#summit_ranged"],"pinnacle":["#pinnacle_ranged"]},"weights":{"pinnacle":{"quality":0.1,"weight":10}}}`.

#### ancientreforging:ancient

Chance de encantamento 0.95; níveis `{"primary":40,"secondary":30}`; efeitos `[{"amplifier":1,"effect":"minecraft:fire_resistance"}]`.

| Atributo | Operação | Valor |
|---|---|---|
| `minecraft:generic.max_health` | `add_value` | `{"min":220,"max":450}` |
| `minecraft:generic.movement_speed` | `add_multiplied_base` | `{"min":0.5,"max":0.8}` |
| `apothic_attributes:projectile_damage` | `add_multiplied_base` | `{"min":0.9,"max":1.8}` |
| `minecraft:generic.knockback_resistance` | `add_value` | `1` |
| `minecraft:generic.armor` | `add_value` | `20` |
| `minecraft:generic.armor_toughness` | `add_value` | `25` |
| `minecraft:generic.scale` | `add_multiplied_total` | `{"min":-0.15,"max":0.25}` |

## Ativação, causalidade, custos e estado

ApothMobEvents.trySpawnInvader → InvaderRegistry/Constraints/TieredWeights → Invader.createBoss/initBoss → ChancedEffectInstance.create/RandomAttributeModifier.apply → BasicBossData.applyGearSet → LootController/NBT/bonus loot. NATURAL/CHUNK_GENERATION de Monster original, jogador, cooldown, chance/superfície por dimensão e checks spawn do host; seleção por ID, createBoss converte para Mob. Peso max(0,weight+Math.round(luck*quality)), tier omitido zero, raridade restrita às chaves stats. AABB declarada não é hitbox real. StepFunction default .01, modificador permanente apenas se atributo presente, chance de efeito default 1, amplifier zero-based, duração 6000 para Creeper e Integer.MAX_VALUE demais. Marcas apoth.boss/raridade, saúde max, gear/bonus loot host; sem mana/charges próprios. IA, owner, bases, estado persistente e dano/loot/spawn final não inferidos.

## Interoperabilidade e validação

[Evidência compartilhada](EVIDENCE-INVADERS-0.2.4.2.md) fixa host/Placebo e consumidores. Registry exato comprovado; falta bytecode do createAttributes e fronteiras causais internas da entidade. Ancient Reforging ausente. NO_MUTATION, fail-closed, sem hook ou QA físico.

## Evidência residual — bases do target e fronteiras de procedures (10/12/2026)

ZIP [16429980798](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48595759071/artifacts/16429980798), SHA-256 `028c395edb05d7747be3dc7e6598251ac20f8b44fc6d85490f12efb05788ea9a`; JAR CF 8268280 SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7` (hashes.txt). `javap -p -s -c -constants net.mcreator.borninchaosv.entity.MissionerEntity`: createAttributes inicia por Mob.createMobAttributes, depois adiciona bases explícitas (não valores efetivos):

- `MOVEMENT_SPEED` = .24
- `MAX_HEALTH` = 150
- `ARMOR` = 10
- `ATTACK_DAMAGE` = 9
- `FOLLOW_RANGE` = 21
- `STEP_HEIGHT` = 1.6
- `KNOCKBACK_RESISTANCE` = 1
- `ATTACK_KNOCKBACK` = 1

Callsites de `net.mcreator.borninchaosv.procedures.*Procedure.execute` observados no corpo da classe (offset por método):

- `hurt@17` → `MissionerPriRanieniiSushchnostiProcedure.execute`.
- `die@13` → `MissionerPriGibieliSushchnostiProcedure.execute`.
- `finalizeSpawn@25` → `MissionerPriNachalnomPrizyvieSushchnostiProcedure.execute`.
- `tickDeath@47` → `MissionerDeathTimeIsReachedProcedure.execute`.
- `lambda$init$0@28` → `MissionarySpawnProProcedure.execute`.

Os nomes das procedures não provam seu comportamento. Não atribuir efeitos, dano, drops ou reset de modificadores a partir de seus nomes. Necessário fechar procedimentos e objetivos de IA efetivamente alcançados; o predicado de spawn natural não equivale ao caminho de criação do host. Sem promoção de certificado; NO_MUTATION / NOT_VERIFIED / NOT_TESTED.


## Complemento — projéteis e efeitos residuais (11/12/2026 UTC)

[ZIP 16475626048](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48687505343/artifacts/16475626048), SHA-256 `a884105be776f8d76b6709347aa3662cc9f37c2f53e71f58a6e622383edbf5be`, target 1.7.6 SHA-256 conferido. `javap -p -s -c -constants`.

- MissionaryChargeEntity.shoot(LivingEntity,LivingEntity) @0–22 cria AbstractArrow via registry, shooter primeiro argumento, stack null. @23–85: dx=target.x−shooter.x, dz análogo, dy=target.y+eyeHeight−1.1−projectile.y+.20000000298023224*hypot(dx,dz); shoot(DDDFF) velocidade2/inaccuracy12. @88–107 silent=true, setBaseDamage(6), knockback1, crit=false. @110–118 addFreshEntity ignora retorno, som em seguida. Não equivale a dano final 6; AbstractArrow e consumidores de projétil AA são relevantes (contrato compartilhado), não confundir com stat melee.
- onHitEntity chama AbstractArrow.onHitEntity primeiro, depois MissionaryChargeKoghdaSnariadPopadaietVSushchnostProcedure.execute, sem condicionamento explícito a retorno de dano nesse override. tick chama super, depois StaffofBlindnessProgecProcedure.execute e descarta quando inGround. Sem consumo de munição no overload do mob. Não inferir efeito da procedure não obtida; seleção residual ampliada pelos nomes exatos. Sem certificação antecipada; NO_MUTATION.


## Complemento causal — artefato exato (11/12/2026 UTC)

[ZIP 16480050762](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48695217226/artifacts/16480050762), SHA-256 `8f3e3dccb40dae6b5698ef90df9a1ea131a6a97025fff7d1cf8cbcdacc85538d`; JAR CF8268280 SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7`; `javap -p -s -c -constants`.

- MissionaryChargeKoghdaSnariadPopadaietVSushchnostProcedure.execute(Entity)V @0–47: entidade não nula, LivingEntity no lado não cliente, solicita JAWATTACK 20 ticks amp0 ambient/visible false; retorno ignorado. Não equivale a dano ou stun confirmado do efeito. Registry BornInChaosV1ModMobEffects associa JAWATTACK a JawattackMobEffect (supplier @0). Corpo da classe ainda ausente; manter parcial. Projétil base6, speed2, inaccuracy12 e knockback1 confirmados no overload do mob.
- MissionerPriNachalnomPrizyvieSushchnostiProcedure.execute: finalizeSpawn tenta ZOMBIE_VILLAGER MOB_SUMMONED em x±2,y,z, blocos de pés/cabeça não oclusivos; ServerLevel, yaw randomFloat*360 quando spawn não nulo; sem owner/gear/raridade copiados; persistentData.callforrain=true. Não presumir chamada finalizeSpawn no host.
- MissionerPriRanieniiSushchnostiProcedure.execute(LevelAccessor,DDD,Entity)V @6–197: !isRaining, callforrain true, HP>100 e HP<maxHealth → LevelData.setRaining(true) e tentativa LIGHTNING_BOLT visualOnly no ServerLevel no centro inferior do bloco, depois callforrain=false. Não confundir raio visual com dano. Limiar100 absoluto e maxHealth efetivo; nenhum tempo de chuva especificado. @197–397 HP<=maxHealth−10 e ausência STUNNING_STRIKE/BLOCK_BREAK + presença MAGIC_DEPLETION solicita STUNNING_STRIKE 42 ticks amp0 ambient/visible false (LivingEntity lado não cliente) e animação stun; retorno addEffect ignorado. Ramo @397–590 quando sem UNDEAD_SUMMONUN e MAGIC_DEPLETION solicita MAGIC_DEPLETION 300 ticks, UNDEAD_SUMMONUN60, DAMAGE_RESISTANCE60; amp e destinos de teleporte a detalhar. Não inferir que nomes de efeitos representam mana ou invocação automática.
- StunningStrikeMobEffect é NEUTRAL, onEffectStarted → StunningStrikePriNalozhieniiEffiektaProcedure (som), shouldApplyEffectTickThisTick retorna true, applyEffectTick chama StunningStrikeKazhdyiTikVoVriemiaEffiektaProcedure e delega retorno super. Procedure @5–65: NBT stunningstrike double==0 define20, senão decrementa1; ao chegar exatamente0 solicita BLOCK_BREAK 500 amp0 no próprio portador, remove STUNNING_STRIKE. @187–384 AABB cúbica centrada no portador inflate4.5 (não raio esférico), consulta Entity, predicado true, ordena por d², exclui MissionerEntity e tipo na tag UNDEAD; solicita STUN 40 amp0 em LivingEntity lado não cliente, hurt GENERIC 9 a todas entidades remanescentes, sem atacante explícito no DamageSource, sem condicionar ao addEffect nem guarda lateral no trecho hurt. Valor9 fixo, não ATTACK_DAMAGE/proj damage. BLOCK_BREAK apenas aplica cooldown shield literal100 em Player; MagicDepletion classe não implementa tick de mana; UndeadSummonun classe NEUTRAL sem produtor de summon no corpo. STUN registry aponta StunMobEffect, ainda ausente. Sem promoção antes de fechar JAWATTACK/STUN e demais branches. NO_MUTATION.

## Consumidor residual — 11/12/2026 UTC

[Run 48706933787, artifact 16484253532](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48706933787/artifacts/16484253532), ZIP SHA-256 `dc98a6ed31f5a9f40ae847996b1c22191ff741cef186b1cfd835d322d3fa4dba`; hashes.txt confirma target CF8268280 SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7`.

- JawattackMobEffect é HARMFUL, onEffectStarted @16 chama JawattackPriNalozhieniiEffiektaProcedure.execute(LevelAccessor,DDD)V; não declara modifiers nem tick próprio. StunMobEffect HARMFUL, construtor @9–72 registra MOVEMENT_SPEED -0.99 ADD_MULTIPLIED_TOTAL (born_in_chaos_v1:effect.stun_0), ATTACK_DAMAGE -0.9 ADD_MULTIPLIED_BASE (effect.stun_1), JUMP_STRENGTH -0.65 ADD_MULTIPLIED_BASE (effect.stun_2). shouldApplyEffectTickThisTick sempre true; applyEffectTick @16 chama StunKazhdyiTikVoVriemiaEffiektaProcedure.execute(LevelAccessor,DDD)V e retorna super. As duas procedures não constam do ZIP; seleção exata adicionada por callsites, sem promoção. NO_MUTATION.

### Parâmetros restantes de reação — bytecode do mesmo ZIP 16484253532

- MissionerPriRanieniiSushchnostiProcedure @397–590: no ramo sem UNDEAD_SUMMONUN e sem MAGIC_DEPLETION, solicita os três efeitos ao próprio LivingEntity no servidor, ambient/visible false: MAGIC_DEPLETION 300 ticks amp0, UNDEAD_SUMMONUN 60 ticks amp0, DAMAGE_RESISTANCE 60 ticks amp2. @592–1608 tenta teleportar o próprio entity, ordem +X8, −X8, +Z8, −Z8, Y inalterado; exige !canOcclude nos blocos de pés e cabeça de cada candidato, sem busca aleatória ou garantia de piso seguro. Se nenhum candidato passa, não chama teleportTo. Partículas e som são efeitos auxiliares, não dano. Não equiparar a deslocamento de alvo externo.

## Evidência de fechamento dos consumidores — 11/12/2026 UTC

[Run 48708061079, ZIP 16484463465](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48708061079/artifacts/16484463465), SHA-256 recalculado `34be749a9782668eb8ff8a3327eeacaa141f003e5825639eb14dfca08cc2f4a4`; hashes.txt confirma JAR CF 8268280 SHA-1 `73704f38ac368c03716f9cc8f537470d3b352fa2`, SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7`. Reprodução: `javap -p -s -c -constants` das classes nomeadas abaixo, namespace net.mcreator.borninchaosv. Sem execução do JAR.

- `JawattackPriNalozhieniiEffiektaProcedure.execute(LevelAccessor,DDD)V` @0–158: quatro tentativas ServerLevel de EntityType.EVOKER_FANGS.spawn MOB_SUMMONED, em BlockPos.containing(x,y,z), (x+1,y,z), (x−1,y,z), (x,y,z−1); não há tentativa z+1. Não fornece owner nem atribui dano ao projétil/mob de origem; dano, duração e seleção das presas permanecem autoridade da entidade vanilla, sem multiplicador ou valor de dano customizado neste produtor. @158–249 som entity.evoker.prepare_attack, volume .6/pitch1, ramo servidor/local. `StunKazhdyiTikVoVriemiaEffiektaProcedure.execute` @0–49 envia somente uma partícula STUNSTARS no servidor em y+1.5, spreads .3/.3/.3, velocidade .2. Não há outro stun/dano nesse tick; modificadores de atributos delimitados acima. JAWATTACK e STUN fechados como consumidores distintos.
- `MissionerEntity.registerGoals` @0–126: retaliação prioridade1 alertOthers, stroll2 .7, look3, float4, Player target5 false/false, ranged1 via $1 -> $RangedAttackGoal speed1.25, intervalMin=Max=60 ticks, raio15. Goal canUse requer target vivo; $1.canContinueToUse chama canUse. tick @0–116 usa d², LoS (seeTime incrementa ou zera), para navegação quando d²<=225 e seeTime>=5, senão navega; não confundir raio de navegação com limite duro de disparo. @134–319 decrementa attackTime, ao zero sem LoS zera SHOOT e retorna, com LoS ativa SHOOT e performRangedAttack(target,clamp(sqrt(d²)/15,.1,1)); recarga floor(f*(60−60)+60)=60; inicial/negativo floor(lerp(f,60,60))=60. `performRangedAttack` @2 não usa float recebido: chama shoot do projétil já descrito. stop limpa target/seeTime/attackTime=-1 e SHOOT=false. StaffofBlindnessProgecProcedure @0–45 apenas quatro partículas DARK_SMOKE servidor, sem dano adicional.
- `hurt` chama reação @17 antes de rejeitar DROWN/LIGHTNING_BOLT; outros delegam Monster.hurt. `MissionarySpawnProProcedure.execute` @0–279: dayTime>=228400, céu y+1 e brilho<=4 ou sem céu e brilho<=0, exclui deep_dark/mushroom_fields, gamerule MISSIONARY_SPAWN, Overworld e tags minecraft:is_overworld ou terralith:all_terralith_biomes. Predicado natural separado do createBoss host. `die` chama super e encaminha DamageSource.getEntity: procedure @0–45 retorna se null; se raining ou thundering, setRaining(false), sem limpar explicitamente thunder; @46–150 ServerPlayer recebe critérios restantes de born_in_chaos_v1:dark_creator se advancement existir/incompleto. tickDeath aos 40 remove KILLED, dropExperience, chama procedure somente partículas DIMLARG14 no servidor. NBT adicional Texture, além dos dados persistentes de callforrain/stunningstrike descritos. Sem custo de mana/munição próprio. Identidade, perfis, consumidores, gates e limites fechados para o perfil regular, NO_MUTATION, NOT_VERIFIED/NOT_TESTED.
