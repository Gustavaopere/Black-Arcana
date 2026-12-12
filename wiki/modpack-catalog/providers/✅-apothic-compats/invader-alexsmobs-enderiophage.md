# Invader Alexsmobs Enderiophage

**Estado:** ✅ contrato técnico estático N2 certificado — perfil regular, registry, atributos, seleção de hospedeiro, dano, infecção, efeito terminal e estado comprovados. NO_MUTATION; hook/QA não verificados.

## Identidade e proveniência

Apothic Compats 0.2.4.2, `apothic_compats-0.2.4.2.jar`, CF 8483936, SHA-1 declarado `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; MC 1.21.1, NeoForge 21.1.250, Java 21. SHA-256 publisher `a03cabe9638a810f214865d1c4ab22651895fb14a2b408bf6f49008af8875930`; 1107 recursos data idênticos ao source pinado, sem paridade local presumida. Target Alex's Mobs Continued 2.1.13, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. [Artefato](https://github.com/Gustavaopere/Black-Arcana/actions/runs/36949047824/artifacts/11202548934) jar-entries.txt: `com/github/alexthe666/alexsmobs/entity/EntityEnderiophage.class`, loot `data/alexsmobs/loot_table/entities/enderiophage.json`. Não prova registro ou atributos. Source de outra versão não promovida.

## Perfis e parâmetros

### Regular

ID `apothic_compats:alexsmobs/enderiophage`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/alexsmobs/enderiophage.json) blob `247acbcfed5e7f20dcc27d5c18dfb63f4874f862`; codec `apotheosis:invader`, alvo `alexsmobs:enderiophage`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"alexsmobs"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"dimensions":["minecraft:the_end"]},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]},"weights":{"summit":{"quality":0.1,"weight":100},"pinnacle":{"quality":0.1,"weight":100}}}`.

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

ID `apothic_compats:alexsmobs/ancient/enderiophage`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/alexsmobs/ancient/enderiophage.json) blob `3b90926b976e5c14d5554b8840f2000ddc9753aa`; codec `apotheosis:invader`, alvo `alexsmobs:enderiophage`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"alexsmobs"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"dimensions":["minecraft:the_end"]},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]},"weights":{"pinnacle":{"quality":0.1,"weight":10}}}`.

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

[Evidência compartilhada](EVIDENCE-INVADERS-0.2.4.2.md) fixa host/Placebo e consumidores; artefato inicial comprova classes/loot; registro e bases demonstrados nos complementos. Ancient Reforging não localizado na modlist; nenhuma execução presumida. NO_MUTATION, fail-closed, sem hook ou QA físico.

## Evidência residual — bases e fronteiras dos consumidores (10/12/2026)

ZIP [16427748894](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48595759071/artifacts/16427748894), SHA-256 `e3762882006832149e7e0fbb89f472bcd7a56eeae8df6e3d069f3d87c82db4d6`; JAR CF 8856498 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8` (hashes.txt). `javap -p -s -c -constants com.github.alexthe666.alexsmobs.entity.EntityEnderiophage`.

Bases explícitas do builder: MAX_HEALTH=20; FOLLOW_RANGE=16; MOVEMENT_SPEED=0.15000000596046448; ATTACK_DAMAGE=2. Valores efetivos dependem de operação, modificadores, clamps e caminho consumidor; não confundir base e resultado.

rideTick@322: AMCompat.hurt com mobAttack(this), fload 10; @399 BLINDNESS 400 ticks em EnderMan; @494 ENDER_FLU 12000 ticks; @602 amplifier limitado por Math.min(n+1,4). Cálculo e consumidores delimitados nos complementos abaixo.

A fronteira residual foi fechada nos complementos seguintes. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.


## Complemento de consumidores — 10/12/2026 (UTC 11/12)

ZIP [16473151880](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48681276491/artifacts/16473151880), SHA-256 `f51e1e37ac6b15aaaeb8cd15fb64761e62445189a96598b2daaa7930959fac55` conferido localmente; hashes.txt SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. `javap -p -s -c -constants`.

- `EntityEnderiophage.rideTick()V` @248–328: servidor, attachTime>15, dano mobAttack(this) 6 se health do hospedeiro > .2*maxHealth, senão 1; com health<1.5 pula hurt e segue ramo subsequente; caso contrário exige AMCompat.hurt true (delegação Entity.hurt). Não lê ATTACK_DAMAGE nesse callsite. @335 fixa dismountCooldown=100. @341–423 EnderMan: missingEye=false, heal(5) do phage, BLINDNESS 400 ticks amp0 no EnderMan, fleeAfterStealTime=400, flying=true e angryEnderman=vehicle.
- @426–605 outro LivingEntity: nextInt(3)==0 e !missingEye; solicita ENDER_FLU 12000 ticks amp0 se ausente; se presente remove instância, solicita mesma duração restante e amplifier min(anterior+1,4), usa defaults 12000/0 apenas se getEffect retornar null nesse ramo. Retornos de remove/addEffect ignorados. A chance não é uma garantia de infecção. O ramo de sucesso cura phage 5 e altera estado; detalhar efeito final somente com consumidor exato.
- NBT adicional Flying, MissingEye, Variant, SlowDownTicks; não há escrita explícita de attachTime/dismountCooldown nesse override. AMEffectRegistry referencia construtor EffectEnderFlu @0 da lambda. Corpo do efeito, targeting e estado delimitados abaixo. NO_MUTATION; sem promover N2.


