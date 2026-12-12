# Invader Alexsmobs Froststalker

**Estado:** ✅ contrato técnico estático N2 certificado — perfil regular, tackle, golpes animados, espinhos, projétil e bases dinâmicas delimitados. NO_MUTATION; hook/QA não verificados.

## Identidade e proveniência

Apothic Compats 0.2.4.2, `apothic_compats-0.2.4.2.jar`, CF 8483936, SHA-1 declarado `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; MC 1.21.1, NeoForge 21.1.250, Java 21. SHA-256 publisher `a03cabe9638a810f214865d1c4ab22651895fb14a2b408bf6f49008af8875930`; 1107 recursos data idênticos ao source pinado ([inventário](SOURCE-ROSTER-0.2.4.2.md)); paridade local não presumida. Target Alex's Mobs Continued 2.1.13, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. [Artefato](https://github.com/Gustavaopere/Black-Arcana/actions/runs/36949047824/artifacts/11202548934) jar-entries.txt: `com/github/alexthe666/alexsmobs/entity/EntityFroststalker.class`, loot `data/alexsmobs/loot_table/entities/froststalker.json`. Não prova registro ou atributos. Source de outra versão não promovida.

## Perfis e parâmetros

### Regular

ID `apothic_compats:alexsmobs/froststalker`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/alexsmobs/froststalker.json) blob `38d8f9245fb51bad9e0b7068ca90f87801ec706d`; codec `apotheosis:invader`, alvo `alexsmobs:froststalker`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"alexsmobs"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"dimensions":["minecraft:overworld"]},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_melee"],"frontier":["#frontier_melee"],"ascent":["#ascent_melee"],"summit":["#summit_melee"],"pinnacle":["#pinnacle_melee"]},"weights":{"ascent":{"quality":0.1,"weight":100},"summit":{"quality":0.1,"weight":100},"pinnacle":{"quality":0.1,"weight":100}}}`.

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

