# Invader Born In Chaos V1 Sir Pumpkinhead

**Estado:** ✅ contrato técnico estático N2 certificado — perfil regular; NO_MUTATION; hook/QA não verificados.

## Identidade e proveniência

Apothic Compats 0.2.4.2, `apothic_compats-0.2.4.2.jar`, CF 8483936, SHA-1 declarado `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; MC 1.21.1, NeoForge 21.1.250, Java 21. SHA-256 publisher `a03cabe9638a810f214865d1c4ab22651895fb14a2b408bf6f49008af8875930`; 1107 recursos data iguais byte a byte à fonte pinada; não equivale a identidade de todo código compilado. Born in Chaos 1.7.6, SHA-1 `73704f38ac368c03716f9cc8f537470d3b352fa2`, SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7`, [artefato 11190708455](https://github.com/Gustavaopere/Black-Arcana/actions/runs/36919074090/artifacts/11190708455). javap-registries.txt: BornInChaosV1ModEntities.<clinit> offset 1289 ID `sir_pumpkinhead`, MobCategory.MONSTER; registerAttributes offset 580 chamada `SirPumpkinheadEntity.createAttributes()Lnet/minecraft/world/entity/ai/attributes/AttributeSupplier$Builder;`, seguida de EntityAttributeCreationEvent.put. Não comprova conteúdo do builder.

## Perfis e parâmetros

### Regular

ID `apothic_compats:born_in_chaos_v1/sir_pumpkinhead`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/born_in_chaos_v1/sir_pumpkinhead.json) blob `fd59af1f97035d4ee3c375521ca59049f253b537`; codec `apotheosis:invader`, alvo `born_in_chaos_v1:sir_pumpkinhead`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"born_in_chaos_v1"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"dimensions":["minecraft:overworld"]},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]},"weights":{"summit":{"quality":0.1,"weight":100},"pinnacle":{"quality":0.1,"weight":100}}}`.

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

[Evidência compartilhada](EVIDENCE-INVADERS-0.2.4.2.md) fixa host/Placebo e consumidores. Registry exato comprovado; falta bytecode do createAttributes e fronteiras causais internas da entidade. Ancient Reforging ausente. NO_MUTATION, fail-closed, sem hook ou QA físico.

## Evidência residual — bases do target e fronteiras de procedures (10/12/2026)

ZIP [16429980798](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48595759071/artifacts/16429980798), SHA-256 `028c395edb05d7747be3dc7e6598251ac20f8b44fc6d85490f12efb05788ea9a`; JAR CF 8268280 SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7` (hashes.txt). `javap -p -s -c -constants net.mcreator.borninchaosv.entity.SirPumpkinheadEntity`: createAttributes inicia por Mob.createMobAttributes, depois adiciona bases explícitas (não valores efetivos):

- `MOVEMENT_SPEED` = .36
- `MAX_HEALTH` = 160
- `ARMOR` = 9
- `ATTACK_DAMAGE` = 6
- `FOLLOW_RANGE` = 20
- `STEP_HEIGHT` = 1.6
- `KNOCKBACK_RESISTANCE` = .9
- `ATTACK_KNOCKBACK` = 1.2

Callsites de `net.mcreator.borninchaosv.procedures.*Procedure.execute` observados no corpo da classe (offset por método):

- `hurt@17` → `SerPumpkinheadPiProcedure.execute`.
- `baseTick@21` → `SerPumpkinheadGProcedure.execute`.
- `lambda$init$0@28` → `SerPumpkinheadSpavnProcedure.execute`.

Os nomes das procedures não provam seu comportamento. Não atribuir efeitos, dano, drops ou reset de modificadores a partir de seus nomes. Necessário fechar procedimentos e objetivos de IA efetivamente alcançados; o predicado de spawn natural não equivale ao caminho de criação do host. Sem promoção de certificado; NO_MUTATION / NOT_VERIFIED / NOT_TESTED.


## Complemento causal — artefato exato (11/12/2026 UTC)

