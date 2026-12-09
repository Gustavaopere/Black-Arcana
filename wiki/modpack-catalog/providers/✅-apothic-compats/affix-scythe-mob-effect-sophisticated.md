# Affix Scythe Mob Effect Sophisticated

**Estado:** ⚠️ candidato a contrato estático de fonte; publicação ledger pendente. NO_MUTATION; QA não executado.

## Identidade e versão

Apothic Compats 0.2.4.2, SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75, CF8483936, fonte 0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4; MC1.21.1 / NeoForge21.1.250 / Java21, Apotheosis8.8.0, AA2.10.1, Malum1.8.2. Ancient Reforging ausente na modlist pinada. [Evidência Malum](EVIDENCE-MALUM-SCYTHE-1.8.2.md).

## Perfis declarados

### apothic_compats:scythe/mob_effect/sophisticated

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/scythe/mob_effect/sophisticated.json), blob `6888985b7f2131f299e78f0dac4f8db7d116bcd6`; codec apotheosis:mob_effect; efeito `apothic_attributes:knowledge`, target `attack_self`, stacking true, cap 3.

Categorias `["apothic_compats:scythe"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"}]`; definição `{"affix_type":"basic_effect","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Duração ticks | Amplificador (zero-based) | CD base ticks |
|---|---:|---:|---:|
| apotheosis:uncommon | 400–600 (passo 20) | 0 | 400 |
| apotheosis:rare | 400–800 (passo 20) | 0 | 400 |
| apotheosis:epic | 400–800 (passo 20) | 0–1 (passo 0.25) | 400 |
| apotheosis:mythic | 400–1000 (passo 20) | 0–2 (passo 0.25) | 400 |

### apothic_compats:scythe/mob_effect/ancient/sophisticated

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/scythe/mob_effect/ancient/sophisticated.json), blob `e85c69c5254d3924a45c1423f13d40c00531156a`; codec apotheosis:mob_effect; efeito `apothic_attributes:knowledge`, target `attack_self`, stacking true, cap omitido (default codec).

Categorias `["apothic_compats:scythe"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`; definição `{"affix_type":"basic_effect","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Duração ticks | Amplificador (zero-based) | CD base ticks |
|---|---:|---:|---:|
| ancientreforging:ancient | 600–1500 (passo 20) | 0–3 (passo 0.5) | 600 |

## Execução, efeito, targeting e parâmetros

Categoria scythe MalumScytheItem MAINHAND; [dispatcher nativo](EVIDENCE-MOB-EFFECT-DISPATCH-8.8.0.md): EnchantmentHelperMixin TAIL doPostAttackEffectsWithItemSource, source.getEntity LivingEntity, todos slots user, gems antes de affixes, i-frame temporário. MobEffectAffix.doPostAttack aplica ao user vivo (não exige alvo LivingEntity nesse ramo); não presumir dispatch de todo hurt Malum, sem RNG próprio. [Contrato consumidor 8.8.0 e fontes específicas](../✅-apotheosis/affixes/melee/mob_effect/sophisticated.md). AA 2.10.1 KnowledgeEffect, EXPERIENCE_GAINED ADD_MULTIPLIED_TOTAL K*(A+1), ALConfig.knowledgeMultiplier default4 range1–1024. Atributo base1 clamp [0,1000], isolado 1+K*(A+1), A0→5x, A1→9x, A3→17x, A8→37x. AttributeEvents BlockDropsEvent breaker LivingEntity e LivingExperienceDropEvent attacking player não nulo HIGH: XP anterior×atributo convertido int. Não gera XP ao acertar, não multiplica todas fontes. Status knowledge compartilhado entre Omniscient/Sophisticated, CD por ID separado. Exclusividade de geração conforme JSON não impede dispatch de itens já existentes.

StepFunction Placebo9.9.2 N=round((max-min)/step), m=min+int(N×(L+.5/N))×step, default .01, getInt trunca, L normal [0,1), persistido até2. Pesos relativos, não chance absoluta. CD por receptor e ID, efetivo max(1,round(base×(1-CDR receptor))) quando base>0, last+C>=gameTime; inicia após tentativa de aplicar; CD0 não consulta/inicia. Stacking candidato D=max(antiga,nova), A=min(cap,antigo+1+novo), update pode manter efeito mais forte; não teto absoluto de efeito ativo. addEffect/merge nativo; sem source explícito na aplicação.

## Custos, estado, interoperabilidade e validação

Não há mana, charges ou cast próprio; custos da arma nativos, AFFIXES/RARITY/L da stack, estado efeito/CD por receptor. [Evidência Malum](EVIDENCE-MALUM-SCYTHE-1.8.2.md) delimita melee/sweep/Rebound, autoria e snapshot. Não duplicar proc, XP, custos ou modificadores. Dados/consumidores de source pinado e SHA-1 release; sem paridade binária, config efetiva ou QA. Ancient condicional. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
