# Affix Staff Melee Mob Effect Caustic

**Estado:** ✅ contrato técnico estático de fonte — perfil stock; ancient condicional, sem QA ou paridade binária.

## Identidade e versão

Apothic Compats 0.2.4.2, SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75, CF8483936, fonte ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4; MC1.21.1 / NeoForge21.1.250 / Java21, Apotheosis8.8.0, AA2.10.1, Malum1.8.2. Ancient Reforging ausente. [Evidência Staff](EVIDENCE-MALUM-STAFF-1.8.2.md).

## `apothic_compats:staff/melee/mob_effect/caustic`

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/staff/melee/mob_effect/caustic.json), blob `8df0e1adf44bcdddb96e6e565d736342beab6071`; codec `apotheosis:mob_effect`, efeito `apothic_attributes:sundering`, target `attack_target`, stacking=true, cap=3 (default quando omitido).

Tipos `["apothic_compats:staff"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"}]`; definição `{"affix_type":"basic_effect","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Duração ticks | Amplificador zero-based | CD ticks |
|---|---|---|---|
| apotheosis:rare | 100–180 (passo 20) | 0 | 60 |
| apotheosis:epic | 100–200 (passo 20) | 0–1 (passo 0.125) | 60 |
| apotheosis:mythic | 200–400 (passo 20) | 0–1 (passo 0.25) | 60 |

## `apothic_compats:staff/melee/mob_effect/ancient/caustic`

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/staff/melee/mob_effect/ancient/caustic.json), blob `580a5c16ccef8c29c16c31b44451b6bcc2a12349`; codec `apotheosis:mob_effect`, efeito `apothic_attributes:sundering`, target `attack_target`, stacking=true, cap=255 (default quando omitido).

Tipos `["apothic_compats:staff"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`; definição `{"affix_type":"basic_effect","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Duração ticks | Amplificador zero-based | CD ticks |
|---|---|---|---|
| ancientreforging:ancient | 400–800 (passo 20) | 0–2 (passo 0.5) | 150 |

## Execução, targeting, parâmetros e efeitos

Categoria staff: AbstractStaffItem MAINHAND prioridade1000, gate Malum; caminho melee não cria categoria distinta. [Dispatcher nativo](EVIDENCE-MOB-EFFECT-DISPATCH-8.8.0.md): EnchantmentHelperMixin TAIL doPostAttackEffectsWithItemSource, causing LivingEntity, todos slots user, gems antes de affixes; i-frame temporário. MobEffectAffix.doPostAttack aplica ao user quando attack_self ou alvo LivingEntity quando attack_target. Não exige força mínima nem RNG próprio. Não presumir que todo hurt de bolt chegue ao dispatcher ou que arma permaneça equipada; não confundir source VOODOO com ataque direto físico. applyEffect lado servidor, CD por receptor+ID; CD>0 efetivo max(1,round(base*(1−CDR receptor))), bloqueia inclusive last+C>=gameTime; após tentativa inicia CD. CD0 sem consulta/início. Stacking candidato D=max(D atual,D novo), A=min(cap,A atual+1+A novo); MobEffectInstance.update e callbacks podem preservar efeito mais forte. Caso contrário addEffect, sem garantia de aceitação. StepFunction Placebo9.9.2 N=round((max−min)/step), m=min+int(N×(L+.5/N))×step, default .01, getInt trunca; L normal [0,1), persistido até2. Pesos relativos.

Sundering AA2.10.1 não possui DoT; LivingEntityMixin getDamageAfterMagicAbsorb no ramo não bypass de resistência/efeitos, D após armadura, R resistência (−1 ausente), D'=max(D*(1−.2*(R+1))+D*.2*(A+1),0); atualiza container se D'>=newDamage. Proteção, absorção e eventos continuam. [Contrato nativo](../✅-apotheosis/affixes/melee/mob_effect/caustic.md).

## Custos, persistência, integração e validação

Sem mana/cast/charges próprias; CD e duração conforme perfil, staff mantém desgaste e carga nativos. AFFIXES/RARITY/L, efeito e cooldown sob autoridade host. Não repetir aplicação, custos, snapshot ou janela de i-frame. JSONs e source pinados (reproduzir git show), [Staff](EVIDENCE-MALUM-STAFF-1.8.2.md), consumidores 8.8.0/AA2.10.1. SHA-1 release, sem SHA-256, paridade binária/config efetiva/QA. Ancient condicional. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
