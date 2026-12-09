# Affix Staff Melee Attribute Mystic

**Estado:** ⚠️ parcial — consumidor específico Lodestone não fechado. NO_MUTATION; QA não executado.

## Identidade e versão

Apothic Compats 0.2.4.2, SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75, CF8483936, fonte ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4; MC1.21.1 / NeoForge21.1.250 / Java21, Apotheosis8.8.0, AA2.10.1, Malum1.8.2. Ancient Reforging ausente. [Evidência Staff](EVIDENCE-MALUM-STAFF-1.8.2.md).

## `apothic_compats:staff/melee/attribute/mystic`

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/staff/melee/attribute/mystic.json), blob `d3b51344a3f612dd33f91d44d0f7a5ead47b5d0a`; codec `apotheosis:attribute`, atributo `lodestone:magic_damage`, operação `add_value`.

Categorias `["apothic_compats:staff"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"}]`; definição `{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Magnitude |
|---|---|
| apotheosis:common | 1–3 (passo 0.01) |
| apotheosis:uncommon | 2–4 (passo 0.01) |
| apotheosis:rare | 3–5 (passo 0.01) |
| apotheosis:epic | 4–6 (passo 0.01) |
| apotheosis:mythic | 5–7 (passo 0.01) |

## `apothic_compats:staff/melee/attribute/ancient/mystic`

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/staff/melee/attribute/ancient/mystic.json), blob `8e5f3741e68e97152575798c3dec3f62f1e85ae8`; codec `apotheosis:attribute`, atributo `lodestone:magic_damage`, operação `add_value`.

Categorias `["apothic_compats:staff"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`; definição `{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Magnitude |
|---|---|
| ancientreforging:ancient | 6–9 (passo 0.01) |

## Execução, efeito, parâmetros e targeting

Categoria staff: AbstractStaffItem MAINHAND prioridade1000, gate Malum; subcaminho melee não constitui categoria distinta. [AttributeAffix](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AttributeAffix.java) blob c5740cb1f25040d9b941cc4a6a47d10318997dba: canApplyTo categoria/raridade, exclui NONE; addModifiers via StackAttributeModifiersEvent usa cat.getSlots, inst.makeUniqueId, valor L e operação, não dano independente. ADD_VALUE soma, ADD_MULTIPLIED_BASE sobre base após soma, ADD_MULTIPLIED_TOTAL sobre total; clamp nativo. StepFunction Placebo9.9.2 N=round((max−min)/step), m=min+int(N×(L+.5/N))×step, default .01, normal L [0,1), persistido até2. Pesos relativos.

MAGIC_DAMAGE efetivo é lido em AbstractStaffItem.shoot e produtores; se M==0, shoot retorna sem fireProjectile. Hex e UnwindingChaos usam M, Erosion .3*M; snapshot magicDamage, owner e spawnDelay, VOODOO no hit. Registro/base/clamp e possíveis modificadores adicionais Lodestone 1.8.2 não comprovados; não presumir equivalência entre regular/ancient.

## Custos, estado, interoperabilidade e validação

Passivo, sem mana/cast/charges/CD próprio. Custos e estado nativos do Staff e AFFIXES/RARITY/L; distinguir atributo atual e snapshot de lançamento. Não repetir proc, dano ou custo. Prova reproduzível por git show dos JSONs, [fonte Staff](EVIDENCE-MALUM-STAFF-1.8.2.md) e consumidores 8.8.0/AA2.10.1/MC1.21.1 no dossiê nativo. SHA-1 de release, sem SHA-256, paridade binária/config efetiva/QA. Ancient condicional. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
