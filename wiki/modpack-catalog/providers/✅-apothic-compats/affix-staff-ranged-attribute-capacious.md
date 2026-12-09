# Affix Staff Ranged Attribute Capacious

**Estado:** ⚠️ candidato a contrato estático de fonte; publicação ledger pendente. NO_MUTATION; QA não executado.

## Identidade e versão

Apothic Compats 0.2.4.2, SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75, CF8483936, fonte ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4; MC1.21.1 / NeoForge21.1.250 / Java21, Apotheosis8.8.0, AA2.10.1, Malum1.8.2. Ancient Reforging ausente. [Evidência Staff](EVIDENCE-MALUM-STAFF-1.8.2.md).

## `apothic_compats:staff/ranged/attribute/capacious`

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/staff/ranged/attribute/capacious.json), blob `ea7be799eac61c1b7cd623dce35a62b364840be3`; codec `apotheosis:attribute`, atributo `malum:charge_capacity`, operação `add_multiplied_total`.

Categorias `["apothic_compats:staff"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"}]`; definição `{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Magnitude |
|---|---|
| apotheosis:common | 0.1–0.2 (passo 0.01) |
| apotheosis:uncommon | 0.15–0.25 (passo 0.01) |
| apotheosis:rare | 0.2–0.3 (passo 0.01) |
| apotheosis:epic | 0.25–0.35 (passo 0.01) |
| apotheosis:mythic | 0.3–0.4 (passo 0.01) |

## `apothic_compats:staff/ranged/attribute/ancient/capacious`

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/staff/ranged/attribute/ancient/capacious.json), blob `2b4b1da8babc96d6a40c68e684085362bf4cc373`; codec `apotheosis:attribute`, atributo `malum:charge_capacity`, operação `add_multiplied_total`.

Categorias `["apothic_compats:staff"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`; definição `{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Magnitude |
|---|---|
| ancientreforging:ancient | 0.45–0.55 (passo 0.01) |

## Execução, efeito, parâmetros e targeting

Categoria staff: AbstractStaffItem MAINHAND prioridade1000, gate Malum; subcaminho ranged não constitui categoria distinta. [AttributeAffix](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AttributeAffix.java) blob c5740cb1f25040d9b941cc4a6a47d10318997dba: canApplyTo categoria/raridade, exclui NONE; addModifiers via StackAttributeModifiersEvent usa cat.getSlots, inst.makeUniqueId, valor L e operação, não dano independente. ADD_VALUE soma, ADD_MULTIPLIED_BASE sobre base após soma, ADD_MULTIPLIED_TOTAL sobre total; clamp nativo. StepFunction Placebo9.9.2 N=round((max−min)/step), m=min+int(N×(L+.5/N))×step, default .01, normal L [0,1), persistido até2. Pesos relativos.

CHARGE_CAPACITY base0 [0,2048] sync, ADD_MULTIPLIED_TOTAL compõe sobre C após fases anteriores; limite B=3*floor(C), disponíveis B−debt, gate>=3, consumeStaffCharge min(debt+3,B). consumeAll toll=floor(disponíveis/3), debt'=debt+3*toll−3; UnwindingChaos pct1 retorna 3+2*toll, shoot depois tenta consumo normal salvo creative. Recovery floor(config100/recoverySpeed) por segmento, sem loop. Não inferir incremento inteiro igual ao multiplicador nem ajuste automático de dívida.

## Custos, estado, interoperabilidade e validação

Passivo, sem mana/cast/charges/CD próprio do affix. Custos e estado nativos Staff e AFFIXES/RARITY/L; distinguir atributo atual e snapshot de lançamento. Não repetir proc, dano, custo ou dívida de charge. Prova reproduzível por git show dos JSONs, [fonte Staff](EVIDENCE-MALUM-STAFF-1.8.2.md) e consumidores 8.8.0/AA2.10.1/MC1.21.1 no dossiê nativo. SHA-1 de release, sem SHA-256, paridade binária/config efetiva/QA. Ancient condicional. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
