# Breeze Overworld — Invader

**✅ Contrato técnico estático — Apotheosis 8.9.0, fonte pinada e identidade física prévia, sem nova paridade binária comprovada.**

## Contrato vigente — 8.9.0

[JSON da release](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/generated/resources/data/apotheosis/apothic_invaders/overworld/breeze.json), blob `3392752a0ba467ff66db55607dd2d7ff4ec3accb`; JAR 8.9.0 previamente observado SHA-1 `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71`, SHA-256 `23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e`. Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; AA 2.11.0, Placebo 9.9.4. Modlist publicada ainda declara 8.8.0; contrato da fonte 8.9.0, não verificação atual da instalação. [Dossiê de ataques nativos e gear melee](../INVADERS-MELEE-CASTERS-8.9.0.md), [cadeia compartilhada e loot](../INVADERS-RANGED-8.9.0.md), [geração](../INVADERS-8.9.0.md), [gear Pinnacle](../ELITES-8.9.0.md).

Breeze: WindCharge nativa, distância² estritamente entre 4 e 256, carga 15 ticks, recuperação 4, cooldown de término 10, velocidade .7 e divergência 5−4*difficultyId. Dano direto 1, multiplicador vivo PROJECTILE_DAMAGE isolado 3.25–5.15; explosão power 3, sem dano de explosão pelo comportamento stock, empurrão com alcance nominal 6 e exposição. COLD_DAMAGE 30–40 não é somado ao impacto do projétil. Owner Breeze; alvo e deflexão condicionados pelo host.

Custo de mana/charges próprio N/A. O perfil não cria spell separado: geração, atributos, equipamento, status e ataques são consumidos pelo provider/host, com eventos e limites indicados no dossiê. Não simular dano ou alvo em paralelo. NO_MUTATION / fail-closed.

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

Invader.initBoss aplica modificadores permanentes com ID do perfil e índice, marca apoth.boss/apoth.boss.rarity, vida máxima, glow condicional, equipamento e bônus loot. Contexto de jogador não comprova owner de dano. AutoAggro define target inicial condicional. Cadeia causal e limites dos ataques nativos constam no contrato vigente e no dossiê atual. Pontos observáveis: trySpawnInvader, getRandomItem, createBoss/initBoss, RandomAttributeModifier.apply, modifyBossItem. NO_MUTATION / fail-closed.

## Validação e limites

JSON idêntico entre releases; consumidores e fronteiras do contrato 8.9.0 rastreados em fonte pinada. Não se certifica IA externa, configuração carregada, transferência de dados em conversões, dano efetivamente aceito ou hook mutador. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY` / `STATIC_TECHNICAL_CATALOG_ONLY` / `NO_MUTATION` / `NOT_VERIFIED` / `NOT_TESTED`.

## Complemento de fonte da versão declarada 8.8.0

JSON stock idêntico; a [reconciliação causal histórica](../INVADERS-8.8.0.md#complemento-causal--versão-declarada-880-dos-invaders) documenta regras nulas na inicialização, gear sets Pinnacle, cap prot_shred e tracking overheal na AA 2.10.1. Aplicar somente aos ramos pertinentes ao perfil. Não transportar pool novo ou correções 8.9.0 à versão declarada. O certificado 8.9.0 é preservado; não se alega nova inspeção binária nem QA/hook.
