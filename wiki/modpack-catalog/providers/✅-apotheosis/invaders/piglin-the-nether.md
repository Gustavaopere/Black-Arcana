# Piglin The Nether — Invader

**✅ Contrato técnico estático certificado — Apotheosis 8.9.0, recorte stock e fontes pinadas.**

## Identidade e proveniência

Registry apothic_invaders, codec `apotheosis:invader`, ID `apotheosis:the_nether/piglin`, entidade `minecraft:piglin`. [JSON 8.9.0](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/generated/resources/data/apotheosis/apothic_invaders/the_nether/piglin.json), blob 40146e437bea0592c9478555f91fbe591bb486e1 idêntico à 8.8.0. JAR SHA-1 físico anteriormente registrado 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, Minecraft 1.21.1 / NeoForge / Java 21. [Delta](../INVADERS-8.9.0.md), [cadeia histórica](../INVADERS-8.8.0.md).

## Ativação, targeting e custos

ApothMobEvents.trySpawnInvader → InvaderRegistry.getRandomItem → BasicBossData.canSpawn → Invader.createBoss/initBoss → tentativa de inserção e cooldown. Monster natural/chunk generation e jogador de contexto; espécie original não precisa coincidir. Restrições `{"dimensions":["minecraft:the_nether"]}`, pesos `{"quality":0.1,"weight":100}`, outros campos basic_data `{"nbt":{"CannotHunt":1,"ImmuneToZombification":1}}`. Pesos não são probabilidades absolutas. N/A mana, cast, charges; cooldown default 3600 ticks por cluster, não ataque. Campos extra `{}`.

## Efeitos e parâmetros

Size declarada `{"height":2.45,"width":0.75}`, não hitbox efetiva. Nome `"use_name_generation"`; gear sets `{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]}`; loot `["apotheosis:entity/boss_drops"]`. Modificadores permanentes por ID do perfil e índice; não totais finais. Composição no [dossiê Elites](../ELITES-8.8.0.md). Equipamento por sorteio, gear sets Pinnacle modificados em 8.9.0.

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

HP16, movimento .35, attack_damage 5; mythic isolado 8.5–10.25 antes de gear/mitigação. Stock adulto (BABY false, IsBaby ausente; finalizeSpawn não executado), gear melee por sorteio. CannotHunt:1 é consumido por readCustomDataFromNbt e canHunt retorna false; impede a tarefa HuntHoglinTask, não imunidade a hoglins. ImmuneToZombification:1 não coincide com IsImmuneToZombification lido pelo host; ver contrato do Brute. >300 ticks em dimensão não piglinSafe com IA ativa e flag falso, NeoForge canLivingConvert, Nausea 200 ticks após conversão. Piglin.zombify processa offhand e libera inventário antes da conversão; não presumir transferência de boss.

PiglinBrain.getPreferredTarget: nenhum se zombified visível a <6 (teste isInRange); senão ANGRY_AT elegível ignorando visão, UNIVERSAL_ANGER e jogador visível targetable, nemesis, por último jogador targetable sem ouro e predicado attackable. FIGHT usa ForgetAttackTargetTask, AttackTask(5,.75) se crossbow, RangedApproachTask(1), MeleeAttackTask(20), CrossbowAttackTask, HuntFinishTask e forget perto de zombified. onAttacked ignora PiglinEntity, limpa admiração/celebração; jogador desabilita admiração 400 ticks; bebê foge 100 ticks; hoglin superior em número pode provocar fuga; vingança em grupo via ANGRY_AT 600 ticks e universal anger quando gamerule. MeleeAttackTask exige visibilidade em memória, hitbox e ausência de ranged utilizável; cooldown 20 mesmo se dano rejeitado. Dano mobAttack vivo conforme melee.

Ramo alternativo se equipado com crossbow (não arma garantida pelo perfil): canUseRangedWeapon apenas CROSSBOW; CrossbowAttackTask requer target memory, crossbow em mão, visibilidade e LookTargetUtil.isTargetWithinAttackRange, que usa alcance 8 se ranged utilizável na mão principal, senão attack box. Duração máxima task 1200 ticks; UNCHARGED→CHARGING→CHARGED→READY_TO_ATTACK, carga floor(20*EnchantmentHelper.getCrossbowChargeTime(stack,user,1.25)), base 25 ticks, espera 20+nextInt(20), shootAt chama CrossbowUser.shoot(this,1.6F), divergência 14-4*difficulty id, alvo brain; projéteis carregados no componente CHARGED_PROJECTILES, efeitos/dano do item e projétil conforme dossiê ranged, não valor fixo do perfil. Não é cast nem custo de mana. NBT inventário, IsBaby, CannotHunt, TimeInOverworld e flag correto são estado host. Gear pode mudar por comportamento nativo; não garantir crossbow ou status no hit.

## Estado, autoria e integração

Invader.initBoss marca apoth.boss/apoth.boss.rarity, restaura vida, glow condicional, equipamento e appendBonusLoot. AutoAggro define target inicial se configurado; jogador de contexto não é owner de dano. Pontos observáveis: trySpawnInvader, createBoss/initBoss, RandomAttributeModifier.apply, modifyBossItem. NO_MUTATION.

## Evidências, validação e limites

[Dossiê de consumidores, blobs e patches](../INVADERS-BRAIN-SHULKER-WOLF-8.9.0.md). [Geração/loot/AA](../INVADERS-RANGED-8.9.0.md), [melee/gear](../INVADERS-MELEE-CASTERS-8.9.0.md), [Pinnacle](../ELITES-8.9.0.md). Contrato delimitado à fonte de release 8.9.0 e host pinado; modlist publicada permanece 8.8.0, não se afirma equivalência do binário efetivamente instalado, configuração, hooks mutadores ou QA física. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Complemento de fonte da versão declarada 8.8.0

JSON stock idêntico; a [reconciliação causal histórica](../INVADERS-8.8.0.md#complemento-causal--versão-declarada-880-dos-invaders) documenta regras nulas na inicialização, gear sets Pinnacle, cap prot_shred e tracking overheal na AA 2.10.1. Aplicar somente aos ramos pertinentes ao perfil. Não transportar pool novo ou correções 8.9.0 à versão declarada. O certificado 8.9.0 é preservado; não se alega nova inspeção binária nem QA/hook.
