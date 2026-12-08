# Shulker The End — Invader

**✅ Contrato técnico estático certificado — Apotheosis 8.9.0, recorte stock e fontes pinadas.**

## Identidade e proveniência

Registry apothic_invaders, codec `apotheosis:invader`, ID `apotheosis:the_end/shulker`, entidade `minecraft:shulker`. [JSON 8.9.0](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/generated/resources/data/apotheosis/apothic_invaders/the_end/shulker.json), blob 398d05d5bf9b338728c6b8e0a940ce8f8c6a557a idêntico à 8.8.0. JAR SHA-1 físico anteriormente registrado 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, Minecraft 1.21.1 / NeoForge / Java 21. [Delta](../INVADERS-8.9.0.md), [cadeia histórica](../INVADERS-8.8.0.md).

## Ativação, targeting e custos

ApothMobEvents.trySpawnInvader → InvaderRegistry.getRandomItem → BasicBossData.canSpawn → Invader.createBoss/initBoss → tentativa de inserção e cooldown. Monster natural/chunk generation e jogador de contexto; espécie original não precisa coincidir. Restrições `{"dimensions":["minecraft:the_end"]}`, pesos `{"quality":2,"weight":20}`, outros campos basic_data `{}`. Pesos não são probabilidades absolutas. N/A mana, cast, charges; cooldown default 3600 ticks por cluster, não ataque. Campos extra `{}`.

## Efeitos e parâmetros

Size declarada `{"height":1.25,"width":1.25}`, não hitbox efetiva. Nome `"use_name_generation"`; gear sets `{"haven":["#haven_ranged"],"frontier":["#frontier_ranged"],"ascent":["#ascent_ranged"],"summit":["#summit_ranged"],"pinnacle":["#pinnacle_ranged"]}`; loot `["apotheosis:entity/boss_drops"]`. Modificadores permanentes por ID do perfil e índice; não totais finais. Composição no [dossiê Elites](../ELITES-8.8.0.md). Equipamento por sorteio, gear sets Pinnacle modificados em 8.9.0.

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

### Consumidor nativo e contrato de combate

HP base30, movimento por fixação/teleporte; setVelocity do host não altera deslocamento como Mob comum. TargetPlayerGoal não inicia em Peaceful, visibilidade; TargetOtherTeamGoal exige scoreboard team e Monster; revenge goal. AABB de busca expandida 4 no eixo da face de fixação, follow range nos outros eixos; não é raio do projétil. ShootBulletGoal alvo vivo, não Peaceful; start counter20/peek100, every tick, distância²<400, recarga 20+nextInt(10)*10 (20–110 ticks), um ShulkerBullet por disparo com owner shulker, alvo e eixo da face. Fora do alcance limpa alvo; stop peek0. Não usa arco/besta do gear como produtor desse ataque. Armor +20 ADD_VALUE quando setPeekAmount(0); remove quando abre. Peek fechado rejeita PersistentProjectileEntity antes de super.damage (não todos projéteis). Escala modifica AABB, abertura progressiva .05/tick, extensão .5-.5*sin((.5+openProgress)*PI), empurra entidades não spectator/noClip/shulker/mesmo veículo pelo delta da extensão*scale; sem dano direto.

ShulkerBullet.tick: vetor desejado por eixo *=1.025 clamp [-1,1]; v += .2*(desired-v); alvo ausente/morto/espectador player aplica gravidade .04. Recalcula caminho por steps, obstáculo ou alinhamento; alvo UUID, Dir, Steps, TXD/Y/Z em NBT. Colisão usa canHit/hitOrDeflect; NeoForge onProjectileImpact cancelável. onEntityHit chama DamageSources.mobProjectile(this,owner living ou null), target.damage 4F; se aceito, onTargetDamaged no servidor e Levitation I 200 ticks com fonte owner ou projétil. Apothic Attributes projectile_damage é consumidor de dano vivo para Projectile/owner living (não arrow snapshot); mythic base 4*(1+.75..1.2)=7–8.8 isolado, antes de mitigação/outros modificadores. onBlockHit partículas/som; onCollision descarte, sem explosão real ou AOE. Dano recebido pelo projétil descarta no servidor; Peaceful descarta. Não há duração fixa garantida nem mana.

Shulker.damage aceito: HP<50% e nextInt(4)==0 tenta teleport; senão se fonte projectile e ShulkerBullet tenta duplicação. Teleport: vivo, IA ativa, até5 offsets inteiros independentes [-8,8], Y acima do bottom, ar, world border, espaço vazio com box deflate 1e-6, face válida; patch EnderEntity cancelável/altera destino após teste da face; sucesso fecha peek via tracker, limpa target. Duplicação exige aberto e teleporte bem sucedido; conta Shulker vivos na AABB original expandida8, chance de criar quando randomFloat >= (n-1)/5; novo EntityType.SHULKER, copia variante/posição antiga, não Invader.initBoss. Não presumir novo boss, herança de afixo ou loot adicional. Gear ranged/loot aplicam-se ao invader original.

## Estado, autoria e integração

Invader.initBoss marca apoth.boss/apoth.boss.rarity, restaura vida, glow condicional, equipamento e appendBonusLoot. AutoAggro define target inicial se configurado; jogador de contexto não é owner de dano. Pontos observáveis: trySpawnInvader, createBoss/initBoss, RandomAttributeModifier.apply, modifyBossItem. NO_MUTATION.

## Evidências, validação e limites

[Dossiê de consumidores, blobs e patches](../INVADERS-BRAIN-SHULKER-WOLF-8.9.0.md). [Geração/loot/AA](../INVADERS-RANGED-8.9.0.md), [melee/gear](../INVADERS-MELEE-CASTERS-8.9.0.md), [Pinnacle](../ELITES-8.9.0.md). Contrato delimitado à fonte de release 8.9.0 e host pinado; modlist publicada permanece 8.8.0, não se afirma equivalência do binário efetivamente instalado, configuração, hooks mutadores ou QA física. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Complemento de fonte da versão declarada 8.8.0

JSON stock idêntico; a [reconciliação causal histórica](../INVADERS-8.8.0.md#complemento-causal--versão-declarada-880-dos-invaders) documenta regras nulas na inicialização, gear sets Pinnacle, cap prot_shred e tracking overheal na AA 2.10.1. Aplicar somente aos ramos pertinentes ao perfil. Não transportar pool novo ou correções 8.9.0 à versão declarada. O certificado 8.9.0 é preservado; não se alega nova inspeção binária nem QA/hook.
