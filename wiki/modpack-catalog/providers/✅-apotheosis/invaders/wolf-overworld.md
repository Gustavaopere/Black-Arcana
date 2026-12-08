# Wolf Overworld — Invader

**✅ Contrato técnico estático certificado — Apotheosis 8.9.0, recorte stock e fontes pinadas.**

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

### Consumidor nativo e contrato de combate

Host WolfEntity base HP8, movimento .3, attack4; escala +1.25 ADD_MULTIPLIED_TOTAL → fator isolado 2.25; mythic attack 6.8–8.4 antes de item/mitigação. JSON AngerTime=99999999 lido por Angerable.readAngerFromNbt; AngryAt e Owner ausentes; stock não domesticado, sem owner de jogador; não garante ataque imediato contra todos. shouldAngerAt exige canTarget e UUID igual ou universal anger com gamerule ativa, timer>0, UUID null. tickAngerLogic(server,true) redefine timer 20–39 s quando alvo muda, decrementa se alvo não player ou ausente, não decrementa para jogador com persistência true. Alvos: TrackOwnerAttacker/AttackWithOwner condicionais a owner, RevengeGoal em grupo, Player com shouldAngerAt, animais untamed sheep/rabbit/fox, tartaruga bebê em terra, skeletons, universal anger. AvoidLlamaGoal untamed até24, strength>=nextInt(5), limpa target. PounceAtTargetGoal(.4) exige alvo, sem controlling passenger, distância² 4..16, chão e nextInt(toGoalTicks(5))==0; vXZ = normalized(targetXZ)*.4 + oldV*.2 se vetor não nulo, Y .4, não dano separado. MeleeAttackGoal(1,true), cooldown20, attack box/visão e Mob.tryAttack conforme dossiê melee. Sem projétil, status próprio ou AOE ofensivo.

TameableEntity NBT Owner/Sitting; Wolf NBT AngerTime/AngryAt, variant, CollarColor. Domesticação apenas rota nativa osso, não tamed, sem raiva, chance 1/3 e NeoForge onAnimalTame cancelável; updateAttributesForTamed base HP40 e setHealth40 se tamed, senão base8; não presumir perda/transferência de boss. Se body armor exatamente WOLF_ARMOR e dano sem BYPASSES_WOLF_ARMOR, applyDamage solicita perda ceil(amount) de durabilidade em BODY em vez de super.applyDamage; não confundir armadura convencional do gear melee com essa rota. Dano recebido pode cancelar sitting; armadura física e modificadores do perfil continuam relevantes. Bioma #c:is_snowy é filtro HolderSet do provider, dependente de tags carregadas; não inferir biomas além da tag. Não há novo recurso ou custo de ataque.

## Estado, autoria e integração

Invader.initBoss marca apoth.boss/apoth.boss.rarity, restaura vida, glow condicional, equipamento e appendBonusLoot. AutoAggro define target inicial se configurado; jogador de contexto não é owner de dano. Pontos observáveis: trySpawnInvader, createBoss/initBoss, RandomAttributeModifier.apply, modifyBossItem. NO_MUTATION.

## Evidências, validação e limites

[Dossiê de consumidores, blobs e patches](../INVADERS-BRAIN-SHULKER-WOLF-8.9.0.md). [Geração/loot/AA](../INVADERS-RANGED-8.9.0.md), [melee/gear](../INVADERS-MELEE-CASTERS-8.9.0.md), [Pinnacle](../ELITES-8.9.0.md). Contrato delimitado à fonte de release 8.9.0 e host pinado; modlist publicada permanece 8.8.0, não se afirma equivalência do binário efetivamente instalado, configuração, hooks mutadores ou QA física. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Complemento de fonte da versão declarada 8.8.0

JSON stock idêntico; a [reconciliação causal histórica](../INVADERS-8.8.0.md#complemento-causal--versão-declarada-880-dos-invaders) documenta regras nulas na inicialização, gear sets Pinnacle, cap prot_shred e tracking overheal na AA 2.10.1. Aplicar somente aos ramos pertinentes ao perfil. Não transportar pool novo ou correções 8.9.0 à versão declarada. O certificado 8.9.0 é preservado; não se alega nova inspeção binária nem QA/hook.
