# Invader Alexscaves Vallumraptor

**Estado:** ✅ contrato técnico estático N2 certificado — perfil regular; Ancient condicionado à dependência opcional ausente da modlist. NO_MUTATION; hook/QA não verificados.

## Identidade e proveniência

Apothic Compats 0.2.4.2, `apothic_compats-0.2.4.2.jar`, CF 8483936, SHA-1 declarado `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; MC 1.21.1, NeoForge 21.1.250, Java 21. SHA-256 publisher a03cabe9638a810f214865d1c4ab22651895fb14a2b408bf6f49008af8875930; 1107 recursos data idênticos ao source pinado; sem paridade de código compilado presumida. Target Alex's Caves Continued 1.0.10, SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`, SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`. [Artefato](https://github.com/Gustavaopere/Black-Arcana/actions/runs/36947136917/artifacts/11202366754) jar-entries.txt: classe `VallumraptorEntity.class`, loot `data/alexscaves/loot_table/entities/vallumraptor.json`. Não prova registro ou atributos. Source de outra versão não promovida.

## Perfis e parâmetros

### Regular

ID `apothic_compats:alexscaves/vallumraptor`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/alexscaves/vallumraptor.json) blob `75c0047eca2b5ce79a9605f2b81c0497c6a5f437`; codec `apotheosis:invader`, alvo `alexscaves:vallumraptor`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"alexscaves"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"biomes":"#apothic_compats:is_primordial_caves"},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]},"weights":{"ascent":{"quality":0.1,"weight":100},"summit":{"quality":0.1,"weight":100},"pinnacle":{"quality":0.1,"weight":100}}}`.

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

ID `apothic_compats:alexscaves/ancient/vallumraptor`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/alexscaves/ancient/vallumraptor.json) blob `0845b57b65ce6bae35a93e26a58110b298481a4e`; codec `apotheosis:invader`, alvo `alexscaves:vallumraptor`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"alexscaves"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"biomes":"#apothic_compats:is_primordial_caves"},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]},"weights":{"pinnacle":{"quality":0.1,"weight":10}}}`.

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

ZIP [16427849799](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48595759071/artifacts/16427849799), SHA-256 `087e957993d19e541aaef7d5decaf5177cff37da4d1755dfd57fa2f92d3121bd`, conferido localmente; `hashes.txt` confirma JAR CF 8856293 SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`. Disassembly `javap -p -s -c -constants` de ACEntityRegistry e `com.github.alexmodguy.alexscaves.server.entity.living.VallumraptorEntity`; literal em static initializer e binding de EntityAttributeCreationEvent.put pelos offsets abaixo. A dimensão é a largura × altura registrada; não é AABB declarada no perfil nem dimensão após escala. As bases explícitas de createAttributes() não são valores efetivos. Os modificadores permanentes do host não substituem bases e não garantem consumo por rotas customizadas. As pendências de registro e bases das seções anteriores foram superadas; consumidores adicionais ainda necessários, sem certificação antecipada.

- Registro literal 248 e binding builder 159; categoria CAVE_CREATURE, dimensão 0.8 × 1.5 blocos.
- Bases explícitas: ATTACK_DAMAGE 3; MOVEMENT_SPEED .2; FOLLOW_RANGE 32; MAX_HEALTH 28.
- Builder termina ACCompat.temptable, herda DinosaurEntity. tick 282–324 alterna movimento .35/.2; 346–376 ao elder HP base32/armor5 e heal36, 398–426 ao sair HP base24/armor0 e heal28 (distinto do builder 28). Não presume reset de modificadores. Falta DinosaurEntity e VallumraptorMeleeGoal para ataque/owner.

NO_MUTATION / NOT_VERIFIED / NOT_TESTED; sem promoção de certificado. Reprodução: JAR pinado e classes acima, mais consumidores ainda pendentes.


## Complemento — combate, matilha e domesticação (10/12/2026)

ZIP [16468193764](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48675051107/artifacts/16468193764), SHA-256 `6a03ed46163087599a0a7d3da58066a6f7369eea71f0917da61295c9d6ef5174`; hashes target 1.0.10 conferidos. Classes `com.github.alexmodguy.alexscaves.server.entity.living.VallumraptorEntity`, $1/$2/$FleeGoal, DinosaurEntity e pacote server.entity.ai: VallumraptorMeleeGoal, MobTargetUntamedGoal, AnimalPackTargetGoal, MobTargetClosePlayers, AnimalJoinPackGoal.

