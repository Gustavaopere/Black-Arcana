# Affix Armor Attribute Mana

**Estado:** ⚠️ parcial — perfis de dados e consumidor nativo verificados; cadeia do atributo e certificado pendentes. NO_MUTATION; hook não verificado; QA físico não executado.

## Identidade

Apothic Compats 0.2.4.2 / Minecraft 1.21.1 / NeoForge. Fonte `ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4`; SHA-1 da release `46d3699a4af63531fe84c69fdd2623fbe71fbc75`. Regular e ancient são IDs distintos de dados, agrupados nesta ficha sem pressupor equivalência ou ativação.

## `apothic_compats:armor/attribute/mana`

- [Fonte JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/armor/attribute/mana.json), blob `c5651a1677449b01b36e55d7912c9732b097f573`.
- Codec `apotheosis:attribute`; atributo `ars_nouveau:ars_nouveau.perk.max_mana`; operação `add_value`.
- Categorias: `["apotheosis:helmet","apotheosis:chestplate","apotheosis:leggings","apotheosis:boots","apotheosis:shield"]`; condições: `[{"type":"neoforge:mod_loaded","modid":"ars_nouveau"}]`.
- Definição: `{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Magnitude |
|---|---|
| apotheosis:common | 15–25; step 0.01 |
| apotheosis:uncommon | 30–40; step 0.01 |
| apotheosis:rare | 45–55; step 0.01 |
| apotheosis:epic | 60–70; step 0.01 |
| apotheosis:mythic | 75–85; step 0.01 |

## `apothic_compats:armor/attribute/ancient/mana`

- [Fonte JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/armor/attribute/ancient/mana.json), blob `f0bb379ba8380c76de32499f17cf7d0da619f75d`.
- Codec `apotheosis:attribute`; atributo `ars_nouveau:ars_nouveau.perk.max_mana`; operação `add_value`.
- Categorias: `["apotheosis:helmet","apotheosis:chestplate","apotheosis:leggings","apotheosis:boots","apotheosis:shield"]`; condições: `[{"type":"neoforge:mod_loaded","modid":"ars_nouveau"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`.
- Definição: `{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Magnitude |
|---|---|
| ancientreforging:ancient | 90–100; step 0.01 |

## Comportamento, targeting e limites

[AttributeAffix.java, Apotheosis 8.8.0](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AttributeAffix.java), blob `c5740cb1f25040d9b941cc4a6a47d10318997dba`: canApplyTo exclui NONE, requer categoria elegível (ou conjunto vazio) e raridade presente. addModifiers retorna se categoria NONE ou atributo nulo; caso contrário emite modificador identificado pela instância, operação e valor em L para slots da categoria, via StackAttributeModifiersEvent. ADD_VALUE soma, ADD_MULTIPLIED_BASE incide sobre a base e ADD_MULTIPLIED_TOTAL sobre o total. StepFunction não constante: N=round((max−min)/step), magnitude=min+int(N×(L+0.5/N))×step; passo default 0,01. L é nível interno, não XP nem chance. Resultado final depende do atributo, clamps e consumidor downstream; não presumir equivalência a dano, resistência ou mana efetivos.

## Custos, estado e validação

Não é cast; sem mana, cooldown ou recurso consumível próprio. Equipamento e regras de raridade pertencem ao host; não há runtime, adapter ou hook implementado. Falta comprovar cadeia de consumo específica do atributo e publicar certificado individual. Ancient e mods opcionais são condicionais; carregamento e identidade binária não verificados.
