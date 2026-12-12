# Invader Cataclysm Modern Remnant

**Estado:** ✅ contrato técnico estático certificado — alvo CREATURE domesticável, fronteira de persistência stock delimitada; sem variante Ancient. NO_MUTATION; hook/QA não verificados.

## Identidade e proveniência

Apothic Compats 0.2.4.2, `apothic_compats-0.2.4.2.jar`, CF 8483936, SHA-1 declarado `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; MC 1.21.1, NeoForge 21.1.250, Java 21. SHA-256 e paridade binária não comprovados. Perfil de invader, não entidade ou magia nova. Target `cataclysm:modern_remnant`, registrado CREATURE em Cataclysm 3.33, registry blob `679845dda69e95c66619fdfbe7b25950dcad556a`; [classe](https://github.com/lender544/new1.20.1/blob/025834103d897b723de7e56b890313949606bb98/src/main/java/com/github/L_Ender/cataclysm/entity/Pet/Modern_Remnant_Entity.java) blob `8bdc92e933f3aaaaa56c3998bd7390e0917a0a03`, extends `LLibraryAnimationPet`, bases explícitas em `modernremnant()`: HP150; knockback resistance .5; armor5; follow32; attack6; step1; speed .4. Não inferir valores herdados ou configuração efetiva.

## Perfis e parâmetros

### Regular

ID `apothic_compats:cataclysm/modern_remnant`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/cataclysm/modern_remnant.json) blob `eefc881be5ccdc8e5b5b7b033521c29de196f905`; codec `apotheosis:invader`, alvo `cataclysm:modern_remnant`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"cataclysm"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"dimensions":["minecraft:overworld"]},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]},"weights":{"ascent":{"quality":0.1,"weight":100},"summit":{"quality":0.1,"weight":100},"pinnacle":{"quality":0.1,"weight":100}}}`.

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

ApothMobEvents.trySpawnInvader → InvaderRegistry/Constraints/TieredWeights → Invader.createBoss/initBoss → ChancedEffectInstance.create/RandomAttributeModifier.apply → BasicBossData.applyGearSet → LootController/NBT/bonus loot. NATURAL/CHUNK_GENERATION de Monster original, contexto jogador, cooldown, chance/superfície do host, filtro dimensão e checks spawn. O filtro Monster incide no spawn original; createBoss carrega o alvo por ID e converte para Mob. Peso efetivo max(0,weight+Math.round(luck*quality)), tier ausente zero; raridade sorteada das chaves stats e pesos host. AABB declarada não equivale à hitbox real. StepFunction default .01; modificadores permanentes se atributo existe; chance default 1, amplifier zero-based, duração Integer.MAX_VALUE para não Creeper. Estado NBT apoth.boss e apoth.boss.rarity, saúde max, gear e bonus loot nativos. Sem cast/mana/charges próprios; alvo entidade gerada, cooldown spawn e tier autoridade host. IA e habilidades próprias pertencem a Cataclysm; não inferir dano, loot, equipamento ou spawn final. Domesticação, owner e consumidores específicos delimitados abaixo; a fronteira de serialização das marcas no ciclo de balde está delimitada abaixo. Categoria CREATURE não demonstra impossibilidade de spawn.

## Validação e interoperabilidade

[Evidência compartilhada](EVIDENCE-INVADERS-0.2.4.2.md) fixa source, classes, registry, fórmulas e consumidores. Pontos observáveis: seleção ponderada, atributos permanentes, gear e marca de invader. Sem mutação, sem duplicar spawn/loot/custos; fail-closed. Contrato estático não comprova configuração efetiva, paridade SHA-256, hook ou QA físico.

## Estado, domesticação e combate — evidência complementar

