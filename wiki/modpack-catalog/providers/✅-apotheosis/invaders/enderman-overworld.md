# Enderman Overworld — Invader

**✅ Contrato técnico estático — Apotheosis 8.9.0, fonte pinada e identidade física prévia, sem nova paridade binária comprovada.**

## Contrato vigente — 8.9.0

[JSON da release](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/generated/resources/data/apotheosis/apothic_invaders/overworld/enderman.json), blob `25eaeb4fe5e8867a6a393752e702a8c8726a72e4`; JAR 8.9.0 previamente observado SHA-1 `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71`, SHA-256 `23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e`. Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; AA 2.11.0, Placebo 9.9.4. Modlist publicada ainda declara 8.8.0; contrato da fonte 8.9.0, não verificação atual da instalação. [Dossiê de ataques nativos e gear melee](../INVADERS-MELEE-CASTERS-8.9.0.md), [cadeia compartilhada e loot](../INVADERS-RANGED-8.9.0.md), [geração](../INVADERS-8.9.0.md), [gear Pinnacle](../ELITES-8.9.0.md).

Enderman: HP base40, movimento .3, ataque7, follow range64; melee 20 ticks, interseção de attack box e hitbox + visão. Teleporte aleatório ±32 horizontal e −32..31 vertical, busca de piso e evento NeoForge cancelável; até64 tentativas contra projétil/poção, retorno true não prova dano. Alvo raiva/olhar e boost temporário .15. Loot boss e rare_boss.

Custo de mana/charges próprio N/A. O perfil não cria spell separado: geração, atributos, equipamento, status e ataques são consumidos pelo provider/host, com eventos e limites indicados no dossiê. Não simular dano ou alvo em paralelo. NO_MUTATION / fail-closed.

## Identidade e proveniência

Perfil stock de substituição de mob natural por boss `minecraft:enderman`, com atributos, efeitos e equipamentos por raridade. Registry apothic_invaders; codec apotheosis:invader; ID `apotheosis:overworld/enderman`. [JSON](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/apothic_invaders/overworld/enderman.json), SHA-1 blob `25eaeb4fe5e8867a6a393752e702a8c8726a72e4`. JAR declarado Apotheosis-1.21.1-8.8.0.jar, SHA-1 histórico 1e4837fcaf24fe73dba1082656736d872690b303; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21. [Dossiê compartilhado](../INVADERS-8.8.0.md).

## Ativação e targeting

ApothMobEvents.trySpawnInvader → InvaderRegistry.getRandomItem → BasicBossData.canSpawn → Invader.createBoss/initBoss → canSpawn → inserção/cancelamento do original/cooldown. Monster NATURAL ou CHUNK_GENERATION, jogador de contexto obrigatório; espécie original não precisa coincidir. Constraints: {"dimensions":["minecraft:overworld"]}. Pesos: {"ascent":{"quality":1.5,"weight":50},"summit":{"quality":1.5,"weight":50},"pinnacle":{"quality":1.5,"weight":50}}; objeto weight/quality único cobre todos os tiers, mapa específico usa zero nos omitidos. Condições adicionais []. Regras de dimension type no dossiê. N/A cast ativo, mana, charges; cooldown natural padrão 3600 ticks compartilhado, não cooldown de ataque. NBT {}, finalize false, suporte [] (TODO), montaria ausente.

## Efeitos e parâmetros

