# Affix Staff Melee Attribute Wizarding

**Estado:** ✅ contrato técnico estático certificado; NO_MUTATION; hook e QA físico não verificados.

## Identidade e versão

Apothic Compats 0.2.4.2, SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75, CF8483936, fonte ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4; MC1.21.1 / NeoForge21.1.250 / Java21, Apotheosis8.8.0, AA2.10.1, Malum1.8.2. Ancient Reforging ausente. [Evidência Staff](EVIDENCE-MALUM-STAFF-1.8.2.md).

## `apothic_compats:staff/melee/attribute/wizarding`

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/staff/melee/attribute/wizarding.json), blob `7bd0858900fbdd4ebae027510fbebc9c658cae3d`; codec `apotheosis:attribute`, atributo `lodestone:magic_damage`, operação `add_multiplied_base`.

Categorias `["apothic_compats:staff"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"}]`; definição `{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Magnitude |
|---|---|
| apotheosis:common | 0.15–0.2 (passo 0.01) |
| apotheosis:uncommon | 0.15–0.25 (passo 0.01) |
| apotheosis:rare | 0.2–0.3 (passo 0.01) |
| apotheosis:epic | 0.25–0.35 (passo 0.01) |
| apotheosis:mythic | 0.25–0.4 (passo 0.01) |

## `apothic_compats:staff/melee/attribute/ancient/wizarding`

[JSON oficial](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/staff/melee/attribute/ancient/wizarding.json), blob `b070178529fac225ffe26849051bea778320fb0f`; codec `apotheosis:attribute`, atributo `lodestone:magic_damage`, operação `add_multiplied_base`.

Categorias `["apothic_compats:staff"]`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`; definição `{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Magnitude |
|---|---|
| ancientreforging:ancient | 0.35–0.65 (passo 0.01) |

## Execução, efeito, parâmetros e targeting

Categoria staff: AbstractStaffItem MAINHAND prioridade1000, gate Malum; subcaminho melee não constitui categoria distinta. [AttributeAffix](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AttributeAffix.java) blob c5740cb1f25040d9b941cc4a6a47d10318997dba: canApplyTo categoria/raridade, exclui NONE; addModifiers via StackAttributeModifiersEvent usa cat.getSlots, inst.makeUniqueId, valor L e operação, não dano independente. ADD_VALUE soma, ADD_MULTIPLIED_BASE sobre base após soma, ADD_MULTIPLIED_TOTAL sobre total; clamp nativo. StepFunction Placebo9.9.2 N=round((max−min)/step), m=min+int(N×(L+.5/N))×step, default .01, normal L [0,1), persistido até2. Pesos relativos.

MAGIC_DAMAGE efetivo capturado ao lançar; Hex e UnwindingChaos usam M, Erosion .3*M por bolt; AbstractStaffItem.shoot não dispara quando M==0. Snapshot magicDamage, owner e spawn delay; VOODOO no impacto. ADD_MULTIPLIED_BASE incide sobre base após soma, não sobre HP perdido. Registro/base/clamp e consumidores delimitados abaixo.

## Custos, estado, interoperabilidade e validação

Passivo, sem mana/cast/charges/CD próprio do affix. Custos e estado nativos Staff e AFFIXES/RARITY/L; distinguir atributo atual e snapshot de lançamento. Não repetir proc, dano, custo ou dívida de charge. Prova reproduzível por git show dos JSONs, [fonte Staff](EVIDENCE-MALUM-STAFF-1.8.2.md) e consumidores 8.8.0/AA2.10.1/MC1.21.1 no dossiê nativo. SHA-1 de release, sem SHA-256, paridade binária/config efetiva/QA. Ancient condicional. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Fechamento do consumidor — Lodestone 1.8.2

MAGIC_DAMAGE base 0, [0,2048], syncable; ADD_VALUE soma, ADD_MULTIPLIED_BASE escala base após aditivos, sem criar dano sobre zero isolado. Post originalDamage>0, causing LivingEntity, c:can_trigger_magic_damage, atributo >0 e alvo vivo solicita minecraft:magic(M), com M×getAttackStrengthScale(0) para Player salvo tag de exceção; zera invulnerableTime, não confere retorno hurt. Pre mágico pode aplicar resistência/proficiência; não duplicar solicitação nativa. Staff MAINHAND: shoot retorna M=0; Hex/UnwindingChaos capturam M e ErosionScepter .3×M por bolt; voodoo impacto com owner living; P/R Pre efetivos então. Voodoo não trigger Post stock. Custos/cargas/CD nativos.

[Evidência de registro, fórmulas, tags, eventos, blobs e limites](EVIDENCE-LODESTONE-ATTRIBUTES-1.8.2.md). Condicionado à classificação/slot e dependências; sem paridade JAR, launch, config efetiva, hook mutador ou QA. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
