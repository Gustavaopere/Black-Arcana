# Invader Alexscaves Deep One

**Estado:** ✅ contrato técnico estático N2 — perfil regular, aquisição, melee, reputação, troca e fuga delimitados; NO_MUTATION.

## Identidade e proveniência

Apothic Compats 0.2.4.2, `apothic_compats-0.2.4.2.jar`, CF 8483936, SHA-1 declarado `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; MC 1.21.1, NeoForge 21.1.250, Java 21. SHA-256 publisher `a03cabe9638a810f214865d1c4ab22651895fb14a2b408bf6f49008af8875930`; 1107 recursos data idênticos ao source pinado (ver [inventário](SOURCE-ROSTER-0.2.4.2.md)), sem paridade de código compilado ou arquivo instalado presumida. Perfil de dados, não entidade ou magia nova. Target instalado Alex's Caves Continued 1.0.10, SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`, SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`, publisher CF 8856293. [Artefato de auditoria 11202366754](https://github.com/Gustavaopere/Black-Arcana/actions/runs/36947136917/artifacts/11202366754), hashes.txt e jar-entries.txt verificados nesta sessão: `com/github/alexmodguy/alexscaves/server/entity/living/DeepOneEntity.class` e `data/alexscaves/loot_table/entities/deep_one.json`. Existência não prova o binding de EntityType, categoria ou fórmula de atributos. Source pública de outra versão não é promovida.

## Perfis e parâmetros

### Regular

ID `apothic_compats:alexscaves/deep_one`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/alexscaves/deep_one.json) blob `445e39ce8c103454d77b01c9745793c7308b3ee0`; codec `apotheosis:invader`, alvo `alexscaves:deep_one`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"alexscaves"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"biomes":"#apothic_compats:is_abyssal_chasm"},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]},"weights":{"summit":{"quality":0.1,"weight":100},"pinnacle":{"quality":0.1,"weight":100}}}`.

#### apotheosis:uncommon

Chance de encantamento 0.25; níveis `{"primary":20,"secondary":12}`; efeitos `[{"amplifier":1,"effect":"minecraft:fire_resistance"}]`.

| Atributo | Operação | Valor |
|---|---|---|
| `minecraft:generic.max_health` | `add_value` | `{"min":20,"max":60}` |
| `minecraft:generic.movement_speed` | `add_multiplied_base` | `{"min":0.15,"max":0.2}` |
| `minecraft:generic.attack_damage` | `add_multiplied_base` | `{"min":0.2,"max":0.4}` |
| `minecraft:generic.knockback_resistance` | `add_value` | `0.3` |
| `minecraft:generic.scale` | `add_multiplied_total` | `{"min":-0.15,"max":0.25}` |

#### apotheosis:rare

Chance de encantamento 0.35; níveis `{"primary":23,"secondary":15}`; efeitos `[{"amplifier":1,"effect":"minecraft:fire_resistance"}]`.

| Atributo | Operação | Valor |
|---|---|---|
| `minecraft:generic.max_health` | `add_value` | `{"min":40,"max":90}` |
| `minecraft:generic.movement_speed` | `add_multiplied_base` | `{"min":0.15,"max":0.25}` |
| `minecraft:generic.attack_damage` | `add_multiplied_base` | `{"min":0.25,"max":0.5}` |
| `minecraft:generic.knockback_resistance` | `add_value` | `0.4` |
| `minecraft:generic.scale` | `add_multiplied_total` | `{"min":-0.15,"max":0.25}` |

#### apotheosis:epic

Chance de encantamento 0.6; níveis `{"primary":35,"secondary":25}`; efeitos `[{"amplifier":1,"effect":"minecraft:fire_resistance"}]`.

| Atributo | Operação | Valor |
|---|---|---|
| `minecraft:generic.max_health` | `add_value` | `{"min":80,"max":150}` |
| `minecraft:generic.movement_speed` | `add_multiplied_base` | `{"min":0.25,"max":0.4}` |
| `minecraft:generic.attack_damage` | `add_multiplied_base` | `{"min":0.3,"max":0.65}` |
| `minecraft:generic.knockback_resistance` | `add_value` | `0.5` |
| `minecraft:generic.armor` | `add_value` | `4` |
| `minecraft:generic.armor_toughness` | `add_value` | `10` |
| `minecraft:generic.scale` | `add_multiplied_total` | `{"min":-0.15,"max":0.25}` |

#### apotheosis:mythic

Chance de encantamento 0.75; níveis `{"primary":35,"secondary":25}`; efeitos `[{"amplifier":1,"effect":"minecraft:fire_resistance"}]`.

| Atributo | Operação | Valor |
|---|---|---|
| `minecraft:generic.max_health` | `add_value` | `{"min":110,"max":180}` |
| `minecraft:generic.movement_speed` | `add_multiplied_base` | `{"min":0.3,"max":0.65}` |
| `minecraft:generic.attack_damage` | `add_multiplied_base` | `{"min":0.7,"max":1.05}` |
| `minecraft:generic.knockback_resistance` | `add_value` | `0.8` |
| `minecraft:generic.armor` | `add_value` | `10` |
| `minecraft:generic.armor_toughness` | `add_value` | `20` |
| `minecraft:generic.scale` | `add_multiplied_total` | `{"min":-0.15,"max":0.25}` |

