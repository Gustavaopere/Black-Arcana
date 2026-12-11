# Invader Ars Nouveau Defender

Estado: ✅ contrato estático regular certificado; Ancient condicionado. NO_MUTATION, QA/hook não verificados.

## Identidade e parâmetros

ID `apothic_compats:ars_nouveau/defender`, entidade `ars_nouveau:wilden_guardian`, codec `apotheosis:invader`, tamanho `{"height":1,"width":1}`, condições `[{"type":"neoforge:mod_loaded","modid":"ars_nouveau"}]`. Apothic Compats 0.2.4.2, CF 8483936 SHA-1 declarado 46d3699a4af63531fe84c69fdd2623fbe71fbc75, MC 1.21.1 NeoForge 21.1.250 Java 21. [Regular](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/ars_nouveau/defender.json) blob `bd0ba8a0bf320bf8ec7d5d6582bc358f08caf585`; [Ancient](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/ars_nouveau/ancient/defender.json) blob `8bac23c799c070105ad0d9b1213628036f574b18`. Basic data `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"dimensions":["minecraft:overworld"]},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]},"weights":{"frontier":{"quality":0.1,"weight":100},"ascent":{"quality":0.1,"weight":100},"summit":{"quality":0.1,"weight":100},"pinnacle":{"quality":0.1,"weight":100}}}`.

### apotheosis:uncommon

Encantamento chance 0.25; níveis `{"primary":20,"secondary":12}`; efeitos `[{"amplifier":1,"effect":"minecraft:fire_resistance"}]`.

| Atributo | Operação | Valor |
|---|---|---|
| `minecraft:generic.max_health` | `add_value` | `{"min":20,"max":60}` |
| `minecraft:generic.movement_speed` | `add_multiplied_base` | `{"min":0.15,"max":0.2}` |
| `minecraft:generic.attack_damage` | `add_multiplied_base` | `{"min":0.2,"max":0.4}` |
| `minecraft:generic.knockback_resistance` | `add_value` | `0.3` |
| `minecraft:generic.scale` | `add_multiplied_total` | `{"min":-0.15,"max":0.25}` |

### apotheosis:rare

Encantamento chance 0.35; níveis `{"primary":23,"secondary":15}`; efeitos `[{"amplifier":1,"effect":"minecraft:fire_resistance"}]`.

| Atributo | Operação | Valor |
|---|---|---|
| `minecraft:generic.max_health` | `add_value` | `{"min":40,"max":90}` |
| `minecraft:generic.movement_speed` | `add_multiplied_base` | `{"min":0.15,"max":0.25}` |
| `minecraft:generic.attack_damage` | `add_multiplied_base` | `{"min":0.25,"max":0.5}` |
| `minecraft:generic.knockback_resistance` | `add_value` | `0.4` |
| `minecraft:generic.scale` | `add_multiplied_total` | `{"min":-0.15,"max":0.25}` |

### apotheosis:epic

Encantamento chance 0.6; níveis `{"primary":35,"secondary":25}`; efeitos `[{"amplifier":1,"effect":"minecraft:fire_resistance"}]`.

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

Encantamento chance 0.75; níveis `{"primary":35,"secondary":25}`; efeitos `[{"amplifier":1,"effect":"minecraft:fire_resistance"}]`.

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

ID `apothic_compats:ars_nouveau/ancient/defender`; gates `[{"type":"neoforge:mod_loaded","modid":"ars_nouveau"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`, tamanho `{"height":1,"width":1}`; basic data `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"dimensions":["minecraft:overworld"]},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]},"weights":{"pinnacle":{"quality":0.1,"weight":10}}}`. Não assumir Ancient Reforging instalado.

### ancientreforging:ancient

Encantamento chance 0.95; níveis `{"primary":40,"secondary":30}`; efeitos `[{"amplifier":1,"effect":"minecraft:fire_resistance"}]`.

| Atributo | Operação | Valor |
|---|---|---|
| `minecraft:generic.max_health` | `add_value` | `{"min":220,"max":450}` |
| `minecraft:generic.movement_speed` | `add_multiplied_base` | `{"min":0.5,"max":0.8}` |
| `minecraft:generic.attack_damage` | `add_multiplied_base` | `{"min":0.8,"max":1.5}` |
| `minecraft:generic.knockback_resistance` | `add_value` | `1.2` |
| `minecraft:generic.armor` | `add_value` | `20` |
| `minecraft:generic.armor_toughness` | `add_value` | `25` |
| `minecraft:generic.scale` | `add_multiplied_total` | `{"min":-0.15,"max":0.25}` |

## Comportamento, targeting e custos

ApothMobEvents.trySpawnInvader → InvaderRegistry/Constraints/TieredWeights → Invader.createBoss/initBoss → ChancedEffectInstance.create/RandomAttributeModifier.apply → BasicBossData.applyGearSet → LootController/NBT/bonus loot. Spawn natural/chunk generation de Monster condicionado ao contexto do jogador, cooldown, chance e superfície do host, seleção do perfil e checks de spawn. Peso efetivo max(0,weight+Math.round(luck*quality)); tier ausente zero, probabilidade individual dependente do pool. Raridade sorteada pelas chaves stats e pesos stock. StepFunction default .01, modificadores permanentes apenas para atributos presentes; efeito chance default 1, duração Integer.MAX_VALUE para não Creeper, amplifier zero-based. Estado NBT apoth.boss e apoth.boss.rarity, saúde max; gear/loot nativos; sem cast/mana/charges próprios. Alvo entidade gerada, não jogador; IA e combate de Ars não alterados pelo perfil além dos dados observados. Não inferir resultado final de dano, loot ou equipamento.

## Validação e interoperabilidade

[Prova compartilhada](EVIDENCE-INVADERS-0.2.4.2.md): registry Ars 5.14.0, fórmulas, consumidores exatos Placebo e Apotheosis, pesos stock, source blobs e limites. Observação read-only; não invocar initBoss, duplicar spawn ou loot; autoridade host preservada. Fonte exata/SHA-1 declarado, não configuração efetiva ou SHA-256. A ficha registra ambas variantes sem contabilizar Ancient como nova habilidade. Certificado inscrito no ledger, escopo regular de fonte; variante Ancient condicionada, sem promoção de hook ou QA.
