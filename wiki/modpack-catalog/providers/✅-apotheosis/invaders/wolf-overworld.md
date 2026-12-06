# Wolf Overworld — Invader

**⚠️ Contrato técnico parcial — Apotheosis 8.9.0.**

## Identidade e proveniência

Registry apothic_invaders, codec `apotheosis:invader`, ID `apotheosis:overworld/wolf`, entidade `minecraft:wolf`. [JSON 8.9.0](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/generated/resources/data/apotheosis/apothic_invaders/overworld/wolf.json), blob bc8093f96d4600ef98f522ce0da684484d294987 idêntico à 8.8.0. JAR SHA-1 físico anteriormente registrado 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, Minecraft 1.21.1 / NeoForge / Java 21. [Delta](../INVADERS-8.9.0.md), [cadeia histórica](../INVADERS-8.8.0.md).

## Ativação, targeting e custos

ApothMobEvents.trySpawnInvader → InvaderRegistry.getRandomItem → BasicBossData.canSpawn → Invader.createBoss/initBoss → tentativa de inserção e cooldown. Monster natural/chunk generation e jogador de contexto; espécie original não precisa coincidir. Restrições `{"biomes":"#c:is_snowy","dimensions":["minecraft:overworld"]}`, pesos `{"frontier":{"quality":1.5,"weight":100},"ascent":{"quality":1.5,"weight":100},"summit":{"quality":1.5,"weight":100},"pinnacle":{"quality":1.5,"weight":100}}`, outros campos basic_data `{"nbt":{"AngerTime":99999999}}`. Pesos não são probabilidades absolutas. N/A mana, cast, charges; cooldown default 3600 ticks por cluster, não ataque. Campos extra `{}`.

## Efeitos e parâmetros

Size declarada `{"height":2.5,"width":1.5}`, não hitbox efetiva. Nome `"use_name_generation"`; gear sets `{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]}`; loot `["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"]`. Modificadores permanentes por ID do perfil e índice; não totais finais. Composição no [dossiê Elites](../ELITES-8.8.0.md). Equipamento por sorteio, gear sets Pinnacle modificados em 8.9.0.

### apotheosis:rare

| Atributo | Operação | Valor declarado |
|---|---|---|
| minecraft:generic.max_health | add_value | `{"min":50,"max":70}` |
| minecraft:generic.movement_speed | add_multiplied_base | `{"min":0.25,"max":0.45}` |
| minecraft:generic.attack_damage | add_multiplied_base | `{"min":0.35,"max":0.55}` |
| minecraft:generic.knockback_resistance | add_value | `0.4` |
| minecraft:generic.scale | add_multiplied_total | `1.25` |

Efeitos `[{"amplifier":1,"effect":"minecraft:fire_resistance"}]`; duração solicitada na inicialização Integer.MAX_VALUE ticks (exceção Creeper no dossiê). Chance secundária `0.35`; níveis `{"primary":23,"secondary":15}`; demais campos `{}`.

### apotheosis:epic

| Atributo | Operação | Valor declarado |
|---|---|---|
| minecraft:generic.max_health | add_value | `{"min":60,"max":100}` |
| minecraft:generic.movement_speed | add_multiplied_base | `{"min":0.3,"max":0.5}` |
| minecraft:generic.attack_damage | add_multiplied_base | `{"min":0.4,"max":0.75}` |
| minecraft:generic.knockback_resistance | add_value | `0.5` |
| minecraft:generic.armor | add_value | `6` |
| minecraft:generic.armor_toughness | add_value | `12` |
| minecraft:generic.scale | add_multiplied_total | `1.25` |

Efeitos `[{"amplifier":1,"effect":"minecraft:fire_resistance"}]`; duração solicitada na inicialização Integer.MAX_VALUE ticks (exceção Creeper no dossiê). Chance secundária `0.6`; níveis `{"primary":35,"secondary":25}`; demais campos `{}`.

### apotheosis:mythic

| Atributo | Operação | Valor declarado |
|---|---|---|
| minecraft:generic.max_health | add_value | `{"min":90,"max":140}` |
| minecraft:generic.movement_speed | add_multiplied_base | `{"min":0.35,"max":0.65}` |
| minecraft:generic.attack_damage | add_multiplied_base | `{"min":0.7,"max":1.1}` |
| minecraft:generic.knockback_resistance | add_value | `0.8` |
| minecraft:generic.armor | add_value | `12` |
| minecraft:generic.armor_toughness | add_value | `20` |
| minecraft:generic.scale | add_multiplied_total | `1.25` |

Efeitos `[{"amplifier":1,"effect":"minecraft:fire_resistance"}]`; duração solicitada na inicialização Integer.MAX_VALUE ticks (exceção Creeper no dossiê). Chance secundária `0.75`; níveis `{"primary":35,"secondary":25}`; demais campos `{}`.

## Estado, autoria e integração

Invader.initBoss marca apoth.boss/apoth.boss.rarity, restaura vida, glow condicional, equipamento e appendBonusLoot. AutoAggro define target inicial se configurado; jogador de contexto não é owner de dano. Pontos observáveis: trySpawnInvader, createBoss/initBoss, RandomAttributeModifier.apply, modifyBossItem. NO_MUTATION.

## Lacunas e validação

JSON oficial lido, blob confrontado com inventário diferencial. Falta fechar consumidor de ataque/IA de `minecraft:wolf`, alcance, dano, tipo, autoria, status, projétil e cooldown quando aplicáveis, gear/loot e atributos específicos. Não certificada. Sem QA física, hook NOT_VERIFIED, QA NOT_TESTED.
