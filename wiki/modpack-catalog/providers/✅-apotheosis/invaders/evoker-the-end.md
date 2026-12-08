# Evoker The End — Invader

**✅ Contrato técnico estático — Apotheosis 8.9.0, fonte pinada e identidade física prévia, sem nova paridade binária comprovada.**

## Contrato vigente — 8.9.0

[JSON da release](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/generated/resources/data/apotheosis/apothic_invaders/the_end/evoker.json), blob `dacc150e1a6f044fc262f9f3f51eaf2a7f917202`; JAR 8.9.0 previamente observado SHA-1 `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71`, SHA-256 `23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e`. Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; AA 2.11.0, Placebo 9.9.4. Modlist publicada ainda declara 8.8.0; contrato da fonte 8.9.0, não verificação atual da instalação. [Dossiê de ataques nativos e gear melee](../INVADERS-MELEE-CASTERS-8.9.0.md), [cadeia compartilhada e loot](../INVADERS-RANGED-8.9.0.md), [geração](../INVADERS-8.9.0.md), [gear Pinnacle](../ELITES-8.9.0.md).

Evoker: Fangs (warmup20, spellTicks40, intervalo de início100), Vex (warmup20, spellTicks100, intervalo340), Wololo (warmup40, spellTicks60, intervalo140). Presas são Entity, não Projectile: dano mágico6 por presa, owner Evoker, exclusão de aliados, hit no warmup−8. Três Vex com owner e vida limitada 600–2380 ticks; ataques usam atributos próprios. PROJECTILE_DAMAGE do perfil não multiplica automaticamente presas nem melee de Vex. Geometria, gating e consumidor no dossiê.

Custo de mana/charges próprio N/A. O perfil não cria spell separado: geração, atributos, equipamento, status e ataques são consumidos pelo provider/host, com eventos e limites indicados no dossiê. Não simular dano ou alvo em paralelo. NO_MUTATION / fail-closed.

## Identidade e proveniência

Registry apothic_invaders, codec `apotheosis:invader`, ID `apotheosis:the_end/evoker`, entidade `minecraft:evoker`. [JSON 8.9.0](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/generated/resources/data/apotheosis/apothic_invaders/the_end/evoker.json), blob dacc150e1a6f044fc262f9f3f51eaf2a7f917202 idêntico à 8.8.0. JAR SHA-1 físico anteriormente registrado 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, Minecraft 1.21.1 / NeoForge / Java 21. [Delta](../INVADERS-8.9.0.md), [cadeia histórica](../INVADERS-8.8.0.md).

## Ativação, targeting e custos

ApothMobEvents.trySpawnInvader → InvaderRegistry.getRandomItem → BasicBossData.canSpawn → Invader.createBoss/initBoss → tentativa de inserção e cooldown. Monster natural/chunk generation e jogador de contexto; espécie original não precisa coincidir. Restrições `{"dimensions":["minecraft:the_end"]}`, pesos `{"summit":{"quality":1.5,"weight":100},"pinnacle":{"quality":1.5,"weight":100}}`, outros campos basic_data `{}`. Pesos não são probabilidades absolutas. N/A mana, cast, charges; cooldown default 3600 ticks por cluster, não ataque. Campos extra `{}`.

## Efeitos e parâmetros

Size declarada `{"height":2.45,"width":0.75}`, não hitbox efetiva. Nome `"use_name_generation"`; gear sets `{"haven":["#haven_ranged"],"frontier":["#frontier_ranged"],"ascent":["#ascent_ranged"],"summit":["#summit_ranged"],"pinnacle":["#pinnacle_ranged"]}`; loot `["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"]`. Modificadores permanentes por ID do perfil e índice; não totais finais. Composição no [dossiê Elites](../ELITES-8.8.0.md). Equipamento por sorteio, gear sets Pinnacle modificados em 8.9.0.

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

JSON idêntico entre releases; consumidores e fronteiras do contrato 8.9.0 rastreados em fonte pinada. Não se certifica IA externa, configuração carregada, transferência de dados em conversões, dano efetivamente aceito ou hook mutador. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY` / `STATIC_TECHNICAL_CATALOG_ONLY` / `NO_MUTATION` / `NOT_VERIFIED` / `NOT_TESTED`.

## Complemento de fonte da versão declarada 8.8.0

JSON stock idêntico; a [reconciliação causal histórica](../INVADERS-8.8.0.md#complemento-causal--versão-declarada-880-dos-invaders) documenta regras nulas na inicialização, gear sets Pinnacle, cap prot_shred e tracking overheal na AA 2.10.1. Aplicar somente aos ramos pertinentes ao perfil. Não transportar pool novo ou correções 8.9.0 à versão declarada. O certificado 8.9.0 é preservado; não se alega nova inspeção binária nem QA/hook.