[ZIP 16480050762](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48695217226/artifacts/16480050762), SHA-256 `8f3e3dccb40dae6b5698ef90df9a1ea131a6a97025fff7d1cf8cbcdacc85538d`; JAR CF8268280 SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7`; `javap -p -s -c -constants`.

- SerPumpkinheadPiProcedure.execute(LevelAccessor,DDD,Entity)V @6–136: !isOnFire e sem MAGIC_DEPLETION, sem teste de HP neste gate; solicita DAMAGE_RESISTANCE 150 ticks amp1 e MAGIC_DEPLETION 200 amp0 (LivingEntity lado não cliente, ambient/visible false), retorno ignorado. @136–834 tenta MR_PUMPKIN MOB_SUMMONED duas vezes em x±2,y,z+.5 com bloco não oclusivo ou SNOW, ServerLevel, copia orientação quando retorno não nulo, sem cópia de marcas/owner/gear. @834+ ramo teleporte e manipulação de posição ainda a delimitar. MagicDepletionMobEffect HARMFUL, fillEffectCures só adiciona PROTECTED_BY_TOTEM, sem tick de mana; gate de presença e tempo do próprio mob.
- SerPumpkinheadGProcedure: baseTick avalia HP<30 (absoluto, não proporção de maxHealth); @97 descarta original no ramo servidor, @339–448 tenta FELSTEED e SIR_PUMPKINHEAD_WITHOUT_HORSE MOB_SUMMONED (este y+1.3), copia orientação se não nulo; não copiar automaticamente atributos de invader, não equiparar discard a morte/drop. @891–905 escreve FEL_SOIL_DESTRUCTIBLE defaultBlockState flag3 na posição abaixo em branch de condição de bloco (inclui KELP_PLANT/SEAGRASS/TALL_SEAGRASS); retorno descartado. Não inferir efeito do bloco pelo nome. Retida para fechar gates de teleporte/transição/solo e consumidor do bloco. NO_MUTATION.

## Consumidor residual — 11/12/2026 UTC

[Run 48706933787, artifact 16484253532](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48706933787/artifacts/16484253532), ZIP SHA-256 `dc98a6ed31f5a9f40ae847996b1c22191ff741cef186b1cfd835d322d3fa4dba`; hashes.txt confirma target CF8268280 SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7`.

- FelSoilDestructibleBlock speedFactor .9, emissão de luz3, getLightBlock15, requiresCorrectToolForDrops. onPlace agenda tick1 e chama FelSoilDestructiblePriDobavlieniiBlokaProcedure.execute(LevelAccessor,DDD)V @34; tick @25 chama FelSoilDestructibleObnovlieniieTikaProcedure.execute(LevelAccessor,DDD)V e reagenda 1; stepOn @12 chama FelSoilKoghdaSushchnostKhoditPoBlokuProcedure.execute(LevelAccessor,Entity)V. newBlockEntity instancia FelSoilDestructibleBlockEntity. Corpos das três procedures ausentes; seleção exata adicionada. Sem promoção, NO_MUTATION.

### Parâmetros restantes de reação e tick — bytecode do mesmo ZIP 16484253532

- SerPumpkinheadPiProcedure @834–1214: tenta teleporte próprio em (x+8,y+1,z+.5), depois (x−8,y+1,z+.5), depois (x+.5,y+1,z+8); testa !canOcclude do bloco de destino. Último fallback (x+.5,y+1,z−8) sem teste equivalente. Não garante destino desobstruído para a hitbox inteira. @1346–1645 se passageiro, stopRiding; consulta entidades em AABB cúbica inflate1.5 centrada nas coordenadas originais, ordena por distância, descarta Boat/ChestBoat no servidor; não confundir discard com dano/drop ou somente veículo anteriormente montado.
- SerPumpkinheadGProcedure @55–99: limiar estritamente HP<30 (fcmpg/ifge), corrigindo descrição anterior de <=30; ao atingir o ramo descarta original no servidor. @590–761, se isInWall ou isInLava, sorteia Math.random()<.5 para (x+3,y+3,z); se falhar, novo sorteio <.5 para (x,y+3,z+3), portanto probabilidades nominais .5/.25/.25 por avaliação. Não há teste de segurança de destino nesses dois ramos. @761–910 verifica o bloco abaixo nas coordenadas originais: WATER, LAVA, KELP_PLANT, SEAGRASS ou TALL_SEAGRASS; solicita substituição por FEL_SOIL_DESTRUCTIBLE defaultBlockState flags3, ignora retorno. Retida apenas a prova causal do consumidor do bloco e eventuais lacunas materiais restantes. NO_MUTATION.

## Evidência de fechamento dos consumidores — 11/12/2026 UTC

