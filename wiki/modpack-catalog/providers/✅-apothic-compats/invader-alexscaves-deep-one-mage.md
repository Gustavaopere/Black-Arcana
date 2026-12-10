# Invader Alexscaves Deep One Mage

**Estado:** ✅ contrato técnico estático N2 — perfil regular, spin, onda, WaterBolt e Bubbled delimitados; NO_MUTATION.

## Identidade e proveniência

Apothic Compats 0.2.4.2, `apothic_compats-0.2.4.2.jar`, CF 8483936, SHA-1 declarado `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; MC 1.21.1, NeoForge 21.1.250, Java 21. SHA-256 publisher `a03cabe9638a810f214865d1c4ab22651895fb14a2b408bf6f49008af8875930`; 1107 recursos data idênticos ao source pinado (ver [inventário](SOURCE-ROSTER-0.2.4.2.md)), sem paridade de código compilado ou arquivo instalado presumida. Perfil de dados, não entidade ou magia nova. Target instalado Alex's Caves Continued 1.0.10, SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`, SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`, publisher CF 8856293. [Artefato de auditoria 11202366754](https://github.com/Gustavaopere/Black-Arcana/actions/runs/36947136917/artifacts/11202366754), hashes.txt e jar-entries.txt verificados nesta sessão: `com/github/alexmodguy/alexscaves/server/entity/living/DeepOneMageEntity.class` e `data/alexscaves/loot_table/entities/deep_one_mage.json`. Existência não prova o binding de EntityType, categoria ou fórmula de atributos. Source pública de outra versão não é promovida.

## Perfis e parâmetros

### Regular

ID `apothic_compats:alexscaves/deep_one_mage`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/alexscaves/deep_one_mage.json) blob `8815426ed0eb2f8a0f25a6ed3c5c88e5ef15620f`; codec `apotheosis:invader`, alvo `alexscaves:deep_one_mage`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"alexscaves"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"biomes":"#apothic_compats:is_abyssal_chasm"},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]},"weights":{"summit":{"quality":0.1,"weight":100},"pinnacle":{"quality":0.1,"weight":100}}}`.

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

ID `apothic_compats:alexscaves/ancient/deep_one_mage`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/alexscaves/ancient/deep_one_mage.json) blob `a41700691848d20224cb06ab668993d0e516618f`; codec `apotheosis:invader`, alvo `alexscaves:deep_one_mage`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"alexscaves"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"biomes":"#apothic_compats:is_abyssal_chasm"},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]},"weights":{"pinnacle":{"quality":0.1,"weight":10}}}`.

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

ApothMobEvents.trySpawnInvader → InvaderRegistry/Constraints/TieredWeights → Invader.createBoss/initBoss → ChancedEffectInstance.create/RandomAttributeModifier.apply → BasicBossData.applyGearSet → LootController/NBT/bonus loot. Gatilho NATURAL/CHUNK_GENERATION de Monster original, contexto jogador, cooldown, chance/superfície por dimensão e checks spawn do host; seleção de alvo pelo ID do JSON, createBoss converte para Mob. Peso efetivo max(0,weight+Math.round(luck*quality)), tier omitido zero, raridade restrita às chaves stats e pesos host. AABB declarada não é hitbox real. StepFunction default .01, modificador permanente só se atributo presente, efeito chance default 1, amplifier zero-based; duração 6000 para Creeper, Integer.MAX_VALUE nos demais. Marcas apoth.boss/raridade, saúde max, gear e bonus loot do host; sem mana/charges próprios. Atributos base, owner, estado persistente e IA do target dependem da implementação exata, não inferidos. Não garantir dano/loot/spawn final.

## Interoperabilidade e validação

[Evidência compartilhada](EVIDENCE-INVADERS-0.2.4.2.md) fixa host e Placebo, fórmulas e consumidores. JSON, registry, bases e consumidores da 1.0.10 comprovados nos complementos. Não confundir loot resource com registry. NO_MUTATION, fail-closed, sem hook ou QA físico.

## Evidência residual — registro, builders e consumidores parciais (10/12/2026)

ZIP [16427849799](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48595759071/artifacts/16427849799), SHA-256 `087e957993d19e541aaef7d5decaf5177cff37da4d1755dfd57fa2f92d3121bd`, conferido localmente; `hashes.txt` confirma JAR CF 8856293 SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`. Disassembly `javap -p -s -c -constants` de ACEntityRegistry e `com.github.alexmodguy.alexscaves.server.entity.living.DeepOneMageEntity`; literal em static initializer e binding de EntityAttributeCreationEvent.put pelos offsets abaixo. A dimensão é a largura × altura registrada; não é AABB declarada no perfil nem dimensão após escala. As bases explícitas de createAttributes() não são valores efetivos. Os modificadores permanentes do host não substituem bases e não garantem consumo por rotas customizadas. As pendências de registro e bases das seções anteriores foram superadas; consumidores adicionais fechados nos complementos finais.

