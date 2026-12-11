# Invader Born In Chaos V1 Door Knight

**Estado:** ✅ contrato técnico estático N2 certificado — perfil regular; variantes Ancient quando existentes condicionadas. NO_MUTATION; hook/QA não verificados.

## Identidade e proveniência

Apothic Compats 0.2.4.2, `apothic_compats-0.2.4.2.jar`, CF 8483936, SHA-1 declarado `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; MC 1.21.1, NeoForge 21.1.250, Java 21. SHA-256 publisher `a03cabe9638a810f214865d1c4ab22651895fb14a2b408bf6f49008af8875930`, SHA-1 correspondente à modlist e 1107/1107 recursos data idênticos à revisão pinada (artefato 16452016617); execução local não observada. Born in Chaos 1.7.6, SHA-1 `73704f38ac368c03716f9cc8f537470d3b352fa2`, SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7`, [artefato 11190708455](https://github.com/Gustavaopere/Black-Arcana/actions/runs/36919074090/artifacts/11190708455). javap-registries.txt: BornInChaosV1ModEntities.<clinit> offset 393 ID `door_knight`, MobCategory.MONSTER; registerAttributes offset 181 chamada `DoorKnightEntity.createAttributes()Lnet/minecraft/world/entity/ai/attributes/AttributeSupplier$Builder;`, seguida de EntityAttributeCreationEvent.put. Builder comprovado abaixo.

## Perfis e parâmetros

### Regular

ID `apothic_compats:born_in_chaos_v1/door_knight`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/born_in_chaos_v1/door_knight.json) blob `69000c7429f2dee1caf9257639b7e1becc6b070f`; codec `apotheosis:invader`, alvo `born_in_chaos_v1:door_knight`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"born_in_chaos_v1"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"dimensions":["minecraft:overworld"]},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]},"weights":{"frontier":{"quality":0.1,"weight":100},"ascent":{"quality":0.1,"weight":100},"summit":{"quality":0.1,"weight":100},"pinnacle":{"quality":0.1,"weight":100}}}`.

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

ApothMobEvents.trySpawnInvader → InvaderRegistry/Constraints/TieredWeights → Invader.createBoss/initBoss → ChancedEffectInstance.create/RandomAttributeModifier.apply → BasicBossData.applyGearSet → LootController/NBT/bonus loot. NATURAL/CHUNK_GENERATION de Monster original, jogador, cooldown, chance/superfície por dimensão e checks spawn do host; seleção por ID, createBoss converte para Mob. Peso max(0,weight+Math.round(luck*quality)), tier omitido zero, raridade restrita às chaves stats. AABB declarada não é hitbox real. StepFunction default .01, modificador permanente apenas se atributo presente, chance de efeito default 1, amplifier zero-based, duração 6000 para Creeper e Integer.MAX_VALUE demais. Marcas apoth.boss/raridade, saúde max, gear/bonus loot host; sem mana/charges próprios. IA, owner, bases, estado persistente e dano/loot/spawn final não inferidos.

## Interoperabilidade e validação

[Evidência compartilhada](EVIDENCE-INVADERS-0.2.4.2.md) fixa host/Placebo e consumidores. Registry exato comprovado; bytecode do createAttributes e parte dos consumidores documentados abaixo; retenção residual explicitada. Ancient Reforging ausente. NO_MUTATION, fail-closed, sem hook ou QA físico.

## Evidência residual — bases do target e fronteiras de procedures (10/12/2026)

ZIP [16429980798](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48595759071/artifacts/16429980798), SHA-256 `028c395edb05d7747be3dc7e6598251ac20f8b44fc6d85490f12efb05788ea9a`; JAR CF 8268280 SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7` (hashes.txt). `javap -p -s -c -constants net.mcreator.borninchaosv.entity.DoorKnightEntity`: createAttributes inicia por Mob.createMobAttributes, depois adiciona bases explícitas (não valores efetivos):

- `MOVEMENT_SPEED` = .21
- `MAX_HEALTH` = 30
- `ARMOR` = 7
- `ATTACK_DAMAGE` = 6
- `FOLLOW_RANGE` = 27
- `STEP_HEIGHT` = .6
- `KNOCKBACK_RESISTANCE` = .3
- `ATTACK_KNOCKBACK` = .5

