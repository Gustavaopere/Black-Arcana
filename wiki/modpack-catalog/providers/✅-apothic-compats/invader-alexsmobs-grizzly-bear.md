# Invader Alexsmobs Grizzly Bear

**Estado:** ✅ contrato técnico estático N2 certificado — perfil regular, golpes animados, mitigação, montaria e domesticação delimitados; Ancient condicionado. NO_MUTATION; hook/QA não verificados.

## Identidade e proveniência

Apothic Compats 0.2.4.2, `apothic_compats-0.2.4.2.jar`, CF 8483936, SHA-1 declarado `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; MC 1.21.1, NeoForge 21.1.250, Java 21. SHA-256 publisher `a03cabe9638a810f214865d1c4ab22651895fb14a2b408bf6f49008af8875930`; 1107 recursos data idênticos ao source pinado ([inventário](SOURCE-ROSTER-0.2.4.2.md)); paridade local não presumida. Target Alex's Mobs Continued 2.1.13, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. [Artefato](https://github.com/Gustavaopere/Black-Arcana/actions/runs/36949047824/artifacts/11202548934) jar-entries.txt: `com/github/alexthe666/alexsmobs/entity/EntityGrizzlyBear.class`, loot `data/alexsmobs/loot_table/entities/grizzly_bear.json`. Não prova registro ou atributos. Source de outra versão não promovida.

## Perfis e parâmetros

### Regular

ID `apothic_compats:alexsmobs/grizzly_bear`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/alexsmobs/grizzly_bear.json) blob `fc8e71b7dc3fbd23a1408ce8d22582243b78eb9f`; codec `apotheosis:invader`, alvo `alexsmobs:grizzly_bear`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"alexsmobs"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"dimensions":["minecraft:overworld"]},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]},"weights":{"frontier":{"quality":0.1,"weight":100},"ascent":{"quality":0.1,"weight":100},"summit":{"quality":0.1,"weight":100},"pinnacle":{"quality":0.1,"weight":100}}}`.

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

ID `apothic_compats:alexsmobs/ancient/grizzly_bear`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/alexsmobs/ancient/grizzly_bear.json) blob `ede839da9b960307dad90d15e3818b323c45e0ff`; codec `apotheosis:invader`, alvo `alexsmobs:grizzly_bear`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"alexsmobs"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"dimensions":["minecraft:overworld"]},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]},"weights":{"pinnacle":{"quality":0.1,"weight":10}}}`.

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

ZIP [16427748894](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48595759071/artifacts/16427748894), SHA-256 `e3762882006832149e7e0fbb89f472bcd7a56eeae8df6e3d069f3d87c82db4d6`; JAR CF 8856498 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8` (hashes.txt). `javap -p -s -c -constants com.github.alexthe666.alexsmobs.entity.EntityGrizzlyBear`.

Bases explícitas do builder: MAX_HEALTH=55; ATTACK_DAMAGE=8; KNOCKBACK_RESISTANCE=0.6000000238418579; MOVEMENT_SPEED=.25. Valores efetivos dependem de operação, modificadores, clamps e caminho consumidor; não confundir base e resultado.

tick@1220 invoca AMCompat.doHurtTarget após animationTick>3; @1245 e @1303 em animationTick=7. Não confundir chamadas com dano efetivo. Falta AMCompat e objetivos locais, inclusive targeting e tame.

Fronteira residual fechada pelo complemento abaixo; preservada a trilha histórica. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.


## Fechamento N2 — combate, owner e atributos (10/12/2026)

ZIP [16467459860](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48675051107/artifacts/16467459860), SHA-256 `ca5c06b7735a011d7f103beb1099722d2f8f78b391d8ff7e46e2f157215f9a63`; hashes.txt confirma SHA-1/SHA-256 do target indicado acima. Reprodução: `javap -p -s -c -constants`: EntityGrizzlyBear, $MeleeAttackGoal, $AttackPlayerGoal, $HurtByTargetGoal, AMCompat, AMTagRegistry e AMEntityRegistry.

