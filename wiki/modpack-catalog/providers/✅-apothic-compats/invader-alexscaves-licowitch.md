# Invader Alexscaves Licowitch

**Estado:** ✅ contrato técnico estático N2 certificado — perfil regular; variantes Ancient quando existentes condicionadas. NO_MUTATION; hook/QA não verificados.

## Identidade e proveniência

Apothic Compats 0.2.4.2, `apothic_compats-0.2.4.2.jar`, CF 8483936, SHA-1 declarado `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; MC 1.21.1, NeoForge 21.1.250, Java 21. SHA-256/paridade binária do addon não comprovados. Target Alex's Caves Continued 1.0.10, SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`, SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`. [Artefato](https://github.com/Gustavaopere/Black-Arcana/actions/runs/36947136917/artifacts/11202366754) jar-entries.txt: classe `LicowitchEntity.class`, loot `data/alexscaves/loot_table/entities/licowitch.json`. Não prova registro ou atributos. Source de outra versão não promovida.

## Perfis e parâmetros

### Regular

ID `apothic_compats:alexscaves/licowitch`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/alexscaves/licowitch.json) blob `4adb85b320d42b76390d5d6dc80b13391a7ce440`; codec `apotheosis:invader`, alvo `alexscaves:licowitch`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"alexscaves"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"biomes":"#apothic_compats:is_candy_cavity"},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_ranged"],"frontier":["#frontier_ranged"],"ascent":["#ascent_ranged"],"summit":["#summit_ranged"],"pinnacle":["#pinnacle_ranged"]},"weights":{"ascent":{"quality":0.1,"weight":100},"summit":{"quality":0.1,"weight":100},"pinnacle":{"quality":0.1,"weight":100}}}`.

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

ID `apothic_compats:alexscaves/ancient/licowitch`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/alexscaves/ancient/licowitch.json) blob `b621f8df9d12de8e57bf35a219cf7e9f7251871c`; codec `apotheosis:invader`, alvo `alexscaves:licowitch`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"alexscaves"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"biomes":"#apothic_compats:is_candy_cavity"},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_ranged"],"frontier":["#frontier_ranged"],"ascent":["#ascent_ranged"],"summit":["#summit_ranged"],"pinnacle":["#pinnacle_ranged"]},"weights":{"pinnacle":{"quality":0.1,"weight":10}}}`.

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

ApothMobEvents.trySpawnInvader → InvaderRegistry/Constraints/TieredWeights → Invader.createBoss/initBoss → ChancedEffectInstance.create/RandomAttributeModifier.apply → BasicBossData.applyGearSet → LootController/NBT/bonus loot. NATURAL/CHUNK_GENERATION de Monster original, jogador, cooldown, chance/superfície por dimensão e checks spawn do host; seleção por ID, createBoss converte para Mob. Peso max(0,weight+Math.round(luck*quality)), tier omitido zero, raridade restrita às chaves stats. AABB declarada não é hitbox real. StepFunction default .01, modificador permanente apenas se atributo presente, chance de efeito default 1, amplifier zero-based, duração 6000 para Creeper e Integer.MAX_VALUE demais. Marcas apoth.boss/raridade, saúde max, gear/bonus loot host; sem mana/charges próprios. IA, owner, bases, estado persistente e dano/loot/spawn final não inferidos.

## Interoperabilidade e validação

[Evidência compartilhada](EVIDENCE-INVADERS-0.2.4.2.md) fixa host/Placebo e consumidores; artefato comprova existência de classes/loot, não registro e bases exatos. Ancient Reforging não localizado na modlist; nenhuma execução presumida. NO_MUTATION, fail-closed, sem hook ou QA físico.

## Evidência residual — registro, builders e consumidores parciais (10/12/2026)

