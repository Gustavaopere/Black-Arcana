# Invader Born In Chaos V1 Dark Vortex

**Estado:** ✅ contrato técnico estático N2 certificado — perfil, atributos, IA, projétil, impacto e fronteiras de autoria/estado demonstrados. NO_MUTATION; hook/QA não verificados.

## Identidade e proveniência

Apothic Compats 0.2.4.2, `apothic_compats-0.2.4.2.jar`, CF 8483936, SHA-1 declarado `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; MC 1.21.1, NeoForge 21.1.250, Java 21. SHA-256 publisher a03cabe9638a810f214865d1c4ab22651895fb14a2b408bf6f49008af8875930; 1107 recursos data idênticos ao source pinado (ver [inventário](SOURCE-ROSTER-0.2.4.2.md)); sem paridade binária local presumida. Born in Chaos 1.7.6, SHA-1 `73704f38ac368c03716f9cc8f537470d3b352fa2`, SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7`, [artefato 11190708455](https://github.com/Gustavaopere/Black-Arcana/actions/runs/36919074090/artifacts/11190708455). javap-registries.txt: BornInChaosV1ModEntities.<clinit> offset 912 ID `dark_vortex`, MobCategory.MONSTER; registerAttributes offset 409 chamada `DarkVortexEntity.createAttributes()Lnet/minecraft/world/entity/ai/attributes/AttributeSupplier$Builder;`, seguida de EntityAttributeCreationEvent.put. Conteúdo do builder comprovado no complemento de bytecode.

## Perfis e parâmetros

### Regular

ID `apothic_compats:born_in_chaos_v1/dark_vortex`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/born_in_chaos_v1/dark_vortex.json) blob `d747a056cfaecedcd28d5759f0d8c79743423244`; codec `apotheosis:invader`, alvo `born_in_chaos_v1:dark_vortex`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"born_in_chaos_v1"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"dimensions":["minecraft:overworld"]},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_ranged"],"frontier":["#frontier_ranged"],"ascent":["#ascent_ranged"],"summit":["#summit_ranged"],"pinnacle":["#pinnacle_ranged"]},"weights":{"ascent":{"quality":0.1,"weight":100},"summit":{"quality":0.1,"weight":100},"pinnacle":{"quality":0.1,"weight":100}}}`.

#### apotheosis:uncommon

Chance de encantamento 0.25; níveis `{"primary":20,"secondary":12}`; efeitos `[{"amplifier":1,"effect":"minecraft:fire_resistance"}]`.

| Atributo | Operação | Valor |
|---|---|---|
| `minecraft:generic.max_health` | `add_value` | `{"min":20,"max":50}` |
| `minecraft:generic.movement_speed` | `add_multiplied_base` | `{"min":0.05,"max":0.1}` |
| `apothic_attributes:projectile_damage` | `add_multiplied_base` | `{"min":0.2,"max":0.4}` |
| `minecraft:generic.knockback_resistance` | `add_value` | `0.25` |
| `minecraft:generic.scale` | `add_multiplied_total` | `{"min":-0.15,"max":0.25}` |

#### apotheosis:rare

Chance de encantamento 0.35; níveis `{"primary":23,"secondary":15}`; efeitos `[{"amplifier":1,"effect":"minecraft:fire_resistance"}]`.

| Atributo | Operação | Valor |
|---|---|---|
| `minecraft:generic.max_health` | `add_value` | `{"min":45,"max":70}` |
| `minecraft:generic.movement_speed` | `add_multiplied_base` | `{"min":0.15,"max":0.25}` |
| `apothic_attributes:projectile_damage` | `add_multiplied_base` | `{"min":0.3,"max":0.55}` |
| `minecraft:generic.knockback_resistance` | `add_value` | `0.4` |
| `minecraft:generic.scale` | `add_multiplied_total` | `{"min":-0.15,"max":0.25}` |

#### apotheosis:epic

Chance de encantamento 0.6; níveis `{"primary":35,"secondary":25}`; efeitos `[{"amplifier":1,"effect":"minecraft:fire_resistance"}]`.

