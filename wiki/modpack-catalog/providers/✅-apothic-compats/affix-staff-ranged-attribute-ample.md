# Affix Staff Ranged Attribute Ample

**Estado:** ⚠️ candidato a contrato estático de fonte; publicação ledger pendente. NO_MUTATION; QA não executado.

## Identidade e versão

Apothic Compats 0.2.4.2, SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75, CF8483936, fonte ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4; MC1.21.1 / NeoForge21.1.250 / Java21, Apotheosis8.8.0, AA2.10.1, Malum1.8.2. Ancient Reforging ausente. [Evidência Staff](EVIDENCE-MALUM-STAFF-1.8.2.md).

## `apothic_compats:staff/ranged/attribute/ample`

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/staff/ranged/attribute/ample.json), blob `1500b5b54d6b912066b9ec9183701900cc62a9d0`; codec `apotheosis:attribute`, atributo `malum:charge_capacity`, operação `add_value`.

Categorias `["apothic_compats:staff"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"}]`; definição `{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Magnitude |
|---|---|
| apotheosis:common | 1–2 (passo 0.01) |
| apotheosis:uncommon | 2–3 (passo 0.01) |
| apotheosis:rare | 4–6 (passo 0.01) |
| apotheosis:epic | 6–8 (passo 0.01) |
| apotheosis:mythic | 8–10 (passo 0.01) |

## `apothic_compats:staff/ranged/attribute/ancient/ample`

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/staff/ranged/attribute/ancient/ample.json), blob `aa4cbdecd39b2cab3759807ebc6ec72dfaa82814`; codec `apotheosis:attribute`, atributo `malum:charge_capacity`, operação `add_value`.

Categorias `["apothic_compats:staff"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`; definição `{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Magnitude |
|---|---|
| ancientreforging:ancient | 12–14 (passo 0.01) |

## Execução, efeito, parâmetros e targeting

Categoria staff: AbstractStaffItem MAINHAND prioridade1000, gate Malum; subcaminho ranged não constitui categoria distinta. [AttributeAffix](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AttributeAffix.java) blob c5740cb1f25040d9b941cc4a6a47d10318997dba: canApplyTo categoria/raridade, exclui NONE; addModifiers via StackAttributeModifiersEvent usa cat.getSlots, inst.makeUniqueId, valor L e operação, não dano independente. ADD_VALUE soma, ADD_MULTIPLIED_BASE sobre base após soma, ADD_MULTIPLIED_TOTAL sobre total; clamp nativo. StepFunction Placebo9.9.2 N=round((max−min)/step), m=min+int(N×(L+.5/N))×step, default .01, normal L [0,1), persistido até2. Pesos relativos.

CHARGE_CAPACITY base0 [0,2048] sync, limite de segmentos B=3*floor(C efetivo), disponíveis B−debt; canUse>=3. consumeStaffCharge debt=min(debt+3,B); consumeAll toll=floor(disponíveis/3), debt'=debt+3*toll−3, retorna toll. UnwindingChaos pct1 chama consumeAll e retorna 3+2*toll; shoot depois tenta consumeStaffCharge salvo creative. Mudança de capacidade não cura dívida ou gera carga independente. Recovery=floor(config100/recoverySpeed), uma unidade de dívida por chamada quando cooldown<=0. Estado por entidade.

## Custos, estado, interoperabilidade e validação

Passivo, sem mana/cast/charges/CD próprio do affix. Custos e estado nativos Staff e AFFIXES/RARITY/L; distinguir atributo atual e snapshot de lançamento. Não repetir proc, dano, custo ou dívida de charge. Prova reproduzível por git show dos JSONs, [fonte Staff](EVIDENCE-MALUM-STAFF-1.8.2.md) e consumidores 8.8.0/AA2.10.1/MC1.21.1 no dossiê nativo. SHA-1 de release, sem SHA-256, paridade binária/config efetiva/QA. Ancient condicional. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