ZIP [16427748894](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48595759071/artifacts/16427748894), SHA-256 `e3762882006832149e7e0fbb89f472bcd7a56eeae8df6e3d069f3d87c82db4d6`; JAR CF 8856498 SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8` (hashes.txt). `javap -p -s -c -constants com.github.alexthe666.alexsmobs.entity.EntityFroststalker`.

Bases explícitas do builder: MAX_HEALTH=24; ARMOR=2; ATTACK_DAMAGE=4.5; MOVEMENT_SPEED=0.30000001192092896. Valores efetivos dependem de operação, modificadores, clamps e caminho consumidor; não confundir base e resultado.

tick@187/241/270 define bases MOVEMENT_SPEED .10000000149011612/.3499999940395355/.25 por currentSpeedMode; @302/328 ARMOR 12/0 por hasSpikedArmor; @1156–1164 lê ATTACK_DAMAGE efetivo e solicita hurt. Falta objetivo FroststalkerAIMelee e projétil IceShard; não presume reset dos modificadores permanentes.

Fronteira residual fechada pelo complemento abaixo; preservada a trilha histórica. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.


## Fechamento N2 — combate, estado e Ice Shard (10/12/2026)

ZIP [16467459860](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48675051107/artifacts/16467459860), SHA-256 `ca5c06b7735a011d7f103beb1099722d2f8f78b391d8ff7e46e2f157215f9a63`; hashes.txt confirma SHA-1/SHA-256 do target indicado acima. Reprodução: `javap -p -s -c -constants`: EntityFroststalker, FroststalkerAIMelee, EntityIceShard, AMCompat, AMEntityRegistry e AMTagRegistry.

- Registry `lambda$static$70`: CREATURE .95×1.15, immuneTo POWDER_SNOW; não é dimensão do perfil. registerGoals: avoid fire1, melee2; HurtByTarget1 (exclui Froststalker, alertOthers), LivingEntity2 intervalo40 mustSee=false/mustReach=true por FROSTSTALKER_TARGETS; Player3 intervalo80 com as mesmas flags e filtro que rejeita o capacete FROSTSTALKER_HELMET (lambda registerGoals$1). isValidLeader: Player com capacete e não lastHurtByMob, ou Froststalker vivo. tick 871–1016 limpa target que é líder válido; quando segue Player toma lastHurtMob vivo não Froststalker, caso contrário lastHurtByMob, e pode atribuí-lo a target. Liderança não é domesticação/owner persistente.
- FroststalkerAIMelee.canUse exige target vivo, rejeita fuga do fogo, exceto ramo de líder válido que exige lastHurtByMob igual ao alvo; canContinue exige target não nulo e não líder válido. start sorteia willJump com nextInt(2)==0, maxPursuitTime=40+nextInt(40), startingOrbit 0–359, clockwise boolean e chama frostJump→jumpFromGround. tick standFor(20); durante perseguição órbita com raio 3+nextInt(5)+largura alvo; ângulo startingOrbit+pursuitTime/maxPursuitTime×360 truncado a int e sinal conforme clockwise. Navegação não equivale a contato. Após perseguição, salto condicionado a LoS, chão, distância<=10; vXZ soma direção horizontal normalizada×.9 e v anterior×.8, Y=.6000000238418579. Tackle @419–498 com distância<=soma larguras+1.1 e LoS solicita mobAttack(this) com ATTACK_DAMAGE efetivo, ignora retorno e reinicia goal. Ramo normal @501–574, mesma distância/LoS, pursuitTime==maxPursuitTime e não tackling chama AMCompat.doHurtTarget, que delega ao override do próprio mob. Não confundir retorno true desse override com dano.
- doHurtTarget(Entity)Z 0–90: se idle, nextInt(4) escolhe SHOVE, BITE, SLASH_L, SLASH_R; retorna true inclusive se ocupado. Durações configuradas 12/13/12/12 ticks; tick servidor @1016–1167 solicita golpe no target atual nos ticks 8/5/7/7 respectivamente, knockback .20000000298023224 com vetor target−self antes de mobAttack(this) com ATTACK_DAMAGE efetivo; não checa distância/LoS novamente nesse consumidor e ignora retorno. Não presumir aceitação, multiplicação por ataque crítico, efeitos de equipamento ou que o alvo inicial permaneceu o mesmo.
- hurt(DamageSource,F)Z @0–95: IS_FIRE dobra amount antes de Animal.hurt; só após sucesso, com spikes, sem spike shaking, causador presente e distância<10, inicia shaking 20+nextInt(60) ticks (20–79), standFor(shakeTime+10). No servidor, tick @698–870 a cada shakeTime positivo divisível por 5 cria 2+nextInt(4) shards, yaw(i+1)/n×360, pitch próprio−nextInt(40), rollOffset0, velocidade .15+.2×nextFloat, inaccuracy1, ignora addFreshEntity. Decrementa tempo; em zero termina shaking e tem chance 1/2 de retirar spikes. A cada tickCount%200==0, água/chuva/bolha recupera spikes; bioma quente sem água solicita WEAKNESS 400 ticks (amplifier default0) e 1/2 perde spikes. isHotBiome: NoAI false, Nether true, senão BiomeTags.SNOW_GOLEM_MELTS na posição floor(X),0,floor(Z). Bases MOVEMENT_SPEED são redefinidas por transição de modo (.1 shaking, .35 bipedal, .25 outro) e ARMOR 12/0 ao mudar estado de spikes; não são remoções de modifiers permanentes. Loot base muda pelo estado spikes, SPIKED_LOOT=alexsmobs:entities/froststalker_spikes.
- EntityIceShard é Entity (não AbstractArrow), registry MISC .45×.45 fireImmune. Construtor registra UUID/ID do Froststalker, posição randomX(.5), eyeY−.10000000149, randomZ(.5). shoot(DDDFF)V normaliza direção, soma três Gaussian independentes×.007499999832361937×inaccuracy, escala por velocidade; shootFromRotation soma velocidade XZ do shooter e Y se fora do chão. tick usa ProjectileUtil.getHitResultOnMoveVector, aplica drag .9900000095367432 e gravidade −.019999999552965164 se habilitada. canHitEntity filtra vivo/pickable/não spectator, até leftOwner evita passageiros do mesmo veículo. onEntityHit @0–67 exige owner LivingEntity, exclui owner e qualquer Froststalker; solicita mobProjectile(shard,owner) com dano 2+3×nextFloat, não lê ATTACK_DAMAGE e não remove shard nem impõe imunidade por alvo nesse método. Não presumir que Apothic Attributes classifique esta Entity como projétil suportado ou que o dano final seja 2–5. onHitBlock remove DISCARDED no servidor; tick também remove nos gates de blocos/água; não há TTL explícito nesse corpo. NBT Owner/LeftOwner, owner por UUID em ServerLevel ou ID no cliente; leftOwner é controle de colisão e não prova de segurança universal.
- Froststalker NBT Spiked, Bipedal, SpikeShaking, StandingTime; shakeTime, leader e pursuitTime não constam do save adicional próprio. Sem copiar estado/gear do perfil ao shard. Modificadores do invader pertencem ao mob criado pelo host; ATTACK_DAMAGE efetivo governa tackle/golpe, não dano de Ice Shard. Custos/tier/loot host conforme contrato acima, sem mana. Parâmetros observáveis não autorizam escrita em atributos, animação, owner, projéteis ou estado. NO_MUTATION, fail-closed; QA não testada.

### Delimitação adicional de compatibilidade (Apothic Attributes 2.10.1)

EntityIceShard deriva diretamente de Entity (javap ZIP 16467459860), portanto não satisfaz os testes instanceof Projectile dos consumidores genéricos do addon/AA, nem instanceof AbstractArrow do consumidor de flecha. [AttributeEvents de AA, revisão pinada](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/impl/AttributeEvents.java), blob `9d20549dbbba4270ac9462a9401e71002c387968`: projDmg exige source.getDirectEntity() instanceof Projectile; arrow exige AbstractArrow. Não presumir escalonamento por PROJECTILE_DAMAGE/ARROW_DAMAGE ou ARROW_VELOCITY nesse IceShard nativo. Essa delimitação não exclui outros produtores/consumidores de evento nem alterações de terceiros. NO_MUTATION.