## Fechamento N2 — seleção de hospedeiro e Ender Flu (11/12/2026 UTC)

[ZIP 16476022113](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48687505343/artifacts/16476022113), SHA-256 `04ace8951cdba964f781dda835e500448627562b069295a47783188339f2a99f` calculado localmente; hashes.txt confirma SHA-1/SHA-256 do target Alex’s Mobs Continued **2.1.13** acima. `javap -p -s -c -constants`.

- `AMEntityRegistry.<clinit>` @1001–1012 registra enderiophage; `lambda$static$58()` @5–35 categoria CREATURE, .85 × 1.95 blocos, intervalo atualização 1 e tracking 8. Binding @865–876 chama `EntityEnderiophage.bakeAttributes()Lnet/minecraft/world/entity/ai/attributes/AttributeSupplier$Builder;` (Monster.createMonsterAttributes + bases acima). Categoria CREATURE e classe Animal não impedem por si só que a fábrica do host use Mob; nenhuma ocorrência física presumida. Predicado estático `canEnderiophageSpawn` retorna true; checkSpawnRules delega o roll configurável AMConfig.enderiophageSpawnRolls, não a seleção por perfil.
- `registerGoals` @52–99: dois objetivos prioridade 1, intervalo 15, mustSee=true/mustReach=true. `$1.canUse/canContinueToUse` exige missingEye e super, seleciona EnderMan. `$2.canUse` exige !missingEye e fleeAfterStealTime==0, super; `$2.canContinueToUse` exige !missingEye e super, sem repetir flee. `lambda$static$0(LivingEntity)Z` aceita EntityEndergrade ou portador de ENDER_FLU. `EntityAINearestTarget3D.getTargetSearchArea(D)` infla bounding box por distância nos três eixos; alcance do host pode ler FOLLOW_RANGE. Retaliação prioridade 3 exclui EnderMan pelo construtor de HurtByTargetGoal.
- `$FlyTowardsTarget.canUse` exige não passageiro, target não nulo, !isBittenByPhage e flee==0; `isBittenByPhage` conta passageiros EntityEnderiophage e retorna true se >3, logo o predicado permite até quatro, não é garantia de capacidade de montaria. tick @10–58: próximo quando d² < (largura alvo + largura própria + 2)². @59–170 MoveControl speed1.6 próximo/1 demais quando flying ou próximo; caso contrário navigation.moveTo speed1.2. @204–278 cooldown==0, AABB própria inflada .3 intersecta a do alvo, !isBittenByPhage, tenta AMCompat.startRiding(this,target,true), ignora retorno; envia mensagem de montagem no servidor. A velocidade é parâmetro de movimento, não distância percorrida garantida.
- `rideTick` incrementa attachTime @44–51; `tick` servidor zera quando não passageiro @85–101. Mordida solicita 6 ou 1 fixos conforme limiar descrito; ATTACK_DAMAGE do invader não é lido nesse callsite. @606–679 cura 5, marca missingEye=true e, no ramo nextInt(3)==0, limpa target/lastHurt e goals no servidor. @679–761 desmonta se hospedeiro sem HP, flee>0, missingEye com hospedeiro não EnderMan ou !missingEye com EnderMan; limpa target, cooldown100, envia mensagem e flying=true. Sem custo de mana, carga ou munição. Autoria da mordida é mobAttack(this); não transferir ao jogador.
- `EffectEnderFlu.shouldApplyEffectTickThisTick(II)Z` guarda duração no campo lastDuration da instância do efeito e retorna duration>0. `applyEffectTick(LivingEntity,I)Z` @0–108: somente lastDuration==1; n=amplifier+1, solicita dano magic() de 10*n, ignora resultado, tenta criar n EntityEnderiophage por AMCompat.create (delegação EntityType.create). Copia posição, onSpawnFromEffect fixa escala anterior/atual .2, setSkinForDimension: Nether 2, Overworld 1, demais 0. No servidor fixa fleeAfterStealTime=20 e pede addFreshEntity, sem usar retorno. No percurso de infecção deste mob amp 0–4 (10–50 de dano solicitado, 1–5 tentativas); efeito genérico não impõe esse clamp. Não há owner/caster persistido no efeito nem atribuição do dano terminal à entidade que infectou; magic() sem atacante explícito. Sem cópia de gear, modifiers ou marca apoth.boss nas novas entidades. lastDuration não é campo por vítima, nem nova persistência; não pressupor segurança de uso concorrente.
- Riscos para integração: valores efetivos de HP e largura podem afetar gates e montagem; duração/amp controlam o efeito terminal, não dano do ataque; filtros de classe/estado e transferência de autoria são distintos. O perfil não cria outro pipeline de recursos. Persistência adicional Flying/MissingEye/Variant/SlowDownTicks demonstrada acima; montagem, sincronização de mensagens e efeitos seguem host, sem garantia física. Sem autorização de mutação, N2 encerrado apenas para o perfil regular. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
