# Invader Cataclysm Deepling Brute

**Estado:** ✅ contrato técnico estático regular certificado; Ancient condicionado. NO_MUTATION, hook/QA não verificados.

## Identidade e parâmetros

ID `apothic_compats:cataclysm/deepling_brute`; entidade `cataclysm:deepling_brute`; codec `apotheosis:invader`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"cataclysm"}]`. Apothic Compats 0.2.4.2, CF 8483936 SHA-1 declarado 46d3699a4af63531fe84c69fdd2623fbe71fbc75; MC 1.21.1 NeoForge 21.1.250 Java 21. [JSON regular](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/cataclysm/deepling_brute.json) blob `67e9392e8d83314b6adca63335dccfdad9688153`. Basic data `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"dimensions":["minecraft:overworld"]},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]},"weights":{"ascent":{"quality":0.1,"weight":100},"summit":{"quality":0.1,"weight":100},"pinnacle":{"quality":0.1,"weight":100}}}`. Cataclysm 3.33 registry/class pinados; valores base declarados HP60 speed .29 attack5 follow20 armor8 knockback resistance .35; não inferir resultado após configurações/atributos/equipamento.

### apotheosis:uncommon

Encantamento: chance 0.25; níveis `{"primary":20,"secondary":12}`; efeitos `[{"amplifier":1,"effect":"minecraft:fire_resistance"}]`.

| Atributo | Operação | Valor |
|---|---|---|
| `minecraft:generic.max_health` | `add_value` | `{"min":20,"max":60}` |
| `minecraft:generic.movement_speed` | `add_multiplied_base` | `{"min":0.15,"max":0.2}` |
| `minecraft:generic.attack_damage` | `add_multiplied_base` | `{"min":0.2,"max":0.4}` |
| `minecraft:generic.knockback_resistance` | `add_value` | `0.3` |
| `minecraft:generic.scale` | `add_multiplied_total` | `{"min":-0.15,"max":0.25}` |

### apotheosis:rare

Encantamento: chance 0.35; níveis `{"primary":23,"secondary":15}`; efeitos `[{"amplifier":1,"effect":"minecraft:fire_resistance"}]`.

| Atributo | Operação | Valor |
|---|---|---|
| `minecraft:generic.max_health` | `add_value` | `{"min":40,"max":90}` |
| `minecraft:generic.movement_speed` | `add_multiplied_base` | `{"min":0.15,"max":0.25}` |
| `minecraft:generic.attack_damage` | `add_multiplied_base` | `{"min":0.25,"max":0.5}` |
| `minecraft:generic.knockback_resistance` | `add_value` | `0.4` |
| `minecraft:generic.scale` | `add_multiplied_total` | `{"min":-0.15,"max":0.25}` |

### apotheosis:epic

Encantamento: chance 0.6; níveis `{"primary":35,"secondary":25}`; efeitos `[{"amplifier":1,"effect":"minecraft:fire_resistance"}]`.

| Atributo | Operação | Valor |
|---|---|---|
| `minecraft:generic.max_health` | `add_value` | `{"min":80,"max":150}` |
| `minecraft:generic.movement_speed` | `add_multiplied_base` | `{"min":0.25,"max":0.4}` |
| `minecraft:generic.attack_damage` | `add_multiplied_base` | `{"min":0.3,"max":0.65}` |
| `minecraft:generic.knockback_resistance` | `add_value` | `0.5` |
| `minecraft:generic.armor` | `add_value` | `4` |
| `minecraft:generic.armor_toughness` | `add_value` | `10` |
| `minecraft:generic.scale` | `add_multiplied_total` | `{"min":-0.15,"max":0.25}` |

### apotheosis:mythic

Encantamento: chance 0.75; níveis `{"primary":35,"secondary":25}`; efeitos `[{"amplifier":1,"effect":"minecraft:fire_resistance"}]`.

| Atributo | Operação | Valor |
|---|---|---|
| `minecraft:generic.max_health` | `add_value` | `{"min":110,"max":180}` |
| `minecraft:generic.movement_speed` | `add_multiplied_base` | `{"min":0.3,"max":0.65}` |
| `minecraft:generic.attack_damage` | `add_multiplied_base` | `{"min":0.7,"max":1.05}` |
| `minecraft:generic.knockback_resistance` | `add_value` | `0.8` |
| `minecraft:generic.armor` | `add_value` | `10` |
| `minecraft:generic.armor_toughness` | `add_value` | `20` |
| `minecraft:generic.scale` | `add_multiplied_total` | `{"min":-0.15,"max":0.25}` |

## Ancient — condicionado

ID `apothic_compats:cataclysm/ancient/deepling_brute`, [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/cataclysm/ancient/deepling_brute.json) blob `92b7648d7842c7852bf889146ff651fe75c8cc90`; gates `[{"type":"neoforge:mod_loaded","modid":"cataclysm"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`, size `{"height":1,"width":1}`, basic data `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"dimensions":["minecraft:overworld"]},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]},"weights":{"pinnacle":{"quality":0.1,"weight":10}}}`. Ancient Reforging não localizado na modlist.

### ancientreforging:ancient

Encantamento: chance 0.95; níveis `{"primary":40,"secondary":30}`; efeitos `[{"amplifier":1,"effect":"minecraft:fire_resistance"}]`.

| Atributo | Operação | Valor |
|---|---|---|
| `minecraft:generic.max_health` | `add_value` | `{"min":220,"max":450}` |
| `minecraft:generic.movement_speed` | `add_multiplied_base` | `{"min":0.5,"max":0.8}` |
| `minecraft:generic.attack_damage` | `add_multiplied_base` | `{"min":0.8,"max":1.5}` |
| `minecraft:generic.knockback_resistance` | `add_value` | `1.2` |
| `minecraft:generic.armor` | `add_value` | `20` |
| `minecraft:generic.armor_toughness` | `add_value` | `25` |
| `minecraft:generic.scale` | `add_multiplied_total` | `{"min":-0.15,"max":0.25}` |

## Cadeia, targeting, custos e estado

ApothMobEvents.trySpawnInvader → InvaderRegistry/Constraints/TieredWeights → Invader.createBoss/initBoss → ChancedEffectInstance.create/RandomAttributeModifier.apply → BasicBossData.applyGearSet → LootController/NBT/bonus loot. NATURAL/CHUNK_GENERATION de Monster, contexto jogador, cooldown, chance/superfície do host, filtro dimensão e checks spawn. Peso efetivo max(0,weight+Math.round(luck*quality)), tier ausente zero, probabilidade individual depende do pool. Raridade sorteada das chaves stats e pesos stock. StepFunction default .01, modificadores permanentes se atributo existe; efeito chance default 1, amplifier zero-based, duração Integer.MAX_VALUE para não Creeper. Estado NBT apoth.boss e apoth.boss.rarity, saúde max, gear/loot nativos. Sem cast/mana/charges próprios; alvo entidade gerada, não jogador; cooldown spawn e tier autoridade host. IA e habilidades da entidade pertencem a Cataclysm; não garantir spawn, dano, loot ou equipamento final.

## Validação e interoperabilidade

[Evidência compartilhada](EVIDENCE-INVADERS-0.2.4.2.md) fixa source, classes target, registry, cadeia, raridades, fórmulas e regras stock. Somente leitura, sem chamar initBoss ou duplicar spawn/loot; não mutar estado ou alterar custos. Certificado regular de fonte, não configuração efetiva, paridade SHA-256, hook homologado ou QA físico; fail-closed.
