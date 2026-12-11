# Invader Alexsmobs Skreecher

**Estado:** ✅ contrato técnico estático N2 — perfil regular, seleção, clapping, Warden, config e persistência delimitados; Ancient condicionado. NO_MUTATION.

## Identidade e proveniência

Apothic Compats 0.2.4.2, `apothic_compats-0.2.4.2.jar`, CF 8483936, SHA-1 declarado `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; MC 1.21.1, NeoForge 21.1.250, Java 21. SHA-256 publisher `a03cabe9638a810f214865d1c4ab22651895fb14a2b408bf6f49008af8875930`; 1107 recursos data idênticos à fonte pinada; sem presumir paridade de código compilado. Target Alex's Mobs Continued 2.1.13, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. [Artefato](https://github.com/Gustavaopere/Black-Arcana/actions/runs/36949047824/artifacts/11202548934) jar-entries.txt: `com/github/alexthe666/alexsmobs/entity/EntitySkreecher.class`, loot `data/alexsmobs/loot_table/entities/skreecher.json`. Não prova registro ou atributos. Source de outra versão não promovida.

## Perfis e parâmetros

### Regular

ID `apothic_compats:alexsmobs/skreecher`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/alexsmobs/skreecher.json) blob `2bd651f1066136ace8e187675c2312750498ecc3`; codec `apotheosis:invader`, alvo `alexsmobs:skreecher`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"alexsmobs"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"dimensions":["minecraft:overworld"]},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]},"weights":{"summit":{"quality":0.1,"weight":100},"pinnacle":{"quality":0.1,"weight":100}}}`.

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

ZIP [16427748894](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48595759071/artifacts/16427748894), SHA-256 `e3762882006832149e7e0fbb89f472bcd7a56eeae8df6e3d069f3d87c82db4d6`; JAR CF 8856498 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8` (hashes.txt). `javap -p -s -c -constants com.github.alexthe666.alexsmobs.entity.EntitySkreecher`.

Bases explícitas do builder: MAX_HEALTH=2; ATTACK_DAMAGE=1; MOVEMENT_SPEED=0.20000000298023224; FOLLOW_RANGE=64. Valores efetivos dependem de operação, modificadores, clamps e caminho consumidor; não confundir base e resultado.

hurt@27 escreve clingCooldown e @33 encaminha ao Monster.hurt. Não há chamada ofensiva direta no corpo extraído; FollowTargetGoal e objetivos locais delimitados no complemento.

Contrato estático regular delimitado nos complementos. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Complemento — aquisição, grito e Warden

[ZIP 16450479676](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48635007187/artifacts/16450479676), SHA-256 `6c58082ffc0a0514ea95412b2b35e8952dadde78e75a6479cde1247d43b2e077`; hashes target 2.1.13 conferidos. EntitySkreecher e inner goals disponíveis no ZIP.
- Goals: float0, FollowTargetGoal2, AvoidEntityGoal<Warden>3 range6 speed1/1.2; HurtByTarget1, Player goal derivado de EntityAINearestTarget3D mustSee=true; getTargetSearchArea sobrescreve range solicitado: inflate16 X/Z, Y -64..320. FollowTargetGoal canUse target vivo e clingCooldown<=0; navega quando clinging para X/Z do alvo e Y de teto menos nextFloat*4, speed1.2000000477, senão speed1. Look360/180; distância horizontal<2.5 e cooldown0 inicia clapping. hurt limpa clinging/clapping, cooldown200+nextInt200 antes de super.hurt; decremento no tick.
- tick clapping/vivo/cooldown<=0: a cada8 som, AMPlatform.ENTITY_ACTION gameEvent e angerAllNearbyWardens; outro ramo a cada15 chama angerAllNearbyWardens. AABB Warden X/Z ±35, Y entre -64 e self.y+(clinging?5:25); Warden com LoS ao Skreecher recebe increaseAngerAt(self,100,false), não ao Player. Sem chamada direta de dano nesse corpo. Não presumir que ATTACK_DAMAGE controla grito.
- clapTick>=100, tentativa ainda não registrada, AMConfig.skreechersSummonWarden: flag marcada antes dos testes de spawn. Busca para baixo até Y>-64 e face UP sturdy; servidor, nenhum Warden próximo e biome tag SKREECHERS_CAN_SPAWN_WARDENS: cria Warden, posiciona X/Z próprios e Y do chão+1, finalizeSpawn TRIGGERED, setAttackTarget(self), increaseAngerAt(self,79,false), addFreshEntity com retorno descartado. Sem cópia explícita das marcas do invader. Não tratar flag como spawn aceito. Ao final servidor para clapping se target ausente/morto, LoS falha, alvo invisível ou self cego ou distância horizontal>20. NBT Clinging, CeilDist, SummonedWarden, ClingCooldown; clapTick transitório.
- Base, configuração e identidade da tag comprovadas abaixo; conteúdo carregado do datapack é variável externa, sem assumir valor efetivo. NO_MUTATION.

## Fechamento N2 — selectors e configuração

[ZIP 16457599953](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48646622395/artifacts/16457599953), SHA-256 `f743501a0f409e136f598bcaafe510c51400b157792ad13520781d4c4674e4db`, hashes.txt SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd` e SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8` conferidos. AMEntityRegistry clinit1800–1811 registra skreecher; lambda static105 0–39 categoria CREATURE, largura .99, altura .95, velocity updates true, intervalo1, tracking8. Binding bakeAttributes1578–1581. EntityAINearestTarget3D(Mob,Class,Z) delega ao NearestAttackableTargetGoal vanilla; sua busca base infla d nos três eixos, mas override EntitySkreecher$1 define AABB própria conforme complemento. AMConfig clinit1019–1020 inicializa skreechersSummonWarden=true; atualização3969–3984 lê BooleanValue de ConfigHolder.COMMON.skreechersSummonWarden. Não afirmar valor real após configuração nem default de arquivo CommonConfig. AMTagRegistry clinit1867–1873 e registerBiomeTag 0–12: biome tag `alexsmobs:skreechers_can_spawn_wardens`. Associação de biomas depende do datapack carregado, não presumida. AMPlatform clinit0–3 vincula exatamente GameEvent.ENTITY_ACTION vanilla. Sem outra escala de dano demonstrada para grito ou Warden; o invader não delega gear/marks ao Warden criado. Custo/tier/cooldown host, sem mana própria. Contrato regular estático; Ancient ausente, hook NOT_VERIFIED, QA NOT_TESTED, NO_MUTATION.
