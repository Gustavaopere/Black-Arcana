# Affix Staff Ranged Mob Effect Grievous

**Estado:** ⚠️ candidato a contrato estático de fonte; publicação ledger pendente. NO_MUTATION; QA não executado.

## Identidade e versão

Apothic Compats 0.2.4.2, SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75, CF8483936, fonte ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4; MC1.21.1 / NeoForge21.1.250 / Java21, Apotheosis8.8.0, AA2.10.1, Malum1.8.2. Ancient Reforging ausente. [Evidência Staff](EVIDENCE-MALUM-STAFF-1.8.2.md).

## `apothic_compats:staff/ranged/mob_effect/grievous`

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/staff/ranged/mob_effect/grievous.json), blob `475b56f16c8d9001cc07b4f4e8eacef8e7f15676`; codec `apotheosis:mob_effect`, efeito `apothic_attributes:grievous`, target `projectile_target`, stacking=false, cap=255 (default quando omitido).

Tipos `["apothic_compats:staff"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"}]`; definição `{"affix_type":"basic_effect","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Duração ticks | Amplificador zero-based | CD ticks |
|---|---|---|---|
| apotheosis:uncommon | 200 | 0 | 500 |
| apotheosis:rare | 200–300 (passo 20) | 0 | 500 |
| apotheosis:epic | 200–300 (passo 20) | 0–1 (passo 0.25) | 400 |
| apotheosis:mythic | 200–300 (passo 20) | 0–2 (passo 0.25) | 400 |

## `apothic_compats:staff/ranged/mob_effect/ancient/grievous`

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/staff/ranged/mob_effect/ancient/grievous.json), blob `9f0d23f14d6612c7fd5bd19654dec1a47dcbfd76`; codec `apotheosis:mob_effect`, efeito `apothic_attributes:grievous`, target `projectile_target`, stacking=false, cap=255 (default quando omitido).

Tipos `["apothic_compats:staff"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`; definição `{"affix_type":"basic_effect","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Duração ticks | Amplificador zero-based | CD ticks |
|---|---|---|---|
| ancientreforging:ancient | 400–600 (passo 20) | 0–3 (passo 0.5) | 200 |

## Execução, targeting, parâmetros e efeitos

Categoria staff: AbstractStaffItem MAINHAND prioridade1000, gate Malum; subcaminho ranged não constitui categoria distinta. Bolts extendem ThrowableItemProjectile, não AbstractArrow; setOwner e setItem antes de addFreshEntity. [AdventureEvents 8.8.0](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/AdventureEvents.java) blob a932667f501bca3827cf58e25b01936e66f60093: EntityJoinLevelEvent HIGH, ignora apoth.generated, owner living, seleciona getUseItem, vazio→mainhand, vazio ou não isRanged→offhand, vazio retorna. Gems/affixes antes de AffixHelper.copyToProjectile; apoth.source_weapon só se conteúdo não vazio. [AffixHelper](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AffixHelper.java) blob 50ac0fa4a9fbe99f241c9b114f2703ed6f3fe3ed. releaseUsing e disparo instantâneo do staff não garantem seleção correta de arma ou snapshot. ProjectileImpactEvent consome snapshot; MobEffectAffix.onProjectileImpact exige ENTITY e alvo LivingEntity; projectile_target aplica à vítima, projectile_self ao owner LivingEntity. Sem exigir AbstractArrow ou confirmação de hurt aceito, não inferir que todo contato chega ao evento. Impact callback pode ocorrer antes dos gates fading/spawnDelay do onHitEntity.

[Dispatcher e cooldown](EVIDENCE-MOB-EFFECT-DISPATCH-8.8.0.md): applyEffect lado servidor, CD por receptor+ID; CD>0 efetivo max(1,round(base*(1−CDR receptor))), bloqueia inclusive last+C>=gameTime; após tentativa inicia CD. CD0 sem consulta/início. Stacking candidato D=max(D atual,D novo), A=min(cap,A atual+1+A novo); MobEffectInstance.update e callbacks podem preservar efeito mais forte. Caso contrário addEffect, sem garantia de aceitação. StepFunction Placebo9.9.2 N=round((max−min)/step), m=min+int(N×(L+.5/N))×step, default .01, getInt trunca; L normal [0,1), persistido até2. Pesos relativos.

GrievousEffect AA2.10.1: HEALING_RECEIVED ADD_VALUE −.4*(A+1), base1 [0,1000]. AttributeEvents.heal HIGH multiplica cura pelo atributo e cancela<=0; não intercepta universalmente setHealth. [Contrato nativo](affix-potato-cannon-mob-effect-grievous.md).

## Custos, persistência, integração e validação

Sem mana/cast/charges próprias; CD/duração conforme dados, staff mantém desgaste e carga nativos. AFFIXES/RARITY/L, snapshot do projétil, efeito e cooldown sob autoridade host; autoria do VOODOO pertence ao bolt/owner e não ao status. Não repetir aplicação, custos ou snapshot. JSONs e source pinados (git show), [Staff](EVIDENCE-MALUM-STAFF-1.8.2.md), consumidores 8.8.0/AA2.10.1. SHA-1 release, sem SHA-256, paridade binária/config efetiva/QA. Ancient condicional. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
