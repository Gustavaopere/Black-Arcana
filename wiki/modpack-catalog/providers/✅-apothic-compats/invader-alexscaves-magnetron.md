# Invader Alexscaves Magnetron

**Estado:** ✅ contrato técnico estático N2 certificado (perfil regular; Ancient condicionado). NO_MUTATION; hook/QA não verificados.

## Identidade e proveniência

Apothic Compats 0.2.4.2, `apothic_compats-0.2.4.2.jar`, CF 8483936, SHA-1 declarado `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; MC 1.21.1, NeoForge 21.1.250, Java 21. SHA-256 do artefato publisher `a03cabe9638a810f214865d1c4ab22651895fb14a2b408bf6f49008af8875930`; paridade local não presumida. Target Alex's Caves Continued 1.0.10, SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`, SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`. [Artefato](https://github.com/Gustavaopere/Black-Arcana/actions/runs/36947136917/artifacts/11202366754) jar-entries.txt: classe `MagnetronEntity.class`, loot `data/alexscaves/loot_table/entities/magnetron.json`. Não prova registro ou atributos. Source de outra versão não promovida.

## Perfis e parâmetros

### Regular

ID `apothic_compats:alexscaves/magnetron`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/alexscaves/magnetron.json) blob `ca5772b49a4be92b47a098f013ae496e4c5d9e1b`; codec `apotheosis:invader`, alvo `alexscaves:magnetron`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"alexscaves"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"biomes":"#apothic_compats:is_magnetic_caves"},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]},"weights":{"ascent":{"quality":0.1,"weight":100},"summit":{"quality":0.1,"weight":100},"pinnacle":{"quality":0.1,"weight":100}}}`.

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

### Ancient — condicionado

ID `apothic_compats:alexscaves/ancient/magnetron`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/alexscaves/ancient/magnetron.json) blob `25656343eea41f767f46081e578705a3c085cdb5`; codec `apotheosis:invader`, alvo `alexscaves:magnetron`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"alexscaves"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"biomes":"#apothic_compats:is_magnetic_caves"},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]},"weights":{"pinnacle":{"quality":0.1,"weight":10}}}`.

#### ancientreforging:ancient

Chance de encantamento 0.95; níveis `{"primary":40,"secondary":30}`; efeitos `[{"amplifier":1,"effect":"minecraft:fire_resistance"}]`.

| Atributo | Operação | Valor |
|---|---|---|
| `minecraft:generic.max_health` | `add_value` | `{"min":220,"max":450}` |
| `minecraft:generic.movement_speed` | `add_multiplied_base` | `{"min":0.5,"max":0.8}` |
| `minecraft:generic.attack_damage` | `add_multiplied_base` | `{"min":0.8,"max":1.5}` |
| `minecraft:generic.knockback_resistance` | `add_value` | `1.2` |
| `minecraft:generic.armor` | `add_value` | `20` |
| `minecraft:generic.armor_toughness` | `add_value` | `25` |
| `minecraft:generic.scale` | `add_multiplied_total` | `{"min":-0.15,"max":0.25}` |

## Ativação, causalidade, custos e estado

ApothMobEvents.trySpawnInvader → InvaderRegistry/Constraints/TieredWeights → Invader.createBoss/initBoss → ChancedEffectInstance.create/RandomAttributeModifier.apply → BasicBossData.applyGearSet → LootController/NBT/bonus loot. NATURAL/CHUNK_GENERATION de Monster original, jogador, cooldown, chance/superfície por dimensão e checks spawn do host; seleção por ID, createBoss converte para Mob. Peso max(0,weight+Math.round(luck*quality)), tier omitido zero, raridade restrita às chaves stats. AABB declarada não é hitbox real. StepFunction default .01, modificador permanente apenas se atributo presente, chance de efeito default 1, amplifier zero-based, duração 6000 para Creeper e Integer.MAX_VALUE demais. Marcas apoth.boss/raridade, saúde max, gear/bonus loot host; sem mana/charges próprios. IA, owner, bases, estado persistente e dano/loot/spawn final não inferidos.

## Interoperabilidade e validação

[Evidência compartilhada](EVIDENCE-INVADERS-0.2.4.2.md) fixa host/Placebo e consumidores; artefato comprova existência de classes/loot, não registro e bases exatos. Ancient Reforging não localizado na modlist; nenhuma execução presumida. NO_MUTATION, fail-closed, sem hook ou QA físico.

## Evidência residual — registro, builders e consumidores parciais (10/12/2026)

ZIP [16427849799](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48595759071/artifacts/16427849799), SHA-256 `087e957993d19e541aaef7d5decaf5177cff37da4d1755dfd57fa2f92d3121bd`, conferido localmente; `hashes.txt` confirma JAR CF 8856293 SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`. Disassembly `javap -p -s -c -constants` de ACEntityRegistry e `com.github.alexmodguy.alexscaves.server.entity.living.MagnetronEntity`; literal em static initializer e binding de EntityAttributeCreationEvent.put pelos offsets abaixo. A dimensão é a largura × altura registrada; não é AABB declarada no perfil nem dimensão após escala. As bases explícitas de createAttributes() não são valores efetivos. Os modificadores permanentes do host não substituem bases e não garantem consumo por rotas customizadas. As pendências de registro e bases das seções anteriores foram superadas; consumidores adicionais ainda necessários, sem certificação antecipada.