AABB declarativa: largura 0.75, altura 3.7; não prova hitbox efetiva. Nome use_name_generation. Gear sets {"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]}. Loot adicional ["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"]. Modificadores solicitados, não totais finais; StepFunction, ordem e clamps de referência no dossiê Elites. Encantamentos e afixos dependem dos sorteios/slots, não são garantidos.

### apotheosis:uncommon

| Atributo | Operação | Valor stock declarado |
|---|---|---|
| `minecraft:generic.max_health` | `add_value` | {"min":20,"max":60} |
| `minecraft:generic.movement_speed` | `add_multiplied_base` | {"min":0.15,"max":0.2} |
| `minecraft:generic.attack_damage` | `add_multiplied_base` | {"min":0.2,"max":0.4} |
| `minecraft:generic.knockback_resistance` | `add_value` | 0.3 |
| `minecraft:generic.scale` | `add_multiplied_total` | {"min":-0.15,"max":0.25} |

Efeitos: `minecraft:fire_resistance` amplifier 1, chance 1, ambient true, visible false. Duração solicitada Integer.MAX_VALUE ticks. Enchant chance secundária 0.25; níveis primário 20, secundário 12.

### apotheosis:rare

| Atributo | Operação | Valor stock declarado |
|---|---|---|
| `minecraft:generic.max_health` | `add_value` | {"min":40,"max":90} |
| `minecraft:generic.movement_speed` | `add_multiplied_base` | {"min":0.15,"max":0.25} |
| `minecraft:generic.attack_damage` | `add_multiplied_base` | {"min":0.25,"max":0.5} |
| `minecraft:generic.knockback_resistance` | `add_value` | 0.4 |
| `minecraft:generic.scale` | `add_multiplied_total` | {"min":-0.15,"max":0.25} |

Efeitos: `minecraft:fire_resistance` amplifier 1, chance 1, ambient true, visible false. Duração solicitada Integer.MAX_VALUE ticks. Enchant chance secundária 0.35; níveis primário 23, secundário 15.

### apotheosis:epic

| Atributo | Operação | Valor stock declarado |
|---|---|---|
| `minecraft:generic.max_health` | `add_value` | {"min":80,"max":150} |
| `minecraft:generic.movement_speed` | `add_multiplied_base` | {"min":0.25,"max":0.4} |
| `minecraft:generic.attack_damage` | `add_multiplied_base` | {"min":0.3,"max":0.65} |
| `minecraft:generic.knockback_resistance` | `add_value` | 0.5 |
| `minecraft:generic.armor` | `add_value` | 4 |
| `minecraft:generic.armor_toughness` | `add_value` | 10 |
| `minecraft:generic.scale` | `add_multiplied_total` | {"min":-0.15,"max":0.25} |

Efeitos: `minecraft:fire_resistance` amplifier 1, chance 1, ambient true, visible false. Duração solicitada Integer.MAX_VALUE ticks. Enchant chance secundária 0.6; níveis primário 35, secundário 25.

### apotheosis:mythic

| Atributo | Operação | Valor stock declarado |
|---|---|---|
| `minecraft:generic.max_health` | `add_value` | {"min":110,"max":180} |
| `minecraft:generic.movement_speed` | `add_multiplied_base` | {"min":0.3,"max":0.65} |
| `minecraft:generic.attack_damage` | `add_multiplied_base` | {"min":0.7,"max":1.05} |
| `minecraft:generic.knockback_resistance` | `add_value` | 0.8 |
| `minecraft:generic.armor` | `add_value` | 10 |
| `minecraft:generic.armor_toughness` | `add_value` | 20 |
| `minecraft:generic.scale` | `add_multiplied_total` | {"min":-0.15,"max":0.25} |

Efeitos: `minecraft:fire_resistance` amplifier 1, chance 1, ambient true, visible false. Duração solicitada Integer.MAX_VALUE ticks. Enchant chance secundária 0.75; níveis primário 35, secundário 25.

## Autoria, persistência e interoperabilidade

Invader.initBoss aplica modificadores permanentes com ID do perfil e índice, marca apoth.boss/apoth.boss.rarity, vida máxima, glow condicional, equipamento e bônus loot. Contexto de jogador não comprova owner de dano. AutoAggro define target inicial condicional. Cadeia causal e limites dos ataques nativos constam no contrato vigente e no dossiê atual. Pontos observáveis: trySpawnInvader, getRandomItem, createBoss/initBoss, RandomAttributeModifier.apply, modifyBossItem. NO_MUTATION / fail-closed.

## Validação e limites

JSON idêntico entre releases; consumidores e fronteiras do contrato 8.9.0 rastreados em fonte pinada. Não se certifica IA externa, configuração carregada, transferência de dados em conversões, dano efetivamente aceito ou hook mutador. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY` / `STATIC_TECHNICAL_CATALOG_ONLY` / `NO_MUTATION` / `NOT_VERIFIED` / `NOT_TESTED`.

## Complemento de fonte da versão declarada 8.8.0

JSON stock idêntico; a [reconciliação causal histórica](../INVADERS-8.8.0.md#complemento-causal--versão-declarada-880-dos-invaders) documenta regras nulas na inicialização, gear sets Pinnacle, cap prot_shred e tracking overheal na AA 2.10.1. Aplicar somente aos ramos pertinentes ao perfil. Não transportar pool novo ou correções 8.9.0 à versão declarada. O certificado 8.9.0 é preservado; não se alega nova inspeção binária nem QA/hook.
