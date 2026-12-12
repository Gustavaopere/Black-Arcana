# Invader Born In Chaos V1 Mother Spider

**Estado:** ✅ contrato técnico estático N2 certificado — perfil regular; NO_MUTATION; hook/QA não verificados.

## Identidade e proveniência

Apothic Compats 0.2.4.2, `apothic_compats-0.2.4.2.jar`, CF 8483936, SHA-1 declarado `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; MC 1.21.1, NeoForge 21.1.250, Java 21. SHA-256 publisher `a03cabe9638a810f214865d1c4ab22651895fb14a2b408bf6f49008af8875930`; 1107 recursos data iguais byte a byte à fonte pinada; não equivale a identidade de todo código compilado. Born in Chaos 1.7.6, SHA-1 `73704f38ac368c03716f9cc8f537470d3b352fa2`, SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7`, [artefato 11190708455](https://github.com/Gustavaopere/Black-Arcana/actions/runs/36919074090/artifacts/11190708455). javap-registries.txt: BornInChaosV1ModEntities.<clinit> offset 3698 ID `mother_spider`, MobCategory.MONSTER; registerAttributes offset 1435 chamada `MotherSpiderEntity.createAttributes()Lnet/minecraft/world/entity/ai/attributes/AttributeSupplier$Builder;`, seguida de EntityAttributeCreationEvent.put. Não comprova conteúdo do builder.

## Perfis e parâmetros

### Regular

ID `apothic_compats:born_in_chaos_v1/mother_spider`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/born_in_chaos_v1/mother_spider.json) blob `f1319bcf1d6aa10afc6eb2cc6fb14a375f11fbb3`; codec `apotheosis:invader`, alvo `born_in_chaos_v1:mother_spider`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"born_in_chaos_v1"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"dimensions":["minecraft:overworld"]},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]},"weights":{"ascent":{"quality":0.1,"weight":100},"summit":{"quality":0.1,"weight":100},"pinnacle":{"quality":0.1,"weight":100}}}`.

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

[Evidência compartilhada](EVIDENCE-INVADERS-0.2.4.2.md) fixa host/Placebo e consumidores. Registry e bases do createAttributes comprovados; fronteiras causais internas parcialmente delimitadas abaixo. Ancient Reforging ausente. NO_MUTATION, fail-closed, sem hook ou QA físico.

## Evidência residual — bases do target e fronteiras de procedures (10/12/2026)

ZIP [16429980798](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48595759071/artifacts/16429980798), SHA-256 `028c395edb05d7747be3dc7e6598251ac20f8b44fc6d85490f12efb05788ea9a`; JAR CF 8268280 SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7` (hashes.txt). `javap -p -s -c -constants net.mcreator.borninchaosv.entity.MotherSpiderEntity`: createAttributes inicia por Mob.createMobAttributes, depois adiciona bases explícitas (não valores efetivos):

- `MOVEMENT_SPEED` = .3
- `MAX_HEALTH` = 90
- `ARMOR` = 0
- `ATTACK_DAMAGE` = 6
- `FOLLOW_RANGE` = 32
- `STEP_HEIGHT` = 2
- `KNOCKBACK_RESISTANCE` = 1
- `ATTACK_KNOCKBACK` = 1.3

Callsites de `net.mcreator.borninchaosv.procedures.*Procedure.execute` observados no corpo da classe (offset por método):

- `hurt@9` → `MotherSpiderSummonProcedure.execute`.
- `die@9` → `MotherSpiderPriGibieliSushchnostiProcedure.execute`.
- `tickDeath@48` → `MotherSpiderDeathTimeIsReachedProcedure.execute`.
- `lambda$init$0@28` → `MotherSpiderSpawnProProcedure.execute`.

Os nomes das procedures não provam seu comportamento. Não atribuir efeitos, dano, drops ou reset de modificadores a partir de seus nomes. Necessário fechar procedimentos e objetivos de IA efetivamente alcançados; o predicado de spawn natural não equivale ao caminho de criação do host. Sem promoção de certificado; NO_MUTATION / NOT_VERIFIED / NOT_TESTED.


## Complemento residual — 10/12/2026 (UTC 11/12)

