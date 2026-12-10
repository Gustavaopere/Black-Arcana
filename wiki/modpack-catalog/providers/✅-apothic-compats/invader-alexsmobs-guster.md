# Invader Alexsmobs Guster

**Estado:** ✅ contrato técnico estático N2 certificado — perfil regular; Ancient condicionado; NO_MUTATION; hook/QA não verificados.

## Identidade e proveniência

Apothic Compats 0.2.4.2, `apothic_compats-0.2.4.2.jar`, CF 8483936, SHA-1 declarado `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; MC 1.21.1, NeoForge 21.1.250, Java 21. SHA-256 publisher do addon `a03cabe9638a810f214865d1c4ab22651895fb14a2b408bf6f49008af8875930`; dados 1107/1107 idênticos à fonte pinada. Target Alex's Mobs Continued 2.1.13, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. [Artefato](https://github.com/Gustavaopere/Black-Arcana/actions/runs/36949047824/artifacts/11202548934) jar-entries.txt: `com/github/alexthe666/alexsmobs/entity/EntityGuster.class`, loot `data/alexsmobs/loot_table/entities/guster.json`. Registro e atributos confirmados abaixo por bytecode. Source de outra versão não promovida.

## Perfis e parâmetros

### Regular

ID `apothic_compats:alexsmobs/guster`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/alexsmobs/guster.json) blob `d0df781c8ce3d769efa14dade6e99f4c6bf1e1f6`; codec `apotheosis:invader`, alvo `alexsmobs:guster`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"alexsmobs"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"dimensions":["minecraft:overworld"]},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_ranged"],"frontier":["#frontier_ranged"],"ascent":["#ascent_ranged"],"summit":["#summit_ranged"],"pinnacle":["#pinnacle_ranged"]},"weights":{"ascent":{"quality":0.1,"weight":100},"summit":{"quality":0.1,"weight":100},"pinnacle":{"quality":0.1,"weight":100}}}`.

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

ID `apothic_compats:alexsmobs/ancient/guster`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/alexsmobs/ancient/guster.json) blob `c8dfcd1245a5426acc0bedbae913cb56a30ca10f`; codec `apotheosis:invader`, alvo `alexsmobs:guster`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"alexsmobs"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"dimensions":["minecraft:overworld"]},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_ranged"],"frontier":["#frontier_ranged"],"ascent":["#ascent_ranged"],"summit":["#summit_ranged"],"pinnacle":["#pinnacle_ranged"]},"weights":{"pinnacle":{"quality":0.1,"weight":10}}}`.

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

ApothMobEvents.trySpawnInvader → InvaderRegistry/Constraints/TieredWeights → Invader.createBoss/initBoss → ChancedEffectInstance.create/RandomAttributeModifier.apply → BasicBossData.applyGearSet → LootController/NBT/bonus loot. NATURAL/CHUNK_GENERATION de Monster original, jogador, cooldown, chance/superfície por dimensão e checks spawn do host; seleção por ID, createBoss converte para Mob. Peso max(0,weight+Math.round(luck*quality)), tier omitido zero, raridade restrita às chaves stats. AABB declarada não é hitbox real. StepFunction default .01, modificador permanente apenas se atributo presente, chance de efeito default 1, amplifier zero-based, duração 6000 para Creeper e Integer.MAX_VALUE demais. Marcas apoth.boss/raridade, saúde max, gear/bonus loot host; sem mana/charges próprios. Consumo e estado delimitados abaixo; resultado final de loot/spawn sujeito ao host.

## Interoperabilidade e validação

[Evidência compartilhada](EVIDENCE-INVADERS-0.2.4.2.md) fixa host/Placebo e consumidores; artefatos verificam classes, registro, bases e consumidores descritos abaixo. Ancient Reforging não localizado na modlist; nenhuma execução presumida. NO_MUTATION, fail-closed, sem hook ou QA físico.

## Evidência residual — bases e fronteiras dos consumidores (10/12/2026)

