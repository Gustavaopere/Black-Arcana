# Invader Cataclysm Koboleton

**Estado:** ✅ contrato técnico estático regular certificado; variante Ancient condicionada (Ancient Reforging não localizado na modlist). NO_MUTATION, hook e QA não verificados.

## Identidade e proveniência

Apothic Compats 0.2.4.2, `apothic_compats-0.2.4.2.jar`, CF 8483936, SHA-1 declarado `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; MC 1.21.1, NeoForge 21.1.250, Java 21. SHA-256 e paridade binária não comprovados. Perfil de invader, não entidade ou magia nova. Target `cataclysm:koboleton`, registrado MONSTER em Cataclysm 3.33, registry blob `679845dda69e95c66619fdfbe7b25950dcad556a`; [classe](https://github.com/lender544/new1.20.1/blob/025834103d897b723de7e56b890313949606bb98/src/main/java/com/github/L_Ender/cataclysm/entity/AnimationMonster/Koboleton_Entity.java) blob `1c66a2fcae0e841c5578c4ee6c19fda80cb3db7c`, extends `Animation_Monster`, bases explícitas em `koboleton()`: follow15; speed .4; attack3; HP25; armor0; step1.25; knockback resistance .25. Não inferir valores herdados ou configuração efetiva.

## Perfis e parâmetros

### Regular

ID `apothic_compats:cataclysm/koboleton`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/cataclysm/koboleton.json) blob `e685c48d86994d8057417815487b49da5fd03dd9`; codec `apotheosis:invader`, alvo `cataclysm:koboleton`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"cataclysm"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"dimensions":["minecraft:overworld"]},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]},"weights":{"ascent":{"quality":0.1,"weight":100},"summit":{"quality":0.1,"weight":100},"pinnacle":{"quality":0.1,"weight":100}}}`.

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

ID `apothic_compats:cataclysm/ancient/koboleton`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/cataclysm/ancient/koboleton.json) blob `32be42c26b8311d26447d88679f900aba8aa4d71`; codec `apotheosis:invader`, alvo `cataclysm:koboleton`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"cataclysm"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"dimensions":["minecraft:overworld"]},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]},"weights":{"pinnacle":{"quality":0.1,"weight":10}}}`.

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

ApothMobEvents.trySpawnInvader → InvaderRegistry/Constraints/TieredWeights → Invader.createBoss/initBoss → ChancedEffectInstance.create/RandomAttributeModifier.apply → BasicBossData.applyGearSet → LootController/NBT/bonus loot. NATURAL/CHUNK_GENERATION de Monster original, contexto jogador, cooldown, chance/superfície do host, filtro dimensão e checks spawn. O filtro Monster incide no spawn original; createBoss carrega o alvo por ID e converte para Mob. Peso efetivo max(0,weight+Math.round(luck*quality)), tier ausente zero; raridade sorteada das chaves stats e pesos host. AABB declarada não equivale à hitbox real. StepFunction default .01; modificadores permanentes se atributo existe; chance default 1, amplifier zero-based, duração Integer.MAX_VALUE para não Creeper. Estado NBT apoth.boss e apoth.boss.rarity, saúde max, gear e bonus loot nativos. Sem cast/mana/charges próprios; alvo entidade gerada, cooldown spawn e tier autoridade host. IA e habilidades próprias pertencem a Cataclysm; não inferir dano, loot, equipamento ou spawn final.

## Validação e interoperabilidade

[Evidência compartilhada](EVIDENCE-INVADERS-0.2.4.2.md) fixa source, classes, registry, fórmulas e consumidores. Pontos observáveis: seleção ponderada, atributos permanentes, gear e marca de invader. Sem mutação, sem duplicar spawn/loot/custos; fail-closed. Certificado de fonte regular não comprova configuração efetiva, paridade SHA-256, hook ou QA físico.
