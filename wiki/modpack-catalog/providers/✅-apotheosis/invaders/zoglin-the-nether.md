# Zoglin The Nether — Invader

**✅ Contrato técnico estático certificado — Apotheosis 8.9.0, recorte stock e fontes pinadas.**

## Identidade e proveniência

Registry apothic_invaders, codec `apotheosis:invader`, ID `apotheosis:the_nether/zoglin`, entidade `minecraft:zoglin`. [JSON 8.9.0](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/generated/resources/data/apotheosis/apothic_invaders/the_nether/zoglin.json), blob a22556f3d4fef332cffb0b9a838c84f940683b49 idêntico à 8.8.0. JAR SHA-1 físico anteriormente registrado 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, Minecraft 1.21.1 / NeoForge / Java 21. [Delta](../INVADERS-8.9.0.md), [cadeia histórica](../INVADERS-8.8.0.md).

## Ativação, targeting e custos

ApothMobEvents.trySpawnInvader → InvaderRegistry.getRandomItem → BasicBossData.canSpawn → Invader.createBoss/initBoss → tentativa de inserção e cooldown. Monster natural/chunk generation e jogador de contexto; espécie original não precisa coincidir. Restrições `{"dimensions":["minecraft:the_nether"]}`, pesos `{"frontier":{"quality":2,"weight":100},"ascent":{"quality":2,"weight":100},"summit":{"quality":2,"weight":100},"pinnacle":{"quality":2,"weight":100}}`, outros campos basic_data `{}`. Pesos não são probabilidades absolutas. N/A mana, cast, charges; cooldown default 3600 ticks por cluster, não ataque. Campos extra `{}`.

## Efeitos e parâmetros

Size declarada `{"height":2,"width":2}`, não hitbox efetiva. Nome `"use_name_generation"`; gear sets `{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]}`; loot `["apotheosis:entity/boss_drops"]`. Modificadores permanentes por ID do perfil e índice; não totais finais. Composição no [dossiê Elites](../ELITES-8.8.0.md). Equipamento por sorteio, gear sets Pinnacle modificados em 8.9.0.

### apotheosis:uncommon

| Atributo | Operação | Valor declarado |
|---|---|---|
| minecraft:generic.max_health | add_value | `{"min":20,"max":60}` |
| minecraft:generic.movement_speed | add_multiplied_base | `{"min":0.15,"max":0.2}` |
| minecraft:generic.attack_damage | add_multiplied_base | `{"min":0.2,"max":0.4}` |
| minecraft:generic.knockback_resistance | add_value | `0.3` |
| minecraft:generic.scale | add_multiplied_total | `{"min":-0.15,"max":0.25}` |

Efeitos `[{"amplifier":1,"effect":"minecraft:fire_resistance"}]`; duração solicitada na inicialização Integer.MAX_VALUE ticks (exceção Creeper no dossiê). Chance secundária `0.25`; níveis `{"primary":20,"secondary":12}`; demais campos `{}`.

### apotheosis:rare

| Atributo | Operação | Valor declarado |
|---|---|---|
| minecraft:generic.max_health | add_value | `{"min":40,"max":90}` |
| minecraft:generic.movement_speed | add_multiplied_base | `{"min":0.15,"max":0.25}` |
| minecraft:generic.attack_damage | add_multiplied_base | `{"min":0.25,"max":0.5}` |
| minecraft:generic.knockback_resistance | add_value | `0.4` |
| minecraft:generic.scale | add_multiplied_total | `{"min":-0.15,"max":0.25}` |

Efeitos `[{"amplifier":1,"effect":"minecraft:fire_resistance"}]`; duração solicitada na inicialização Integer.MAX_VALUE ticks (exceção Creeper no dossiê). Chance secundária `0.35`; níveis `{"primary":23,"secondary":15}`; demais campos `{}`.

### apotheosis:epic

| Atributo | Operação | Valor declarado |
|---|---|---|
| minecraft:generic.max_health | add_value | `{"min":80,"max":150}` |
| minecraft:generic.movement_speed | add_multiplied_base | `{"min":0.25,"max":0.4}` |
| minecraft:generic.attack_damage | add_multiplied_base | `{"min":0.3,"max":0.65}` |
| minecraft:generic.knockback_resistance | add_value | `0.5` |
| minecraft:generic.armor | add_value | `4` |
| minecraft:generic.armor_toughness | add_value | `10` |
| minecraft:generic.scale | add_multiplied_total | `{"min":-0.15,"max":0.25}` |

Efeitos `[{"amplifier":1,"effect":"minecraft:fire_resistance"}]`; duração solicitada na inicialização Integer.MAX_VALUE ticks (exceção Creeper no dossiê). Chance secundária `0.6`; níveis `{"primary":35,"secondary":25}`; demais campos `{}`.

