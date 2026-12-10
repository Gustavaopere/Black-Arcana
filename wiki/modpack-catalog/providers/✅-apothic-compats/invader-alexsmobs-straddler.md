# Invader Alexsmobs Straddler

**Estado:** ✅ contrato técnico estático N2 certificado — perfil regular; NO_MUTATION; hook/QA não verificados.

## Identidade e proveniência

Apothic Compats 0.2.4.2, `apothic_compats-0.2.4.2.jar`, CF 8483936, SHA-1 declarado `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; MC 1.21.1, NeoForge 21.1.250, Java 21. SHA-256 publisher do addon `a03cabe9638a810f214865d1c4ab22651895fb14a2b408bf6f49008af8875930`; dados 1107/1107 idênticos à fonte pinada. Target Alex's Mobs Continued 2.1.13, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. [Artefato](https://github.com/Gustavaopere/Black-Arcana/actions/runs/36949047824/artifacts/11202548934) jar-entries.txt: `com/github/alexthe666/alexsmobs/entity/EntityStraddler.class`, loot `data/alexsmobs/loot_table/entities/straddler.json`. Registro e atributos confirmados abaixo por bytecode. Source de outra versão não promovida.

## Perfis e parâmetros

### Regular

ID `apothic_compats:alexsmobs/straddler`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/alexsmobs/straddler.json) blob `74aab87da4176dd63f4f1bc1ce1258049ede7018`; codec `apotheosis:invader`, alvo `alexsmobs:straddler`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"alexsmobs"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"dimensions":["minecraft:the_nether"]},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_ranged"],"frontier":["#frontier_ranged"],"ascent":["#ascent_ranged"],"summit":["#summit_ranged"],"pinnacle":["#pinnacle_ranged"]},"weights":{"summit":{"quality":0.1,"weight":100},"pinnacle":{"quality":0.1,"weight":100}}}`.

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

## Ativação, causalidade, custos e estado

ApothMobEvents.trySpawnInvader → InvaderRegistry/Constraints/TieredWeights → Invader.createBoss/initBoss → ChancedEffectInstance.create/RandomAttributeModifier.apply → BasicBossData.applyGearSet → LootController/NBT/bonus loot. NATURAL/CHUNK_GENERATION de Monster original, jogador, cooldown, chance/superfície por dimensão e checks spawn do host; seleção por ID, createBoss converte para Mob. Peso max(0,weight+Math.round(luck*quality)), tier omitido zero, raridade restrita às chaves stats. AABB declarada não é hitbox real. StepFunction default .01, modificador permanente apenas se atributo presente, chance de efeito default 1, amplifier zero-based, duração 6000 para Creeper e Integer.MAX_VALUE demais. Marcas apoth.boss/raridade, saúde max, gear/bonus loot host; sem mana/charges próprios. Consumo e estado delimitados abaixo; resultado final de loot/spawn sujeito ao host.

## Interoperabilidade e validação

[Evidência compartilhada](EVIDENCE-INVADERS-0.2.4.2.md) fixa host/Placebo e consumidores; artefatos verificam classes, registro, bases e consumidores descritos abaixo. Ancient Reforging não localizado na modlist; nenhuma execução presumida. NO_MUTATION, fail-closed, sem hook ou QA físico.

## Evidência residual — bases e fronteiras dos consumidores (10/12/2026)