- Registro literal 792 e binding builder 579; categoria MONSTER, dimensão 1.35 × 2.5 blocos.
- Bases explícitas: MOVEMENT_SPEED .25; MAX_HEALTH 80; ATTACK_DAMAGE 4.
- Herda DeepOneBaseEntity, instala DeepOneAttackGoal. startDisappearBehavior(Player) contém ramo de remove(DISCARDED) no offset 81; não equivale a morte/bonus loot. Base e consumidor de ataque mágico delimitados nos complementos.

NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Reprodução: JAR pinado e classes acima, mais consumidores nos complementos.

## Complemento — ataque mágico, AOE e descarte

[Consumidores comuns e proveniência](EVIDENCE-INVADERS-0.2.4.2.md#deep-ones--consumidores-compartilhados-no-artefato-complementar). startAttackBehavior navega 1.2 se distância > larguras +20. Spin com distância < larguras +2, cooldown <=0 e idle, cooldown 1000+nextInt(60); ramo ranged com cooldown <=0, idle e LoS => animação, cooldown 30+nextInt(20); tick decrementa ambos quando >0. Ataque na animação tick16 com alvo vivo chama useMagicAttack. Spin consulta LivingEntity em AABB.inflate(2,0,2), exclui aliado e Deep One; coeficiente .4 de ATTACK_DAMAGE efetivo e knockback base 1 via método comum, também sujeito a LoS/distância. useMagicAttack escolhe aleatoriamente cinco WaveEntity (i=-2..2, caster X/Z e alvo Y, lifespan floor(distância)+10, yaw -atan2(dx,dz)*57.2958+10*i) ou WaterBoltEntity com owner this, bubbling nextInt(2)==0, UUID alvo, velocidade .6/inaccuracy 30 e mira Y+.6700000167*distância horizontal. Wave.attackEntities(float) consulta AABB.inflate(.5), exclui owner/aliado do owner e Deep Ones; mobProjectile(wave,owner), dano solicitado argumento+1, knockback .1+.5*argumento; não inferir relação do argumento com ATTACK_DAMAGE. WaterBolt.damageMobs: AABB.inflate(2,2,2), filtros de alianças/Deep One/owner, mobProjectile com owner, dano fixo 3, após hurt aceito e bubbling solicita BUBBLED 200 ticks. Não confundir dano solicitado com dano final ou presumir scaling do host. Desaparecimento após animação tick >50 usa DISCARDED, não morte. BubbledEffect, fronteiras comuns, janela do spin e argumento da onda fechados nos complementos.

## Fechamento dos consumidores compartilhados — 10/12/2026

[ACWorldData, altar, Submarine e BubbledEffect](EVIDENCE-INVADERS-0.2.4.2.md#deep-ones--fechamento-das-fronteiras-compartilhadas-10122026), ZIP 16461689958, SHA-256 conferido. A reputação pertence ao save do mundo (clamp -100..100 em escrita); troca usa altar e tabela nativa; perigo/luzes do submarino e efeitos do InkBomb delimitados. Essas provas superam as pendências compartilhadas e de registro dos lotes anteriores. Não garantem QA física nem mutação segura.

Mage.tick: animação spin 70 ticks, janela de ataque a cada tick de animação divisível por 6 (182–267), dano solicitado 0.4 x ATTACK_DAMAGE efetivo, knockback 0.4; movimento atual x0.6 mais vetor normalizado ao alvo x0.1. Fora da água aplica Bubbled 200 se ausente, na água remove. WaveEntity (Entity, não Projectile) tick 502–527 passa x=2*getSlamAmount(1)+1+getWaveScale() a attackEntities, com getSlamAmount(1)=slamProgress*0.1. Dano solicitado x+1=2+scale+0.2*slamProgress, knockback 0.1+0.5*x; não lê ATTACK_DAMAGE. Scale default 1, sem setter chamado pelo mage. WaterBoltEntity estende Projectile, ao contrário da onda; não confundir dano fixo solicitado com escala AA em evento. Progressão/estado e descarte delimitados abaixo.

## Fechamento — vida útil, movimento, autoria e persistência

Mesmo [ZIP 16461689958](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48653610143/artifacts/16461689958), SHA-256 a6717f8d7f2d9aa24595acfac8c9247d3a75793547dcdd33657d24bcceed56cd, javap -p -s -c -constants, classes WaveEntity e WaterBoltEntity.

- WaveEntity.defineSynchedData: SLAMMING=false, LIFESPAN=10, WAITING_TICKS=0, Y_ROT=0, WAVE_SCALE=1; mage substitui lifespan/yaw. getDimensions usa dimensão base x WAVE_SCALE, atualização chama refreshDimensions. tick 12–44 se waiting>0 decrementa no servidor, invisível, retorna. Slamming soma 1 a slamProgress enquanto <10 e descarta quando ==10 (57–102), sem return explícito após discard. Gravidade -0.04 fora da água/bolha se noGravity=false. Forward=rotateY(-yaw)(0,0,0.2*min(activeWaveTicks/10,1)^2). tick 502–527 solicita ataque em cada tick ativo no servidor. Depois move SELF com delta*0.9+forward e grava componentes x0.99/y0.98/z0.99. Slamming também inicia se activeWaveTicks>lifespan ou activeWaveTicks>10 e velocidade horizontal <0.04 (570–609); incrementa activeWaveTicks ao final. Cada alvo filtrado provoca setSlamming(true) e knockback independentemente do retorno hurt. Com escala 1, dano solicitado 3+0.2*slamProgress. Campo owner usado diretamente em damageSources e filtros; construtor atribui owner e UUID, getOwner resolve UUID no servidor se campo null, mas attackEntities não chama getter. NBT adicional somente Owner/Lifespan, não slamming/progress/activeWaveTicks/waiting/scale; não garantir owner resolvido após reload.
- WaterBoltEntity construtor: dieIn=-1, ricochet=false, seekAmount=.3f; caster não Player => posição eyeY-.1, setOwner(caster); BUBBLING default false e UUID alvo empty sincronizados, mage define bubbling e UUID. tick 14–158 servidor: alvo resolvido, (tickCount>3 ou seekAmount>.3d), dieIn=-1, distância>1.5 e (tickCount<20 ou seekAmount>.3d e tickCount<40), v'=v*(1-(seekAmount-.3f)*.3f)+normalize(alvo.pos+(0,.85*altura,0)-pos)*seekAmount. Preservar diferença literal float/double no gate. tick 330–365 descarta no ramo noneMatch do predicado de block states e fora da água/bolha; não atribuir significado adicional sem bootstrap. Outro ramo v*0.9 e gravidade -0.07 quando aplicável. Posição antes de ProjectileUtil.getHitResultOnMoveVector; impact não MISS passa EventHooks.onProjectileImpact e só chama onHit se não cancelado (655–693). onHitEntity no servidor exige !ownedBy(hit) e tickCount>2, então damageMobs e dieIn=5 se era -1. onHitBlock no servidor chama damageMobs e mesmo contador sem gate de idade. tick 693–721 decrementa dieIn positivo e descarta em zero; hits adicionais nesse intervalo não têm guarda dieIn no onHitEntity/onHitBlock. damageMobs solicita 3 via ACCompat.hurt e somente se aceito+bubbling solicita BUBBLED 200; ricochet ramo opcional default false não alterado pelo Mage. NBT adicional read/write somente Bubbling sem chamada super nesses overrides: não garantir persistência de owner/target UUID/ricochet/dieIn.

Escopo N2 fechado para o perfil addon: parâmetros/tier/gates host, bases, consumidores do atributo e rotas independentes, seleção, autoria e limites de estado. Dano, knockback e efeito são solicitações, não resultados garantidos. Não transformar wave, bolt, Bubbled ou barter em casts novos do addon. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