Callsites de `net.mcreator.borninchaosv.procedures.*Procedure.execute` observados no corpo da classe (offset por método):

- `hurt@21` → `ZombieswithDoorKoghdaSushchnostRanienaProcedure.execute`.
- `tickDeath@47` → `DoorKnightDeathTimeIsReachedProcedure.execute`.
- `lambda$init$1@28` → `ZombieswithDoorNaturalnoieUsloviiePoiavlieniiaSushchnostiProcedure.execute`.

Os nomes das procedures não provam seu comportamento. Não atribuir efeitos, dano, drops ou reset de modificadores a partir de seus nomes. Necessário fechar procedimentos e objetivos de IA efetivamente alcançados; o predicado de spawn natural não equivale ao caminho de criação do host. Sem promoção de certificado; NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Evidência complementar — defesa, scoreboard e fronteira residual

[ZIP 16451331458](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48635007187/artifacts/16451331458), SHA-256 `c3c6c35bb6f14dbc6f4f94d3011c68f782e3c2c6d26c856319b31eae0e6ea8ab`, conferido; JAR CF 8268280 acima. Disassembly `javap -p -s -c -constants`. Registry 393–432 MONSTER, .9 × 1.9, tracking 64/update 3; `$1.canPerformAttack(LivingEntity)Z` 0–41 isTimeToAttack, distância quadrática <2.56 e LoS; melee prioridade 1 speed 1.2, Player prioridade 2 mustSee=false/mustReach=false, HurtByTarget alertOthers prioridade 3, BreakDoorGoal prioridade 4 predicado Difficulty sempre true (não equivale a quebrar qualquer bloco); stroll .8. Sem override do ataque direto; atributos efetivos pelo Mob. `hurt` 0–47 chama procedure ANTES de rejeitar DROWN ou delegar Monster.hurt; atacante DamageSource.getEntity, não necessariamente projétil direto. `ZombieswithDoorKoghdaSushchnostRanienaProcedure.execute(LevelAccessor,DDD,Entity,Entity)V` 0–595: entidades não nulas, DoorKnight/variante not despawn, atacante Player/Mob/Monster, alvo sem fogo, HP >=5, não dentro de parede, bloco abaixo != MAGMA_BLOCK. Se sem BLOCK_BREAK e sem DAMAGE_RESISTANCE, tenta resistência amp 3 por 20 ticks e lentidão amp 2 por 10 ticks, ambient/visible false no lado não cliente (122–267). Se tem resistência e não BLOCK_BREAK, lado não cliente sorteia som doorblokc/doorblokc2 com Math.random()<.45; não confundir chance de som com chance de bloquear dano. 524–595 obtém/cria objective DUMMY `bloc`, seta score 1 para scoreboard name da entidade; sem side guard explícito nesse trecho. Consumidores de bloc e BLOCK_BREAK não estão comprovados pelo ZIP; não certificar efeito completo de defesa. NBT adicional Texture. `tickDeath` ==30 remove KILLED, dropExperience, procedure DoorKnightDeathTimeIsReached; já comprovada na ficha Fallen Chaos Knight (gamerule MAGGOTS_APPEARANCE e Math.random()<.2, duas tentativas MAGGOT MOB_SUMMONED). Predicado natural `ZombieswithDoorNaturalnoieUsloviiePoiavlieniiaSushchnostiProcedure` 0–323 exige DOORKNIGHTSPAWN, sky y+1 e brilho <=4 OU sem sky e brilho <=0, exclui deep_dark/mushroom_fields; (Overworld e tags minecraft:is_overworld/terralith:all_terralith_biomes/alexscaves:toxic_caves) OU biome plains. Separar do host. Próximo extrair leitores/escritores exatos de bloc/BLOCK_BREAK e gamerule se necessário. NO_MUTATION; sem certificado.


## Complemento — projéteis e efeitos residuais (11/12/2026 UTC)