- Registro literal 112 e binding builder 33; categoria MONSTER, dimensão 0.8 × 2.0 blocos.
- Bases explícitas: ATTACK_DAMAGE 2; ARMOR 6; MOVEMENT_SPEED .2; FOLLOW_RANGE 32; MAX_HEALTH 30.
- tick 934–962 ao formar redefine HP base 80 e knockback resistance 1, solicita heal(80); 995–1023 ao desfazer redefine HP 30 e knockback resistance 0, heal(30). refreshDimensions em ambas transições. Não equivale a remover modificadores permanentes. Classe usa MagnetronPartEntity e MagnetronEntity$MeleeGoal; falta delimitar multipart/dano.

NO_MUTATION / NOT_VERIFIED / NOT_TESTED; sem promoção de certificado. Reprodução: JAR pinado e classes acima, mais consumidores ainda pendentes.

## Complemento — dano por pose, transformação e fronteira multipart

[ZIP 16459236042](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48646622395/artifacts/16459236042), SHA-256 5e6db645cdac23f596e5ac6999868518d913a13b55c908e135b0df7f5bf375e7; mesmo JAR alvo pinado acima. MagnetronEntity, MagnetronPartEntity, MagnetronEntity$MeleeGoal, AttackPose e MagnetronJoint disassembled.

- registerGoals: melee prioridade 1, target retaliação 1 e jogador 2. MeleeGoal.canUse: alvo vivo. tick: cooldown reduz se positivo; distância horizontal quadrática d2, medida de ataque max(.75*abs(deltaY), sqrt(d2)). Formação quando d2<10 e não formed. Ataque inicia em forma completa, pose NONE, progress>=1, medida<5, cooldown<=0; slam 15 ticks, punches 10; solicita dano quando medida<7.5 e progress>=.9; não presumir um único hit aceito por animação. Navegação 1.0.
- getHandDamageValueAdd: tag ANVIL +6, STONECUTTER +4, tag MAGNETRON_WEAPONS +2, outros +0. dealDamage lê getHandDamageValueAdd(true) duas vezes (offsets 1/7), e getPoseForHand também usa true duas vezes: não corrigir esse comportamento documentalmente. Punch solicita mobAttack(this) com 2+bonus, slam 2+ambos os bônus; não lê ATTACK_DAMAGE efetivo. Slam AABB (-5,-1,-5)..(5,2,5) movida por chão obtido via ACMath.getGroundBelowPosition e vetor (0,0,2) rotacionado por -body yaw, filtra aliado e Magnetron. launch ignora hurt boolean, só no chão, empurra X/Z = deslocamento/max(dx²+dz²,.001) vezes 1 ou .5, Y=.5 ou .2. Slam usa true, punch usa true para AZURE_MAGNET/SCARLET_MAGNET da mão consultada; demais false. Não presumir consumo de ATTACK_KNOCKBACK nem perda líquida de HP.
- startForming server-only: busca blocos, quando suficientes atribui primeiras duas posições às mãos e restantes às partes; marca formed mesmo quando insuficientes; grava posições/estados. Só tenta destruir blocos com mobGriefing true (ACCompat.gameRule default true), destroyBlock(pos,false), retorno ignorado; captura estado antes. Não inferir permissão nem sucesso de destruição a partir de formed. HP/knockback resistance base redefinidos e heal solicitado conforme seção anterior, não remoção de modifiers. NBT Formed, Blockstates, BlockPoses. canBeAffected delega Monster e rejeita MAGNETIZING. shouldDropBlocks exige última fonte de dano não nula e causador/direto ou lastHurtByPlayer; morte contém criação de FallingBlockEntity. Não igualar isso a drop garantido.
- MagnetronPartEntity.hurt: parent, invulnerabilidade e causador verificados; só envia MultipartEntityMessage(parent ID, causador ID, 1, dano) quando level do causador client-side; retorna false em todos os ramos. Não é prova de dano repassado ao parent; handler servidor precisa ser verificado. isPickable depende do parent; is(entity) aceita self/parent. Fronteiras residuais fechadas no complemento seguinte. NO_MUTATION.

