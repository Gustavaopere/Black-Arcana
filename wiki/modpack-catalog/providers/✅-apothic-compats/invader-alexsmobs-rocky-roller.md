# Invader Alexsmobs Rocky Roller

**Estado:** ✅ contrato técnico estático certificado — perfil regular, ataque por rolamento, retaliação e terremoto delimitados; Ancient condicionado. NO_MUTATION; hook/QA não verificados.

## Identidade e proveniência

Apothic Compats 0.2.4.2, `apothic_compats-0.2.4.2.jar`, CF 8483936, SHA-1 declarado `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; MC 1.21.1, NeoForge 21.1.250, Java 21. SHA-256 publisher `a03cabe9638a810f214865d1c4ab22651895fb14a2b408bf6f49008af8875930`; 1107 recursos data iguais ao source pinado ([inventário](SOURCE-ROSTER-0.2.4.2.md)); paridade binária local não presumida. Target Alex's Mobs Continued 2.1.13, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. [Artefato](https://github.com/Gustavaopere/Black-Arcana/actions/runs/36949047824/artifacts/11202548934) jar-entries.txt: `com/github/alexthe666/alexsmobs/entity/EntityRockyRoller.class`, loot `data/alexsmobs/loot_table/entities/rocky_roller.json`. Não prova registro ou atributos. Source de outra versão não promovida.

## Perfis e parâmetros

### Regular

ID `apothic_compats:alexsmobs/rocky_roller`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/alexsmobs/rocky_roller.json) blob `b96b8cf0a9368b607efb98a14be1a0fb46040b95`; codec `apotheosis:invader`, alvo `alexsmobs:rocky_roller`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"alexsmobs"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"dimensions":["minecraft:overworld"]},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]},"weights":{"frontier":{"quality":0.1,"weight":100},"ascent":{"quality":0.1,"weight":100},"summit":{"quality":0.1,"weight":100},"pinnacle":{"quality":0.1,"weight":100}}}`.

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

[Evidência compartilhada](EVIDENCE-INVADERS-0.2.4.2.md) fixa host/Placebo e consumidores; artefato comprova existência de classes/loot, não registro e bases exatos. Ancient Reforging não localizado na modlist; nenhuma execução presumida. NO_MUTATION, fail-closed, sem hook ou QA físico.

## Evidência residual — bases e fronteiras dos consumidores (10/12/2026)