[ZIP 16475626048](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48687505343/artifacts/16475626048), SHA-256 `a884105be776f8d76b6709347aa3662cc9f37c2f53e71f58a6e622383edbf5be`, target 1.7.6 SHA-256 conferido. `javap -p -s -c -constants`.

- BlockBreakMobEffect: categoria HARMFUL; onEffectStarted(LivingEntity,I)V chama BlockBreakKoghdaEffiektNachatprimienienProcedure.execute(Entity)V @1. O corpo de inicialização não foi obtido neste ZIP, portanto não confundir presença do efeito com consumidor completo. Extração acrescentada pelo callsite; busca de candidatos de campo BLOCK_BREAK e scoreboard a partir de constant pool, com limites, sem atribuir semântica só pelo nome. Mantém parcial, NO_MUTATION.


## Complemento causal — artefato exato (11/12/2026 UTC)

[ZIP 16480050762](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48695217226/artifacts/16480050762), SHA-256 `8f3e3dccb40dae6b5698ef90df9a1ea131a6a97025fff7d1cf8cbcdacc85538d`, conferido localmente; hashes.txt confirma JAR CF 8268280 SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7`. `javap -p -s -c -constants`.

- `BlockBreakKoghdaEffiektNachatprimienienProcedure.execute(Entity)V` @0–166: null retorna; testa item literal Items.SHIELD na mão secundária e, somente se não for shield, na principal; se a entidade é Player, ItemCooldowns.addCooldown(item,100). Não há alteração de bloco, dano ou destruição de escudo nesse corpo. Nenhum cooldown de item aplicado ao mob por esta procedure; BLOCK_BREAK na defesa/invocação do mob funciona também como gate de presença, não como custo de escudo. Sem side guard explícito no corpo.
- ZombieswithDoorPriObnovlieniiTaktaSushchnostiProcedure.onEntityAttacked(LivingIncomingDamageEvent)V encaminha evento.getEntity ao execute; o corpo testa classe regular ou variante NotDespawn, DAMAGE_RESISTANCE presente, BLOCK_BREAK ausente, !onFire e score "bloc"==1, então grava score0 e animação "block". Não há setAmount/cancel no corpo observado; não confundir animação com cancelamento de dano. Leitor helper interno e vínculo de anotação de subscriber ainda não extraídos; não promover antes de fechar essas duas fronteiras. NO_MUTATION.

## Fechamento do consumidor de scoreboard — 11/12/2026 UTC

[Run 48706933787, artifact 16484253532](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48706933787/artifacts/16484253532), ZIP SHA-256 `dc98a6ed31f5a9f40ae847996b1c22191ff741cef186b1cfd835d322d3fa4dba`; hashes.txt confirma target CF 8268280 SHA-1 `73704f38ac368c03716f9cc8f537470d3b352fa2`, SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7`.

- `ZombieswithDoorPriObnovlieniiTaktaSushchnostiProcedure.verbose.txt` comprova RuntimeVisibleAnnotations EventBusSubscriber na classe e SubscribeEvent em onEntityAttacked(LivingIncomingDamageEvent)V, sem prioridade customizada explícita. Entrada @12 encaminha evento e vítima ao execute(Event,Entity)V. Helpers $1/$2 `getScore(String,Entity)I` @0–40 consultam scoreboard da entidade, getObjective, retornam 0 se ausente, senão ScoreHolder.forNameOnly(entity.getScoreboardName), getOrCreatePlayerScore e ScoreAccess.get. Não é contador por atacante nem cooldown de item; pode materializar score no objective existente.
- Execute usa literal bloc @70/231, consumidores @73/234, score.set(0) @145/306, animação block @161/322 nas rotas regular/NotDespawn. Gates e produtor detalhados acima; nenhum setAmount/setCanceled. Estado é scoreboard nativo, não um novo campo do addon. O efeito BLOCK_BREAK permanece gate, com cooldown de shield apenas no Player conforme corpo comprovado anteriormente. Autoridade Born in Chaos/NeoForge; não interpretar o listener nativo como hook mutador homologado. N2 regular fechado, NO_MUTATION, sem QA físico.
