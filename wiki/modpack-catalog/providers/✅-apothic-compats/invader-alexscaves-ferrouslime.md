# Invader Alexscaves Ferrouslime

**Estado:** ✅ contrato técnico estático N2 — perfil regular, aquisição de alvo, dano, merge/split e lifecycle comprovados; Ancient condicionado. NO_MUTATION.

## Identidade e proveniência

Apothic Compats 0.2.4.2, `apothic_compats-0.2.4.2.jar`, CF 8483936, SHA-1 declarado `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; MC 1.21.1, NeoForge 21.1.250, Java 21. SHA-256 publisher a03cabe9638a810f214865d1c4ab22651895fb14a2b408bf6f49008af8875930; 1107 recursos data idênticos ao source (ver [inventário](SOURCE-ROSTER-0.2.4.2.md)), sem paridade de código compilado presumida. Target Alex's Caves Continued 1.0.10, SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`, SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`. [Artefato](https://github.com/Gustavaopere/Black-Arcana/actions/runs/36947136917/artifacts/11202366754) jar-entries.txt: classe `FerrouslimeEntity.class`, loot `data/alexscaves/loot_table/entities/ferrouslime.json`. Não prova registro ou atributos. Source de outra versão não promovida.

## Perfis e parâmetros

### Regular

ID `apothic_compats:alexscaves/ferrouslime`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/alexscaves/ferrouslime.json) blob `99cf199880bbeb7e4a611af35ec4062403d11063`; codec `apotheosis:invader`, alvo `alexscaves:ferrouslime`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"alexscaves"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"biomes":"#apothic_compats:is_magnetic_caves"},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]},"weights":{"summit":{"quality":0.1,"weight":100},"pinnacle":{"quality":0.1,"weight":100}}}`.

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

[Evidência compartilhada](EVIDENCE-INVADERS-0.2.4.2.md) fixa host/Placebo e consumidores; artefato comprova existência de classes/loot, não registro e bases exatos. Ancient Reforging não localizado na modlist; nenhuma execução presumida. NO_MUTATION, fail-closed, sem hook ou QA físico.

## Evidência residual — registro, builders e consumidores parciais (10/12/2026)

