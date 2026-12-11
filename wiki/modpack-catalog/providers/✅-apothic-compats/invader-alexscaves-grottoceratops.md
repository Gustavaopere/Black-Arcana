# Invader Alexscaves Grottoceratops

**Estado:** ✅ contrato técnico estático N2 — perfil regular, aquisição reativa, dano, cura e estado do target comprovados; Ancient condicionado. NO_MUTATION.

## Identidade e proveniência

Apothic Compats 0.2.4.2, `apothic_compats-0.2.4.2.jar`, CF 8483936, SHA-1 declarado `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; MC 1.21.1, NeoForge 21.1.250, Java 21. SHA-256 publisher a03cabe9638a810f214865d1c4ab22651895fb14a2b408bf6f49008af8875930; 1107 recursos data idênticos ao source (ver [inventário](SOURCE-ROSTER-0.2.4.2.md)), sem paridade de código compilado presumida. Target Alex's Caves Continued 1.0.10, SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`, SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`. [Artefato](https://github.com/Gustavaopere/Black-Arcana/actions/runs/36947136917/artifacts/11202366754) jar-entries.txt: classe `GrottoceratopsEntity.class`, loot `data/alexscaves/loot_table/entities/grottoceratops.json`. Não prova registro ou atributos. Source de outra versão não promovida.

## Perfis e parâmetros

### Regular

ID `apothic_compats:alexscaves/grottoceratops`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/alexscaves/grottoceratops.json) blob `14161d66ab1f95292fa3c7a034d3b885d40ca2b7`; codec `apotheosis:invader`, alvo `alexscaves:grottoceratops`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"alexscaves"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"biomes":"#apothic_compats:is_primordial_caves"},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]},"weights":{"summit":{"quality":0.1,"weight":100},"pinnacle":{"quality":0.1,"weight":100}}}`.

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

ZIP [16427849799](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48595759071/artifacts/16427849799), SHA-256 `087e957993d19e541aaef7d5decaf5177cff37da4d1755dfd57fa2f92d3121bd`, conferido localmente; `hashes.txt` confirma JAR CF 8856293 SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`. Disassembly `javap -p -s -c -constants` de ACEntityRegistry e `com.github.alexmodguy.alexscaves.server.entity.living.GrottoceratopsEntity`; literal em static initializer e binding de EntityAttributeCreationEvent.put pelos offsets abaixo. A dimensão é a largura × altura registrada; não é AABB declarada no perfil nem dimensão após escala. As bases explícitas de createAttributes() não são valores efetivos. Os modificadores permanentes do host não substituem bases e não garantem consumo por rotas customizadas. As pendências de registro e bases das seções anteriores foram superadas; consumidores adicionais ainda necessários, sem certificação antecipada.

- Registro literal 265 e binding builder 180; categoria CAVE_CREATURE, dimensão 2.3 × 2.5 blocos.
- Bases explícitas: ATTACK_DAMAGE 10; MOVEMENT_SPEED .2; KNOCKBACK_RESISTANCE .9; FOLLOW_RANGE 32; MAX_HEALTH 50; ARMOR 8.
- Builder termina com ACCompat.temptable; herda DinosaurEntity. hurt(DamageSource,float) chama DinosaurEntity.hurt no offset 18; GrottoceratopsMeleeGoal instalado. Efeitos herdados e ataque delimitados na seção de fechamento abaixo.

NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Reprodução: JAR pinado, classes acima e complemento abaixo.


## Fechamento N2 — combate, cura e estado

[ZIP 16459236042](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48646622395/artifacts/16459236042), SHA-256 5e6db645cdac23f596e5ac6999868518d913a13b55c908e135b0df7f5bf375e7, hashes do target conferidos. GrottoceratopsEntity, DinosaurEntity, GrottoceratopsMeleeGoal, GrottoceratopsEatPlantsGoal, ACCompat.

- registerGoals 185–217: HurtByTargetGoal prioridade 1 exclui GrottoceratopsEntity e setAlertOthers; nenhum NearestAttackableTargetGoal<Player> nessa variante. Invader por si não implica ataque imediato ao jogador. MeleeGoal prioridade 1, canUse alvo vivo. Seleção de ram/tail quando distância < soma das larguras +3 e NO_ANIMATION; animações 20 ticks, ram coeficiente 1 e tail 1.5, janelas ticks 11–12. checkAndDealDamage 0–127 exige LoS e distância < soma das larguras +1, lê AttributeInstance.getValue de ATTACK_DAMAGE, solicita dano mobAttack(this) multiplicado pelo coeficiente, depois ACCompat.knockback (= delegação LivingEntity.knockback) força .8+.5*coeficiente, sem condicionar ao retorno hurt. Navegação 1.35 fora de ramo de animação. Aumento de ATTACK_DAMAGE afeta esse valor solicitado; ATTACK_KNOCKBACK não é lido pelo método; escala altera larguras usadas nos gates, não substituir pela AABB de spawn do JSON.
- hurt 0–21 multiplica dano recebido por .75 se entidade direta VallumraptorEntity, depois delega DinosaurEntity.hurt. tick 157–199 solicita heal(5) se CHEW (40 ticks) ou CHEW_FROM_GROUND (60) e tick da animação > duração-1; tick 251–278 a cada 100 ticks, saúde < max efetivo, solicita heal(2). Não garantir cura líquida nem inferir multiplicador HEALING_RECEIVED sem host/AA. tick 278–347 decrementa resetAttackerCooldown positivo; quando <=0, servidor, não baby e lastHurtByMob nulo/morto, setTarget(lastHurtByMob) e cooldown 600.
- EatPlantsGoal prioridade 5, range do construtor 16; canContinue exige super e mão principal vazia; acceptedDistance largura+1. isValidTarget lê bloco acima: CURLY_FERN lower ou tag GROTTOCERATOPS_FOOD_BLOCKS; tick quando alcançado e idle inicia CHEW_FROM_GROUND, após tick>15 solicita destroyBlock(pos,false), ignora retorno; se estado anterior CURLY_FERN, solicita FIDDLEHEAD. Não há checagem própria de mobGriefing nesse método; não afirmar destruição aceita. Cura decorre de animação, não do retorno do destroyBlock. isFood TREE_STAR, setInLove chama super e CHEW se idle; getBreedOffspring cria nova entidade via ACCompat.createEntity, sem copiar modifiers/marcas nessa chamada.
- DinosaurEntity estende TamableAnimal; NBT delega super e grava/recupera Command, Egg, AltSkin (Retro true legado =>1). travel cancela path e zera entrada quando dancing/sitting, depois delega. canOwnerMount, canOwnerCommand, tamesFromHatching, onFeedMixture retornam false e não têm overrides na variante. isAlliedTo trata owner quando tame e outros TamableAnimal do mesmo owner, depois fallback. Não atribuir owner pelo invader. O ciclo autônomo de reprodução/ovo é fronteira do target e não do perfil de geração; não afirmar transmissão dos modificadores a descendentes. O contrato cobre a geração e o mob resultante, não catálogo independente de reprodução nem gameplay do target inteiro.
- Intervenção potencial: parâmetros de atributo e tier no host, consumo do atributo no checkAndDealDamage, gates de IA e cura; hooks mutadores não comprovados, não implementar. Custo inicial/chance/cooldown do perfil conforme host acima, nenhum cast/mana próprio. Ancient condicionado à presença não observada. QA física NOT_TESTED, NO_MUTATION.
