# Invader Alexscaves Caniac

**Estado:** ✅ contrato técnico estático N2 do perfil regular; Ancient condicionado. NO_MUTATION; hook/QA não verificados.

## Identidade e proveniência

Apothic Compats 0.2.4.2, `apothic_compats-0.2.4.2.jar`, CF 8483936, SHA-1 declarado `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; MC 1.21.1, NeoForge 21.1.250, Java 21. SHA-256 publisher a03cabe9638a810f214865d1c4ab22651895fb14a2b408bf6f49008af8875930; 1107 recursos data idênticos ao source (ver [inventário](SOURCE-ROSTER-0.2.4.2.md)), sem paridade de código compilado presumida. Perfil de dados, não entidade ou magia nova. Target instalado Alex's Caves Continued 1.0.10, SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`, SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`, publisher CF 8856293. [Artefato de auditoria 11202366754](https://github.com/Gustavaopere/Black-Arcana/actions/runs/36947136917/artifacts/11202366754), hashes.txt e jar-entries.txt verificados nesta sessão: `com/github/alexmodguy/alexscaves/server/entity/living/CaniacEntity.class` e `data/alexscaves/loot_table/entities/caniac.json`. Existência não prova o binding de EntityType, categoria ou fórmula de atributos. Source pública de outra versão não é promovida.

## Perfis e parâmetros

### Regular

ID `apothic_compats:alexscaves/caniac`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/alexscaves/caniac.json) blob `355fee8102e4577cbe15f1ea4c2793695da6aaaf`; codec `apotheosis:invader`, alvo `alexscaves:caniac`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"alexscaves"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"biomes":"#apothic_compats:is_candy_cavity"},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]},"weights":{"ascent":{"quality":0.1,"weight":100},"summit":{"quality":0.1,"weight":100},"pinnacle":{"quality":0.1,"weight":100}}}`.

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

ID `apothic_compats:alexscaves/ancient/caniac`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/alexscaves/ancient/caniac.json) blob `d323dd725232561522837a8d973a1913a0973ca3`; codec `apotheosis:invader`, alvo `alexscaves:caniac`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"alexscaves"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"biomes":"#apothic_compats:is_candy_cavity"},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]},"weights":{"pinnacle":{"quality":0.1,"weight":10}}}`.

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

[Evidência compartilhada](EVIDENCE-INVADERS-0.2.4.2.md) fixa host e Placebo, fórmulas e consumidores. JSON e arquivo exato de presença comprovados; falta disassembly do registro/atributos e fronteiras causalmente relevantes de CaniacEntity na 1.0.10. Não confundir loot resource com registry. NO_MUTATION, fail-closed, sem hook ou QA físico.

## Evidência residual — registro, builders e consumidores parciais (10/12/2026)

ZIP [16427849799](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48595759071/artifacts/16427849799), SHA-256 `087e957993d19e541aaef7d5decaf5177cff37da4d1755dfd57fa2f92d3121bd`, conferido localmente; `hashes.txt` confirma JAR CF 8856293 SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`. Disassembly `javap -p -s -c -constants` de ACEntityRegistry e `com.github.alexmodguy.alexscaves.server.entity.living.CaniacEntity`; literal em static initializer e binding de EntityAttributeCreationEvent.put pelos offsets abaixo. A dimensão é a largura × altura registrada; não é AABB declarada no perfil nem dimensão após escala. As bases explícitas de createAttributes() não são valores efetivos. Os modificadores permanentes do host não substituem bases e não garantem consumo por rotas customizadas. As pendências de registro e bases das seções anteriores foram superadas; consumidores reavaliados no complemento abaixo.

- Registro literal 1132 e binding builder 768; categoria MONSTER, dimensão 0.9 × 2.3 blocos.
- Bases explícitas: MOVEMENT_SPEED .25; MAX_HEALTH 38; ATTACK_DAMAGE 2; FOLLOW_RANGE 48.
- tick() 268–281 e 300–315 lê ATTACK_DAMAGE via AttributeInstance.getValue para o dano solicitado por hurtMobsFromArmSwing(ZFF)V; knockback solicitado .1. Método 205/250 filtra aliado/friendly fire da Licowitch, 260–275 exige distância <3.15 e chama ACCompat.hurt, 278–305 aplica knockback apenas no ramo aceito. tick 395–456 troca base de MOVEMENT_SPEED .4 em corrida, .25 ao sair. canBeAffected rejeita HUNGER além do super; shouldDropLoot exige possession ID −1 além do super. ACCompat e PossessedByLicowitch demonstrados abaixo.

NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Reprodução: JAR pinado e classes acima, complemento abaixo.

## Fechamento causal — extração complementar

[ZIP 16451526289](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48635007187/artifacts/16451526289), SHA-256 60bdc9d6c6770aa312e41b6197160c0995d7a2239f6ec7f750eae87aef365605 verificado; JAR 1.0.10 CF8856293 SHA-256 36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c. Disassembly javap -p -s -c -constants de classes indicadas e ACCompat; não executar runtime.

**CaniacEntity / CaniacMeleeGoal.** registerGoals 16–53 instala fuga de Wolf (10, speeds 1/1.2), melee priority 1; HurtByTarget priority 1 e Player priority 2 (mustSee=true, mustReach=false, 111–148). CaniacMeleeGoal.canUse exige alvo vivo; stop zera corrida/spin/chase. tick usa distância, largura do alvo/própria e animações; na rota de agarrar, após tick15 e vetor de distância menor que 10, ajusta movimento do alvo; ticks 20–22, linha de visão e distância <3.5 solicitam mobAttack(this) com dano fixo 3 (180–215), independente de ATTACK_DAMAGE. Lunge ticks 11–13 altera movimento próprio; escolha aleatória nextInt(15)==0 quando 4<dist<12 e sem animação. tick do mob exige spin>0 e vivo, ramo servidor testa wrapDegrees(armRot)%180>75 em cada braço, usa ATTACK_DAMAGE efetivo e knockback .1; hurtMobsFromArmSwing 0–34 tem chance .1 de dano×1.5 e knockback 1. Centro do AABB = posição + vetor (±.75,1,1.25)×getScale rotacionado por −yBodyRot; cubo ±1 de lado em cada eixo (35–137), não se escala o raio do cubo. Busca LivingEntity NO_CREATIVE_OR_SPECTATOR; exclui self, aliado e mesmo EntityType (149–220); se possuído e Licowitch válida, friendly fire encerra o método inteiro, não apenas pula alvo (223–256); distância estrita <3.15 e hurt aceito antes do knockback. PossessedByLicowitch.getPossessingLicowitch resolve ID −1 como null, senão Level.getEntity(id) se Licowitch. Licowitch.isFriendlyFire 0–32 compara ID do possuído, 33–53 Witch ou self. ACCompat.hurt/knockback delegam diretamente Entity.hurt e LivingEntity.knockback, portanto resistência/aceitação continuam nativas. Possession id é estado sincronizado; não há override de save/read adicionais no Caniac; não injeta possession no perfil. Sem promessa de loot efetivo, inclusive shouldDropLoot. A base de velocidade é reescrita na corrida, não o modificador permanente.

STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