## Ativação, causalidade, custos e estado

ApothMobEvents.trySpawnInvader → InvaderRegistry/Constraints/TieredWeights → Invader.createBoss/initBoss → ChancedEffectInstance.create/RandomAttributeModifier.apply → BasicBossData.applyGearSet → LootController/NBT/bonus loot. Gatilho NATURAL/CHUNK_GENERATION de Monster original, contexto jogador, cooldown, chance/superfície por dimensão e checks spawn do host; seleção de alvo pelo ID do JSON, createBoss converte para Mob. Peso efetivo max(0,weight+Math.round(luck*quality)), tier omitido zero, raridade restrita às chaves stats e pesos host. AABB declarada não é hitbox real. StepFunction default .01, modificador permanente só se atributo presente, efeito chance default 1, amplifier zero-based; duração 6000 para Creeper, Integer.MAX_VALUE nos demais. Marcas apoth.boss/raridade, saúde max, gear e bonus loot do host; sem mana/charges próprios. Atributos base, owner, estado persistente e IA do target dependem da implementação exata, não inferidos. Não garantir dano/loot/spawn final.

## Interoperabilidade e validação

[Evidência compartilhada](EVIDENCE-INVADERS-0.2.4.2.md) fixa host e Placebo, fórmulas e consumidores. JSON, registro, bases e consumidores da 1.0.10 comprovados pelos complementos abaixo. Não confundir loot resource com registry. NO_MUTATION, fail-closed, sem hook ou QA físico.

## Evidência residual — registro, builders e consumidores parciais (10/12/2026)

ZIP [16427849799](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48595759071/artifacts/16427849799), SHA-256 `087e957993d19e541aaef7d5decaf5177cff37da4d1755dfd57fa2f92d3121bd`, conferido localmente; `hashes.txt` confirma JAR CF 8856293 SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`. Disassembly `javap -p -s -c -constants` de ACEntityRegistry e `com.github.alexmodguy.alexscaves.server.entity.living.DeepOneEntity`; literal em static initializer e binding de EntityAttributeCreationEvent.put pelos offsets abaixo. A dimensão é a largura × altura registrada; não é AABB declarada no perfil nem dimensão após escala. As bases explícitas de createAttributes() não são valores efetivos. Os modificadores permanentes do host não substituem bases e não garantem consumo por rotas customizadas. As pendências de registro e bases das seções anteriores foram superadas; consumidores adicionais fechados no complemento final.

- Registro literal 741 e binding builder 537; categoria MONSTER, dimensão 0.9 × 2.2 blocos.
- Bases explícitas: MOVEMENT_SPEED .25; MAX_HEALTH 30; ATTACK_DAMAGE 3.
- Herda DeepOneBaseEntity; registerGoals instala DeepOneAttackGoal, DeepOneBarterGoal e DeepOneReactToPlayerGoal. A cadeia de dano/hostilidade e persistência herdada está descrita na evidência compartilhada; não assumir comportamento de Monster direto.

NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Reprodução: JAR pinado e classes acima, mais consumidores nos complementos.

## Complemento — ataque, troca e desaparecimento

[Consumidores comuns e proveniência](EVIDENCE-INVADERS-0.2.4.2.md#deep-ones--consumidores-compartilhados-no-artefato-complementar). DeepOneEntity.registerGoals: ataque prioridade 0, barter 1, reação 2, desaparecer 3, wander 4; retaliação prioridade 1 e alvo hostil Player 2. startAttackBehavior: sem animação e distância < larguras +1 escolhe scratch/bite aleatoriamente; navega velocidade 1.3 se distância > larguras +4. Janelas scratch ticks 6..8 e 13..15; bite 4..7; coeficiente de dano 1, passa pela verificação compartilhada de LoS/distância. Múltiplas solicitações não provam múltiplos hits aceitos. startDisappearBehavior: instala INK_BOMB se mão vazia, inicia throw quando sem animação; após tick >10 limpa a mão se for ink bomb e delega ao comportamento base. Não atribuir ink bomb ao gear inicial do invader; item pode ser instalado/substituído por IA. O combate consome ATTACK_DAMAGE efetivo; nenhum novo atributo/mutação do host. Fronteiras compartilhadas fechadas no complemento final.

## Fechamento dos consumidores compartilhados — 10/12/2026

[ACWorldData, altar, Submarine e BubbledEffect](EVIDENCE-INVADERS-0.2.4.2.md#deep-ones--fechamento-das-fronteiras-compartilhadas-10122026), ZIP 16461689958, SHA-256 conferido. A reputação pertence ao save do mundo (clamp -100..100 em escrita); troca usa altar e tabela nativa; perigo/luzes do submarino e efeitos do InkBomb delimitados. Essas provas superam as pendências compartilhadas e de registro dos lotes anteriores. Não garantem QA física nem mutação segura.

Conclusão N2: parâmetros do perfil e consumo de ATTACK_DAMAGE efetivo em melee, targeting, alcance, estado e autoria comprovados. Custo/chance/cooldown pertencem ao host; nenhum cast/mana próprio. Barter e fuga são rotas autônomas do target, não ações novas do addon. Sem pressupor resultados de loot, afixos preservados, hits efetivos ou spawn físico.