ZIP [16427748894](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48595759071/artifacts/16427748894), SHA-256 `e3762882006832149e7e0fbb89f472bcd7a56eeae8df6e3d069f3d87c82db4d6`; JAR CF 8856498 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8` (hashes.txt). `javap -p -s -c -constants com.github.alexthe666.alexsmobs.entity.EntityStraddler`.

Bases explícitas do builder: MAX_HEALTH=28; KNOCKBACK_RESISTANCE=.8; ARMOR=5; FOLLOW_RANGE=32; ATTACK_DAMAGE=2; MOVEMENT_SPEED=0.30000001192092896. Valores efetivos dependem de operação, modificadores, clamps e caminho consumidor; não confundir base e resultado.

Classe referencia StraddlerAIShoot e EntityStradpole; ausência de chamada direta hurt/doHurtTarget no corpo não prova ausência de dano. Objetivo e consumidor confirmados no fechamento abaixo.

Fronteira residual fechada para a rota regular descrita abaixo. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Fechamento N2 — consumidor exato

Artefato [16450479676](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48635007187/artifacts/16450479676), ZIP SHA-256 `6c58082ffc0a0514ea95412b2b35e8952dadde78e75a6479cde1247d43b2e077`, JAR alvo conforme acima. `AMEntityRegistry` inicializador 797–808 liga `straddler` ao supplier; 703–714 no registro de atributos invoca `EntityStraddler.bakeAttributes`. `registerGoals` 0–20 instala `StraddlerAIShoot(this,0.5,30,16)` prioridade 1; 102–157 registra retaliação, Player e AbstractVillager com visão. `shouldShoot()` retorna true, sem consumo de munição; `StradpoleCount` inicia 0 e é persistido, não debitado nesta rota. `StraddlerAIShoot.canUse/canContinueToUse` exigem target ou navegação ainda ativa conforme respectivos ramos e `shouldShoot`; `tick` 113–167 para navegação dentro de distância quadrática 256 e visão acumulada ≥20, senão move; 377–434 interrompe uso após perda prolongada de visão ou inicia animação se visível e não lançando. Cooldown armazenado 30, não inferir disparo periódico a partir desse campo. Animação de lançamento tem 30 ticks.

`EntityStraddler.tick` 72–334: vivo, animação launch, tick 20 e target não nulo → `AMCompat.create` (EntityType.create) STRADPOLE, ParentUUID do Straddler, posição no olho, vetor para olho do alvo menos 1.10000002384; soma `0.2*sqrt(dx²+dy²+dz²)` ao Y, `shoot(dx,dy,dz,2,0)` e `addFreshEntity` somente servidor. `EntityStradpole` estende WaterAnimal, implementa Bucketable, **não** Projectile. `shoot` 0–191 normaliza vetor, ruído gaussiano vezes 0.0074999998 e inaccuracy (aqui 0), velocidade 2, seta DespawnSoon e LAUNCHED. `tick` 2–56 testa colisão via ProjectileUtil.getHitResultOnMoveVector quando LAUNCHED; `canHitEntity` exclui spectator, Straddler e Stradpole. `onImpact` 23–217 rebate em bloco com suporte não vazio, invertendo componente conforme direção; desativa lançamento se tickCount>200 ou ricochetCount>20 no teste anterior ao incremento. `tick` 238–277 descarta após despawnTimer>100 quando DespawnSoon; sem cópia das marcas, gear ou modificadores Invader para o filho.

`getParent` 0–32 resolve UUID no ServerLevel, null no cliente/ausente. `onEntityHit` 0–135 exige parent LivingEntity, servidor e atingido LivingEntity; não bloqueando solicita **3.0** com `DamageSources.mobProjectile(stradpole,parent)`, ignora resultado de hurt e chama knockback **0.699999988079071** com diferenças X/Z parent−stradpole. Se atingido bloqueia, consulta **getTarget() do Stradpole**, somente se Player chama `damageShieldFor(3)`; não assumir que é a vítima. Este método 0–140 exige ability SHIELD_BLOCK, computa `1+floor(damage)` = 4 de durabilidade solicitada quando damage≥3, usa hurtAndBreak e limpa slot se vazio. Em ambos ramos válidos LAUNCHED=false. AMCompat delega knockback ao LivingEntity e hurtAndBreak ao ItemStack. Sem leitura de ATTACK_DAMAGE do parent para este impacto; o `projectile_damage` do perfil não implica escala desse dano fixo, pois a rota padrão de Apothic Attributes exige entidade direta Projectile (fronteira compartilhada), enquanto Stradpole é WaterAnimal; outros modificadores de dano do host não excluídos. ParentUUID, FromBucket, DespawnSoon são persistidos; LAUNCHED e contadores não são escritos por addAdditionalSaveData. Não equiparar uso de ProjectileUtil/mobProjectile a herança Projectile. Hooks mutadores NOT_VERIFIED; QA físico NOT_TESTED; NO_MUTATION / fail-closed.