| Atributo | Operação | Valor |
|---|---|---|
| `minecraft:generic.max_health` | `add_value` | `{"min":95,"max":120}` |
| `minecraft:generic.movement_speed` | `add_multiplied_base` | `{"min":0.25,"max":0.4}` |
| `apothic_attributes:projectile_damage` | `add_multiplied_base` | `{"min":0.45,"max":0.65}` |
| `minecraft:generic.knockback_resistance` | `add_value` | `0.5` |
| `minecraft:generic.armor` | `add_value` | `4` |
| `minecraft:generic.armor_toughness` | `add_value` | `10` |
| `minecraft:generic.scale` | `add_multiplied_total` | `{"min":-0.15,"max":0.25}` |

#### apotheosis:mythic

Chance de encantamento 0.75; níveis `{"primary":35,"secondary":25}`; efeitos `[{"amplifier":1,"effect":"minecraft:fire_resistance"}]`.

| Atributo | Operação | Valor |
|---|---|---|
| `minecraft:generic.max_health` | `add_value` | `{"min":125,"max":150}` |
| `minecraft:generic.movement_speed` | `add_multiplied_base` | `{"min":0.3,"max":0.65}` |
| `apothic_attributes:projectile_damage` | `add_multiplied_base` | `{"min":0.75,"max":1.2}` |
| `minecraft:generic.knockback_resistance` | `add_value` | `0.8` |
| `minecraft:generic.armor` | `add_value` | `10` |
| `minecraft:generic.armor_toughness` | `add_value` | `20` |
| `minecraft:generic.scale` | `add_multiplied_total` | `{"min":-0.15,"max":0.25}` |

## Ativação, causalidade, custos e estado

ApothMobEvents.trySpawnInvader → InvaderRegistry/Constraints/TieredWeights → Invader.createBoss/initBoss → ChancedEffectInstance.create/RandomAttributeModifier.apply → BasicBossData.applyGearSet → LootController/NBT/bonus loot. NATURAL/CHUNK_GENERATION de Monster original, jogador, cooldown, chance/superfície por dimensão e checks spawn do host; seleção por ID, createBoss converte para Mob. Peso max(0,weight+Math.round(luck*quality)), tier omitido zero, raridade restrita às chaves stats. AABB declarada não é hitbox real. StepFunction default .01, modificador permanente apenas se atributo presente, chance de efeito default 1, amplifier zero-based, duração 6000 para Creeper e Integer.MAX_VALUE demais. Marcas apoth.boss/raridade, saúde max, gear/bonus loot host; sem mana/charges próprios. IA, owner, bases, estado persistente e dano/loot/spawn final não inferidos.

## Interoperabilidade e validação

[Evidência compartilhada](EVIDENCE-INVADERS-0.2.4.2.md) fixa host/Placebo e consumidores. Registry, builder e cadeia causal interna comprovados pelos complementos abaixo. Ancient Reforging ausente. NO_MUTATION, fail-closed, sem hook ou QA físico.

## Evidência residual — bases do target e fronteiras de procedures (10/12/2026)

