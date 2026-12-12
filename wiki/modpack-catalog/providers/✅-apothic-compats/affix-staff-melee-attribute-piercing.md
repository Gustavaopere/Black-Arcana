# Affix Staff Melee Attribute Piercing

**Estado:** ✅ contrato técnico estático de fonte — perfil stock; ancient condicional, sem QA ou paridade binária.

## Identidade e versão

Apothic Compats 0.2.4.2, SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75, CF8483936, fonte ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4; MC1.21.1 / NeoForge21.1.250 / Java21, Apotheosis8.8.0, AA2.10.1, Malum1.8.2. Ancient Reforging ausente. [Evidência Staff](EVIDENCE-MALUM-STAFF-1.8.2.md).

## `apothic_compats:staff/melee/attribute/piercing`

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/staff/melee/attribute/piercing.json), blob `38cca74d83aab9f2c019b4cb57a3fa81b2691594`; codec `apotheosis:attribute`, atributo `apothic_attributes:armor_pierce`, operação `add_value`.

Categorias `["apothic_compats:staff"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"}]`; definição `{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Magnitude |
|---|---|
| apotheosis:common | 2–4 (passo 0.25) |
| apotheosis:uncommon | 2–4 (passo 0.25) |
| apotheosis:rare | 4–8 (passo 0.25) |
| apotheosis:epic | 5–10 (passo 0.25) |
| apotheosis:mythic | 5–12 (passo 0.25) |

## `apothic_compats:staff/melee/attribute/ancient/piercing`

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/staff/melee/attribute/ancient/piercing.json), blob `fd919233266f6cf91ab056c2b3ec357b56e7d9f3`; codec `apotheosis:attribute`, atributo `apothic_attributes:armor_pierce`, operação `add_value`.

Categorias `["apothic_compats:staff"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`; definição `{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Magnitude |
|---|---|
| ancientreforging:ancient | 10–24 (passo 0.25) |

## Execução, efeito, parâmetros e targeting

Categoria staff: AbstractStaffItem MAINHAND prioridade1000, gate Malum; subcaminho melee não constitui categoria distinta. [AttributeAffix](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AttributeAffix.java) blob c5740cb1f25040d9b941cc4a6a47d10318997dba: canApplyTo categoria/raridade, exclui NONE; addModifiers via StackAttributeModifiersEvent usa cat.getSlots, inst.makeUniqueId, valor L e operação, não dano independente. ADD_VALUE soma, ADD_MULTIPLIED_BASE sobre base após soma, ADD_MULTIPLIED_TOTAL sobre total; clamp nativo. StepFunction Placebo9.9.2 N=round((max−min)/step), m=min+int(N×(L+.5/N))×step, default .01, normal L [0,1), persistido até2. Pesos relativos.

ARMOR_PIERCE base0 [0,1000]. [Penetração AA](../✅-apotheosis/MELEE-ATTRIBUTE-AFFIXES-8.8.0.md#penetração): CombatRulesMixin→ALCombatRules.getDamageAfterArmor usa source.getEntity LivingEntity, atributo atual. Após shred, P>.001 subtrai P×(1−bypass resistance), default min(.02*toughness,.6). A'<=0: D'=D+.015*(-A')*D por default; positiva default a/(a+A'), a=10 se D<20, senão10+(D−20)/2. Config e proteção separadas. Não altera armadura permanentemente, não aplica a bypasses_armor. Bolt VOODOO owner vivo pode consumir se rota armor elegível, sem inferir dano final.

## Custos, estado, interoperabilidade e validação

Passivo, sem mana/cast/charges/CD próprio. Custos e estado nativos do Staff e AFFIXES/RARITY/L; distinguir atributo atual e snapshot de lançamento. Não repetir proc, dano ou custo. Prova reproduzível por git show dos JSONs, [fonte Staff](EVIDENCE-MALUM-STAFF-1.8.2.md) e consumidores 8.8.0/AA2.10.1/MC1.21.1 no dossiê nativo. SHA-1 de release, sem SHA-256, paridade binária/config efetiva/QA. Ancient condicional. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