## Fechamento residual — multipart, geometria e mundo (10/12/2026)

[ZIP 16468193764](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48675051107/artifacts/16468193764), SHA-256 `6a03ed46163087599a0a7d3da58066a6f7369eea71f0917da61295c9d6ef5174`; hashes do target iguais aos acima. Comando javap -p -s -c -constants, classes MagnetronEntity, MagnetronPartEntity, MultipartEntityMessage, ACMath e ACCompat.

- MultipartEntityMessage.handle enfileira processamento e marca handled. A resolução ocorre no level do jogador do contexto; handler exige duas entidades resolvidas, parent multipart e proximidade inferior a 16. Tipo 0 chama interação para Player; tipo 1 solicita parent.hurt com fonte generic e dano convertido a float, ignora retorno. ACCompat.isMultipartEntity delega à entidade; MagnetronEntity.isMultipartEntity retorna true e getParts retorna allParts. A rota não conserva automaticamente a autoria original do golpe; não usar essa mensagem como hook ou prova de autoridade segura. hurt do parent delega Monster.hurt e, após sucesso com jogador não criativo e condições de forma/IA, solicita formação. Fonte generic não implica aquele ramo.
- ACMath.getGroundBelowPosition(BlockGetter,Vec3): inicia em BlockPos.containing, desce enquanto acima do mínimo e collision shape vazio; obtém altura pelo ponto mais próximo da shape para (x%1,1,z%1), fallback zero, retorna Vec3.upFromBottomCenterOf. A geometria de slam da seção anterior depende desse resultado; não confundir AABB com alcance radial.
- tick 708–911: morto e shouldDropBlocks; formado itera partes com estado não nulo, e com mobGriefing permite procurar posição livre acima (limitada pela altura máxima) e FallingBlockEntity.fall; limpa estado da parte no ramo. droppedHeart é flag distinta: seta true antes de criar falling block HEART_OF_IRON com eixo da direção; esse ramo não testa mobGriefing diretamente. removeParts remove as PartEntity com RemovalReason.KILLED. Não há prova de drop efetivo, nem guarda de lado explícita imediatamente nesse trecho; não executar em runtime nem conceder autorização de edição de mundo.
- readAdditionalSaveData/addAdditionalSaveData registram Formed, Blockstates e BlockPoses; droppedHeart não aparece nesses dois métodos. Não afirmar persistência integral ou duplicação em reload sem QA. Modificadores do invader são do host e suas bases interagem com a transformação, mas ataques customizados e dano multipart não devem ser tratados como escalados automaticamente.

N2 cobre comportamento estático regular, parâmetros, seleção, custos, fronteiras, estado e validação reprodutível. Ancient depende de ancientreforging. Sem integração mutadora, sem QA física, NO_MUTATION/fail-closed.