- VallumraptorMeleeGoal.canUse()Z: target vivo, não dancing, não Player creative. tick()V ativa running; leaping solicita checkAndDealDamage a cada tick do goal e encerra leaping quando onGround ou ACCompat.isInWaterOrBubble. STARTLEAP para navegação, olha olhos do alvo; animationTick>15 e onGround inicia leaping, velocidade horizontal = normalização do deslocamento horizontal ×.9 + movimento anterior ×.5 quando lengthSqr>1e-7, Y=.6000000238418579. tick da entidade @594–616 multiplica X/Z do movimento por 1.100000023841858 enquanto leaping. Não garantir trajetória ou alcance.
- Sem leap, navegação moveTo(target,1). Distância < largura própria + largura do alvo +1 seleciona tentativa de animação idle: bite 1/2; slash2 1/4; slash1 1/4 (dois nextBoolean). Bite nos ticks 6–8; slash nos ticks 8–10. Fora do limiar próximo, distância estritamente >3 e <7, nextInt(5 tame / 10 untamed)==0 solicita STARTLEAP se idle. stop limpa running e leaping. Não converter janelas de solicitação em número de hits aceitos.
- checkAndDealDamage(LivingEntity)V @0–85 exige LoS e distância < larguras+1; som scratch; DamageSources.mobAttack(raptor), ATTACK_DAMAGE lido via AttributeInstance.getValue()D e convertido float; LivingEntity.hurt, retorno ignorado. Sem knockback próprio nesse corpo. O modifier de ataque do invader pode afetar o valor solicitado, não prova dano final.
- registerGoals: sit prioridade1, AnimalJoinPackGoal prioridade5 (60,8), FleeGoal 6, TemptGoal 7 (DINOSAUR_NUGGET, speed1.1), melee8, AnimalLootChestsGoal 11 (20); targetSelector inclui $2 MobTargetItemGoal prioridade1 (start/stop liga/desliga running), OwnerHurtByTarget 2, OwnerHurtTarget 3, HurtByTarget 4 excluindo a própria classe e alertOthers, AnimalPackTargetGoal 5 Grottoceratops intervalo30, packSizeMandatory5, untamed; MobTargetUntamedGoal 6 Mob intervalo100, mustSee=true/mustReach=false, predicado ACTagRegistry.VALLUMRAPTOR_TARGETS; MobTargetClosePlayers 8 intervalo120 range12, mustSee/mustReach=true, recusa baby/tame, followDistance fixo e área AABB inflate(12,12,12). Não presumir conteúdo efetivo da tag.
- Elder é líder válido se Vallumraptor vivo; finalizeSpawn atribui elder se grupo ageable size0, ou nextInt(2)==0 sem esse grupo; seleção não é garantida pelo host. tick @821–1078 propaga alvo vivo não creative aos membros seguintes não aliados quando elder; se tame, HP<.45*maxHP e hide<=0 inicia hide/flee 80–119 ticks e limpa target/lastHurt do atacante Mob. Se Grottoceratops alvo, (tickCount+id)%20==0, untamed e packSize<4, flee 100–199 ticks e limpa target próprio. FleeGoal.canUse exige contador>0 e posição; stop limpa posição/running.
- DinosaurEntity.isAlliedTo(Entity)Z consulta owner, identidade de owner de outro TamableAnimal e aliados do owner, fallback TamableAnimal; não transferir autoria ao owner automaticamente. Parent grava Command, Egg, AltSkin (leitura aceita Retro legado); Vallumraptor grava Elder, RelaxedTime, JustLootedChest; não inferir persistência dos timers leaping/flee/animation nem de referências da matilha.
- afterSteal(BlockPos)V grava centro da posição como fleeFromPosition, flee 300–379 ticks, justLootedChest=true, eatHeldItemIn 40–59 com DINOSAUR_NUGGET ou 100–179 demais. tick servidor @669–786 decrementa contador, quando <=0 e canTargetItem(mainHand), broadcast45, heal5, se nugget e justLootedChest relax 200–399 ticks, shrink(1), limpa flag. onFeedMixture(ItemStack,Player)Z exige SERENE_SALAD, relaxed>0 e !tame; heal5, relaxed=0, tame(player), command1, orderedToSit=true, broadcast7, retorna true. Parent canOwnerMount=false; canOwnerCommand override true. A aquisição/consumo do salad depende do caller; não assumir custo extra além do fluxo do host.
- AnimalLootChestsGoal e MobTargetItemGoal foram extraídos no complemento abaixo; permanecem os predicados delegados. Não confundir afterSteal com autorização de acesso ao inventário; sem certificar mutação. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.


