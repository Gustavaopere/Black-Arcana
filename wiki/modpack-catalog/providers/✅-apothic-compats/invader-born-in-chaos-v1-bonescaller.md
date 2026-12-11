# Invader Born In Chaos V1 Bonescaller

**Estado:** ✅ contrato técnico estático N2 certificado — perfil regular; variantes Ancient quando existentes condicionadas. NO_MUTATION; hook/QA não verificados.

## Identidade e proveniência

Apothic Compats 0.2.4.2, `apothic_compats-0.2.4.2.jar`, CF 8483936, SHA-1 declarado `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; MC 1.21.1, NeoForge 21.1.250, Java 21. SHA-256/paridade binária do addon não comprovados. Born in Chaos 1.7.6, SHA-1 `73704f38ac368c03716f9cc8f537470d3b352fa2`, SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7`, [artefato 11190708455](https://github.com/Gustavaopere/Black-Arcana/actions/runs/36919074090/artifacts/11190708455). javap-registries.txt: BornInChaosV1ModEntities.<clinit> offset 696 ID `bonescaller`, MobCategory.MONSTER; registerAttributes offset 314 chamada `BonescallerEntity.createAttributes()Lnet/minecraft/world/entity/ai/attributes/AttributeSupplier$Builder;`, seguida de EntityAttributeCreationEvent.put. Não comprova conteúdo do builder.

## Perfis e parâmetros

### Regular

ID `apothic_compats:born_in_chaos_v1/bonescaller`; [JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/apothic_invaders/born_in_chaos_v1/bonescaller.json) blob `11b1fe25abe7eb8319012ba875ccabb141377c4e`; codec `apotheosis:invader`, alvo `born_in_chaos_v1:bonescaller`, size `{"height":1,"width":1}`, gates `[{"type":"neoforge:mod_loaded","modid":"born_in_chaos_v1"}]`. Basic data: `{"bonus_loot":["apotheosis:entity/boss_drops","apotheosis:entity/rare_boss_drops"],"constraints":{"dimensions":["minecraft:overworld"]},"name":"use_name_generation","valid_gear_sets":{"haven":["#haven_ranged"],"frontier":["#frontier_ranged"],"ascent":["#ascent_ranged"],"summit":["#summit_ranged"],"pinnacle":["#pinnacle_ranged"]},"weights":{"frontier":{"quality":0.1,"weight":100},"ascent":{"quality":0.1,"weight":100},"summit":{"quality":0.1,"weight":100},"pinnacle":{"quality":0.1,"weight":100}}}`.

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

[Evidência compartilhada](EVIDENCE-INVADERS-0.2.4.2.md) fixa host/Placebo e consumidores. Registry exato comprovado; falta bytecode do createAttributes e fronteiras causais internas da entidade. Ancient Reforging ausente. NO_MUTATION, fail-closed, sem hook ou QA físico.

## Evidência residual — bases do target e fronteiras de procedures (10/12/2026)

ZIP [16429980798](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48595759071/artifacts/16429980798), SHA-256 `028c395edb05d7747be3dc7e6598251ac20f8b44fc6d85490f12efb05788ea9a`; JAR CF 8268280 SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7` (hashes.txt). `javap -p -s -c -constants net.mcreator.borninchaosv.entity.BonescallerEntity`: createAttributes inicia por Mob.createMobAttributes, depois adiciona bases explícitas (não valores efetivos):

- `MOVEMENT_SPEED` = .2
- `MAX_HEALTH` = 25
- `ARMOR` = 1
- `ATTACK_DAMAGE` = 3
- `FOLLOW_RANGE` = 16
- `STEP_HEIGHT` = .6
- `KNOCKBACK_RESISTANCE` = .2
- `ATTACK_KNOCKBACK` = .2

Callsites de `net.mcreator.borninchaosv.procedures.*Procedure.execute` observados no corpo da classe (offset por método):

- `hurt@17` → `BonescallerKoghdaSushchnostRanienaProcedure.execute`.
- `die@9` → `BonescallerPriGibieliSushchnostiProcedure.execute`.
- `baseTick@21` → `DecrepitSkeletonPriObnovlieniiTaktaSushchnostiProcedure.execute`.
- `lambda$init$0@28` → `BonescallerNaturalnoieUsloviiePoiavlieniiaSushchnostiProcedure.execute`.

Os nomes das procedures não provam seu comportamento. Não atribuir efeitos, dano, drops ou reset de modificadores a partir de seus nomes. Necessário fechar procedimentos e objetivos de IA efetivamente alcançados; o predicado de spawn natural não equivale ao caminho de criação do host. Sem promoção de certificado; NO_MUTATION / NOT_VERIFIED / NOT_TESTED.


## Complemento — projéteis e efeitos residuais (11/12/2026 UTC)

[ZIP 16475626048](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48687505343/artifacts/16475626048), SHA-256 `a884105be776f8d76b6709347aa3662cc9f37c2f53e71f58a6e622383edbf5be`, target 1.7.6 SHA-256 conferido. `javap -p -s -c -constants`.

- StaffofMagicArrows2ProjectileEntity.shoot(LivingEntity,LivingEntity) @0–22 cria AbstractArrow via registry, shooter primeiro argumento, stack null. @23–85: dx=target.x−shooter.x, dz análogo, dy=target.y+eyeHeight−1.1−projectile.y+.20000000298023224*hypot(dx,dz); shoot(DDDFF) velocidade2/inaccuracy12. @88–107 silent=true, setBaseDamage(2.5), knockback0, crit=false. @110–118 addFreshEntity ignora retorno, som em seguida. Não equivale a dano final 2.5; AbstractArrow e consumidores de projétil AA são relevantes (contrato compartilhado), não confundir com stat melee.
- onHitEntity chama AbstractArrow.onHitEntity primeiro, depois StaffofMagicArrowsProjectileKoghdaSnariadPopadaietVSushchnostProcedure.execute, sem condicionamento explícito a retorno de dano nesse override. tick chama super, depois StaffofMagicArrowsKoghdaSnariadLietitTaktProcedure.execute e descarta quando inGround. Sem consumo de munição no overload do mob. Não inferir efeito da procedure não obtida; seleção residual ampliada pelos nomes exatos. Sem certificação antecipada; NO_MUTATION.


## Complemento causal — artefato exato (11/12/2026 UTC)

[ZIP 16480050762](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48695217226/artifacts/16480050762), SHA-256 `8f3e3dccb40dae6b5698ef90df9a1ea131a6a97025fff7d1cf8cbcdacc85538d`, conferido; hashes.txt confirma JAR CF 8268280 SHA-256 `a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7`. `javap -p -s -c -constants`.

- RangedAttackGoal (classe interna própria, não assumir implementação vanilla) prioridade1, speed1.25, min=max45, radius10 (quadrado100). canUse exige target vivo; subclass canContinueToUse retorna canUse. tick@0–116 mede d² e LoS, seeTime incrementa enquanto LoS senão zera; se d²<=100 e seeTime>=5 para navegação, senão moveTo(target,1.25). LookControl 30/30. @134–256 predecrementa attackTime; zero sem LoS seta SHOOT=false e retorna, zero com LoS seta SHOOT=true e chama performRangedAttack(target,clamp(sqrt(d²)/10,.1,1)); reset floor((sqrt(d²)/10)*(max−min)+min)=45. @259–293 se negativo agenda floor(lerp(sqrt(d²)/10,min,max))=45; stop reseta target/seeTime/attackTime/SHOOT. Raio controla navegação, não é gate estrito de disparo neste corpo. O método do mob ignora float de distância e chama shoot(shooter,target).
- StaffofMagicArrows2ProjectileEntity extends AbstractArrow; produtor, velocidade2, inaccuracy12, baseDamage2.5, knockback0, no crit, owner shooter e ausência de consumo de munição no overload do mob conforme seção acima. onHitEntity após super chama StaffofMagicArrowsProjectileKoghdaSnariadPopadaietVSushchnostProcedure.execute(LevelAccessor,Entity)V @5–58: ServerLevel MAGICHIT 5 partículas no alvo y+1, dispersão .3/.4/.3, speed .1; sem segundo dano/efeito. tick procedure StaffofMagicArrowsKoghdaSnariadLietitTaktProcedure.execute(LevelAccessor,DDD)V: MAGICTRAIL uma partícula ServerLevel, dispersão0 e speed .1. Não derivar dano final 2.5 do baseDamage; integração projectile_damage depende de consumidor AA documentado, e não de ATTACK_DAMAGE melee.
- MagicDepletionMobEffect: HARMFUL; fillEffectCures(Set,MobEffectInstance)V apenas adiciona PROTECTED_BY_TOTEM, não chama super; sem override tick, modifier ou custo de mana no corpo. O uso documentado é gate hasEffect para novo summon; não interpretar nome como drenagem de recurso. Duração de instância é cooldown indireto, aplicação não garantida (retornos descartados).
- BonescallerNaturalnoieUsloviiePoiavlieniiaSushchnostiProcedure.execute(LevelAccessor,DDD)Z: BONESCALLERSPAWN, (céu y+1 && brilho<=4) ou (!céu && brilho<=0), exclui deep_dark/mushroom_fields, ((Overworld && (minecraft:is_overworld ou terralith:all_terralith_biomes)) ou soul_sand_valley). Não confundir com gates de seleção do host. NBT extra Texture, tickDeath30 remove KILLED/dropExperience. Não há hook mutador homologado nem QA físico.
- BonescallerEntity.hurt@17 chama BonescallerKoghdaSushchnostRanienaProcedure antes de recusar FALL ou DROWN; outros delegam ao Monster.hurt com float original. Reação @6–93 sem MAGIC_DEPLETION, !isOnFire e health<=maxHealth−2; @96–191 solicita DAMAGE_RESISTANCE 100 ticks amp1, MAGIC_DEPLETION 160 amp0, ambient/visible false, guard LivingEntity lado não cliente. @382–878 tenta dois BABY_SKELETON_MINION em x±2,y,z+.5 com bloco não oclusivo ou SNOW, ServerLevel MOB_SUMMONED; copia orientação quando retorno não nulo, não copia gear/marcas/owner. Goal HurtByTarget1 alertOthers, Player7 false/false; RestrictSun2 com RainP (sem chuva/trovão), AvoidEntity Wolf3 e DreadHound4 raio6 speed1/1, stroll5 .8. baseTick chama DecrepitSkeletonPriObnovlieniiTaktaSushchnostiProcedure (céu y+1, daytime, sem chuva/trovão/água/fogo, servidor igniteForSeconds5; céu+inWaterRainOrBubble clearFire). die chama super e procedure com source.getEntity: ServerPlayer advancement born_in_chaos_v1:junior_summoner, award dos critérios restantes. N2 do produtor/perfil; sem presunção de dano final ou execução física. NO_MUTATION.