ZIP [16427849799](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48595759071/artifacts/16427849799), SHA-256 `087e957993d19e541aaef7d5decaf5177cff37da4d1755dfd57fa2f92d3121bd`, conferido localmente; `hashes.txt` confirma JAR CF 8856293 SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`. Disassembly `javap -p -s -c -constants` de ACEntityRegistry e `com.github.alexmodguy.alexscaves.server.entity.living.FerrouslimeEntity`; literal em static initializer e binding de EntityAttributeCreationEvent.put pelos offsets abaixo. A dimensão é a largura × altura registrada; não é AABB declarada no perfil nem dimensão após escala. As bases explícitas de createAttributes() não são valores efetivos. Os modificadores permanentes do host não substituem bases e não garantem consumo por rotas customizadas. As pendências de registro e bases das seções anteriores foram superadas; consumidores reavaliados no complemento abaixo.

- Registro literal 163 e binding builder 96; categoria MONSTER, dimensão 0.85 × 0.85 blocos.
- Bases explícitas: ATTACK_DAMAGE 2; MOVEMENT_SPEED .35; MAX_HEALTH 10.
- tick 68–113 redefine bases HP=clamp(10×headCount,10,100) e ataque=clamp(2×headCount,2,10) quando progresso de merge chega a 5 e headCount mudou; 116–156 lê HP máximo efetivo e solicita heal(ceil(max−health)) se headCount>0 e health<max. Ataque secundário tick 241–296 requer attackProgress≥3, alvo não nulo e distância<getSlimeSize(1), solicita mobAttack(this), dano fixo 4+2×headCount (não usa ATTACK_DAMAGE). doHurtTarget define ATTACK_TICK=10 e chama super. split/makeSlime cria novo alvo por ACCompat.createEntity, copia nome/noAI/invulnerabilidade/cooldown, remove original DISCARDED; não inferir transporte de marcas NBT. ACCompat demonstrado abaixo.

NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Reprodução: JAR pinado e classes acima, complemento abaixo.

## Fechamento causal — extração complementar

[ZIP 16451526289](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48635007187/artifacts/16451526289), SHA-256 60bdc9d6c6770aa312e41b6197160c0995d7a2239f6ec7f750eae87aef365605 verificado; JAR 1.0.10 CF8856293 SHA-256 36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c. Disassembly javap -p -s -c -constants de classes indicadas e ACCompat; não executar runtime.

**FerrouslimeEntity.** ACCompat.doHurtTarget delega LivingEntity.doHurtTarget; MeleeGoal.tick 51–118 testa distância <1+getSlimeSize(1), LoS e cooldown=0; solicita golpe nativo (ATTACK_DAMAGE efetivo), grava cooldown 10 e decrementa no mesmo tick. Segundo ataque fixo e bases de merge conforme seção anterior. getSlimeSize(p) offsets 0–32: min(3.2f, (float)(ln(headCount−1+getMergeProgress(p))+1)×1.2f), getMergeProgress(p) = (prev+(curr−prev)×p)×.2; não há clamp inferior explícito da função. getDefaultDimensions escala dimensões herdadas por getSlimeSize(1), distinto do size JSON. HEADS inicial 1, ATTACK_TICK inicial 0, ambos sincronizados; setHeadCount escreve diretamente, sem clamp; classe não sobrescreve save/read adicionais. FormGoal.canUse exige vivo e mergeCooldown<=0, procura Ferrouslime mais próximo em AABB inflate30 (100 ticks sem target/20 com target no contador de busca); canContinue exige ambos canForm e distância<32. tick move speed1, quando distância<=.5+(widthA+widthB)/2 e outro ainda canForm soma headCounts no sobrevivente, descarta outro e fixa mergeCooldown600. Não copia atributos/marks do outro. split e remove em morte com headCount>=2 criam duas entidades com n/2 e n−floor(n/2), cooldown1200; ACCompat.createEntity chama EntityType.create(Level) diretamente, makeSlime 0–93 copia apenas posição, headCount, nome, noAI, invulnerabilidade, mergeCooldown e rotações, não marcas apoth nem modifiers; requests addFreshEntity não comprovam aceitação. Não tratar discard como morte nem propagar automaticamente invader. dropFromLootTable só delega se headCount<=1; não afirmar que isso bloqueia todos os listeners externos de bonus loot. isNoGravity true, checkFallDamage sem ação, canBeAffected exclui MAGNETIZING. A fronteira residual MobTarget3DGoal<Player> foi resolvida na extração complementar abaixo.

NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Fechamento N2 — aquisição tridimensional

[ZIP 16459236042](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48646622395/artifacts/16459236042), SHA-256 `5e6db645cdac23f596e5ac6999868518d913a13b55c908e135b0df7f5bf375e7` conferido; hashes.txt confirma SHA-1 e SHA-256 do JAR alvo 1.0.10 acima. `FerrouslimeEntity.registerGoals()V` 103–142: HurtByTargetGoal prioridade 1 sem classes excluídas explícitas; MobTarget3DGoal<Player> prioridade 2 com mustSee=true, overload de três argumentos. `MobTarget3DGoal.<init>(Mob,Class,boolean)V` 0–7 encaminha exatamente ao construtor vanilla de NearestAttackableTargetGoal; `getTargetSearchArea(D)AABB` 0–13 usa mob.getBoundingBox().inflate(d,d,d), não o size do perfil, nem uma esfera fixa. Não há filtro extra no overload usado. O goal de melee canUse exige target vivo e tick moveTo(speed=1), LoS e limiar já descrito; stop zera cooldown. Não confundir aquisição com hit aceito ou LookAtPlayerGoal (8 blocos, só olhar). O host modifica atributos/gear do sobrevivente original; criação de entidades-filhas e merge não são novos casts/objetos independentes deste addon. Limite: valores efetivos e spawn físico dependem do host/configuração; sem integração mutadora homologada. NO_MUTATION / fail-closed.
