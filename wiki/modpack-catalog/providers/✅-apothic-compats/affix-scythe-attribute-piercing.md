# Affix Scythe Attribute Piercing

**Estado:** ✅ contrato técnico estático de fonte — perfil stock; ancient condicional, sem QA ou paridade binária.

## Identidade e versão

Apothic Compats 0.2.4.2, SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75, CF8483936, fonte 0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4; MC1.21.1 / NeoForge21.1.250 / Java21, Apotheosis8.8.0, AA2.10.1, Malum1.8.2. Ancient Reforging ausente na modlist pinada. [Evidência Malum](EVIDENCE-MALUM-SCYTHE-1.8.2.md).

## Perfis declarados

### apothic_compats:scythe/attribute/piercing

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/scythe/attribute/piercing.json), blob `1e789c4f22a8dc08cf99b6ac0d8f7cee3d84a4de`; codec apotheosis:attribute; atributo `apothic_attributes:armor_pierce`, operação `add_value`.

Categorias `["apothic_compats:scythe"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"}]`; definição `{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Magnitude |
|---|---:|
| apotheosis:common | 2–4 (passo 0.25) |
| apotheosis:uncommon | 2–4 (passo 0.25) |
| apotheosis:rare | 4–8 (passo 0.25) |
| apotheosis:epic | 5–10 (passo 0.25) |
| apotheosis:mythic | 5–12 (passo 0.25) |

### apothic_compats:scythe/attribute/ancient/piercing

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/scythe/attribute/ancient/piercing.json), blob `50b885acb792a15e68757c1cf3091a7809f29a3d`; codec apotheosis:attribute; atributo `apothic_attributes:armor_pierce`, operação `add_value`.

Categorias `["apothic_compats:scythe"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`; definição `{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Magnitude |
|---|---:|
| ancientreforging:ancient | 10–24 (passo 0.25) |

## Execução, efeito, parâmetros, targeting

[AttributeAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AttributeAffix.java), blob c5740cb1f25040d9b941cc4a6a47d10318997dba; canApplyTo categoria/raridade; addModifiers via StackAttributeModifiersEvent usa slot da categoria, ID inst.makeUniqueId(), valor StepFunction e operação; categoria scythe MalumScytheItem MAINHAND. Atributo no portador, não ataque independente. ADD_VALUE soma antes de ADD_MULTIPLIED_BASE; ADD_MULTIPLIED_BASE acrescenta fração do valor após aditivos; ADD_MULTIPLIED_TOTAL multiplica composto por (1+m), clamp nativo. StepFunction Placebo9.9.2 N=round((max-min)/step), m=min+int(N×(L+.5/N))×step, default .01, L normal [0,1), persistido até2. Pesos relativos, não chance absoluta.

ARMOR_PIERCE base0 [0,1000], [§ Penetração](../✅-apotheosis/MELEE-ATTRIBUTE-AFFIXES-8.8.0.md#penetração): CombatRulesMixin→ALCombatRules.getDamageAfterArmor, source.getEntity() LivingEntity, atributo atual. Após shred, P>.001 subtrai P×(1−resistência bypass), default resistência min(.02×toughness,.6). A'≤0: D'=D+negativeArmorFactor×(−A')×D (default .015); positiva default a/(a+A'), a=10 se D<20, senão10+(D−20)/2; custom config e proteção separada. Não altera armadura permanentemente, não se aplica a bypasses_armor. Rebound pode consumir via owner atual e stack temporária, não afirmar sucesso universal.

## Custos, estado, interoperabilidade, validação

Afixo passivo, sem mana, cooldown, charge, projétil ou AOE próprio; custos nativos, AFFIXES/RARITY/L da stack. [Evidência Malum](EVIDENCE-MALUM-SCYTHE-1.8.2.md) delimita melee, sweep e Rebound, autoria e snapshot; [dossiê consumidor](../✅-apotheosis/MELEE-ATTRIBUTE-AFFIXES-8.8.0.md) fixa AA, MC e NeoForge. Não duplicar dano, cura, aplicação ou custos. Dados e condições de source pinado e SHA-1 de release; sem paridade binária, config efetiva ou QA. Ancient somente com dependências; NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
