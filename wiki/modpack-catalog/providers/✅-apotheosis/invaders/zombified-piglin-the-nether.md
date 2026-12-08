# Zombified Piglin The Nether — Invader

**✅ Contrato técnico estático — Apotheosis 8.9.0, fonte pinada e identidade física prévia, sem nova paridade binária comprovada.**

## Identidade e proveniência

Registry apothic_invaders, codec `apotheosis:invader`, ID `apotheosis:the_nether/zombified_piglin`, entidade `minecraft:zombified_piglin`. [JSON 8.9.0](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/generated/resources/data/apotheosis/apothic_invaders/the_nether/zombified_piglin.json), blob be03b59590b56ff7c63d815b9bb0f9b6dab8a744 idêntico à 8.8.0. JAR SHA-1 físico anteriormente registrado 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, Minecraft 1.21.1 / NeoForge / Java 21. [Delta](../INVADERS-8.9.0.md), [cadeia histórica](../INVADERS-8.8.0.md).

## Contrato vigente — 8.9.0

[Geração, loot e atributos AA](../INVADERS-RANGED-8.9.0.md), [ataque melee e gear sets](../INVADERS-MELEE-CASTERS-8.9.0.md), [gear Pinnacle](../ELITES-8.9.0.md), [atributos e mitigação](../ROYALTY-8.9.0.md). JAR 8.9.0 SHA-256 previamente registrado `23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e`; modlist e dossiê ainda 8.8.0. Contrato da fonte 8.9.0, não comprovação de runtime instalado. NeoForge 21.1.250 como referência histórica, Java 21. Sem finalizeSpawn executado, suporte/montaria, mana ou charges próprias.

[Proveniência dos consumidores](../INVADERS-PHANTOM-VINDICATOR-ZOMBIFIED-8.9.0.md).

**Ataque.** ZombifiedPiglinEntity.initCustomGoals: ZombieAttackGoal(this,1.0,false), vingança em grupo, ActiveTargetGoal(PlayerEntity,10,true,false,this::shouldAngerAt) e UniversalAngerGoal. Base attack5, mov .23, reforços 0, demais bases herdadas de Zombie. MeleeAttackGoal cooldown20, interseção da attack box e visão. ZombieEntity.tryAttack delega MobEntity.tryAttack: atributo vivo, mobAttack(this), encantamentos e efeitos condicionados à aceitação; se aceito, mão principal vazia, mob em fogo e nextFloat<localDifficulty*.3, solicita ignição por 2*(int)localDifficulty segundos. Sem projétil próprio. Mythic isolado 5*(1+.7..1.05)=8.5..10.25 pré-gear/mitigação. Gear melee por tier, não espada dourada garantida do initialize (não executado). canConvertInWater=false; conversão de aldeão em zombie villager herdada, Normal (1/2) ou Hard, canLivingConvert cancelável e onLivingConvert após sucesso; não presumir transferência do boss.

**Raiva, targeting e persistência.** mobTick adiciona temporariamente minecraft:attacking +.05 ADD_VALUE se adulto, angerTime>0 e modifier ausente; remove ao cessar raiva. tickAngerLogic(server,true) sincroniza UUID com alvo, sorteia 20–39s quando muda; não decrementa enquanto alvo jogador e persistência true; alvo morto/ausente com UUID de mob resolvido pode encerrar, ao zerar limpa alvo/UUID/attacker. shouldAngerAt exige canTarget e UUID correspondente, ou jogador sob UNIVERSAL_ANGER, raiva positiva e UUID nulo. FORGIVE_DEAD_PLAYERS condiciona forgive. Com alvo, tickAngerPassing rearma 4–6s; se visível, busca zombified piglins em box a partir da posição expandida (follow_range vivo,10,follow_range), exclui si/espectadores, exige target nulo e não aliado do alvo; chama setTarget, evento NeoForge cancelável/substituível. Não transfere dano nem estado de invader, sem AOE ofensivo próprio. NBT AngerTime, AngryAt(UUID) por Angerable.readAngerFromNbt com resolução no servidor; cooldown da propagação e som não persistidos na rotina específica. NBT IsBaby não fornecido pelo perfil; não presume bebê. Player de contexto não é owner de dano.

## Ativação, targeting e custos

ApothMobEvents.trySpawnInvader → InvaderRegistry.getRandomItem → BasicBossData.canSpawn → Invader.createBoss/initBoss → tentativa de inserção e cooldown. Monster natural/chunk generation e jogador de contexto; espécie original não precisa coincidir. Restrições `{"dimensions":["minecraft:the_nether"]}`, pesos `{"quality":0.1,"weight":100}`, outros campos basic_data `{}`. Pesos não são probabilidades absolutas. N/A mana, cast, charges; cooldown default 3600 ticks por cluster, não ataque. Campos extra `{}`.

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

## Estado, autoria e integração

Invader.initBoss marca apoth.boss/apoth.boss.rarity, restaura vida, glow condicional, equipamento e appendBonusLoot. AutoAggro define target inicial se configurado; jogador de contexto não é owner de dano. Pontos observáveis: trySpawnInvader, createBoss/initBoss, RandomAttributeModifier.apply, modifyBossItem. NO_MUTATION.

## Validação e limites

JSON idêntico entre releases; consumidores e fronteiras do contrato stock rastreados em fontes pinadas. [Evidência e reprodução](../INVADERS-PHANTOM-VINDICATOR-ZOMBIFIED-8.9.0.md). Não se certifica dano efetivamente aceito, comportamento de mixins externos, configuração carregada, instalação atual ou hook mutador. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY` / `STATIC_TECHNICAL_CATALOG_ONLY` / `NO_MUTATION` / `NOT_VERIFIED` / `NOT_TESTED`.

## Complemento de fonte da versão declarada 8.8.0

JSON stock idêntico; a [reconciliação causal histórica](../INVADERS-8.8.0.md#complemento-causal--versão-declarada-880-dos-invaders) documenta regras nulas na inicialização, gear sets Pinnacle, cap prot_shred e tracking overheal na AA 2.10.1. Aplicar somente aos ramos pertinentes ao perfil. Não transportar pool novo ou correções 8.9.0 à versão declarada. O certificado 8.9.0 é preservado; não se alega nova inspeção binária nem QA/hook.
