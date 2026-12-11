# Invader Alexsmobs Tarantula Hawk

**Estado:** ⚠️ parcial — perfil e presença de classe/loot comprovados; registry, atributos e consumidores do target não delimitados. NO_MUTATION; hook/QA não verificados.

## Identidade e proveniência

Apothic Compats 0.2.4.2, `apothic_compats-0.2.4.2.jar`, CF 8483936, SHA-1 declarado `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; MC 1.21.1, NeoForge 21.1.250, Java 21. SHA-256 publisher `a03cabe9638a810f214865d1c4ab22651895fb14a2b408bf6f49008af8875930`; sem paridade local presumida. Target Alex's Mobs Continued 2.1.13, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. [Artefato](https://github.com/Gustavaopere/Black-Arcana/actions/runs/36949047824/artifacts/11202548934) jar-entries.txt: `com/github/alexthe666/alexsmobs/entity/EntityTarantulaHawk.class`, loot `data/alexsmobs/loot_table/entities/tarantula_hawk.json`. Não prova registro ou atributos. Source de outra versão não promovida.

## Perfis e parâmetros

### Regular

ID `apothic_compats:alexsmobs/tarantula_hawk`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/alexsmobs/tarantula_hawk.json) blob `3f1cfba7766ef68ff5867b979e0d33b81dea147f`; codec `apotheosis:invader`, alvo `alexsmobs:tarantula_hawk`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"alexsmobs"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"dimensions":["minecraft:overworld"]},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]},"weights":{"frontier":{"quality":0.1,"weight":100},"ascent":{"quality":0.1,"weight":100},"summit":{"quality":0.1,"weight":100},"pinnacle":{"quality":0.1,"weight":100}}}`.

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

## Evidência residual — bases e fronteiras dos consumidores (10/12/2026)

ZIP [16427748894](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48595759071/artifacts/16427748894), SHA-256 `e3762882006832149e7e0fbb89f472bcd7a56eeae8df6e3d069f3d87c82db4d6`; JAR CF 8856498 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8` (hashes.txt). `javap -p -s -c -constants com.github.alexthe666.alexsmobs.entity.EntityTarantulaHawk`.

Bases explícitas do builder: MAX_HEALTH=18; ARMOR=4; FOLLOW_RANGE=32; MOVEMENT_SPEED=0.30000001192092896; ATTACK_DAMAGE=5. Valores efetivos dependem de operação, modificadores, clamps e caminho consumidor; não confundir base e resultado.

tick@1078–1083 solicita hurt por mobAttack(this), constante 10, não ATTACK_DAMAGE nesse callsite. Falta AIMelee/AIBury para dano, efeitos e ownership; não presume multiplicação do hit fixo.

O contrato do perfil permanece parcial até fechar a fronteira residual. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.


## Complemento de consumidores — 10/12/2026 (UTC 11/12)

ZIP [16473151880](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48681276491/artifacts/16473151880), SHA-256 `f51e1e37ac6b15aaaeb8cd15fb64761e62445189a96598b2daaa7930959fac55` conferido localmente; hashes.txt SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. `javap -p -s -c -constants`.

- `EntityTarantulaHawk$AIMelee.tick()V` @604–739: attackProgress==0 solicita ATTACK_TICK=7; attackProgress==5 chama AMCompat.doHurtTarget(Mob,Entity)Z, delega Mob.doHurtTarget, ignora retorno. Se bredBuryFlag e alvo health<=1 após tentativa, heal(5) no alvo. Solicita DEBILITATING_STING 2400 ticks se AMCompat.isArthropod (EntityTypeTags.ARTHROPOD via holder), senão 600; amp1 se bredBuryFlag, senão amp0. Não condiciona o efeito à aceitação do golpe. Distinto da chamada fixa de dano 10 em tick; não presumir que o atributo ATTACK_DAMAGE altere esse valor fixo.
- `EntityTarantulaHawk$AIBury.tick()V` @0–87 flying=false, dragging=true, inicia digging se distância quadrática ao centro buryPos <9 e !digging, grava stageX/Y/Z da presa. @88–175 digging: target.noPhysics=true, digTime++, ejectPassengers, setPos(stageX,stageY−min(3,digTime*.05f),stageZ), navigation.moveTo(stage, .8500000238418579); ramo não digging navega ao bloco com velocidade .5. Não é teleporte garantido nem prova de controle fora do goal. Consumidores do efeito e ciclo de restauração/remoção ainda pendentes.
- AMEffectRegistry referencia construtor EffectDebilitatingSting @0 da lambda; não deduzir efeitos a partir do nome. Faltam corpo do efeito, demais filtros de AIBury, persistência e autoria. NO_MUTATION; sem promover N2.


## Consumidor Debilitating Sting — 11/12/2026 UTC

[ZIP 16476022113](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48687505343/artifacts/16476022113), SHA-256 `04ace8951cdba964f781dda835e500448627562b069295a47783188339f2a99f` e hashes target 2.1.13 conferidos. `javap -p -s -c -constants com.github.alexthe666.alexsmobs.effect.EffectDebilitatingSting`.

- Construtor @14–39: efeito NEUTRAL, modifier MOVEMENT_SPEED ADD_MULTIPLIED_BASE −1.0, id alexsmobs:paralysis (AMCompat.attrModId usa namespace alexsmobs e segundo argumento). Não equivale necessariamente a zerar o valor final com outros modificadores ativos. `shouldApplyEffectTickThisTick(II)Z` guarda lastDuration e retorna duration>0.
- `applyEffectTick(LivingEntity,I)Z` @0–65 não artrópode: remove modifier alexsmobs:paralysis se presente e, se health>.5*maxHealth, solicita magic() 1 por tick de efeito; não força HP mínimo nem garante dano aceito. Artrópode @68–145: se dentro de bloco opaco, velocidade zero/noPhysics=true; noGravity recebe resultado do predicado, jumping=false; se Mob não passageiro e MoveControl de classe diferente de MoveControl base, força vetor (0,−1,0). `isEntityInsideOpaqueBlock` usa AABB centrada nos olhos com largura e profundidade .8*largura do pose, altura 1e−6, predicado de bloco sufocante e interseção da forma de colisão; não equivale a mero bloco não vazio.
- Artrópode e lastDuration==1 @145–325: solicita magic() 30*(amp+1), sem depender do retorno; se amp>0 procura bloco vazio acima a partir da posição até Y>=256, cria um Tarantula Hawk baby na posição X/Z da vítima, Y encontrado+.1; no servidor finalizeSpawn BREEDING e addFreshEntity (retorno ignorado). Restaura noGravity=false/noPhysics=false nesse ramo final, não há prova de restauração por remoção antecipada. Sem atribuição explícita do dano terminal à vespa original nem transferência de owner/gear/raridade ao baby. A amp1 do ataque reprodutivo implica pedido 60 de dano e uma tentativa de spawn, não dano/filhote garantidos.
- Restam delimitar os demais filtros do goal de enterro/combate e a persistência/owner da vespa antes da certificação. NO_MUTATION.
