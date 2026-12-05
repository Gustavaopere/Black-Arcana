# Breeze Overworld — Invader

**⚠️ Contrato técnico parcial — Apotheosis 8.8.0.**

## Identidade e proveniência

Perfil stock de substituição de mob natural por boss `minecraft:breeze`, com atributos, efeitos e equipamentos por raridade. Registry apothic_invaders; codec apotheosis:invader; ID `apotheosis:overworld/breeze`. [JSON](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/apothic_invaders/overworld/breeze.json), SHA-1 blob `3392752a0ba467ff66db55607dd2d7ff4ec3accb`. JAR declarado Apotheosis-1.21.1-8.8.0.jar, SHA-1 histórico 1e4837fcaf24fe73dba1082656736d872690b303; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21. [Dossiê compartilhado](../INVADERS-8.8.0.md).

## Ativação e targeting

ApothMobEvents.trySpawnInvader → InvaderRegistry.getRandomItem → BasicBossData.canSpawn → Invader.createBoss/initBoss → canSpawn → inserção/cancelamento do original/cooldown. Monster NATURAL ou CHUNK_GENERATION, jogador de contexto obrigatório; espécie original não precisa coincidir. Constraints: {"dimensions":["minecraft:overworld"]}. Pesos: {"summit":{"quality":1.5,"weight":40},"pinnacle":{"quality":1.5,"weight":40}}; objeto weight/quality único cobre todos os tiers, mapa específico usa zero nos omitidos. Condições adicionais []. Regras de dimension type no dossiê. N/A cast ativo, mana, charges; cooldown natural padrão 3600 ticks compartilhado, não cooldown de ataque. NBT {}, finalize false, suporte [] (TODO), montaria ausente.

## Efeitos e parâmetros

AABB declarativa: largura 1.2, altura 3.6; não prova hitbox efetiva. Nome use_name_generation. Gear sets {"haven":["#haven_ranged"],"frontier":["#frontier_ranged"],"ascent":["#ascent_ranged"],"summit":["#summit_ranged"],"pinnacle":["#pinnacle_ranged"]}. Loot adicional ["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"]. Modificadores solicitados, não totais finais; StepFunction, ordem e clamps de referência no dossiê Elites. Encantamentos e afixos dependem dos sorteios/slots, não são garantidos.

### apotheosis:mythic

| Atributo | Operação | Valor stock declarado |
|---|---|---|
| `minecraft:generic.max_health` | `add_value` | {"min":90,"max":140} |
| `minecraft:generic.movement_speed` | `add_multiplied_base` | {"min":0.35,"max":0.65} |
| `apothic_attributes:cold_damage` | `add_value` | {"min":30,"max":40} |
| `apothic_attributes:projectile_damage` | `add_multiplied_base` | {"min":2.25,"max":4.15} |
| `minecraft:generic.knockback_resistance` | `add_value` | 0.8 |
| `minecraft:generic.armor` | `add_value` | 12 |
| `minecraft:generic.armor_toughness` | `add_value` | 20 |
| `minecraft:generic.scale` | `add_multiplied_total` | 1 |

Efeitos: `minecraft:fire_resistance` amplifier 1, chance 1, ambient true, visible false; `minecraft:resistance` amplifier 1, chance 1, ambient true, visible false. Duração solicitada Integer.MAX_VALUE ticks. Enchant chance secundária 1; níveis primário 100, secundário 80.

## Autoria, persistência e interoperabilidade

Invader.initBoss aplica modificadores permanentes com ID do perfil e índice, marca apoth.boss/apoth.boss.rarity, vida máxima, glow condicional, equipamento e bônus loot. Contexto de jogador não comprova owner de dano. AutoAggro define target inicial condicional. Dano, alcance, projétil, AOE, velocidade, cooldown de ataque e atribuição nativos ainda não comprovados para este perfil, exceto parâmetros de inicialização acima. Pontos observáveis: trySpawnInvader, getRandomItem, createBoss/initBoss, RandomAttributeModifier.apply, modifyBossItem. NO_MUTATION / fail-closed.

## Validação e pendências

JSON confrontado com Invader/BossStats e geração na fonte pinada. Lacuna material: WindCharge, impacto/explosão/knockback, owner e consumidor cold_damage/projectile_damage. Pendências comuns no dossiê. Sem certificação nova; PINNED_SOURCE_WITH_RELEASE_SHA_ONLY; sem releitura física, hook NOT_VERIFIED, QA NOT_TESTED.
