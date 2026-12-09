# Affix Staff Ranged Attribute Agile

**Estado:** ⚠️ candidato a contrato estático de fonte; publicação ledger pendente. NO_MUTATION; QA não executado.

## Identidade e versão

Apothic Compats 0.2.4.2, SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75, CF8483936, fonte ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4; MC1.21.1 / NeoForge21.1.250 / Java21, Apotheosis8.8.0, AA2.10.1, Malum1.8.2. Ancient Reforging ausente. [Evidência Staff](EVIDENCE-MALUM-STAFF-1.8.2.md).

## `apothic_compats:staff/ranged/attribute/agile`

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/staff/ranged/attribute/agile.json), blob `8154af3bde66860a53ae14860fc5fa7649c956be`; codec `apotheosis:attribute`, atributo `malum:charge_duration`, operação `add_multiplied_total`.

Categorias `["apothic_compats:staff"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"}]`; definição `{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Magnitude |
|---|---|
| apotheosis:common | -0.15–-0.2 (passo -0.01) |
| apotheosis:uncommon | -0.2–-0.25 (passo -0.01) |
| apotheosis:rare | -0.3–-0.35 (passo -0.01) |
| apotheosis:epic | -0.4–-0.45 (passo -0.01) |
| apotheosis:mythic | -0.5–-0.55 (passo -0.01) |

## `apothic_compats:staff/ranged/attribute/ancient/agile`

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/staff/ranged/attribute/ancient/agile.json), blob `dbf72a0facdf50375f002d5b32abbb5b005f34d3`; codec `apotheosis:attribute`, atributo `malum:charge_duration`, operação `add_multiplied_total`.

Categorias `["apothic_compats:staff"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`; definição `{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Magnitude |
|---|---|
| ancientreforging:ancient | -0.6–-0.65 (passo -0.01) |

## Execução, efeito, parâmetros e targeting

Categoria staff: AbstractStaffItem MAINHAND prioridade1000, gate Malum; subcaminho ranged não constitui categoria distinta. [AttributeAffix](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AttributeAffix.java) blob c5740cb1f25040d9b941cc4a6a47d10318997dba: canApplyTo categoria/raridade, exclui NONE; addModifiers via StackAttributeModifiersEvent usa cat.getSlots, inst.makeUniqueId, valor L e operação, não dano independente. ADD_VALUE soma, ADD_MULTIPLIED_BASE sobre base após soma, ADD_MULTIPLIED_TOTAL sobre total; clamp nativo. StepFunction Placebo9.9.2 N=round((max−min)/step), m=min+int(N×(L+.5/N))×step, default .01, normal L [0,1), persistido até2. Pesos relativos.

CHARGE_DURATION base0 [0,2048] sync, modificador base do staff MAINHAND. Duração de carga T=20*atributo efetivo, não attack speed; use duration<=0 dispara pct1 no servidor, depois startUsingItem; onUseTick release se T<=0. Delta=min(T,72000−remaining)/T; fullyCharged=72000−ceil(T); pct==1 necessário nos três staffs. Oath Overeager Fist libera no ponto e dá CD5t. Não afirmar recuperação de charge mais rápida; dívida/recovery são separadas.

## Custos, estado, interoperabilidade e validação

Passivo, sem mana/cast/charges/CD próprio do affix. Custos e estado nativos Staff e AFFIXES/RARITY/L; distinguir atributo atual e snapshot de lançamento. Não repetir proc, dano, custo ou dívida de charge. Prova reproduzível por git show dos JSONs, [fonte Staff](EVIDENCE-MALUM-STAFF-1.8.2.md) e consumidores 8.8.0/AA2.10.1/MC1.21.1 no dossiê nativo. SHA-1 de release, sem SHA-256, paridade binária/config efetiva/QA. Ancient condicional. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
