# Phantom The End — Invader

**✅ Contrato técnico estático — Apotheosis 8.9.0, fonte pinada e identidade física prévia, sem nova paridade binária comprovada.**

## Identidade e proveniência

Registry apothic_invaders, codec `apotheosis:invader`, ID `apotheosis:the_end/phantom`, entidade `minecraft:phantom`. [JSON 8.9.0](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/generated/resources/data/apotheosis/apothic_invaders/the_end/phantom.json), blob c6dc71c13a540196460f7a87745cf5ec65799e6c idêntico à 8.8.0. JAR SHA-1 físico anteriormente registrado 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, Minecraft 1.21.1 / NeoForge / Java 21. [Delta](../INVADERS-8.9.0.md), [cadeia histórica](../INVADERS-8.8.0.md).

## Contrato vigente — 8.9.0

[Geração, loot e atributos AA](../INVADERS-RANGED-8.9.0.md), [ataque melee e gear sets](../INVADERS-MELEE-CASTERS-8.9.0.md), [gear Pinnacle](../ELITES-8.9.0.md), [atributos e mitigação](../ROYALTY-8.9.0.md). JAR 8.9.0 SHA-256 previamente registrado `23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e`; modlist e dossiê ainda 8.8.0. Contrato da fonte 8.9.0, não comprovação de runtime instalado. NeoForge 21.1.250 como referência histórica, Java 21. Sem finalizeSpawn executado, suporte/montaria, mana ou charges próprias.

[Proveniência dos consumidores](../INVADERS-PHANTOM-VINDICATOR-ZOMBIFIED-8.9.0.md).

**Alvo e ataque.** PhantomEntity.FindTargetGoal.canStart procura jogadores em AABB própria expandida (16,64,16), TargetPredicate attackable com baseMaxDistance 64, fator de detecção e piso 2, visão, exclusão de si/equipe, elegibilidade; ordena por Y decrescente. Delay inicial toGoalTicks(20), depois toGoalTicks(60). StartAttackGoal.start define CIRCLE e getTickCount(10); tick em CIRCLE muda para SWOOP quando contador acaba e rearma getTickCount((8+nextInt(4))*20). Âncora 20–39 blocos acima do alvo, piso seaLevel+1. Goal.getTickCount usa ceilDiv(ticks,2) quando não every tick. SwoopMovementGoal.shouldContinue exige alvo vivo, não jogador criativo/espectador, modo SWOOP; age>nextCatCheckAge rearma age+20 e busca gatos válidos em AABB expandida 16, que impedem continuação. stop limpa alvo e retorna CIRCLE. tick mira bodyY(.5); interseção AABB própria expandida .2 e AABB do alvo chama tryAttack(Entity):boolean e volta CIRCLE mesmo quando dano rejeitado. Colisão horizontal ou hurtTime>0 também interrompe. Um alvo por mergulho, sem projétil/AOE próprio. setTarget sujeito ao evento NeoForge.

**Dano e tamanho.** MobEntity.tryAttack lê GENERIC_ATTACK_DAMAGE vivo, DamageSources.mobAttack(this), encantamentos e consequências condicionadas à aceitação. DefaultAttributeRegistry registra PHANTOM com HostileEntity.createHostileAttributes; default attack_damage 2, HP20. PhantomEntity.onSizeChanged redefine base de dano 6+Size e dimensões; setPhantomSize clamp 0–64, SIZE inicia 0, DataTracker.set sem force dispara callback somente se diferente. Invader.createBoss carrega fake NBT com id e sem Size, readCustomDataFromNbt usa getInt(Size)=0; callback não dispara nesse caso e finalizeSpawn não executado. Na rota stock sem alteração externa, base inicial 2, não assumir 6; mudança real de Size redefine a base. Mythic isolado 2*(1+.7..1.05)=3.4..4.1 antes de gear, enchants e mitigação. getBaseDimensions aplica 1+.15*Size além do atributo scale; size declarativo não é hitbox efetiva. tickMovement solicita fogo 8s se vivo e afetado pela luz do dia; Fire Resistance do perfil não elimina necessariamente o estado visual. Sem status de impacto próprio.

**Movimento e estado.** PhantomMoveControl.tick controla targetSpeed inicial .1, colisão horizontal gira 180° e retorna .1; aproxima 1.8 por .005*(1.8/targetSpeed) se mudança angular <3°, senão aproxima .2 por .025, yaw até 4°; velocidade converge 20% para vetor calculado. FlyingEntity.travel aplica atrito (.91 ar, .8 água, .5 lava), sem rota de queda convencional. Modificador GENERIC_MOVEMENT_SPEED do perfil não é lido diretamente por targetSpeed; não inferir bônus proporcional no mergulho. CIRCLE raio inicial [5,15), offset Y [-4,5), alterações por RNG e obstáculos. NBT AX/AY/AZ e Size; targetPosition, movementType e contador não são salvos pela rotina específica.

## Ativação, targeting e custos

ApothMobEvents.trySpawnInvader → InvaderRegistry.getRandomItem → BasicBossData.canSpawn → Invader.createBoss/initBoss → tentativa de inserção e cooldown. Monster natural/chunk generation e jogador de contexto; espécie original não precisa coincidir. Restrições `{"dimensions":["minecraft:the_end"]}`, pesos `{"ascent":{"quality":0.1,"weight":50},"summit":{"quality":0.1,"weight":50},"pinnacle":{"quality":0.1,"weight":50}}`, outros campos basic_data `{}`. Pesos não são probabilidades absolutas. N/A mana, cast, charges; cooldown default 3600 ticks por cluster, não ataque. Campos extra `{}`.

## Efeitos e parâmetros

Size declarada `{"height":0.75,"width":1.2}`, não hitbox efetiva. Nome `"use_name_generation"`; gear sets `{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]}`; loot `["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"]`. Modificadores permanentes por ID do perfil e índice; não totais finais. Composição no [dossiê Elites](../ELITES-8.8.0.md). Equipamento por sorteio, gear sets Pinnacle modificados em 8.9.0.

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
