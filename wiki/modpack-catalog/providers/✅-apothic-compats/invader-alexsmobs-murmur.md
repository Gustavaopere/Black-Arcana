# Invader Alexsmobs Murmur

**Estado:** ✅ contrato técnico estático certificado — perfil regular, corpo/cabeça, autoria, dano e ciclo de vida delimitados; Ancient condicionado. NO_MUTATION; hook/QA não verificados.

## Identidade e proveniência

Apothic Compats 0.2.4.2, `apothic_compats-0.2.4.2.jar`, CF 8483936, SHA-1 declarado `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; MC 1.21.1, NeoForge 21.1.250, Java 21. SHA-256/paridade binária do addon não comprovados. Target Alex's Mobs Continued 2.1.13, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. [Artefato](https://github.com/Gustavaopere/Black-Arcana/actions/runs/36949047824/artifacts/11202548934) jar-entries.txt: `com/github/alexthe666/alexsmobs/entity/EntityMurmur.class`, loot `data/alexsmobs/loot_table/entities/murmur.json`. Não prova registro ou atributos. Source de outra versão não promovida.

## Perfis e parâmetros

### Regular

ID `apothic_compats:alexsmobs/murmur`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/alexsmobs/murmur.json) blob `464e10bb1d74196e68e70e7a2688841e1c38ca45`; codec `apotheosis:invader`, alvo `alexsmobs:murmur`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"alexsmobs"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"dimensions":["minecraft:overworld"]},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]},"weights":{"summit":{"quality":0.1,"weight":100},"pinnacle":{"quality":0.1,"weight":100}}}`.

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

ID `apothic_compats:alexsmobs/ancient/murmur`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/alexsmobs/ancient/murmur.json) blob `e246fde6968c32ce0499a2726bbe8bba340b0170`; codec `apotheosis:invader`, alvo `alexsmobs:murmur`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"alexsmobs"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"dimensions":["minecraft:overworld"]},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]},"weights":{"pinnacle":{"quality":0.1,"weight":10}}}`.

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

[Evidência compartilhada](EVIDENCE-INVADERS-0.2.4.2.md) fixa host/Placebo e consumidores; artefato comprova existência de classes/loot, não registro e bases exatos. Ancient Reforging não localizado na modlist; nenhuma execução presumida. NO_MUTATION, fail-closed, sem hook ou QA físico.

## Evidência residual — bases e fronteiras dos consumidores (10/12/2026)

ZIP [16427748894](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48595759071/artifacts/16427748894), SHA-256 `e3762882006832149e7e0fbb89f472bcd7a56eeae8df6e3d069f3d87c82db4d6`; JAR CF 8856498 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8` (hashes.txt). `javap -p -s -c -constants com.github.alexthe666.alexsmobs.entity.EntityMurmur`.

Bases explícitas do builder: MAX_HEALTH=30; FOLLOW_RANGE=48; ATTACK_DAMAGE=3; KNOCKBACK_RESISTANCE=0.30000001192092896; MOVEMENT_SPEED=0.20000000298023224. Valores efetivos dependem de operação, modificadores, clamps e caminho consumidor; não confundir base e resultado.

Classe de corpo referencia EntityMurmurHead; não há chamada direta hurt/doHurtTarget no disassembly do corpo, o que não prova ausência de ataque. Falta cabeça e seus consumidores para delimitar autoria/atributos.

A fronteira residual acima foi fechada pela extração complementar abaixo; preservada a trilha histórica. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Fechamento N2 — corpo, cabeça e mordida (10/12/2026)

ZIP [16464455523](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48653610143/artifacts/16464455523), SHA-256 `9f073d5192b54fa7d345ffe471aa3ac25a3109eb0bef608c9cb0bd34f2ab6bd9`; target SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. `javap -p -s -c -constants` de AMEntityRegistry, EntityMurmur, EntityMurmurHead, EntityMurmurHead$AttackGoal, EntityMurmurHead$MoveController, EntityAINearestTarget3D e AMCompat.

- Registry `lambda$static$107` registra `murmur` MONSTER 0.7×1.45 tracking 8; `lambda$static$108` registra `murmur_head` MONSTER .55×.55 tracking 8. Binding de builders @1614 e @1632. Corpo: bases acima. Cabeça separada: HP30, follow48, attack3, speed .20000000298023224. A dimensão registrada não equivale à AABB do perfil.
- `EntityMurmur.tick` @51–100: servidor, `getHead()==null` cria nova cabeça, grava UUID e ID sincronizado; `createHead` constrói `EntityMurmurHead(this)` e chama `addFreshEntity`, ignorando retorno. Não é outro invader selecionado pelo perfil; não copia gear, marcas, modificadores ou efeitos do corpo nesse caminho. Corpo resolve UUID no ServerLevel, ID no cliente. NBT `HeadUUID`; cabeça persiste `BodyUUID`, resolve corpo correspondente. Cabeça remove-se DISCARDED quando corpo removido ou ausente após tickCount>20; não presume morte/loot pelo descarte.
- Corpo registra FloatGoal0, AnimalAILeaveWater1, AnimalAIWanderRanged2 (55,1,14,7), HurtByTargetGoal0. Cabeça: AttackGoal1; retaliação1, Player2 (intervalo10), AbstractVillager3 (intervalo30), ambos mustSee=false/mustReach=true; `EntityAINearestTarget3D` delimita aquisição. `tick` @303–382 sincroniza alvo vivo com corpo mediante canAttack; rejeição pelo corpo limpa ambos. Quando recolhida e corpo vivo, retorna ao pescoço+Y .550000011920929; distância<1 reposiciona, caso contrário v normalizado ×.3 com alvo vivo ou ×.15 sem alvo, noPhysics=true até proximidade.
- AttackGoal.canUse exige alvo vivo; start zera time/cooldown; stop recolhe e desativa raiva. `tick` @51–121: distância corpo/alvo>16 e time>30 solicita navegação do corpo 1.35; >64 recolhe. Cooldown==0 estende cabeça; após time>30 persegue eye position a 1.3. @436–528: distância cabeça/olhos do alvo <1.5 e LoS, define biteCooldown=5+nextInt(15), solicita `hurt(mobAttack(head),5.0f)` e ignora retorno. @572–589 decrementa cooldown positivo inclusive na mesma execução; não equivale a cooldown absoluto de 5–19 ticks de servidor. Não lê ATTACK_DAMAGE do corpo nem da cabeça nesse callsite. Autoria = cabeça. Nenhum consumo mana/charge.
- `EntityMurmurHead.hurt` @0–40: invulnerabilidade antes; se corpo resolvido, solicita dano original ×.5 ao corpo via AMCompat.hurt (delega Entity.hurt); se aceito retorna true; caso contrário aplica dano original à cabeça via Monster.hurt. `isInvulnerableTo` inclui IN_WALL. Não afirmar divisão garantida de dano, dupla aplicação ou resultado pós mitigação.
- O perfil e `Invader.createBoss` atuam no corpo registrado; atributos efetivos do corpo influenciam consumidores vanilla do próprio corpo, mas o ataque fixo da cabeça e seu builder separado não recebem propagação automática. Ancient mantém gate ausente. Hooks/QA NÃO verificados; nenhuma mutação ou runtime implementado.