ZIP [16429980798](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48595759071/artifacts/16429980798), SHA-256 `028c395edb05d7747be3dc7e6598251ac20f8b44fc6d85490f12efb05788ea9a`; JAR CF 8268280 SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7` (hashes.txt). `javap -p -s -c -constants net.mcreator.borninchaosv.entity.DarkVortexEntity`: createAttributes inicia por Mob.createMobAttributes, depois adiciona bases explícitas (não valores efetivos):

- `MOVEMENT_SPEED` = .3
- `MAX_HEALTH` = 35
- `ARMOR` = 0
- `ATTACK_DAMAGE` = 4
- `FOLLOW_RANGE` = 17
- `STEP_HEIGHT` = .6
- `KNOCKBACK_RESISTANCE` = .7
- `ATTACK_KNOCKBACK` = .4

Callsites de `net.mcreator.borninchaosv.procedures.*Procedure.execute` observados no corpo da classe (offset por método):

- `die@9` → `DarkVortexPriGibieliSushchnostiProcedure.execute`.
- `baseTick@21` → `DarcGonProcedure.execute`.
- `lambda$init$0@28` → `DarkVortexSProcedure.execute`.

Os nomes das procedures não provam seu comportamento. Não atribuir efeitos, dano, drops ou reset de modificadores a partir de seus nomes. Necessário fechar procedimentos e objetivos de IA efetivamente alcançados; o predicado de spawn natural não equivale ao caminho de criação do host. Sem promoção de certificado; NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Complemento — IA ranged, imunidades e descarte solar

[ZIP 16460329718](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48653610143/artifacts/16460329718), SHA-256 189408efa8aefa4e318da2c23fad07ceafad9690f09cbcd57e90286dd2ca71d8, hashes target reconferidos. javap -p -s -c -constants DarkVortexEntity, $1, $2, $RangedAttackGoal e procedures indicadas. Registry offsets 912–951 MONSTER .6 × 1.8, tracking 70/update3. HurtByTarget alertOthers prioridade1, ranged prioridade1 com speed 1.25, intervalo 50 e radius14; RestrictSunGoal prioridade2 condicionado a RainPProcedure (não chuva nem trovoada), stroll3 .8, look4, Player alvo5 mustSee=false/mustReach=false. $2.canContinueToUse delega canUse, que exige target vivo. RangedAttackGoal.tick: LoS acumula seeTime ou zera; para navegação se d²<=radius² e seeTime>=5, senão move. Decrementa attackTime; em zero sem LoS retorna, com LoS solicita performRangedAttack(target,clamp(d/14,.1,1)); intervalo configurado 50, sem garantia de cadência quando LoS perdido. Radius governa navegação, não guarda final de disparo. DarkVortexEntity.performRangedAttack(LivingEntity,F)V offset2 chama StaffofBlindnessProjectileEntity.shoot(LivingEntity,LivingEntity), ignora float e retorno. A classe foi posteriormente extraída e delimitada no complemento abaixo.

hurt retorna false para AbstractArrow direto, FALL, CACTUS, DROWN, EXPLOSION/PLAYER_EXPLOSION, TRIDENT, WITHER/WITHER_SKULL; demais delegam Monster.hurt. ignoreExplosion retorna true. die chama super e DarkVortexPriGibieliSushchnostiProcedure com DamageSource.getEntity, prêmio de critérios restantes do avanço born_in_chaos_v1:the_wind_darkening para ServerPlayer quando aplicável; não garantir avanço/drops. DarcGonProcedure.execute(LevelAccessor,DDD,Entity)V 6–165: gamerule DISAPPEARANCEOFSPIRITSUNDERTHESUN=true, sky y+1, Level.isDay, sem chuva nem trovoada e lado servidor => discard, partículas DARK_SMOKE; descartar não é morrer. Partícula DIM no ServerLevel fora desse gate. NBT adicional Texture; tickDeath remove KILLED e dropExperience em deathTime==20. Predicado DarkVortexSProcedure exige DARKVORTEXSPAWN, brilho <=4 com sky y+1 ou <=0 sem sky, exclui deep_dark/mushroom_fields, Overworld e tags minecraft:is_overworld ou terralith:all_terralith_biomes. Consumidores efetivos de impacto e PROJECTILE_DAMAGE demonstrados no complemento final. NO_MUTATION.

## Complemento — projétil Staff of Blindness (10/12/2026)

ZIP [16469915676](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48675051107/artifacts/16469915676), SHA-256 `b10a95a9bf3fb23acff9610b6d6715cfc5744d0c91f6434fe8df65ee36554a7a`; hashes.txt confirma target SHA-1/SHA-256 acima. javap -p -s -c -constants net.mcreator.borninchaosv.entity.StaffofBlindnessProjectileEntity.

- Deriva AbstractArrow; construtor recebe LivingEntity shooter e Level, delega com PROJECTILE_ITEM DARK_CHARGE e stack de arma null. shoot(LivingEntity,LivingEntity) @0–85 usa dx,dz entre alvo e caster; dy=alvo.y+eyeHeight-1.1-projétil.y+hypot(dx,dz)*.20000000298023224. Pede shoot(dx,dy,dz,2.0f,12.0f); silent=true, baseDamage=1.1, knockback=1, crit=false; addFreshEntity ignora retorno. Float do ranged goal não altera esses parâmetros. Não confundir baseDamage com dano final.
- doKnockback(LivingEntity,DamageSource)V @0–80: se knockback>0, vetor horizontal normalizado × knockback × .6 × max(0,1-KNOCKBACK_RESISTANCE); comprimento²>0 pede push(x,.1,z). doPostHurtEffects chama super e reduz arrowCount em 1. onHitEntity @0–12 chama super antes de StaffofBlindnessKoghdaSnariadPopadaietVSushchnostProcedure.execute(Entity)V, sem condicionar a retorno de hurt. tick @0–34 chama AbstractArrow.tick, StaffofBlindnessProgecProcedure.execute(LevelAccessor,DDD)V e descarta se inGround. As duas procedures foram posteriormente obtidas no ZIP final abaixo; NO_MUTATION.


## Fechamento do impacto e da interoperabilidade — 10/12/2026

ZIP [16471256759](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48678373364/artifacts/16471256759), SHA-256 `db13402b9a0e43419c20a992c50d3242767c94a4fc44bfbce2d4c2344a7fcd42`; hashes.txt reproduz SHA-1/SHA-256 do target 1.7.6 acima. Disassembly javap -p -s -c -constants:

- `net.mcreator.borninchaosv.procedures.StaffofBlindnessKoghdaSnariadPopadaietVSushchnostProcedure.execute(Lnet/minecraft/world/entity/Entity;)V` @0–45: alvo não nulo, LivingEntity e lado não cliente; solicita BLINDNESS vanilla por 80 ticks, amplifier 0, via MobEffectInstance(Holder,II) e LivingEntity.addEffect; ignora retorno. É chamado após super.onHitEntity, sem condicionar à aceitação do dano; não confundir duração solicitada com duração efetiva ou imunidade.
- `StaffofBlindnessProgecProcedure.execute(Lnet/minecraft/world/level/LevelAccessor;DDD)V` @0–45: ServerLevel, 4 partículas DARK_SMOKE no ponto atual, spread .1 em cada eixo e velocidade .1; não causa dano, não aplica status. O tick do projétil descarta se inGround após super.tick e emissão. Sem novo custo, carga ou pool de mana.
- [Apothic Attributes 2.10.1, AttributeEvents](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/impl/AttributeEvents.java), blob `9d20549dbbba4270ac9462a9401e71002c387968`: arrow(EntityJoinLevelEvent)V exige AbstractArrow, lado servidor, marcador próprio falso; owner LivingEntity fornece ARROW_DAMAGE e ARROW_VELOCITY. Aplica multiplicadores ao baseDamage e vetor de movimento e marca processamento. O addon tem outro marcador e consumidor de velocidade (ver ficha [projectile-velocity](projectile-velocity.md)); não presumir ordem ou aplicação dupla efetiva.
- Mesmo arquivo, projDmg(LivingIncomingDamageEvent)V, prioridade HIGHEST: source.getDirectEntity() instanceof Projectile e source.getEntity() instanceof LivingEntity; multiplica event.amount pelo PROJECTILE_DAMAGE efetivo do owner no impacto, não por um snapshot no lançamento. [ALObjects](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/api/ALObjects.java), blob `18d281a8f884d5f5034b00ce30952e27523e4af3`: ARROW_DAMAGE, ARROW_VELOCITY e PROJECTILE_DAMAGE registrados com base 1, limites 0–10. Não somar bônus de famílias distintas como se fossem o mesmo atributo. O modifier add_multiplied_base do perfil opera pelo atributo host; PROJECTILE_DAMAGE é lido no evento de dano, não altera BLINDNESS.
- [Espelho MC 1.21.1, PersistentProjectileEntity](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/entity/projectile/PersistentProjectileEntity.java), blob `286e330355dfe0a310465a667ac4793534fa4839`, onEntityHit: source arrow(projétil, owner ou próprio projétil), dano preliminar ceil(clamp(magnitude do vetor × baseDamage ajustado se weaponStack não nulo e servidor, 0, 2147483647)); crítico, perfuração e demais branches do host subsequentes. Neste target o construtor recebe stack de arma null, mas não se presume invariância após terceiros. Fórmula não equivale ao dano final; evento, mitigação, invulnerabilidade, redirecionamento ou deflexão podem alterar resultado.
- Owner do tiro é o shooter passado ao construtor do AbstractArrow; impacto e autoria do dano seguem super. Persistência herdada, sem override de save/read no projétil; não afirmar persistência autônoma do campo knockback. Disparo e efeito não são hooks homologados.

Contrato N2 estático do objeto regular encerrado; verificação física e hook mutador não realizados. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
