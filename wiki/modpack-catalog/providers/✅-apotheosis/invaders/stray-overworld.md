# Stray Overworld — Invader

**✅ Contrato técnico estático — Apotheosis 8.9.0, fonte pinada e identidade física prévia, sem nova paridade binária comprovada.**

## Contrato vigente — 8.9.0

[JSON da release](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/generated/resources/data/apotheosis/apothic_invaders/overworld/stray.json), blob `10b03ba15a3854c9448a0c5d00c14d7c64bba06f`; JAR 8.9.0 previamente observado SHA-1 `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71`, SHA-256 `23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e`. Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; AA 2.11.0, Placebo 9.9.4. Modlist publicada ainda declara 8.8.0; esta ficha certifica fonte 8.9.0, não identidade atual do arquivo local. [Dossiê causal de ataques e loot](../INVADERS-RANGED-8.9.0.md) complementa os parâmetros abaixo; [delta de gear sets](../ELITES-8.9.0.md), [cadeia de geração](../INVADERS-8.9.0.md) e [prova histórica](../INVADERS-8.8.0.md) permanecem. Em caso de divergência vale a seção atual.

Stray no Overworld, peso 50 quality .1 Frontier–Pinnacle; arco 20/40 ticks conforme dificuldade, Arrow recebe Slowness I 600 ticks; PROJECTILE_DAMAGE no dano, não baseDamage ou velocidade.

Afixos/gear são escolhidos pelo provider; ausência de ataque próprio de item ou de cast adicional não autoriza simular outro ataque. Invader bem-sucedido retorna antes de aplicar Tier Augments, Augmentation e Elite ao mob original; não pressupor imunidade a outros listeners. Custo próprio mana/charges N/A; cooldown de geração compartilhado. Consumidores de status/armadura/HP/velocidade, escala e efeitos de equipamentos no dossiê. NO_MUTATION.

## Identidade e proveniência

Registry apothic_invaders, codec `apotheosis:invader`, ID `apotheosis:overworld/stray`, entidade `minecraft:stray`. [JSON 8.9.0](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/generated/resources/data/apotheosis/apothic_invaders/overworld/stray.json), blob 10b03ba15a3854c9448a0c5d00c14d7c64bba06f idêntico à 8.8.0. JAR SHA-1 físico anteriormente registrado 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, Minecraft 1.21.1 / NeoForge / Java 21. [Delta](../INVADERS-8.9.0.md), [cadeia histórica](../INVADERS-8.8.0.md).

## Ativação, targeting e custos

ApothMobEvents.trySpawnInvader → InvaderRegistry.getRandomItem → BasicBossData.canSpawn → Invader.createBoss/initBoss → tentativa de inserção e cooldown. Monster natural/chunk generation e jogador de contexto; espécie original não precisa coincidir. Restrições `{"dimensions":["minecraft:overworld"]}`, pesos `{"frontier":{"quality":0.1,"weight":50},"ascent":{"quality":0.1,"weight":50},"summit":{"quality":0.1,"weight":50},"pinnacle":{"quality":0.1,"weight":50}}`, outros campos basic_data `{}`. Pesos não são probabilidades absolutas. N/A mana, cast, charges; cooldown default 3600 ticks por cluster, não ataque. Campos extra `{}`.

## Efeitos e parâmetros

Size declarada `{"height":2.45,"width":0.75}`, não hitbox efetiva. Nome `"use_name_generation"`; gear sets `{"haven":["#haven_ranged"],"frontier":["#frontier_ranged"],"ascent":["#ascent_ranged"],"summit":["#summit_ranged"],"pinnacle":["#pinnacle_ranged"]}`; loot `["apotheosis:entity/boss_drops"]`. Modificadores permanentes por ID do perfil e índice; não totais finais. Composição no [dossiê Elites](../ELITES-8.8.0.md). Equipamento por sorteio, gear sets Pinnacle modificados em 8.9.0.

### apotheosis:uncommon

| Atributo | Operação | Valor declarado |
|---|---|---|
| minecraft:generic.max_health | add_value | `{"min":20,"max":50}` |
| minecraft:generic.movement_speed | add_multiplied_base | `{"min":0.05,"max":0.1}` |
| apothic_attributes:projectile_damage | add_multiplied_base | `{"min":0.2,"max":0.4}` |
| minecraft:generic.knockback_resistance | add_value | `0.25` |
| minecraft:generic.scale | add_multiplied_total | `{"min":-0.15,"max":0.25}` |

