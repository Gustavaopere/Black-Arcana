# Affix Staff Melee Attribute Lacerating

**Estado:** ⚠️ candidato a contrato estático de fonte; publicação ledger pendente. NO_MUTATION; QA não executado.

## Identidade e versão

Apothic Compats 0.2.4.2, SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75, CF8483936, fonte ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4; MC1.21.1 / NeoForge21.1.250 / Java21, Apotheosis8.8.0, AA2.10.1, Malum1.8.2. Ancient Reforging ausente. [Evidência Staff](EVIDENCE-MALUM-STAFF-1.8.2.md).

## `apothic_compats:staff/melee/attribute/lacerating`

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/staff/melee/attribute/lacerating.json), blob `025fd30a75f94528e417f089221e40c79c525e76`; codec `apotheosis:attribute`, atributo `apothic_attributes:crit_damage`, operação `add_value`.

Categorias `["apothic_compats:staff"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"}]`; definição `{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Magnitude |
|---|---|
| apotheosis:common | 0.1–0.2 (passo 0.01) |
| apotheosis:uncommon | 0.1–0.2 (passo 0.01) |
| apotheosis:rare | 0.15–0.25 (passo 0.01) |
| apotheosis:epic | 0.15–0.25 (passo 0.01) |
| apotheosis:mythic | 0.25–0.4 (passo 0.01) |

## `apothic_compats:staff/melee/attribute/ancient/lacerating`

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/staff/melee/attribute/ancient/lacerating.json), blob `21b256fa760d6bbf3260f26dd551b062d4fceae6`; codec `apotheosis:attribute`, atributo `apothic_attributes:crit_damage`, operação `add_value`.

Categorias `["apothic_compats:staff"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`; definição `{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Magnitude |
|---|---|
| ancientreforging:ancient | 0.5–0.8 (passo 0.01) |

## Execução, efeito, parâmetros e targeting

Categoria staff: AbstractStaffItem MAINHAND prioridade1000, gate Malum; subcaminho melee não constitui categoria distinta. [AttributeAffix](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AttributeAffix.java) blob c5740cb1f25040d9b941cc4a6a47d10318997dba: canApplyTo categoria/raridade, exclui NONE; addModifiers via StackAttributeModifiersEvent usa cat.getSlots, inst.makeUniqueId, valor L e operação, não dano independente. ADD_VALUE soma, ADD_MULTIPLIED_BASE sobre base após soma, ADD_MULTIPLIED_TOTAL sobre total; clamp nativo. StepFunction Placebo9.9.2 N=round((max−min)/step), m=min+int(N×(L+.5/N))×step, default .01, normal L [0,1), persistido até2. Pesos relativos.

CRIT_DAMAGE base1.5 [1,100]. [Críticos AA](../✅-apotheosis/MELEE-ATTRIBUTE-AFFIXES-8.8.0.md#críticos): apothCriticalStrike HIGH lê source.getEntity LivingEntity e atributos atuais; rejeita cannot_critically_strike, não exige directEntity físico; D=D0+Σ D0*(K_i−1), K_i+1=.85*K_i, C decrementa 1 por iteração enquanto nextFloat<=C e K>1. CriticalHitEvent HIGH usa max(event multiplier,K) somente se vanillaCritical; não força crítico de queda. Bolt VOODOO causing owner vivo pode passar gate se tags permitirem; não garantir dano aceito.

## Custos, estado, interoperabilidade e validação

Passivo, sem mana/cast/charges/CD próprio. Custos e estado nativos do Staff e AFFIXES/RARITY/L; distinguir magnitude de atributo atual e snapshot de lançamento. Não repetir proc, dano ou custo. Prova reproduzível por git show dos JSONs e [fonte Staff](EVIDENCE-MALUM-STAFF-1.8.2.md), consumidores 8.8.0/AA2.10.1 e MC1.21.1 no dossiê nativo. SHA-1 de release, sem SHA-256 ou paridade binária/config efetiva/QA. Ancient condicional. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
