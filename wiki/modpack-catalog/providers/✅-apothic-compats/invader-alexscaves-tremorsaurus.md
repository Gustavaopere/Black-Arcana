# Invader Alexscaves Tremorsaurus

**Estado:** ✅ contrato técnico estático N2 certificado — perfil regular; Ancient condicionado à dependência opcional ausente da modlist. NO_MUTATION; hook/QA não verificados.

## Identidade e proveniência

Apothic Compats 0.2.4.2, `apothic_compats-0.2.4.2.jar`, CF 8483936, SHA-1 declarado `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; MC 1.21.1, NeoForge 21.1.250, Java 21. SHA-256 publisher `a03cabe9638a810f214865d1c4ab22651895fb14a2b408bf6f49008af8875930`; 1107 recursos data idênticos à fonte pinada; sem presumir paridade de código compilado. Target Alex's Caves Continued 1.0.10, SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`, SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`. [Artefato](https://github.com/Gustavaopere/Black-Arcana/actions/runs/36947136917/artifacts/11202366754) jar-entries.txt: classe `TremorsaurusEntity.class`, loot `data/alexscaves/loot_table/entities/tremorsaurus.json`. Não prova registro ou atributos. Source de outra versão não promovida.

## Perfis e parâmetros

### Regular

ID `apothic_compats:alexscaves/tremorsaurus`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/alexscaves/tremorsaurus.json) blob `db1e27257f20f827d87e1c04352568742a2d61bf`; codec `apotheosis:invader`, alvo `alexscaves:tremorsaurus`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"alexscaves"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"biomes":"#apothic_compats:is_primordial_caves"},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]},"weights":{"pinnacle":{"quality":0.1,"weight":100}}}`.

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

ID `apothic_compats:alexscaves/ancient/tremorsaurus`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/alexscaves/ancient/tremorsaurus.json) blob `77931c27c8dd42b1b37b10fcd8e66c22936e5496`; codec `apotheosis:invader`, alvo `alexscaves:tremorsaurus`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"alexscaves"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"biomes":"#apothic_compats:is_primordial_caves"},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]},"weights":{"pinnacle":{"quality":0.1,"weight":10}}}`.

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

## Evidência residual — registro, builders e consumidores parciais (10/12/2026)

ZIP [16427849799](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48595759071/artifacts/16427849799), SHA-256 `087e957993d19e541aaef7d5decaf5177cff37da4d1755dfd57fa2f92d3121bd`, conferido localmente; `hashes.txt` confirma JAR CF 8856293 SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`. Disassembly `javap -p -s -c -constants` de ACEntityRegistry e `com.github.alexmodguy.alexscaves.server.entity.living.TremorsaurusEntity`; literal em static initializer e binding de EntityAttributeCreationEvent.put pelos offsets abaixo. A dimensão é a largura × altura registrada; não é AABB declarada no perfil nem dimensão após escala. As bases explícitas de createAttributes() não são valores efetivos. Os modificadores permanentes do host não substituem bases e não garantem consumo por rotas customizadas. As pendências de registro e bases das seções anteriores foram superadas; consumidores adicionais ainda necessários, sem certificação antecipada.

- Registro literal 299 e binding builder 222; categoria CAVE_CREATURE, dimensão 2.5 × 3.85 blocos.
- Bases explícitas: ATTACK_DAMAGE 14; MOVEMENT_SPEED .2; KNOCKBACK_RESISTANCE .9; FOLLOW_RANGE 32; MAX_HEALTH 150; ARMOR 8.
- Builder termina ACCompat.temptable, herda DinosaurEntity. tick 232–274 alterna velocidade base .35/.2; 588–610 riderHitEntity recebe mobAttack(this) com ATTACK_DAMAGE efetivo; outra rota 1047–1060 solicita 5+nextInt(2), independente do stat. Falta base, goal e ACCompat para limites de targeting/knockback e montagem.

NO_MUTATION / NOT_VERIFIED / NOT_TESTED; sem promoção de certificado. Reprodução: JAR pinado e classes acima, mais consumidores ainda pendentes.

## Complemento — mordida, presa e rugido

[ZIP 16459236042](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48646622395/artifacts/16459236042), SHA-256 `5e6db645cdac23f596e5ac6999868518d913a13b55c908e135b0df7f5bf375e7`; hashes target 1.0.10 conferidos. TremorsaurusEntity, TremorsaurusMeleeGoal e DinosaurEntity, ACCompat.
- canUse exige target vivo e não dancing; start running=!isVehicle, stop running=false. tick move1, look, tryRoar. Distância < soma das larguras+1 e idle permite seleção: (!random.nextBoolean && max(altura,largura do alvo)<2) ou isFlyingTarget encaminha a shake se adulto, senão bite; demais bite. checkAndDealDamage nos ticks 11–12 de bite exige LoS e distância < larguras+2, lê ATTACK_DAMAGE efetivo por AttributeInstance.getValue e solicita mobAttack(this), knockback .5 com deslocamento self−target, não ATTACK_KNOCKBACK; retorno hurt não condiciona knockback.
- tryRoar idle/cooldown0 fixa 200+nextInt200, decremento enquanto positivo. scareMobs AABB inflate(30,10,30), LivingEntity excluindo tag RESISTS_TREMORSAURUS_ROAR e aliados; PathfinderMob elegível não sentado limpa target/lastHurtByMob e recebe tentativa de fuga; tame recebe WEAKNESS 200 amp0 ambient/visible true. Não inferir conteúdo da tag nem resultado de navegação.
- tick 940–1081 resolve HeldMobId !=-1, até tick35 move presa em direção a getShakePreyPos, a cada10 solicita mobAttack(this) 5+nextInt(2), não lê ATTACK_DAMAGE; depois escala velocidade .60000002384. Assim multiplicadores de dano do invader não escalam automaticamente essa rota. onFeedMixture SERENE_SALAD + STUNNED remove efeito, visual, incrementa tentativas servidor; sucesso tentativas>3 e nextInt(2)==0 ou >8, solicita tame do player e broadcast. canOwnerMount para não baby.
- As fronteiras de ACFlyingAnimals, STUNNED e montaria estão delimitadas na seção final. NO_MUTATION.