Ambas classes herdam AnimationPet → TamableAnimal; InternalAnimationPet e LLibraryAnimationPet são intermediárias. AnimationPet.defineSynchedData inicializa COMMAND=0 e SITTING=false; addAdditionalSaveData/readAdditionalSaveData chamam super e gravam/leem CmPetSitting/Command. removeWhenFarAway retorna false. O JSON regular não declara NBT de owner, e Invader.createBoss usa NBT inicial com id quando basic_data.nbt ausente; nenhuma chamada de tame ou atribuição de owner pelo host. O construtor da entidade executa AnimationPet.setConfigattribute(LivingEntity,double,double): se atributo existe, adiciona modificador transitório ADD_VALUE com diferença base*multiplier-base, IDs cataclysm:pet_health/pet_damage; cura à saúde máxima na parte HP. CMCommonConfig declara multiplicadores 1.0 e os recarrega do config; valor efetivo não observado. Invader.initBoss acrescenta seus próprios modificadores permanentes depois da criação e usa getAttribute, sem inventar atributo ausente.

As rotas de balde chamam addAdditionalSaveData/readAdditionalSaveData diretamente via BUCKET_ENTITY_DATA, além dos métodos default Bucketable. Pickup usa ItemUtils.createFilledResult, registra critério no servidor e descarta entidade. ModItems registra ambos os baldes via ModernRemantBucket (não ModFishBucket); ModernRemantBucket.use faz raycast sem fluido, exige hit BLOCK e level.mayInteract, chama checkExtraContent herdado, registra stat e devolve item vazio. Não há cópia explícita de getPersistentData() no código Cataclysm examinado. A fronteira de persistência stock está delimitada na seção seguinte; não equiparar pickup a morte com loot.

Modern Remnant: constructor xpReward=0, FROM_BUCKET=false. registerGoals adiciona defesa/ataque do owner, retaliation, NonTameRandomTargetGoal<LivingEntity> com predicado ModTag.MODERN_REMNANT_TARGET; tag stock contém minecraft:sniffer, replace=false (datapacks podem ampliar). ModernRemnantAIMelee.canUse exige target vivo; modo CIRCLE dura 120+nextInt(40) ticks (ou troca quando distância <5), raio 8+nextInt(4); modo MELEE volta a iniciar após 120 ticks. Ativa animação bite quando distância quadrada ≤4 e sem animação; no tick 5 da animação de 11 ticks, se distância < largura*2.5*largura*2.5+largura do alvo, usa float getAttributeValue(ATTACK_DAMAGE) em target.hurt(damageSources().mobAttack(this.mob),damage); o modificador permanente do perfil pode alterar este consumidor, sem garantir dano aceito. Tame via SNIFFER_EGG antes de EventHooks.onAnimalTame; sem cancelamento tame(player), evento 7; cancelamento evento 6. Heal(5) se domesticado, alimento do tag BONE_ITEM e HP abaixo do máximo. Pickup de balde exige isTame, não verifica isOwnedBy nessa ramificação; comando exige owner, interação não consumida, sem shift. Comando 0→1→2→0 e senta em 2; travel com sit interrompe navegação e zera vetor. NBT adicional FromBucket além do super. Na rota stock a marca não é transportada; ver fechamento abaixo.

## Fechamento N2 — ciclo de balde

NeoForge 21.1.250 Entity.java.patch serializa NeoForgeData fora de addAdditionalSaveData/readAdditionalSaveData. Os métodos Cataclysm de balde usam apenas dados adicionais e default Bucketable; MobBucketItem cria nova entidade com BUCKET, depois lê BUCKET_ENTITY_DATA. EntityType lê ENTITY_DATA separadamente; o balde recém-criado não recebe persistentData por esta rota. Invader grava apoth.boss e apoth.boss.rarity em getPersistentData. Portanto marcas antigas não são transportadas no ciclo stock delimitado; BUCKET também não satisfaz gate NATURAL/CHUNK_GENERATION de trySpawnInvader. Não significa perda de todo equipamento, modificadores, efeitos ou estado nativo; sem prova de runtime externo. [Cadeia com revisões e blobs](EVIDENCE-INVADERS-0.2.4.2.md#cataclysm--fechamento-da-fronteira-de-balde-211250). Sem paridade binária, configuração efetiva, hook ou QA. STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