### apotheosis:mythic

| Atributo | Operação | Valor declarado |
|---|---|---|
| minecraft:generic.max_health | add_value | `{"min":110,"max":180}` |
| minecraft:generic.movement_speed | add_multiplied_base | `{"min":0.3,"max":0.65}` |
| minecraft:generic.attack_damage | add_multiplied_base | `{"min":0.7,"max":1.05}` |
| minecraft:generic.knockback_resistance | add_value | `0.8` |
| minecraft:generic.armor | add_value | `10` |
| minecraft:generic.armor_toughness | add_value | `20` |
| minecraft:generic.scale | add_multiplied_total | `{"min":-0.15,"max":0.25}` |

Efeitos `[{"amplifier":1,"effect":"minecraft:fire_resistance"}]`; duração solicitada na inicialização Integer.MAX_VALUE ticks (exceção Creeper no dossiê). Chance secundária `0.75`; níveis `{"primary":35,"secondary":25}`; demais campos `{}`.

### Consumidor nativo e contrato de combate

HP40, movimento .3, knockback resistance .6, attack knockback1, attack6 adulto. Brain IDLE UpdateAttackTargetTask: primeiro VISIBLE_MOBS que não seja ZOGLIN/CREEPER e Sensor.testAttackableTargetPredicate. FIGHT RangedApproachTask(1), MeleeAttackTask(40 adulto/15 bebê), ForgetAttackTargetTask. MeleeAttackTask exige visibilidade em memória, attack box e ausência de arma ranged utilizável, grava cooldown mesmo se tryAttack rejeitado. Dano aceito recebido de LivingEntity elegível pode gravar ATTACK_TARGET por 200 ticks se nova distância² <= antiga+16 (ou sem alvo anterior). getTarget lê Brain, não presumir setTarget comum suficiente. BABY false inicial, sem IsBaby no perfil; se setBaby(true) redefine base attack .5. movementCooldownTicks=10 em tryAttack é animação/status, não cooldown Brain.

Zoglin.tryAttack exige LivingEntity, chama Hoglin.tryAttack: f=attack_damage vivo; adulto e int(f)>0 → dano solicitado f/2+random.nextInt(int(f)), senão f. Fonte mobAttack(attacker). Se aceito, EnchantmentHelper.onTargetDamaged(server) e adulto Hoglin.knockback; não há chamada de getDamage de encantamento nessa fórmula nativa (outros hooks/item podem afetar). Mythic isolado f=10.2..12.3; dano depende de sorteio inteiro limitado por truncamento de f, não igual f. Knockback: k=attack_knockback-target.knockback_resistance; se k>0, vetor horizontal unitário atacante→alvo * k*(randomFloat*.5+.2), rotateY(nextInt(21)-10) em radianos (argumento sem conversão), Y=k*randomFloat*.5, addVelocity e velocityModified true. Não aplicar em bebê. Um alvo, nenhum projétil, AOE ou status próprio no ataque. Resistência a knockback do próprio Zoglin afeta dano/impulsos recebidos, não f de ataque. IsBaby true é persistido; atributos/gear/loot do perfil permanecem fronteiras comuns. Sem mana/cast/charges.

## Estado, autoria e integração

Invader.initBoss marca apoth.boss/apoth.boss.rarity, restaura vida, glow condicional, equipamento e appendBonusLoot. AutoAggro define target inicial se configurado; jogador de contexto não é owner de dano. Pontos observáveis: trySpawnInvader, createBoss/initBoss, RandomAttributeModifier.apply, modifyBossItem. NO_MUTATION.

## Evidências, validação e limites

[Dossiê de consumidores, blobs e patches](../INVADERS-BRAIN-SHULKER-WOLF-8.9.0.md). [Geração/loot/AA](../INVADERS-RANGED-8.9.0.md), [melee/gear](../INVADERS-MELEE-CASTERS-8.9.0.md), [Pinnacle](../ELITES-8.9.0.md). Contrato delimitado à fonte de release 8.9.0 e host pinado; modlist publicada permanece 8.8.0, não se afirma equivalência do binário efetivamente instalado, configuração, hooks mutadores ou QA física. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Complemento de fonte da versão declarada 8.8.0

JSON stock idêntico; a [reconciliação causal histórica](../INVADERS-8.8.0.md#complemento-causal--versão-declarada-880-dos-invaders) documenta regras nulas na inicialização, gear sets Pinnacle, cap prot_shred e tracking overheal na AA 2.10.1. Aplicar somente aos ramos pertinentes ao perfil. Não transportar pool novo ou correções 8.9.0 à versão declarada. O certificado 8.9.0 é preservado; não se alega nova inspeção binária nem QA/hook.
