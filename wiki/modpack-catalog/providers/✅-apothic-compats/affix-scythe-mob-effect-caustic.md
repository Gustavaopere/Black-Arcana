# Affix Scythe Mob Effect Caustic

**Estado:** ✅ contrato técnico estático de fonte — perfil stock; ancient condicional, sem QA ou paridade binária.

## Identidade e versão

Apothic Compats 0.2.4.2, SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75, CF8483936, fonte 0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4; MC1.21.1 / NeoForge21.1.250 / Java21, Apotheosis8.8.0, AA2.10.1, Malum1.8.2. Ancient Reforging ausente na modlist pinada. [Evidência Malum](EVIDENCE-MALUM-SCYTHE-1.8.2.md).

## Perfis declarados

### apothic_compats:scythe/mob_effect/caustic

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/scythe/mob_effect/caustic.json), blob `7c1b3de618e63ac54e2297f2bf4b556bff1bdee5`; codec apotheosis:mob_effect.

Categorias `["apothic_compats:scythe"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"}]`; definição `{"affix_type":"basic_effect","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`. Efeito `apothic_attributes:sundering`, target `attack_target`, stacking true, cap 3.

| Raridade | Duração ticks | Amplificador (zero-based) | CD base ticks |
|---|---:|---:|---:|
| apotheosis:rare | 100–180 (passo 20) | 0 | 60 |
| apotheosis:epic | 100–200 (passo 20) | 0–1 (passo 0.125) | 60 |
| apotheosis:mythic | 200–400 (passo 20) | 0–1 (passo 0.25) | 60 |

### apothic_compats:scythe/mob_effect/ancient/caustic

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/scythe/mob_effect/ancient/caustic.json), blob `b1e7b472dbacf7d891d3ef5af260e0dd7b9d62ec`; codec apotheosis:mob_effect.

Categorias `["apothic_compats:scythe"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`; definição `{"affix_type":"basic_effect","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`. Efeito `apothic_attributes:sundering`, target `attack_target`, stacking true, cap omitido (default codec).

| Raridade | Duração ticks | Amplificador (zero-based) | CD base ticks |
|---|---:|---:|---:|
| ancientreforging:ancient | 400–800 (passo 20) | 0–2 (passo 0.5) | 150 |

## Execução, efeito, targeting e parâmetros

Categoria Scythe MalumScytheItem MAINHAND, raridades conforme dados. [Dispatcher nativo](EVIDENCE-MOB-EFFECT-DISPATCH-8.8.0.md): EnchantmentHelperMixin TAIL doPostAttackEffectsWithItemSource, source.getEntity LivingEntity, todos slots user, gems antes de affixes, i-frame temporário no dispatch. MobEffectAffix.doPostAttack exige alvo LivingEntity para attack_target, receptor alvo; sem RNG próprio. Não exigir classe de projétil nem presumir dispatch de todo hurt Malum. [Sundering AA2.10.1 e consumidor](../✅-apotheosis/affixes/melee/mob_effect/caustic.md): sem DoT próprio; LivingEntityMixin getDamageAfterMagicAbsorb no ramo não bypass de efeitos/resistência, R resistência (−1 ausente), D entrada após armadura, valor D*(1−.2*(R+1))+D*.2*(A+1), Math.max(valor,0), atualiza container se valor>=newDamage. Proteção de encantamento, absorção, outros eventos continuam. Não converter em dano final fixo.

StepFunction Placebo9.9.2 N=round((max-min)/step), m=min+int(N×(L+.5/N))×step, default .01, getInt trunca, L normal [0,1), persistido até2. Pesos relativos, não chance absoluta. CD por receptor e ID, efetivo max(1,round(base×(1-CDR receptor))) quando base>0, last+C>=gameTime; inicia após tentativa de aplicar; CD0 não consulta/inicia. Stacking candidato D=max(antiga,nova), A=min(cap,antigo+1+novo), update pode manter efeito mais forte; não teto absoluto do efeito ativo.

## Custos, estado, interoperabilidade e validação

Não há mana, charges ou cast próprio; custos do ataque/arma nativos, AFFIXES/RARITY/L da stack. [Evidência Malum](EVIDENCE-MALUM-SCYTHE-1.8.2.md) delimita melee/sweep/Rebound, autoria e snapshot. Estado de efeito e CD por receptor no host; não duplicar proc ou alterar duração via segundo sistema. Dados e condições pinados, SHA-1 release, sem paridade binária, config efetiva ou QA. Ancient condicional. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