## Complemento — produtores de aquisição (10/12/2026, UTC 11/12)

[ZIP 16472407047](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48681276491/artifacts/16472407047), SHA-256 `f7325039995c83b4ffdaff96519e5e4a5d255d06d422f8a77ea14f497e34b26e` calculado localmente; hashes.txt confirma SHA-1/SHA-256 target 1.0.10. javap -p -s -c -constants, classes do pacote com.github.alexmodguy.alexscaves.server.entity.ai e living.VallumraptorEntity.

- AnimalLootChestsGoal(Animal,I)V delega MoveToBlockGoal com speed=1, parâmetro horizontal=20 (callsite da entidade), vertical=6; nextStartTick retorna reducedTickDelay(100+nextInt(100)). canUse rejeita tame e mão principal não vazia; canContinueToUse exige super e mão vazia, não repete explicitamente tame. isChestRaidable exige BaseEntityBlock, BlockEntity Container, não vazio e ChestThief.isLootable(Container); captura Exception desse trecho e retorna false. A aceitação do container delegado foi delimitada abaixo.
- tick()V @74–156 compara distância quadrática ao centro do bloco com acceptedDistance=largura²+3, exige hasLineOfSightChest. Para navegação, inicia abertura; quando didOpeningChest (VallumraptorEntity exige GRAB e animationTick>15), fecha e seleciona item. getFoodFromInventory percorre slots não vazios com shouldLootItem; lista vazia retorna EMPTY, um retorna esse item, n>1 usa nextInt(n−1) (último candidato excluído, não distribuição uniforme entre todos). Vallumraptor.shouldLootItem delega canTargetItem: tag VALLUMRAPTOR_STEALS OU (ACCompat.isEdible e isMeat), exclui VALLUMRAPTOR_EGG em ambos os casos.
- @253–346 copia stack, setCount(1); se mão ocupada e servidor tenta spawnAtLocation do anterior, ignora retorno; setItemInHand MAIN_HAND, shrink(1) do stack retornado do container, afterSteal(BlockPos), stop. Não inferir transação de inventário, proteção de claim ou sincronia; sem gate explícito de lado no shrink nesse corpo, apesar da execução ordinária de goals. Não há autorização de mutação para perks.
- MobTargetItemGoal(PathfinderMob,Z)V fixa executionChance=10, radius=9, offhand=false via overload. canUse rejeita passageiro, veículo com controlling passenger, tame orderedToSit e mão ocupada; salvo mustUpdate, noActionTime>=100 e gameTime%10!=0 rejeita; nextInt(10)!=0 e gameTime%10!=0 rejeita. Busca ItemEntity por seletor delegado na AABB de raio 9 centrada na posição da entidade +(.5,.5,.5), não esfera nem alcance FOLLOW_RANGE efetivo; getFollowDistance retorna 32 mas getTargetableArea usa radius. Ordena por sorter delegado, toma primeiro, chama onFindTarget.
- tick @127–211 exige target vivo, distância quadrática < getMaxDistToItem (Vallumraptor retorna 2), mão vazia; chama onGetItem e stop independentemente de sucesso. Vallumraptor.onGetItem(ItemEntity)V @0–126 inicia GRAB se idle, só coleta com GRAB tick>15; tentativa de soltar item anterior se servidor e mão ocupada, take(item,1), copia um para MAIN_HAND e shrink(1) do item no chão, eatHeldItemIn=50 tame/200 untamed. Não chama afterSteal nesse corpo; não confundir com roubo de baú nem com transferência garantida. A transição relaxada do complemento anterior depende da flag justLootedChest.
- Esses corpos foram obtidos no complemento seguinte; custo da interação de domesticação ainda precisa de produtor explícito.


## Fechamento dos seletores de aquisição — 11/12/2026 UTC

[ZIP 16475641422](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48687505343/artifacts/16475641422), SHA-256 `ee33f320898dd51de8c48640c9a8326258eca1689d81e3b3eef98354ef6ece86` conferido localmente; hashes.txt confirma target 1.0.10. `javap -p -s -c -constants`:

- `ChestThief.isLootable(Container)Z` @0–37 percorre todos os slots; retorna true no primeiro shouldLootItem, senão false. Não há filtro de owner/claim neste corpo. `VallumraptorEntity.canTargetItem(ItemStack)Z` @0–50: (tag VALLUMRAPTOR_STEALS ou (FOOD presente e tag ItemTags.MEAT)) e não VALLUMRAPTOR_EGG; `ACCompat.isEdible` consulta DataComponents.FOOD, `isMeat` consulta tag MEAT. Conteúdo de tags continua dependente de reload, não fixar uma lista sem evidência.
- `VallumraptorEntity.registerGoals` @285–295 constrói $2 com true, que chama MobTargetItemGoal(PathfinderMob,Z); overload fixa interval10, mustSee=true/mustReach=false, tickThreshold=0, radius9, offhand=false. `$1.apply(ItemEntity)Z` @0–47 exige stack não vazio, canTargetItem e tickCount>0 (estrito). `$Sorter.compare(Entity,Entity)I` @0–42 ordena por distanceToSqr ascendente; empates retornam zero. `TargetsDroppedItems.onFindTarget(ItemEntity)V` default no-op e não há override na classe Vallumraptor; `onGetItem` e getMaxDistToItem são os já descritos. `MobTargetItemGoal.canContinueToUse` @0–60 exige (largura do mob>2 ou navegação não concluída), target não nulo e vivo. Assim seleção não equivale à coleta garantida.
- O produtor de onFeedMixture e o custo foram comprovados na seção final. NO_MUTATION.


## Fechamento N2 — produtor da alimentação e fronteiras causais (11/12/2026 UTC)

[ZIP 16479856762](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48695217226/artifacts/16479856762), SHA-256 `789ea74ee7e3eb8cabcdc6317920382b3248324dd0578d64e0e396b4f5c0c05c` calculado localmente; hashes.txt confirma SHA-1 e SHA-256 target 1.0.10. `javap -p -s -c -constants`.

- `com.github.alexmodguy.alexscaves.server.item.PrehistoricMixtureItem.interactLivingEntity(ItemStack,Player,LivingEntity,InteractionHand)InteractionResult` @0–48: lê DataComponents.FOOD via ACCompat.food; exige lado não cliente, alvo Mob, canFeedMob e FOOD não nulo; heal(nutrition) do componente antes do callback. @51–71 chama DinosaurEntity.onFeedMixture(stack,player); retorno true pula o ramo genérico de efeitos. Se false, @74–148 aplica as instâncias devolvidas por ACCompat.foodEffects (retornos addEffect ignorados) e, no caso de SERENE_SALAD, solicita removeEffect(STUNNED). @216–264: se !Player.isCreative, shrink(1) do stack e tenta adicionar uma BOWL ao inventário, se falha solicita drop(BOWL,true); retorna SUCCESS independentemente do resultado de domesticação. Ramo inelegível delega Item.interactLivingEntity @265–274. Custo de uma unidade por interação elegível, não por sucesso; sem mana. Cura inicial vem de nutrition do componente efetivo, não de multiplicador de dano. `canFeedMob(Player,Mob)Z` @0–41 autoriza explicitamente Tremorsaurus com STUNNED e SERENE_SALAD; @75–97 regra geral aceita se target nulo ou distinto do player (exceção Relicheirus/PRIMORDIAL_SOUP @42–74 alheia a estes perfis). Nenhum teste de creative no gate de domesticação; creative só evita gasto.

- VallumraptorEntity.onFeedMixture(ItemStack,Player)Z @0–69: SERENE_SALAD, RelaxedFor>0 e !isTame; heal(5) adicional à cura por nutrition já solicitada, seta RelaxedForTime(0), tame(player), command1, orderedToSit(true), broadcast7 e retorna true; demais retornam false. A flag de roubo, nugget e relaxamento decorrem das rotas anteriores, não de simples presença do item na mão. Custo de uma unidade fora de creative comprovado, sem depender de retorno true do callback. Owner atribuído pelo tame, autoria do golpe continua o mob. Não inferir valor absoluto de cura efetiva com outros modificadores, clamp ou cancelamento. A fronteira de FOOD/tag é o componente/tag efetivo em runtime; não constitui lacuna de fórmula do perfil. Ataque usa ATTACK_DAMAGE efetivo, HP e movimento têm mudanças de base específicas do elder/running, perfil não autoriza alterar inventário ou bypass de claims. N2 restrito ao regular; Ancient preservado como condicionado. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