ZIP [16472466648](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48681276491/artifacts/16472466648), SHA-256 `05f554864037490ee9ab2a1a54efab7278ba2fc5db9f323b5906cd60cb4643ea`; JAR alvo SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7`. `javap -p -s -c -constants`.

- `MotherSpiderEntity$1.canPerformAttack(LivingEntity)Z`: isTimeToAttack, distanceToSqr estritamente menor que 3.61, hasLineOfSight. O alcance fixo desse goal não é multiplicado por generic.scale. Ataque delegado ao MeleeAttackGoal/host; não presumir valor final do dano.
- `MotherSpiderEntity$2.canUse()Z` @41–56: NearestAttackableTargetGoal.canUse e SpidersMotherAtackCodisionProcedure.execute(LevelAccessor,DDD)Z; esta última retorna brilho bruto local <=9 no BlockPos da aranha. O filtro é do goal de Player (prioridade 6), não universal aos outros goals nem predicado de spawn.
- `hurt(DamageSource,F)Z` @9 invoca MotherSpiderSummonProcedure antes de rejeitar FALL @18–28 ou delegar Spider.hurt @32. Não depende de aceitação posterior do dano. Procedure `execute(LevelAccessor,D,Entity)V` @20–83: sem BLOCK_BREAK, fora de lava e health < maxHealth; usa os valores efetivos de saúde do host.
- @116–175 solicita DAMAGE_RESISTANCE 80 ticks amp0 e BLOCK_BREAK 100 ticks amp0, ambos ambient/visible false, guardas LivingEntity e !isClientSide; retorno addEffect ignorado. @176–738 tenta até dois BABY_SPIDER em BlockPos.containing(x±2,y+1,z+0.5), bloco sem oclusão ou SNOW, ServerLevel, MobSpawnType.MOB_SUMMONED; @296 e segundo ramo após @541 chamadas spawn, orientação copiada quando entidade retornada; sem cópia explícita de owner, gear, raridade ou marcas de invader. Partículas POOF/WEB_SPLASH no ramo. Nenhuma garantia de aceitação ou número efetivo.
- Pendente: consumidor de BLOCK_BREAK, demais objetivos, procedures de morte e spawn. Mantém parcial; NO_MUTATION / NOT_VERIFIED / NOT_TESTED.


## Complemento — projéteis e efeitos residuais (11/12/2026 UTC)

[ZIP 16475626048](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48687505343/artifacts/16475626048), SHA-256 `a884105be776f8d76b6709347aa3662cc9f37c2f53e71f58a6e622383edbf5be`, target 1.7.6 SHA-256 conferido. `javap -p -s -c -constants`.

- BlockBreakMobEffect: categoria HARMFUL; onEffectStarted(LivingEntity,I)V chama BlockBreakKoghdaEffiektNachatprimienienProcedure.execute(Entity)V @1. O corpo de inicialização não foi obtido neste ZIP, portanto não confundir presença do efeito com consumidor completo. Extração acrescentada pelo callsite; busca de candidatos de campo BLOCK_BREAK e scoreboard a partir de constant pool, com limites, sem atribuir semântica só pelo nome. Mantém parcial, NO_MUTATION.


## Complemento causal — artefato exato (11/12/2026 UTC)

[ZIP 16480050762](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48695217226/artifacts/16480050762), SHA-256 `8f3e3dccb40dae6b5698ef90df9a1ea131a6a97025fff7d1cf8cbcdacc85538d`, conferido; hashes.txt confirma JAR CF 8268280 SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7`. `javap -p -s -c -constants`.