ZIP [16427849799](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48595759071/artifacts/16427849799), SHA-256 `087e957993d19e541aaef7d5decaf5177cff37da4d1755dfd57fa2f92d3121bd`, conferido localmente; `hashes.txt` confirma JAR CF 8856293 SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`. Disassembly `javap -p -s -c -constants` de ACEntityRegistry e `com.github.alexmodguy.alexscaves.server.entity.living.LicowitchEntity`; literal em static initializer e binding de EntityAttributeCreationEvent.put pelos offsets abaixo. A dimensão é a largura × altura registrada; não é AABB declarada no perfil nem dimensão após escala. As bases explícitas de createAttributes() não são valores efetivos. Os modificadores permanentes do host não substituem bases e não garantem consumo por rotas customizadas. As pendências de registro e bases das seções anteriores foram superadas; consumidores adicionais ainda necessários, sem certificação antecipada.

- Registro literal 1285 e binding builder 894; categoria MONSTER, dimensão 0.8 × 1.9 blocos.
- Bases explícitas: MOVEMENT_SPEED .25; MAX_HEALTH 40; ATTACK_DAMAGE 3; FOLLOW_RANGE 48.
- registerGoals instala LicowitchAttackGoal; tickPossessedEntity(Entity) offset39 chama Mob.setTarget, killAllPossessedEntities() offset81 chama Entity.hurt. Não confundir dano de controle de possuídos com golpe regular. Falta goal e classes downstream para delimitar ataque e autoria.

NO_MUTATION / NOT_VERIFIED / NOT_TESTED; sem promoção de certificado. Reprodução: JAR pinado e classes acima, mais consumidores ainda pendentes.


## Complemento causal — ataque, feitiços e caldeirão (11/12/2026 UTC)

[ZIP 16479856762](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48695217226/artifacts/16479856762), SHA-256 `789ea74ee7e3eb8cabcdc6317920382b3248324dd0578d64e0e396b4f5c0c05c`, conferido; target 1.0.10 CF 8856293 SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`. `javap -p -s -c -constants`, classes LicowitchAttackGoal, LicowitchEntity, SpinningPeppermintEntity, SugarStaffHexEntity, PossessedByLicowitch, LicowitchUseCrucibleGoal.

- LicowitchAttackGoal.tick()V decrementa cooldowns positivos e, se duration>200 e checkReachCooldown==0, agenda nova checagem em 100+nextInt(40), solicita teleporte para bottom center do alvo se canTeleport e não alcançável. Seleção de ataque com alvo vivo, LoS e sem animação: peppermint cooldown80, hex200, potion100 (último exige d<10 e alvo sem HUNGER). Ramos aleatórios sequenciais, não três chances independentes; peppermint d<10 SPELL0 tick18, hex d<7 SPELL1 tick36, potion d<10 swing tick6. stop reseta contadores de cooldown/duration; não inferir consumo de mana ou stack do perfil.
- peppermintAttack(LivingEntity)V cria 3 SpinningPeppermintEntity com owner licowitch, yaw=180−atan2(dx,dz)*180/pi+(i−1)*30, raio inicial3.5, fase i*120, velocidade inicial 12/8 conforme modo. tick @62–74 sobrescreve raio3 e velocidade7; no modo straight, aceleração (0,0,−.01*speed) rotacionada por −yaw, quando sujeito a gravidade multiplica vetor por .899999976 e acrescenta Y−.08; colisão vertical acrescenta Y .899999976 e escala X/Z .4. No modo orbital centro inicialmente posição corrente, aproxima centro do olho do alvo do owner mob com deslocamento limitado a1 vezes .05, ângulo +=speed, raio=min(1,tickCount/30)*3, delta=.05*speed*(posição desejada−posição). Lifespan default200, seeking −1; descarte no servidor quando timer<=0. hurtEntities: LivingEntity na AABB, owner existente, não aliado, !=owner e filtro isFriendlyFire da witch (Witch ou mob possuído pela mesma Licowitch ou self); mobProjectile(this,owner) com valor fixo3, knockback .3000000119 após hurt aceito; seeking!=-1 com hit aceito implica discard. Classe estende Entity, não Projectile: não equiparar nome do DamageSource ao teste de classe do consumidor projectile_damage do host. NBT Owner UUID, lifespan, despawnsIn, Straight, AroundX/Y/Z, SpinSpeed/Radius, StartAngle/SpinAngle; resolução owner por UUID no servidor.
- hexAttack(LivingEntity)V: se lista de possuídos<3 e nextBoolean, procura posição até15 tentativas (x/z nextInt20−10, y por altura do olho+nextInt4, ground abaixo e ray COLLIDER/NONE MISS). createRandomPossessedMob usa um float: limiares .1 Candicorn, .2 Gummy Bear, .5 Gumbeeper, .65 Caramel Cube, .75 Gingerbread Man, restante Caniac. finalizeSpawn MOB_SUMMONED, setPossessedByLicowitch, addFreshEntity com retorno ignorado; registra UUID, não há cópia de gear/raridade do invader. Alternativa cria SugarStaffHexEntity no chão, owner witch, delta horizontal .25*(alvoGround−selfGround). Entity, lifespan default100, escala1, dimensões 4*escala × .25; noPhysics e delta*(.7,.8,.7). hurtEntities(boolean) no tick usa AABB e distância<=4, filtros owner/aliados, indirectMagic(this,owner) 1 normal/6 quando restante<5, knockback .899999976 no ramo final independente do retorno de hurt. NBT owner/lifespan/despawnsIn; não presumir escala persistida nem dano multiplicado pelo projectile_damage. tickPossessedEntity define ID de posse e alvo; killAllPossessedEntities solicita magic()300 sem owner atacante explícito, não golpe do invader.
- potionAttack usa ThrownPotion, owner da witch, dx/dz incluem velocidade do alvo, dy=eyeY−1.1000000238−selfY+.2*hypot(dx,dz), speed .75/inaccuracy8. Strong Hunger registrado HUNGER 1800 ticks amp4; resultado splash depende da aplicação vanilla e não é duração garantida. Sem shrink de stack no produtor. Witch imune a HUNGER; cura própria via animação EAT, cooldown200, heal5 no tick90. Teleporte: progresso>=40 setPos destino, limpa destino no servidor, cooldown200+nextInt300. Goal aleatório testa isUnobstructed em AABB deslocada; não estender esta garantia à rota de ataque.
- LicowitchUseCrucibleGoal.canUse exige alvo inexistente/morto e NO_ANIMATION; cooldown inicial10, reset350+nextInt200, reutiliza lastCruciblePos elegível com cooldown10; busca POI CONVERSION_CRUCIBLE_KEY raio32, ordena por distância, chance nextInt4==0. canWitchUseCrucibleAt: ConversionCrucibleBlockEntity, witchMode aceito para posição lembrada; senão sem convertingToBiome, filledLevel==0 e !witchMode. tick pode solicitar teleporte se inalcançável, usa LoS; setWitchModeDuration(10), rerollWantedItem e markUpdated; copia getWantItem para mão (não retira de inventário), swing tick4 cria ItemEntity de cópia, velocidade normalizada .13 + Y .4, setNeverPickUp, addFreshEntity sem checar retorno, toss cooldown50. Consumidor do caldeirão e atribuição dos efeitos de conversão ainda requerem confirmação; mantida retenção residual em vez de promover apenas com os feitiços. NO_MUTATION.