## Fechamento N2 — produtor da alimentação e fronteiras causais (11/12/2026 UTC)

[ZIP 16479856762](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48695217226/artifacts/16479856762), SHA-256 `789ea74ee7e3eb8cabcdc6317920382b3248324dd0578d64e0e396b4f5c0c05c` calculado localmente; hashes.txt confirma SHA-1 e SHA-256 target 1.0.10. `javap -p -s -c -constants`.

- `com.github.alexmodguy.alexscaves.server.item.PrehistoricMixtureItem.interactLivingEntity(ItemStack,Player,LivingEntity,InteractionHand)InteractionResult` @0–48: lê DataComponents.FOOD via ACCompat.food; exige lado não cliente, alvo Mob, canFeedMob e FOOD não nulo; heal(nutrition) do componente antes do callback. @51–71 chama DinosaurEntity.onFeedMixture(stack,player); retorno true pula o ramo genérico de efeitos. Se false, @74–148 aplica as instâncias devolvidas por ACCompat.foodEffects (retornos addEffect ignorados) e, no caso de SERENE_SALAD, solicita removeEffect(STUNNED). @216–264: se !Player.isCreative, shrink(1) do stack e tenta adicionar uma BOWL ao inventário, se falha solicita drop(BOWL,true); retorna SUCCESS independentemente do resultado de domesticação. Ramo inelegível delega Item.interactLivingEntity @265–274. Custo de uma unidade por interação elegível, não por sucesso; sem mana. Cura inicial vem de nutrition do componente efetivo, não de multiplicador de dano. `canFeedMob(Player,Mob)Z` @0–41 autoriza explicitamente Tremorsaurus com STUNNED e SERENE_SALAD; @75–97 regra geral aceita se target nulo ou distinto do player (exceção Relicheirus/PRIMORDIAL_SOUP @42–74 alheia a estes perfis). Nenhum teste de creative no gate de domesticação; creative só evita gasto.

- TremorsaurusMeleeGoal.isFlyingTarget()Z @0–10 delega ACFlyingAnimals.isFlyingAnimal(Entity)Z, que testa exclusivamente instanceof net.minecraft.world.entity.animal.FlyingAnimal; não testa voo atual. STUNNED é predicado de entrada e removido no callback, não produzido pela ação de domesticação ou pelo JSON do invader. O efeito externo não é um novo cast do perfil; conteúdo dinâmico da tag RESISTS_TREMORSAURUS_ROAR não é fixado. wantsToAttack(LivingEntity,LivingEntity)Z @0–48 recusa outro Tremorsaurus se tameAttempts>0 ou STUNNED; demais delegados ao pai. onFeedMixture @89–157 incrementa contador no servidor, sorteia 1/2 apenas quando tentativas>3, garante solicitação de tame quando >8; NBT TameAttempts escrito/lido, além de estado herdado. Não garante sucesso físico da interação.
- getRiddenInput(Player,Vec3)Vec3 @0–45 retorna (xxa*.35,0,zza*.8*(zza<0?.5:1)); getRiddenSpeed(Player)F @0–8 lê MOVEMENT_SPEED efetivo. getControllingPassenger() retorna primeiro passageiro se Player, senão null; não equivale a validação de owner nesse corpo. DinosaurEntity.mobInteract @328–353 solicita startRiding no servidor no ramo de mount elegível, retorno true resulta CONSUME. tickRidden @6–53, se input horizontal !=0, orienta pelo player e limpa target.
- onKeyPacket(Entity,I)V @0–67 exige isPassengerOfSameVehicle; key2 com meter>=1 e animação idle/null solicita ROAR, gira e zera meter. tick @900–940 aumenta meter por .0035 a cada tick isVehicle até min(1,meter+.0035), zera quando não vehicle; ~286 ticks partindo de zero, sujeito a float/tick. key3 @67–207, idle/null, raycast até 10 com predicado !self && !isAlliedTo, guarda EntityHitResult, escolhe shake se (nextBoolean && largura<2) ou FlyingAnimal; senão bite. Não confundir raycast 10 com alcance efetivo de hit. O método é callsite observável, não autorização de pacote nem homologação da segurança de rede.
- tick @508–664 no ramo servidor: bite em tick11–12, LoS e distância < larguras+2, solicita mobAttack(this) com ATTACK_DAMAGE efetivo, knockback .5 em LivingEntity independentemente do retorno hurt, limpa riderHitEntity. @667–794 seleciona riderHitEntity se LivingEntity ou target; vivo, distância <10 montado / <5.5 não montado, SHAKE_PREY e tick<=35: seta HeldMobId; fora desse ramo limpa ID e referência quando havia presa. Dano fixo 5–6 e deslocamento já descritos; não atribuir dano ao rider. NBT de tentativas não implica persistência do meter/referência rider. Atributos do perfil afetam HP, movimento, ataque e escala nas rotas efetivamente leitoras, não o dano fixo. Sem hook autorizado; NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