- BLOCK_BREAK onEffectStarted -> BlockBreakKoghdaEffiektNachatprimienienProcedure.execute(Entity)V: ItemCooldowns.addCooldown(Items.SHIELD,100) somente Player com shield literal em offhand ou (senão) main hand; sem efeito de item no próprio mob. Presença usada no gate de summon já delimitado. Não implica quebrar bloco ou escudo.
- registerGoals chama Spider.registerGoals; melee próprio prioridade1 speed1.2, d²<3.61 e LoS conforme seção anterior; retaliação2 alertOthers, stroll3 speed1, look4, float5, target Player6 condicionado a brilho<=9, IronGolem7, CorpseFly8, BloodyGadfly9, Maggot10, false/false nos NearestAttackableTargetGoal. Não universalizar filtro de luz. Spawn natural exige MOTHER_SPIDER_SPAWN, !canSeeSkyFromBelowWater(y+1) e brilho<=0, exclui deep_dark/mushroom_fields, Overworld e tags minecraft:is_overworld/terralith:all_terralith_biomes.
- hurt chama summon antes de recusar FALL; die chama super e MotherSpiderPriGibieliSushchnostiProcedure com source.getEntity: ServerPlayer advancement born_in_chaos_v1:arachnophobes_nightmare, concede critérios restantes. NBT extra Texture; baseTick refreshDimensions. tickDeath30 remove KILLED, dropExperience e chama MotherSpiderDeathTimeIsReachedProcedure @48.
- MotherSpiderDeathTimeIsReachedProcedure.execute(LevelAccessor,DDD,Entity)V @191–300: loop inicia i=0, a cada teste i< Mth.nextInt(RandomSource.create(),3,6), novo sorteio em cada iteração; não distribuição uniforme única de 3–6. Tenta BABY_SPIDER MOB_SUMMONED em x,y+1,z no ServerLevel; retorna null pode ocorrer, copia orientação se não nulo. @300–1045 tenta setBlock(COBWEB_COVER defaultBlockState,3) em centro e cardinais quando AIR/CAVE_AIR, diagonais condicionadas a Math.random()<.4 além da condição de bloco. Retornos descartados; não inferir permissão de claim, resultado físico ou redução de movimento do bloco por seu nome. Retida fronteira de comportamento do bloco; demais producers/targeting/death fechados. NO_MUTATION.

## Consumidor residual — 11/12/2026 UTC

[Run 48706933787, artifact 16484253532](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48706933787/artifacts/16484253532), ZIP SHA-256 `dc98a6ed31f5a9f40ae847996b1c22191ff741cef186b1cfd835d322d3fa4dba`; hashes.txt confirma target CF8268280 SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7`.

- CobwebCoverBlock construtor @0–46: ignitedByLava, som COBWEB, strength(.2,0), noCollission, friction .4, speedFactor .7, noOcclusion; shape 16×1×16 unidades voxel, flammability5/spread1. onPlace agenda tick2; tick @25 chama CobwebCoverPriObnovlieniiTikaProcedure.execute(LevelAccessor,DDD)V e reagenda 2 ticks; entityInside @11 chama CobwebCoverPriStolknovieniiSushchnostiSBlokomProcedure.execute(Entity)V. Corpos ausentes no ZIP; selecionados por nome exato. Não assumir efeito adicional, duração ou destruição; sem promoção. NO_MUTATION.

## Evidência de fechamento dos consumidores — 11/12/2026 UTC

[Run 48708061079, ZIP 16484463465](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48708061079/artifacts/16484463465), SHA-256 recalculado `34be749a9782668eb8ff8a3327eeacaa141f003e5825639eb14dfca08cc2f4a4`; hashes.txt confirma JAR CF 8268280 SHA-1 `73704f38ac368c03716f9cc8f537470d3b352fa2`, SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7`. Reprodução: `javap -p -s -c -constants` das classes nomeadas abaixo, namespace net.mcreator.borninchaosv. Sem execução do JAR.

- `CobwebCoverPriObnovlieniiTikaProcedure.execute(LevelAccessor,DDD)V` @0–58: se estado no próprio BlockPos é exatamente Blocks.WATER.defaultBlockState por identidade OU bloco abaixo !canOcclude, solicita destroyBlock(pos,false), ignora retorno. Não detecta todo fluido por tag, nem temporizador fixo de expiração. Nenhum side guard no corpo; scheduler do bloco observado anteriormente. `CobwebCoverPriStolknovieniiSushchnostiSBlokomProcedure.execute(Entity)V` @0–66: null retorna, isInstance Spider, CaveSpider, BabySpiderEntity, MotherSpiderEntity ou BabySpiderControlledEntity exclui; demais chama Entity.makeStuckInBlock(Blocks.AIR.defaultBlockState, Vec3(.25,.05,.25)). Vetor de controle de movimento, não dano e não afirma redução final linear de velocidade; física vanilla recebe o vetor. Sem owner, dano ou efeito de status novo no bloco. No perfil invader, autoria do summon e criação de cobertura continua do target, não do host/Black Arcana. Cadeia relevante de morte/controle de área, atributos, custos, filtros, identidade e evidências agora delimitada. N2 perfil regular; NO_MUTATION, NOT_VERIFIED/NOT_TESTED.
