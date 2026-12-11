# Affix Staff Ranged Mob Effect Ivy Laced

**Estado:** ✅ contrato técnico estático de fonte — perfil stock; ancient condicional, sem QA ou paridade binária.

## Identidade e versão

Apothic Compats 0.2.4.2, SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75, CF8483936, fonte ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4; MC1.21.1 / NeoForge21.1.250 / Java21, Apotheosis8.8.0, AA2.10.1, Malum1.8.2. Ancient Reforging ausente. [Evidência Staff](EVIDENCE-MALUM-STAFF-1.8.2.md).

## `apothic_compats:staff/ranged/mob_effect/ivy_laced`

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/staff/ranged/mob_effect/ivy_laced.json), blob `69ac39ad5925283701b4e99b9d4a839decaf9369`; codec `apotheosis:mob_effect`, efeito `minecraft:poison`, target `projectile_target`, stacking=true, cap=5 (default quando omitido).

Tipos `["apothic_compats:staff"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"}]`; definição `{"affix_type":"basic_effect","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Duração ticks | Amplificador zero-based | CD ticks |
|---|---|---|---|
| apotheosis:rare | 100–160 (passo 20) | 0 | 40 |
| apotheosis:epic | 100–160 (passo 20) | 0–1 (passo 0.25) | 40 |
| apotheosis:mythic | 100–200 (passo 20) | 0–2 (passo 0.25) | 40 |

## `apothic_compats:staff/ranged/mob_effect/ancient/ivy_laced`

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/staff/ranged/mob_effect/ancient/ivy_laced.json), blob `ee5a1f68b43b8cb8b86d59a4414bb27cf56f43f0`; codec `apotheosis:mob_effect`, efeito `minecraft:poison`, target `projectile_target`, stacking=true, cap=255 (default quando omitido).

Tipos `["apothic_compats:staff"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`; definição `{"affix_type":"basic_effect","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Duração ticks | Amplificador zero-based | CD ticks |
|---|---|---|---|
| ancientreforging:ancient | 200–400 (passo 20) | 0–3 (passo 0.5) | 20 |

## Execução, targeting, parâmetros e efeitos

Categoria staff: AbstractStaffItem MAINHAND prioridade1000, gate Malum; subcaminho ranged não constitui categoria distinta. Bolts extendem ThrowableItemProjectile, não AbstractArrow; setOwner e setItem antes de addFreshEntity. [AdventureEvents 8.8.0](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/AdventureEvents.java) blob a932667f501bca3827cf58e25b01936e66f60093: EntityJoinLevelEvent HIGH, ignora apoth.generated, owner living, seleciona getUseItem, vazio→mainhand, vazio ou não isRanged→offhand, vazio retorna. Gems/affixes antes de AffixHelper.copyToProjectile; apoth.source_weapon só se conteúdo não vazio. [AffixHelper](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AffixHelper.java) blob 50ac0fa4a9fbe99f241c9b114f2703ed6f3fe3ed. releaseUsing e disparo instantâneo do staff não garantem seleção correta de arma ou snapshot. ProjectileImpactEvent consome snapshot; MobEffectAffix.onProjectileImpact exige ENTITY e alvo LivingEntity; projectile_target aplica à vítima, projectile_self ao owner LivingEntity. Sem exigir AbstractArrow ou confirmação de hurt aceito, não inferir que todo contato chega ao evento. Impact callback pode ocorrer antes dos gates fading/spawnDelay do onHitEntity.

[Dispatcher e cooldown](EVIDENCE-MOB-EFFECT-DISPATCH-8.8.0.md): applyEffect lado servidor, CD por receptor+ID; CD>0 efetivo max(1,round(base*(1−CDR receptor))), bloqueia inclusive last+C>=gameTime; após tentativa inicia CD. CD0 sem consulta/início. Stacking candidato D=max(D atual,D novo), A=min(cap,A atual+1+A novo); MobEffectInstance.update e callbacks podem preservar efeito mais forte. Caso contrário addEffect, sem garantia de aceitação. StepFunction Placebo9.9.2 N=round((max−min)/step), m=min+int(N×(L+.5/N))×step, default .01, getInt trunca; L normal [0,1), persistido até2. Pesos relativos.

PoisonStatusEffect MC1.21.1: I=25>>A (shift int Java), duração restante%I==0 ou todo tick quando I<=0; HP>1 antes de solicitar 1 HP via magic(), sem owner explícito. D finita sem refresh, floor(D/I) oportunidades se I>0, D senão; não garante piso final com outros modificadores. [Contrato nativo](affix-potato-cannon-mob-effect-ivy-laced.md).

## Custos, persistência, integração e validação

Sem mana/cast/charges próprias; CD/duração conforme dados, staff mantém desgaste e carga nativos. AFFIXES/RARITY/L, snapshot do projétil, efeito e cooldown sob autoridade host; autoria do VOODOO pertence ao bolt/owner e não ao status. Não repetir aplicação, custos ou snapshot. JSONs e source pinados (git show), [Staff](EVIDENCE-MALUM-STAFF-1.8.2.md), consumidores 8.8.0/AA2.10.1. SHA-1 release, sem SHA-256, paridade binária/config efetiva/QA. Ancient condicional. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