ZIP [16427748894](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48595759071/artifacts/16427748894), SHA-256 `e3762882006832149e7e0fbb89f472bcd7a56eeae8df6e3d069f3d87c82db4d6`; JAR CF 8856498 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8` (hashes.txt). `javap -p -s -c -constants com.github.alexthe666.alexsmobs.entity.EntityGuster`.

Bases explícitas do builder: MAX_HEALTH=16; FOLLOW_RANGE=32; ATTACK_DAMAGE=1; MOVEMENT_SPEED=.2. Valores efetivos dependem de operação, modificadores, clamps e caminho consumidor; não confundir base e resultado.

aiStep@369–380 calcula 1 menos KNOCKBACK_RESISTANCE efetivo de alvo LivingEntity, não resistência própria. Objetivo e consumidor confirmados no fechamento abaixo.

Fronteira residual fechada para a rota regular descrita abaixo. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Fechamento N2 — consumidor exato

Artefato [16450479676](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48635007187/artifacts/16450479676), ZIP SHA-256 `6c58082ffc0a0514ea95412b2b35e8952dadde78e75a6479cde1247d43b2e077`, JAR alvo conforme acima. `AMEntityRegistry` inicializador 712–723 liga guster ao supplier e registro de atributos 667–678 chama `EntityGuster.bakeAttributes`. `registerGoals` 0–13 instala MeleeGoal prioridade 0; 75–130 retaliação, Player e AbstractVillager (mustSee=true). MeleeGoal.canUse target != null; tick 0–73 para navegação se está levantando o próprio alvo, senão moveTo(target,1.25), não chama ataque corpo a corpo. `hurt` 0–34 rejeita invulnerável (AMCompat.isInvulnerableTo), e para DamageTypeTags.IS_PROJECTILE solicita `(damage+1)/3` a Monster.hurt, não simplesmente damage/3. Sensível a água; causeFallDamage retorna false.

`doPush` 0–47 seleciona entidade não Guster se não há lifted e liftingTime≥0; maxLiftTime=30+nextInt(30). `aiStep` 0–149 servidor, a cada 15 ticks se não há lifted busca ItemEntity em boundingBox.inflate(0.8000000119), escolhe item no chão mais próximo e fixa ID e mesmo tempo. 339–550 com lifted e liftingTime≥0 incrementa t; fator `k=clamp(1−KNOCKBACK_RESISTANCE efetiva da vítima,0,1)` para LivingEntity, senão 1; raio `r=1+.05*t` ou para ItemEntity `.2+.025*t`; ângulo `a=−.25*t`; pontos X=Guster.X+r*sin(pi+a), Z=Guster.Z+r*cos(a). Sobrescreve velocidade alvo `(k*(X−target.X),.1*k,k*(Z−target.Z))`, hasImpulse=true. Se t>maxLiftTime, limpa ID para 0, t=−20, sorteia maxLiftTime novamente. 556–637 recupera t negativo ou captura target não Guster quando distância < largura própria +1. Não é dano direto nem leitura da resistência própria como magnitude; escala modifica largura efetiva, sem reescalar as constantes. LIFT_ENTITY/VARIANT sincronizados iniciam 0; `finalizeSpawn` 0–47 seleciona variante 2 Nether, 1 biome red, senão 0; criação Invader sem finalizeSpawn mantém default 0 na ausência de outra escrita. Variante decide loot padrão, soul/red ou regular; NBT Variante pela rotina de save/read; lifted e timers não persistidos por essa rotina.

`aiStep` 640–735 só servidor e shootingTicks≥0; em zero com target, vivo, e target não sendo lifted atual, `spit(target)`; sorteia 40+nextInt(40) mesmo quando não dispara; se positivo decrementa. `spit` 0–164 cria `EntitySandShot(Level,Guster)`, diferença X/Z target−Guster, Y=target.getY(1/3)−shot.Y, adiciona `.35*sqrt(dx²+dz²)` ao Y, shoot(1,10), copia variante, adiciona entidade. Construtor SandShot 0–89 seta shooter UUID/id e posição à frente por `(width+1)*.35` conforme yBodyRot, Y=eyeY+.2. `shoot` 0–81 normaliza vetor, adiciona gaussiano por eixo vezes .0074999998×10, velocidade 1. SandShot estende Entity, **não** Projectile. `tick` 203–242 testa colisão via ProjectileUtil; 246–390 descarta pelo teste noneMatch de estados de bloco, água/bolha; posição += velocidade anterior, velocidade *= .9900000095, Y−=.0299999993 sempre e mais −.0299999993 se gravidade habilitada. Impacto de bloco descarta no servidor. `canHitEntity` 0–52 exige não spectator, vivo, pickable, e shooter inexistente ou leftOwner ou não partilha veículo. `getSandShooter` resolve UUID no ServerLevel ou network ID no outro ramo. `onEntityHit` 0–78 se owner LivingEntity solicita 2.5 fixo com mobProjectile(shot,owner) e ignora retorno; se owner Player e atingido LivingEntity ainda aplica BLINDNESS 100 ticks amplifier 0 ambient=true particles=false, não aplicável ao Guster. Não descarta no ramo de impacto em entidade; não inferir dano único. Persiste Owner UUID e LeftOwner, não transfere marca/gear de invader ao shot. Sem leitura de ATTACK_DAMAGE do Guster nesse impacto; `projectile_damage` não comprova amplificação de 2.5, fronteira Apothic Attributes exige entidade direta Projectile; outros modificadores do host não excluídos. Sem mana/charges/munição do perfil. Hook NOT_VERIFIED; QA NOT_TESTED; NO_MUTATION / fail-closed.
