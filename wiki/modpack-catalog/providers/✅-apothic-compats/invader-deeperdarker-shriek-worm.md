# Invader Deeperdarker Shriek Worm

**Estado:** ✅ contrato estático regular certificado; Ancient condicionado. NO_MUTATION; hook/QA não verificados.

## Identidade e parâmetros

ID `apothic_compats:deeperdarker/shriek_worm`, entidade `deeperdarker:shriek_worm`, codec `apotheosis:invader`, tamanho `{"height":1,"width":1}`, condições `[{"type":"neoforge:mod_loaded","modid":"deeperdarker"}]`. Apothic Compats 0.2.4.2, CF 8483936 SHA-1 declarado 46d3699a4af63531fe84c69fdd2623fbe71fbc75, MC 1.21.1 NeoForge 21.1.250 Java 21. [Regular](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/deeperdarker/shriek_worm.json) blob `2045c8ee84fff76a33b00350d459005fe8bb33fe`; [Ancient](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/deeperdarker/ancient/shriek_worm.json) blob `919eef984f8fdda2590ffedbc06eb6c54cac9a99`. Basic data `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"dimensions":["deeperdarker:otherside"]},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]},"weights":{"ascent":{"quality":0.1,"weight":100},"summit":{"quality":0.1,"weight":100},"pinnacle":{"quality":0.1,"weight":100}}}`. Registro Deeper and Darker 1.4.1 pinado; atributos base explícitos: HP 100, attack damage 7, movement speed 0, attack knockback 0, knockback resistance 1; outros herdados/condicionados. O tamanho do perfil não representa dimensão física garantida da entidade.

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

## Ancient — variante condicionada

ID `apothic_compats:deeperdarker/ancient/shriek_worm`, gates `[{"type":"neoforge:mod_loaded","modid":"deeperdarker"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`, tamanho `{"height":1,"width":1}`, basic data `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"dimensions":["deeperdarker:otherside"]},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]},"weights":{"pinnacle":{"quality":0.1,"weight":10}}}`. Ancient Reforging não localizado na modlist.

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

## Comportamento, targeting, custos e estado

ApothMobEvents.trySpawnInvader → InvaderRegistry/Constraints/TieredWeights → Invader.createBoss/initBoss → ChancedEffectInstance.create/RandomAttributeModifier.apply → BasicBossData.applyGearSet → LootController/NBT/bonus loot. Spawn natural/chunk generation de Monster condicionado ao jogador, cooldown, chance/superfície host e checks de spawn. Dimensão `deeperdarker:otherside` e dimension_type comprovados; data map do addon define chances Haven 0, Frontier .013, Ascent .018, Summit .025, Pinnacle .03, superfície any. Não são chances individuais. Peso efetivo max(0,weight+Math.round(luck*quality)); tier ausente zero. Sorteio de raridade pelas chaves stats e pesos stock; StepFunction default .01, atributos permanentes apenas se presentes. Efeito chance default 1, amplifier zero-based, duração Integer.MAX_VALUE para não Creeper. Estado NBT apoth.boss, apoth.boss.rarity, saúde max, gear/loot nativos. Sem cast/mana/charges próprios; cooldown de spawn host. Alvo é entidade gerada, não jogador; não inferir movimento/dano final da IA nativa (inclusive Shriek Worm com base speed zero). Não garantir seleção de equipamento ou loot.

## Validação e interoperabilidade

[Prova compartilhada](EVIDENCE-INVADERS-0.2.4.2.md): registry e dimensão Deeper and Darker 1.4.1, host/Placebo, fórmulas e blobs. Read-only, preservar autoridade host e entidade nativa, não duplicar spawn/loot nem aplicar modificadores manualmente. Fonte exata + SHA-1 declarado, não SHA-256, configuração efetiva ou QA. Certificado regular de fonte, variante Ancient condicionada; NO_MUTATION/fail-closed.
