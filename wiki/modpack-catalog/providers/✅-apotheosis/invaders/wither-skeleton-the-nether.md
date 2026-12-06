# Wither Skeleton The Nether — Invader

**⚠️ Contrato técnico parcial — Apotheosis 8.9.0.**

## Identidade e proveniência

Registry apothic_invaders, codec `apotheosis:invader`, ID `apotheosis:the_nether/wither_skeleton`, entidade `minecraft:wither_skeleton`. [JSON 8.9.0](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/generated/resources/data/apotheosis/apothic_invaders/the_nether/wither_skeleton.json), blob 641746f2a0747c7b7e5dda843574bc3c4ad02e23 idêntico à 8.8.0. JAR SHA-1 físico anteriormente registrado 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, Minecraft 1.21.1 / NeoForge / Java 21. [Delta](../INVADERS-8.9.0.md), [cadeia histórica](../INVADERS-8.8.0.md).

## Ativação, targeting e custos

ApothMobEvents.trySpawnInvader → InvaderRegistry.getRandomItem → BasicBossData.canSpawn → Invader.createBoss/initBoss → tentativa de inserção e cooldown. Monster natural/chunk generation e jogador de contexto; espécie original não precisa coincidir. Restrições `{"dimensions":["minecraft:the_nether"]}`, pesos `{"ascent":{"quality":1.5,"weight":100},"summit":{"quality":1.5,"weight":100},"pinnacle":{"quality":1.5,"weight":100}}`, outros campos basic_data `{}`. Pesos não são probabilidades absolutas. N/A mana, cast, charges; cooldown default 3600 ticks por cluster, não ataque. Campos extra `{}`.

## Efeitos e parâmetros

Size declarada `{"height":3.7,"width":0.75}`, não hitbox efetiva. Nome `"use_name_generation"`; gear sets `{"haven":["#haven_ranged"],"frontier":["#frontier_ranged"],"ascent":["#ascent_ranged"],"summit":["#summit_ranged"],"pinnacle":["#pinnacle_ranged"]}`; loot `["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"]`. Modificadores permanentes por ID do perfil e índice; não totais finais. Composição no [dossiê Elites](../ELITES-8.8.0.md). Equipamento por sorteio, gear sets Pinnacle modificados em 8.9.0.

### apotheosis:epic

| Atributo | Operação | Valor declarado |
|---|---|---|
| minecraft:generic.max_health | add_value | `{"min":60,"max":100}` |
| minecraft:generic.movement_speed | add_multiplied_base | `{"min":0.3,"max":0.5}` |
| apothic_attributes:fire_damage | add_value | `{"min":7,"max":12}` |
| apothic_attributes:arrow_damage | add_multiplied_base | `{"min":0.45,"max":0.65}` |
| minecraft:generic.knockback_resistance | add_value | `0.5` |
| minecraft:generic.armor | add_value | `6` |
| minecraft:generic.armor_toughness | add_value | `12` |
| minecraft:generic.scale | add_multiplied_total | `{"min":-0.15,"max":0.25}` |

Efeitos `[{"amplifier":1,"effect":"minecraft:fire_resistance"}]`; duração solicitada na inicialização Integer.MAX_VALUE ticks (exceção Creeper no dossiê). Chance secundária `0.75`; níveis `{"primary":45,"secondary":30}`; demais campos `{}`.

### apotheosis:mythic

| Atributo | Operação | Valor declarado |
|---|---|---|
| minecraft:generic.max_health | add_value | `{"min":90,"max":140}` |
| minecraft:generic.movement_speed | add_multiplied_base | `{"min":0.35,"max":0.65}` |
| apothic_attributes:fire_damage | add_value | `{"min":12,"max":20}` |
| apothic_attributes:arrow_damage | add_multiplied_base | `{"min":0.75,"max":1.2}` |
| minecraft:generic.knockback_resistance | add_value | `0.8` |
| minecraft:generic.armor | add_value | `12` |
| minecraft:generic.armor_toughness | add_value | `20` |
| minecraft:generic.scale | add_multiplied_total | `{"min":-0.15,"max":0.25}` |

Efeitos `[{"amplifier":1,"effect":"minecraft:fire_resistance"}]`; duração solicitada na inicialização Integer.MAX_VALUE ticks (exceção Creeper no dossiê). Chance secundária `0.95`; níveis `{"primary":60,"secondary":40}`; demais campos `{}`.

## Estado, autoria e integração

Invader.initBoss marca apoth.boss/apoth.boss.rarity, restaura vida, glow condicional, equipamento e appendBonusLoot. AutoAggro define target inicial se configurado; jogador de contexto não é owner de dano. Pontos observáveis: trySpawnInvader, createBoss/initBoss, RandomAttributeModifier.apply, modifyBossItem. NO_MUTATION.

## Lacunas e validação

JSON oficial lido, blob confrontado com inventário diferencial. Falta fechar consumidor de ataque/IA de `minecraft:wither_skeleton`, alcance, dano, tipo, autoria, status, projétil e cooldown quando aplicáveis, gear/loot e atributos específicos. Não certificada. Sem QA física, hook NOT_VERIFIED, QA NOT_TESTED.
