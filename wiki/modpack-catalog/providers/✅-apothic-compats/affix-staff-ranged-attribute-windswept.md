# Affix Staff Ranged Attribute Windswept

**Estado:** ✅ contrato técnico estático de fonte — perfil stock; ancient condicional, sem QA ou paridade binária.

## Identidade e versão

Apothic Compats 0.2.4.2, SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75, CF8483936, fonte ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4; MC1.21.1 / NeoForge21.1.250 / Java21, Apotheosis8.8.0, AA2.10.1, Malum1.8.2. Ancient Reforging ausente. [Evidência Staff](EVIDENCE-MALUM-STAFF-1.8.2.md).

## `apothic_compats:staff/ranged/attribute/windswept`

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/staff/ranged/attribute/windswept.json), blob `3e326e5305dc6b41e33b5d39ad1b1b02c951733a`; codec `apotheosis:attribute`, atributo `minecraft:generic.movement_speed`, operação `add_multiplied_total`.

Categorias `["apothic_compats:staff"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"}]`; definição `{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Magnitude |
|---|---|
| apotheosis:common | 0.15–0.25 (passo 0.01) |
| apotheosis:uncommon | 0.15–0.3 (passo 0.01) |
| apotheosis:rare | 0.15–0.3 (passo 0.01) |
| apotheosis:epic | 0.15–0.35 (passo 0.01) |
| apotheosis:mythic | 0.2–0.4 (passo 0.01) |

## `apothic_compats:staff/ranged/attribute/ancient/windswept`

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/staff/ranged/attribute/ancient/windswept.json), blob `4b1d8c7bc8e46884c4cc5a64a46ce8c6a9cbe8c7`; codec `apotheosis:attribute`, atributo `minecraft:generic.movement_speed`, operação `add_multiplied_total`.

Categorias `["apothic_compats:staff"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`; definição `{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Magnitude |
|---|---|
| ancientreforging:ancient | 0.4–0.8 (passo 0.01) |

## Execução, efeito, parâmetros e targeting

Categoria staff: AbstractStaffItem MAINHAND prioridade1000, gate Malum; subcaminho ranged não constitui categoria distinta. [AttributeAffix](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AttributeAffix.java) blob c5740cb1f25040d9b941cc4a6a47d10318997dba: canApplyTo categoria/raridade, exclui NONE; addModifiers via StackAttributeModifiersEvent usa cat.getSlots, inst.makeUniqueId, valor L e operação, não dano independente. ADD_VALUE soma, ADD_MULTIPLIED_BASE sobre base após soma, ADD_MULTIPLIED_TOTAL sobre total; clamp nativo. StepFunction Placebo9.9.2 N=round((max−min)/step), m=min+int(N×(L+.5/N))×step, default .01, normal L [0,1), persistido até2. Pesos relativos.

MOVEMENT_SPEED base registro .7/jogador .1, faixa [0,1024] conforme [contrato nativo](affix-curios-attribute-windswept.md). ADD_MULTIPLIED_TOTAL escala estágio multiplicativo, não velocidade absoluta em blocos/s; movimento, sprint, status, colisão e uso de item sob host. Não afeta diretamente velocidade de bolt nem charge duration.

## Custos, estado, interoperabilidade e validação

Passivo, sem mana/cast/charges/CD próprio do affix. Custos e estado nativos Staff e AFFIXES/RARITY/L; distinguir atributo atual e snapshot de lançamento. Não repetir proc, dano, custo ou dívida de charge. Prova reproduzível por git show dos JSONs, [fonte Staff](EVIDENCE-MALUM-STAFF-1.8.2.md) e consumidores 8.8.0/AA2.10.1/MC1.21.1 no dossiê nativo. SHA-1 de release, sem SHA-256, paridade binária/config efetiva/QA. Ancient condicional. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