## Fechamento do consumidor do caldeirão — 11/12/2026 UTC

[Run 48706933787, artifact 16483174029](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48706933787/artifacts/16483174029), ZIP SHA-256 `16c0db8047a6fb1cef3d238bfc89e2cca7dda562175b32dde4e3b8e697beb958`; hashes.txt confirma JAR CF 8856293 SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`, SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`. `javap -p -s -c -constants` de ConversionCrucibleBlockEntity e LicowitchUseCrucibleGoal.

- `LicowitchUseCrucibleGoal.tick()V` @371–405 renova modo por 10 ticks e reroll/markUpdated apenas na transição de inativo para ativo. `isWitchMode()Z` é witchModeDuration>0; `setWitchModeDuration(I)V` escreve o campo. `rerollWantedItem()V` @53–82 escolhe LICOWITCH_RADIANT_ESSENCE no modo Witch. Não é retirada de recurso do inventário do jogador.
- `ConversionCrucibleBlockEntity.tick(Level,BlockPos,BlockState,ConversionCrucibleBlockEntity)V` @672–840, ramo servidor, a cada 5 ticks consulta ItemEntity no/acima do bloco; testa item por identidade contra wantStack.getItem (não equivalência de componentes); consome uma unidade e termina a busca no ramo de correspondência. `consumeItem(ItemStack)V` @0–42 shrink(1), filledLevel=min(filledLevel+1, modo Witch?6:10), reroll, splashTimer=10. Nenhum owner/caster da entidade de item exigido nesse consumidor. @948–1009 decrementa o modo no ramo servidor; ao expirar zera fill, limpa biome, displayStack e wantStack, biomeColor=-1 e markUpdated. `readCrucibleData` @124–132 e `saveAdditional` @140–148 persistem WitchModeDuration.
- A rota de conversão de bioma em tick @220–399 exige fill>=10, convertingToBiome não nulo e !isWitchMode; conversionTime até100, chamadas de spread no servidor e convertBiome. A rota de enchimento da witch tem teto6 e não satisfaz essa conversão; não atribuir modificação de bioma ao ataque, ao afixo ou ao modo Witch. Conversão normal por jogadores é mecânica do host Alex's Caves, não uma ação do perfil invader. Authority: goal/BlockEntity do target; não duplicar consumo nem usar hook mutador sem contrato. N2 do perfil regular fechado; hook/QA permanecem não verificados, NO_MUTATION.