Efeitos `[{"amplifier":1,"effect":"minecraft:fire_resistance"}]`; duração solicitada na inicialização Integer.MAX_VALUE ticks (exceção Creeper no dossiê). Chance secundária `0.25`; níveis `{"primary":20,"secondary":12}`; demais campos `{}`.

### apotheosis:rare

| Atributo | Operação | Valor declarado |
|---|---|---|
| minecraft:generic.max_health | add_value | `{"min":45,"max":70}` |
| minecraft:generic.movement_speed | add_multiplied_base | `{"min":0.15,"max":0.25}` |
| apothic_attributes:projectile_damage | add_multiplied_base | `{"min":0.3,"max":0.55}` |
| minecraft:generic.knockback_resistance | add_value | `0.4` |
| minecraft:generic.scale | add_multiplied_total | `{"min":-0.15,"max":0.25}` |

Efeitos `[{"amplifier":1,"effect":"minecraft:fire_resistance"}]`; duração solicitada na inicialização Integer.MAX_VALUE ticks (exceção Creeper no dossiê). Chance secundária `0.35`; níveis `{"primary":23,"secondary":15}`; demais campos `{}`.

### apotheosis:epic

| Atributo | Operação | Valor declarado |
|---|---|---|
| minecraft:generic.max_health | add_value | `{"min":95,"max":120}` |
| minecraft:generic.movement_speed | add_multiplied_base | `{"min":0.25,"max":0.4}` |
| apothic_attributes:projectile_damage | add_multiplied_base | `{"min":0.45,"max":0.65}` |
| minecraft:generic.knockback_resistance | add_value | `0.5` |
| minecraft:generic.armor | add_value | `4` |
| minecraft:generic.armor_toughness | add_value | `10` |
| minecraft:generic.scale | add_multiplied_total | `{"min":-0.15,"max":0.25}` |

Efeitos `[{"amplifier":1,"effect":"minecraft:fire_resistance"}]`; duração solicitada na inicialização Integer.MAX_VALUE ticks (exceção Creeper no dossiê). Chance secundária `0.6`; níveis `{"primary":35,"secondary":25}`; demais campos `{}`.

### apotheosis:mythic

| Atributo | Operação | Valor declarado |
|---|---|---|
| minecraft:generic.max_health | add_value | `{"min":125,"max":150}` |
| minecraft:generic.movement_speed | add_multiplied_base | `{"min":0.3,"max":0.65}` |
| apothic_attributes:projectile_damage | add_multiplied_base | `{"min":0.75,"max":1.2}` |
| minecraft:generic.knockback_resistance | add_value | `0.8` |
| minecraft:generic.armor | add_value | `10` |
| minecraft:generic.armor_toughness | add_value | `20` |
| minecraft:generic.scale | add_multiplied_total | `{"min":-0.15,"max":0.25}` |

Efeitos `[{"amplifier":1,"effect":"minecraft:fire_resistance"}]`; duração solicitada na inicialização Integer.MAX_VALUE ticks (exceção Creeper no dossiê). Chance secundária `0.75`; níveis `{"primary":35,"secondary":25}`; demais campos `{}`.

## Estado, autoria e integração

Invader.initBoss marca apoth.boss/apoth.boss.rarity, restaura vida, glow condicional, equipamento e appendBonusLoot. AutoAggro define target inicial se configurado; jogador de contexto não é owner de dano. Pontos observáveis: trySpawnInvader, createBoss/initBoss, RandomAttributeModifier.apply, modifyBossItem. NO_MUTATION.

## Validação e limites

JSON idêntico entre as releases; contrato da versão 8.9.0 e cadeia causal delimitados pelo dossiê atual. Não se certifica IA de terceiros, configuração carregada, dano efetivamente aceito ou hook mutador. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY` / `STATIC_TECHNICAL_CATALOG_ONLY` / `NO_MUTATION` / `NOT_VERIFIED` / `NOT_TESTED`.

## Complemento de fonte da versão declarada 8.8.0

JSON stock idêntico; a [reconciliação causal histórica](../INVADERS-8.8.0.md#complemento-causal--versão-declarada-880-dos-invaders) documenta regras nulas na inicialização, gear sets Pinnacle, cap prot_shred e tracking overheal na AA 2.10.1. Aplicar somente aos ramos pertinentes ao perfil. Não transportar pool novo ou correções 8.9.0 à versão declarada. O certificado 8.9.0 é preservado; não se alega nova inspeção binária nem QA/hook.