[Run 48708061079, ZIP 16484463465](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48708061079/artifacts/16484463465), SHA-256 recalculado `34be749a9782668eb8ff8a3327eeacaa141f003e5825639eb14dfca08cc2f4a4`; hashes.txt confirma JAR CF 8268280 SHA-1 `73704f38ac368c03716f9cc8f537470d3b352fa2`, SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7`. Reprodução: `javap -p -s -c -constants` das classes nomeadas abaixo, namespace net.mcreator.borninchaosv. Sem execução do JAR.

- `FelSoilDestructiblePriDobavlieniiBlokaProcedure.execute(LevelAccessor,DDD)V` @0–81: !isClientSide, se BlockEntity existe grava persistentData double destructible=200; se Level, sendBlockUpdated(pos,state,state,3). `FelSoilDestructibleObnovlieniieTikaProcedure.execute` @0–100 no servidor: lê por helper $1.getValue(LevelAccessor,BlockPos,String)D, subtrai1, grava destructible, envia atualização flag3; @100–140 helper $2.getValue compara exatamente zero e solicita destroyBlock(pos,false), ignora retorno (sem side guard explícito neste trecho). Periodicidade de um tick agendado, não duração real garantida; faltam corpos dos dois helpers para comprovar chave ausente e valor de fallback. `FelSoilDestructibleBlockEntity` encontrado: container tamanho inicial0, save/load delegam super e ContainerHelper, update packet/tag vanilla; não tem contador independente declarado. `FelSoilKoghdaSushchnostKhoditPoBlokuProcedure.execute(LevelAccessor,Entity)V` @0–62: null retorna; Mob ou Monster ou Player, não agachado e !fireImmune, solicita hurt(HOT_FLOOR,1) sem atacante explícito, sem guarda lateral no corpo e sem testar aceitação; dano efetivo depende do host. Não vincular esse dano ao atributo melee do invader. Resta extrair exatamente $1 e $2 do timer, sem ampliar outras cadeias.
- `SirPumpkinheadEntity.registerGoals`: melee1 speed1, $1.canPerformAttack requer isTimeToAttack, d²<1.96 e LoS; retaliação2, target Player3 false/false, stroll4 speed1. `hurt` chama reação antes de rejeitar IN_FIRE/FALL/DROWN/LIGHTNING_BOLT/EXPLOSION/PLAYER_EXPLOSION e delegar ao Monster.hurt. NBT Texture, tickDeath20 remove KILLED/dropExperience. `SerPumpkinheadSpavnProcedure` exige SERPUMPKINHEADSPAWN e SEASONAL_EVENTS, e calendário Java 25–31 outubro ou 1–7 novembro ou HALLOWEEN_EVENT, mais céu/luz (<=4 com céu y+1, <=0 sem céu), exclui deep_dark/mushroom_fields, tags minecraft:is_overworld ou terralith:all_terralith_biomes e Overworld. Não equiparar ao caminho host. `SerPumpkinheadGProcedure` @498–547 na transição HP<30 tenta LightningBolt no servidor, sem setVisualOnly neste produtor, no centro inferior da posição original, sem owner explícito. @547–587 se não chove OU não troveja, setRaining(true), não setThundering. Dano/efeito da entidade vanilla não é valor fixo do ataque melee. NO_MUTATION; mantido parcial exclusivamente pelo timer.

## Fechamento do temporizador Fel Soil — 11/12/2026 UTC

[Run 48710706834, ZIP 16486221686](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48710706834/artifacts/16486221686), SHA-256 recalculado `81b30d4afd2bb853701f542a54183e25627aaa5d5a4f46a30819efff5d9dcdd5`; hashes.txt confirma JAR Born in Chaos 1.7.6 CF 8268280 SHA-1 `73704f38ac368c03716f9cc8f537470d3b352fa2` e SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7`. Reproduzir `javap -p -s -c -constants` nas classes `net.mcreator.borninchaosv.procedures.FelSoilDestructibleObnovlieniieTikaProcedure`, `$1` e `$2` (nomes binários completos, sufixos literais).

- Ambos os helpers `getValue(LevelAccessor,BlockPos,String)D` @0–27 consultam `getBlockEntity(pos)`, se presente retornam `getPersistentData().getDouble(key)` @14–23, senão retornam −1 @24–27. Nenhum filtro de classe ou clamp; fallback de chave ausente em CompoundTag presente pertence ao contrato vanilla (getDouble retorna 0 para chave ausente/não numérica). Em execute @0–100 o decremento só ocorre no servidor com BlockEntity presente; `destructible` recebe valor lido menos 1 @67–72; Level recebe sendBlockUpdated flag3 @97. @100–140, fora da guarda lateral explícita, o segundo helper lê o valor corrente @117; compara exatamente 0 (dcmpl/ifne) e solicita destroyBlock(pos,false) @134, retorno ignorado. Com estado inicial 200 e um decremento por tick agendado, a solicitação ocorre no 200º decremento (nominal 200 ticks/10 s a 20 TPS, sem garantia de tempo real, carregamento ou sucesso). Sem BlockEntity retorna −1 e não destrói; chave ausente no servidor passa 0→−1, não ativa a igualdade. Valores negativos/fracionários não são corrigidos automaticamente; não é um teste <=0. Não há owner/caster registrado nem dano no timer.
- A cadeia relevante está fechada: perfil Invader → atributos/gear/loot/seleção do host → reações, targeting, fase, teleporte e alteração de solo do target → Fel Soil (estado persistente, dano HOT_FLOOR e expiração). Pontos observáveis para futuras perks: parâmetros do JSON, builder, chamada hurt e SerPumpkinheadGProcedure, criação do bloco, stepOn e tick; não são APIs mutadoras aprovadas. Alterar dano de melee não altera automaticamente HOT_FLOOR1; alterar maxHealth não escala o limiar fixo 30. Modificar o mundo exige política de segurança própria, fora desta catalogação. Não presumir posse dos summons, efeito de datapacks/config real ou aceitação de dano/destruição. Certificação N2 somente estática; NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
