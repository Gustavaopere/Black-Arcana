# Vindicator Overworld — Invader

**✅ Contrato técnico estático — Apotheosis 8.9.0, fonte pinada e identidade física prévia, sem nova paridade binária comprovada.**

## Identidade e proveniência

Registry apothic_invaders, codec `apotheosis:invader`, ID `apotheosis:overworld/vindicator`, entidade `minecraft:vindicator`. [JSON 8.9.0](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/generated/resources/data/apotheosis/apothic_invaders/overworld/vindicator.json), blob d550c460df9527551210f2b23c75f57397275f7f idêntico à 8.8.0. JAR SHA-1 físico anteriormente registrado 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, Minecraft 1.21.1 / NeoForge / Java 21. [Delta](../INVADERS-8.9.0.md), [cadeia histórica](../INVADERS-8.8.0.md).

## Contrato vigente — 8.9.0

[Geração, loot e atributos AA](../INVADERS-RANGED-8.9.0.md), [ataque melee e gear sets](../INVADERS-MELEE-CASTERS-8.9.0.md), [gear Pinnacle](../ELITES-8.9.0.md), [atributos e mitigação](../ROYALTY-8.9.0.md). JAR 8.9.0 SHA-256 previamente registrado `23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e`; modlist e dossiê ainda 8.8.0. Contrato da fonte 8.9.0, não comprovação de runtime instalado. NeoForge 21.1.250 como referência histórica, Java 21. Sem finalizeSpawn executado, suporte/montaria, mana ou charges próprias.

[Proveniência dos consumidores](../INVADERS-PHANTOM-VINDICATOR-ZOMBIFIED-8.9.0.md).

**Ataque e targeting.** VindicatorEntity.initGoals: MeleeAttackGoal(this,1.0,false) prioridade 4, RevengeGoal de raiders, alvos PlayerEntity, MerchantEntity e IronGolemEntity. ActiveTargetGoal usa follow_range como distância-base, predicado attackable/visão, AABB expandida horizontalmente pela distância e verticalmente 4 para não jogadores; jogadores pela busca closestPlayer. Reciprocidade default 10 convertida por toGoalTicks. IllagerEntity.canTarget rejeita MerchantEntity bebê; isTeammate considera ILLAGER_FRIENDS sem equipes explícitas. Invader.initBoss remove do goalSelector classe alvo exata Villager; não comprova remoção do targetSelector MerchantEntity. TargetGoal Johnny prioridade 4, LivingEntity::isMobOrPlayer, visão/navegação, sem sorteio de busca; exige flag johnny. NBT Johnny e setCustomName exatamente "Johnny" ativam essa variante; nome gerado não garante o ramo. NeoForge pode cancelar/substituir setTarget. Ataque único, sem projétil/status próprio; MeleeAttackGoal cooldown 20 ticks, attack box e visão, MobEntity.tryAttack lê atributo vivo, mobAttack(this), encantamentos e consequências condicionadas à aceitação. HP24, mov .35, follow12, attack5; mythic isolado 5*(1+.7..1.05)=8.5..10.25 pré-gear. Não é dano líquido. Gear melee por tier; initEquipment nativo (iron axe fora de raid) não executado pelo createBoss, não garantir machado. Navegação por portas condicionada a raid ativa, BreakDoorGoal dificuldade NORMAL/HARD, tentativa nextInt(toGoalTicks(10))==0 e super; LongDoorInteractGoal exige raid. Não é spell de destruição; gates do host continuam. Johnny salvo quando true; gear/atributos persistem pela cadeia nativa.

## Ativação, targeting e custos

ApothMobEvents.trySpawnInvader → InvaderRegistry.getRandomItem → BasicBossData.canSpawn → Invader.createBoss/initBoss → tentativa de inserção e cooldown. Monster natural/chunk generation e jogador de contexto; espécie original não precisa coincidir. Restrições `{"dimensions":["minecraft:overworld"]}`, pesos `{"ascent":{"quality":1.5,"weight":100},"summit":{"quality":1.5,"weight":100},"pinnacle":{"quality":1.5,"weight":100}}`, outros campos basic_data `{}`. Pesos não são probabilidades absolutas. N/A mana, cast, charges; cooldown default 3600 ticks por cluster, não ataque. Campos extra `{}`.

## Efeitos e parâmetros

Size declarada `{"height":2.45,"width":0.75}`, não hitbox efetiva. Nome `"use_name_generation"`; gear sets `{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]}`; loot `["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"]`. Modificadores permanentes por ID do perfil e índice; não totais finais. Composição no [dossiê Elites](../ELITES-8.8.0.md). Equipamento por sorteio, gear sets Pinnacle modificados em 8.9.0.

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