ZIP [16427748894](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48595759071/artifacts/16427748894), SHA-256 `e3762882006832149e7e0fbb89f472bcd7a56eeae8df6e3d069f3d87c82db4d6`; JAR CF 8856498 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8` (hashes.txt). `javap -p -s -c -constants com.github.alexthe666.alexsmobs.entity.EntityRockyRoller`.

Bases explícitas do builder: MAX_HEALTH=10; ARMOR=20; FOLLOW_RANGE=20; KNOCKBACK_RESISTANCE=0.699999988079071; ATTACK_DAMAGE=2; MOVEMENT_SPEED=.25. Valores efetivos dependem de operação, modificadores, clamps e caminho consumidor; não confundir base e resultado.

tick@239 solicita hurt com parcela random.nextFloat()*2 somada; earthquake@101 solicita efeito 20 ticks/amplifier0; hurt@71 solicita thorns(this) 2 ao LivingEntity. Não se presume dano final, consumo de ATTACK_DAMAGE ou sucesso. Falta AI melee/roll e efeito.

A lacuna do efeito Earthquake foi fechada abaixo para o contrato estático; mantida a trilha histórica. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Complemento — rolamento e consumidor pendente (10/12/2026)

ZIP [16464455523](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48653610143/artifacts/16464455523), SHA-256 `9f073d5192b54fa7d345ffe471aa3ac25a3109eb0bef608c9cb0bd34f2ab6bd9`; JAR target SHA-256 acima. AMEntityRegistry, EntityRockyRoller, $AIMelee, $AIRollIdle e AMEffectRegistry.

- Registry `lambda$static$81`: MONSTER 1.2×1.45 tracking8, literal `rocky_roller` @25. Alvos Villager1 e Player2, retaliação3; AIMelee1 e AIRollIdle2.
- `tick`: raiva no servidor com alvo vivo e distância²<400; se rolling e cooldown<=0, `handleRoll`; contato usa AABB inflada .30000001192092896, exclui próprio/alinhado; pede `mobAttack(this)` com dano (5 se alvo atual, 2 nos demais)+2*nextFloat. Não lê ATTACK_DAMAGE nessa colisão. Lançamento em solo independe de retorno do hurt; contato com alvo estende maxRollTime=rollCounter+10. `handleRoll`: incrementa contador; colisão horizontal no servidor com earthquakeCooldown==0 e angry chama earthquake, atribui cooldown=maxRollTime; quando contador>maxRollTime encerra, cooldown 10+nextInt(10), contador0 e velocidade ZERO. `rollFor` exige cooldown0, define maxRollTime e zera earthquakeCooldown. `hurt` em condição estacionária, excluindo MAGIC, EXPLOSION, outro RockyRoller e hurtMarked, solicita thorns(this) 2 ao LivingEntity direto antes da delegação ao pai.
- `earthquake` busca LivingEntity em AABB.inflate(6,8,6), vivos e não RockyRoller, solicita EARTHQUAKE 20 ticks, amplifier0; ramo de blocos condicionado por céu e MOB_GRIEFING, não se confunde com aplicação do efeito. AMEffectRegistry @276–290 e factory `lambda$static$15` vincula `EffectEarthquake`; corpo desse efeito ausente no ZIP. Extração complementar limitada a essa classe, sem certificar antes de inspecionar o consumidor. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Fechamento N2 — Earthquake, movimento e persistência (10/12/2026)

ZIP [16467459860](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48675051107/artifacts/16467459860), SHA-256 `ca5c06b7735a011d7f103beb1099722d2f8f78b391d8ff7e46e2f157215f9a63`; hashes.txt confirma SHA-1 e SHA-256 do target acima. Reproduzir com `javap -p -s -c -constants` de EntityRockyRoller, $AIMelee, $AIRollIdle, AMEffectRegistry e EffectEarthquake do mesmo JAR.

- AIMelee.canUse @0–38 exige alvo vivo e não rolling. tick: posição de recuo reavaliada se distância² ao alvo>60 ou sem visibilidade da posição; validRollDistance=3+largura do alvo. Até rollTimeout<40, se distância ao alvo <= limiar e posição de recuo distante²>2.25, pede navegação a 1.6; senão orienta yaw ao alvo e pede rollFor(30+nextInt(40)), 30–69. stop zera timeout. AIRollIdle exige chão, ausência de rolling/cooldown/alvo vivo e bloco frontal inferior vazio; start pede rollFor(30+nextInt(30)), 30–59. Não garantir duração efetiva.
- handleRoll @108–257: primeiro contador soma à velocidade XZ anterior vetor (-sin(yaw),cos(yaw)) × .35 adulto ou .2 baby, fixa rollDelta e rollYRot, pede Y=.27; depois conserva XZ armazenados e Y corrente. Não lê MOVEMENT_SPEED diretamente nesse caminho. ANGRY e ROLLING sincronizados, inicializados false; sem override de read/addAdditionalSaveData na classe examinada. Contadores e rollDelta em memória, sem persistência própria demonstrada.
- earthquake @0–110: AABB (6,8,6), LivingEntity vivos exceto Rocky Roller; solicita 20 ticks, amplifier0, ambient=false, particles=false, icon=true; ignora retorno de addEffect. Registry liga alexsmobs:earthquake a EffectEarthquake. Construtor HARMFUL (cor 15788513), sem modifier; shouldApplyEffectTickThisTick(II)Z exige duração>0 e applyEffectTick(LivingEntity,I)Z retorna true sem mutar alvo, sem dano/knockback ou atributo nesse corpo. Fonte histórica [ClientEvents](https://github.com/AlexModGuy/AlexsMobs/blob/09755dade2cfbdf14839e026d3af446f9d3ff843/src/main/java/com/github/alexthe666/alexsmobs/client/event/ClientEvents.java) aponta câmera; fórmula visual do port não demonstrada e não é parâmetro do gameplay do perfil.
- earthquake @110–511: somente sem céu e MOB_GRIEFING=true; procura acima de pos+(0,2,0) até bloco sólido não dripstone ou limite vertical. Três semieixos independentes 2+nextInt(2); filtra caixa fechada por distância² <= ((a+b+c)*.333f+.5f)^2 e Fallable. Dripstone pendente: procura topo, chama FallingBlockEntity.fall, destroyBlock(pos,false) e addFreshEntity, sem checar retorno; outros Fallable recebem scheduleTick(...,2). Não garantir queda, dano final ou duplicação. Game event/som se alvo elegível ou ramo de bloco marcou flag, não prova aplicação aceita.
- Modificadores e gear atuam no próprio mob sob authority Apotheosis; contato e espinhos não leem ATTACK_DAMAGE. Alterar alcance/efeitos/blocos exigiria boundary não homologado; risco de world safety no ramo de blocos. NO_MUTATION / fail-closed, QA não testada.
