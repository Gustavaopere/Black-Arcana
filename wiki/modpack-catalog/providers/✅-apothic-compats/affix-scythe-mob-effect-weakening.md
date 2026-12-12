# Affix Scythe Mob Effect Weakening

**Estado:** ✅ contrato técnico estático de fonte — perfil stock; ancient condicional, sem QA ou paridade binária.

## Identidade e versão

Apothic Compats 0.2.4.2, SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75, CF8483936, fonte 0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4; MC1.21.1 / NeoForge21.1.250 / Java21, Apotheosis8.8.0, AA2.10.1, Malum1.8.2. Ancient Reforging ausente na modlist pinada. [Evidência Malum](EVIDENCE-MALUM-SCYTHE-1.8.2.md).

## Perfis declarados

### apothic_compats:scythe/mob_effect/weakening

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/scythe/mob_effect/weakening.json), blob `b3f5e3033adb29a419aee00dc6f2d8c5b5b3d487`; codec apotheosis:mob_effect; efeito `minecraft:weakness`, target `attack_target`, stacking false, cap omitido (default codec).

Categorias `["apothic_compats:scythe"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"}]`; definição `{"affix_type":"basic_effect","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Duração ticks | Amplificador (zero-based) | CD base ticks |
|---|---:|---:|---:|
| apotheosis:uncommon | 80–140 (passo 20) | 0 | 300 |
| apotheosis:rare | 80–160 (passo 20) | 0 | 300 |
| apotheosis:epic | 80–180 (passo 20) | 0–1 (passo 0.25) | 300 |
| apotheosis:mythic | 80–200 (passo 20) | 0–2 (passo 0.125) | 300 |

### apothic_compats:scythe/mob_effect/ancient/weakening

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/scythe/mob_effect/ancient/weakening.json), blob `f4c6219cb20542d937184991addbf2352659cca7`; codec apotheosis:mob_effect; efeito `minecraft:weakness`, target `attack_target`, stacking false, cap omitido (default codec).

Categorias `["apothic_compats:scythe"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`; definição `{"affix_type":"basic_effect","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Duração ticks | Amplificador (zero-based) | CD base ticks |
|---|---:|---:|---:|
| ancientreforging:ancient | 150–450 (passo 20) | 0–3 (passo 0.25) | 150 |

## Execução, efeito, targeting e parâmetros

Categoria scythe MalumScytheItem MAINHAND; [dispatcher nativo](EVIDENCE-MOB-EFFECT-DISPATCH-8.8.0.md): EnchantmentHelperMixin TAIL doPostAttackEffectsWithItemSource, source.getEntity LivingEntity, todos slots user, gems antes de affixes, i-frame temporário. MobEffectAffix.doPostAttack aplica ao alvo se LivingEntity; não presumir dispatch de todo hurt Malum, sem RNG próprio. [Contrato consumidor 8.8.0 e fontes específicas](../✅-apotheosis/affixes/melee/mob_effect/weakening.md). Minecraft Weakness: StatusEffects ATTACK_DAMAGE ADD_VALUE -4*(A+1), mesmo ID de efeito/modificador; A0 reduz 4 pontos de atributo antes de multiplicadores/clamp, não dano final de toda magia. addEffect merge nativo não força substituir efeito mais forte.

StepFunction Placebo9.9.2 N=round((max-min)/step), m=min+int(N×(L+.5/N))×step, default .01, getInt trunca, L normal [0,1), persistido até2. Pesos relativos, não chance absoluta. CD por receptor e ID, efetivo max(1,round(base×(1-CDR receptor))) quando base>0, last+C>=gameTime; inicia após tentativa de aplicar; CD0 não consulta/inicia. Stacking candidato D=max(antiga,nova), A=min(cap,antigo+1+novo), update pode manter efeito mais forte; não teto absoluto de efeito ativo. addEffect/merge nativo; sem source explícito na aplicação.

## Custos, estado, interoperabilidade e validação

Não há mana, charges ou cast próprio; custos da arma nativos, AFFIXES/RARITY/L da stack, estado efeito/CD por receptor. [Evidência Malum](EVIDENCE-MALUM-SCYTHE-1.8.2.md) delimita melee/sweep/Rebound, autoria e snapshot. Não duplicar proc, XP, custos ou modificadores. Dados/consumidores de source pinado e SHA-1 release; sem paridade binária, config efetiva ou QA. Ancient condicional. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
