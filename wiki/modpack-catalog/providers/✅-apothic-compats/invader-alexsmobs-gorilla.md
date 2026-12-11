# Invader Alexsmobs Gorilla

**Estado:** ✅ contrato técnico estático N2 — perfil regular, dano por valor base, alteração de atributos, objetivos, tame e owner delimitados; Ancient condicionado. NO_MUTATION.

## Identidade e proveniência

Apothic Compats 0.2.4.2, `apothic_compats-0.2.4.2.jar`, CF 8483936, SHA-1 declarado `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; MC 1.21.1, NeoForge 21.1.250, Java 21. SHA-256 publisher `a03cabe9638a810f214865d1c4ab22651895fb14a2b408bf6f49008af8875930`; 1107 recursos data idênticos à fonte pinada; sem presumir paridade de código compilado. Target Alex's Mobs Continued 2.1.13, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. [Artefato](https://github.com/Gustavaopere/Black-Arcana/actions/runs/36949047824/artifacts/11202548934) jar-entries.txt: `com/github/alexthe666/alexsmobs/entity/EntityGorilla.class`, loot `data/alexsmobs/loot_table/entities/gorilla.json`. Não prova registro ou atributos. Source de outra versão não promovida.

## Perfis e parâmetros

### Regular

ID `apothic_compats:alexsmobs/gorilla`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/alexsmobs/gorilla.json) blob `c9ae460926024548d60fd10a288511aaff68ee3e`; codec `apotheosis:invader`, alvo `alexsmobs:gorilla`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"alexsmobs"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"dimensions":["minecraft:overworld"]},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]},"weights":{"frontier":{"quality":0.1,"weight":100},"ascent":{"quality":0.1,"weight":100},"summit":{"quality":0.1,"weight":100},"pinnacle":{"quality":0.1,"weight":100}}}`.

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

ZIP [16427748894](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48595759071/artifacts/16427748894), SHA-256 `e3762882006832149e7e0fbb89f472bcd7a56eeae8df6e3d069f3d87c82db4d6`; JAR CF 8856498 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8` (hashes.txt). `javap -p -s -c -constants com.github.alexthe666.alexsmobs.entity.EntityGorilla`.

Bases explícitas do builder: MAX_HEALTH=30; FOLLOW_RANGE=32; ARMOR=0; ATTACK_DAMAGE=7; KNOCKBACK_RESISTANCE=.5; MOVEMENT_SPEED=.25. Valores efetivos dependem de operação, modificadores, clamps e caminho consumidor; não confundir base e resultado.

tick@1125–1135 lê getBaseValue de ATTACK_DAMAGE, não getAttributeValue, e solicita dano mobAttack; @1179/1192 altera HP base50 e ataque10; @1242/1255 HP30 e ataque8. Os modificadores não são necessariamente removidos; o ataque observado ignora-os. GorillaAIChargeLooker e fronteiras de tame/target delimitados abaixo.

Contrato estático regular delimitado; sem garantir resultado físico. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Fechamento N2 — dano, silverback e domesticação

[ZIP 16450479676](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48635007187/artifacts/16450479676), SHA-256 `6c58082ffc0a0514ea95412b2b35e8952dadde78e75a6479cde1247d43b2e077`, verificado; hashes.txt do target CF8856498 conforme identidade. EntityGorilla, GorillaAIChargeLooker, AMCompat, AMEntityRegistry, javap -p -s -c -constants.

- Registry clinit 185–196, lambda static 10: CREATURE, 1.15×1.35, tracking10; bakeAttributes binding192. TamableAnimal. Goals: melee vanilla prioridade2 speed1.2 following=true, charge3 speed1.6; retaliação alertOthers, OwnerHurtByTarget, OwnerHurtTarget. Não há NearestAttackableTargetGoal<Player> direto nessa classe; invader não implica hostilidade.
- doHurtTarget(Entity)Z 0–18 inicia ANIMATION_ATTACK se idle e retorna true. tick 1004–1138: servidor, target não nulo, animação e tick10; movimento horizontal .02, knockback1 via AMCompat delega LivingEntity.knockback, mobAttack(this), ATTACK_DAMAGE.getBaseValue@1125–1135, ignora retorno hurt. Não há nova checagem de distância/LoS/vivo nesse ramo; admissão vanilla separada. ADD_MULTIPLIED_BASE do perfil não é consumido por essa leitura base; não inferir dano final.
- tick 1139–1265 adulto silverback redefine HP base50, ataque10, heal50; saída HP30, ataque8, heal30. Builder ataque7 não equivale ao reset8. RefreshDimensions, sem remoção explícita de modifiers. finalizeSpawn seleciona silverback por grupo/aleatoriedade; createBoss host não chama finalizeSpawn. NBT Silverback, Standing, GorillaSitting, ForcedToSit; owner/tame herdados. hurt 0–57 verifica invulnerabilidade via AMCompat, desassenta e, se tame e causador não nulo não Player/AbstractArrow, encaminha (amount+1)/2 a super.hurt.
- GorillaAIChargeLooker.canUse 0–179: silverback não tame; pré-decrementa runDelay e testa ==0 (não <=0). Quando passa, delay100+nextInt200, Player não spectator em AABB inflate20, mais próximo que satisfaz dot(view normalizado, direção normalizada dos olhos do player aos olhos do gorilla)>1-.025/distância e LoS do player. Sem filtro creative explícito. canContinue starer e gorilla vivo. tick desassenta, poundChestCooldown50, distância>1+soma das larguras navega1.6/sprint se não sentado/em pé; dentro para, olha180/30, para sprint, se idle chest animation/stand max45; chest tick>=10 encerra. stop limpa starer, sprint false, delay300+nextInt200. Goal não chama hurt/setTarget; não inferir reachability a partir de delay inicial.
- onGetItem copia stack unitário, servidor dropa mão anterior não vazia, substitui mão; BANANAS com owner não nulo em untamed guarda UUID bananaThrowerID. canTargetItem usa GORILLA_FOODSTUFFS. tick 0–104: comida da mão, eatingTime>100 e não vazia, heal4; banana+UUID registrado+random<.3 chama AMCompat.setTame (setTame(true,true)) e setOwnerUUID, advancement se ServerPlayer, broadcasts7/6, crafting remainder se aplicável, shrink1, reset. Não presumir lado físico ou conteúdo de tags. mobInteract 29–94 tame+banana+HP<max solicita heal5/usePlayerItem, sem gate owner nesse ramo; comando exige tame, owner, item não food e resultados anteriores não SUCCESS. isFood tame+GORILLA_BREEDABLES. Coleta completa/reprodução do mod alvo fora da raiz; onGetItem e seus consumidores delimitados.
- Custo/tier/cooldown do perfil conforme host; sem mana própria. Não implementar reset/alteração de owner, atributos, gear ou marks. Ancient condicionado; QA NOT_TESTED, hook NOT_VERIFIED, NO_MUTATION.