- Registry `lambda$static$0`: CREATURE 1.6×1.8, tracking10, binding bakeAttributes em initializeAttributes @12; dimensões em pé 1.7×2.75 declaradas, refreshDimensions não equivale à AABB do perfil. TamableAnimal, não pressupor hostilidade por se tornar invader. Goals: SitWhenOrdered1, followOwner2 (1.2, distâncias5/2), melee4 (1.25, following=true); target OwnerHurtByTarget1, OwnerHurtTarget2, retaliação3, AttackPlayerGoal5, outro Player6, NonTameRandomTargetGoal Fox7/Wolf8. AttackPlayerGoal constrói intervalo3, mustSee=true/mustReach=true, followDistance5, rejeita baby, AprilFoolsFlag>=1 e honeyed; retaliação baby avisa outros e para, alertOther só Grizzly adulto. Ally: se tame, owner, outro TamableAnimal do mesmo owner ou aliado do owner; senão delega ao pai. Não inferir uma regra universal de exclusão para todos os caminhos de ataque.
- MeleeAttackGoal.amCheckAndPerformAttack(LivingEntity,D)V @0–92 compara distância² <= 3+largura alvo (a função retorna esse valor diretamente, não o eleva ao quadrado), idle ou SNIFF, seleciona MAUL com primeiro nextBoolean=true, senão SWIPE_L ou R com segundo boolean. MAUL duração20, SNIFF12, SWIPE_R15, SWIPE_L20 ticks. tick @996–1150 pode substituir alvo local por lastHurtMob do primeiro Player passageiro se distância<largura própria+3, não aliado, UUID diferente do próprio; escolhe animação se idle/sniff. A fonte do golpe continua o urso, não o passageiro.
- tick @1171–1365: target local não nulo, distância<larguras somadas+2.5; MAUL solicita golpe quando animationTick%5==0 e >3, SWIPE_L/R no tick7. AMCompat.doHurtTarget(Mob,Entity)Z delega Mob.doHurtTarget(Entity)Z, não há override de dano direto na classe. Rota usa atributos efetivos do Mob (não constante do perfil), autoria nativa; retorno ignorado. Swipes também pedem knockback .5, yaw±90, componentes sin(rad),−cos(rad), via AMCompat→LivingEntity.knockback, independentemente da aceitação do golpe. Sem nova LoS nesse trecho; não prometer quantidade de hits aceitos ou DPS. O passo de sprint é guardado pelo lado servidor, não existe side guard explícito em cada callsite de dano; autoridade do engine permanece.
- isInvulnerableTo: msgId igual a sting ou IN_WALL, senão pai. hurt @0–58 verifica invulnerabilidade, desassenta, se causador DamageSource.getEntity não nulo, tame, não Player e não AbstractArrow, passa (amount+1)/3 a TamableAnimal.hurt. Não trocar getEntity por getDirectEntity; não interpretar fórmula como redução constante de 2/3, nem dano pós-armadura.
- onGetItem(ItemEntity)V copia stack de tamanho1, se mão anterior não vazia pede drop no servidor, substitui main hand. Se GRIZZLY_TAMEABLES, owner do ItemEntity não nulo e honeyed, grava salmonThrowerID do owner; senão null. canTargetItem usa GRIZZLY_FOODSTUFFS. tick @165–702 ativa alimentação/sentado, eatingTime>100 e mão não vazia: tag GRIZZLY_HONEY → honeyed=true, heal10, honeyedTime700; demais heal4. Se GRIZZLY_TAMEABLES, não tame, UUID salvo e nextFloat<.3, AMCompat.setTame(true)→setTame(true,true), setOwnerUUID, avanço se ServerPlayer e broadcast7 (6 se falha do sorteio). Reaproveita crafting remainder e shrink1; sem side guard explícito neste segmento. Servidor decrementa honeyedTime e desliga honeyed quando <=0. Tags são predicados do registry, conteúdo efetivo depende de datapacks; não presumir itens a partir do nome. isFood exige tame+GRIZZLY_BREEDABLES.
- mobInteract @184–353: resultados prévios diferentes de SUCCESS, tame, isOwnedBy, item não food; se não shift e adulto chama Player.startRiding; senão alterna command 0/1/2 (2 senta/forcedSit). getControllingPassenger escolhe primeiro Player entre passageiros, não revalida owner. getRiddenSpeed lê MOVEMENT_SPEED efetivo; input X=.25×xxa, Z=.5×zza (recuo mais .5), se zza==0 retorna ZERO. tickRidden com input não nulo de movimento orienta yaw/pitch do passageiro (pitch×.25), step1, para navegação, limpa target e sprint=true. travel zera input se sentado. Montaria não dá autoridade para atribuir dano ao jogador. tick servidor @1451–1532: vivo, tame e adulto, decrementa FurTime; quando <=0 solicita BEAR_FUR e reinicia 24000+nextInt(24000), sem garantir drop.
- NBT próprio Honeyed, Snowy, Standing, BearSitting, ForcedToSit, SnowPerm, FurTime, BearCommand; owner/tame no pai. honeyedTime, salmonThrowerID e animationTick não são persistidos por addAdditionalSaveData próprio. Anger timer declara 20–39 segundos via TimeUtil, sem afirmar que todos os caminhos escrevem estado. Custo/tier do host, sem mana própria. Atributos do invader podem alimentar dano vanilla e velocidade, mas não justificam alterar owner, attack timers, gear ou NBT. Ancient condicionado; hook NOT_VERIFIED, QA NOT_TESTED, NO_MUTATION/fail-closed.
