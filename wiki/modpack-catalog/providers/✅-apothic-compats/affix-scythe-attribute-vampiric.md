# Affix Scythe Attribute Vampiric

**Estado:** ⚠️ candidato a contrato estático de fonte; publicação ledger pendente. NO_MUTATION; QA não executado.

## Identidade e versão

Apothic Compats 0.2.4.2, SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75, CF8483936, fonte 0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4; MC1.21.1 / NeoForge21.1.250 / Java21, Apotheosis8.8.0, AA2.10.1, Malum1.8.2. Ancient Reforging ausente na modlist pinada. [Evidência Malum](EVIDENCE-MALUM-SCYTHE-1.8.2.md).

## Perfis declarados

### apothic_compats:scythe/attribute/vampiric

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/scythe/attribute/vampiric.json), blob `f8eb047213acc8517ba6de3312582545c2caf740`; codec apotheosis:attribute; atributo `apothic_attributes:life_steal`, operação `add_value`.

Categorias `["apothic_compats:scythe"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"}]`; definição `{"affix_type":"stat","exclusive_set":["apothic_compats:scythe/attribute/berserking"],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Magnitude |
|---|---:|
| apotheosis:common | 0.15–0.2 (passo 0.01) |
| apotheosis:uncommon | 0.15–0.2 (passo 0.01) |
| apotheosis:rare | 0.15–0.25 (passo 0.01) |
| apotheosis:epic | 0.15–0.3 (passo 0.01) |
| apotheosis:mythic | 0.25–0.4 (passo 0.01) |

### apothic_compats:scythe/attribute/ancient/vampiric

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/scythe/attribute/ancient/vampiric.json), blob `eee658d06e04e9e50bc8a35a0a5dceb4c16a30e2`; codec apotheosis:attribute; atributo `apothic_attributes:life_steal`, operação `add_value`.

Categorias `["apothic_compats:scythe"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`; definição `{"affix_type":"stat","exclusive_set":["apothic_compats:scythe/attribute/berserking"],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Magnitude |
|---|---:|
| ancientreforging:ancient | 0.5–0.8 (passo 0.01) |

## Execução, efeito, parâmetros, targeting

[AttributeAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AttributeAffix.java), blob c5740cb1f25040d9b941cc4a6a47d10318997dba; canApplyTo categoria/raridade; addModifiers via StackAttributeModifiersEvent usa slot da categoria, ID inst.makeUniqueId(), valor StepFunction e operação; categoria scythe MalumScytheItem MAINHAND. Atributo no portador, não ataque independente. ADD_VALUE soma antes de ADD_MULTIPLIED_BASE; ADD_MULTIPLIED_BASE acrescenta fração do valor após aditivos; ADD_MULTIPLIED_TOTAL multiplica composto por (1+m), clamp nativo. StepFunction Placebo9.9.2 N=round((max-min)/step), m=min+int(N×(L+.5/N))×step, default .01, L normal [0,1), persistido até2. Pesos relativos, não chance absoluta.

LIFE_STEAL base0 [0,10]; [§ Cura e absorção](../✅-apotheosis/MELEE-ATTRIBUTE-AFFIXES-8.8.0.md#cura-e-absorção): LivingDamageEvent.Post, directEntity LivingEntity e físico, q=min(post.newDamage,PRE_DAMAGE_HEALTH), se Ls>.001 solicita heal(q×Ls). LivingHealEvent HIGH HEALING_RECEIVED multiplica, cancela<=0; clamp HP e não revive. Rebound direct projétil não passa gate, ainda que físico; melee/sweep com source direto físico podem passar. Não converte dano bruto nem garante HP efetivo.

## Custos, estado, interoperabilidade, validação

Afixo passivo, sem mana, cooldown, charge, projétil ou AOE próprio; custos nativos, AFFIXES/RARITY/L da stack. [Evidência Malum](EVIDENCE-MALUM-SCYTHE-1.8.2.md) delimita melee, sweep e Rebound, autoria e snapshot; [dossiê consumidor](../✅-apotheosis/MELEE-ATTRIBUTE-AFFIXES-8.8.0.md) fixa AA, MC e NeoForge. Não duplicar dano, cura, aplicação ou custos. Dados e condições de source pinado e SHA-1 de release; sem paridade binária, config efetiva ou QA. Ancient somente com dependências; NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
