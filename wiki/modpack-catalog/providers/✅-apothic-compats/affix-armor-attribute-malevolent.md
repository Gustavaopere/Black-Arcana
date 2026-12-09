# Affix Armor Attribute Malevolent

**Estado:** ⚠️ parcial — perfis de dados e consumidor nativo verificados; cadeia do atributo e certificado pendentes. NO_MUTATION; hook não verificado; QA físico não executado.

## Identidade

Apothic Compats 0.2.4.2 / Minecraft 1.21.1 / NeoForge. Fonte `ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4`; SHA-1 da release `46d3699a4af63531fe84c69fdd2623fbe71fbc75`. Regular e ancient são IDs distintos de dados, agrupados nesta ficha sem pressupor equivalência ou ativação.

## `apothic_compats:armor/attribute/malevolent`

- [Fonte JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/armor/attribute/malevolent.json), blob `bbefd4d2067b3f9cb608ba77dbd73fd32a93a7db`.
- Codec `apotheosis:attribute`; atributo `malum:malignant_conversion`; operação `add_multiplied_base`.
- Categorias: `["apotheosis:helmet","apotheosis:chestplate","apotheosis:leggings","apotheosis:boots"]`; condições: `[{"type":"neoforge:mod_loaded","modid":"malum"}]`.
- Definição: `{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Magnitude |
|---|---|
| apotheosis:uncommon | 0.05–0.15; step 0.01 |
| apotheosis:rare | 0.15–0.25; step 0.01 |
| apotheosis:epic | 0.25–0.35; step 0.01 |
| apotheosis:mythic | 0.35–0.45; step 0.01 |

## `apothic_compats:armor/attribute/ancient/malevolent`

- [Fonte JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/armor/attribute/ancient/malevolent.json), blob `1cba46b82c761ed58a020e07a63da515fe8687ca`.
- Codec `apotheosis:attribute`; atributo `malum:malignant_conversion`; operação `add_multiplied_base`.
- Categorias: `["apotheosis:helmet","apotheosis:chestplate","apotheosis:leggings","apotheosis:boots"]`; condições: `[{"type":"neoforge:mod_loaded","modid":"malum"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`.
- Definição: `{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Magnitude |
|---|---|
| ancientreforging:ancient | 0.45–0.55; step 0.01 |

## Comportamento, targeting e limites

[AttributeAffix.java, Apotheosis 8.8.0](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AttributeAffix.java), blob `c5740cb1f25040d9b941cc4a6a47d10318997dba`: canApplyTo exclui NONE, requer categoria elegível (ou conjunto vazio) e raridade presente. addModifiers retorna se categoria NONE ou atributo nulo; caso contrário emite modificador identificado pela instância, operação e valor em L para slots da categoria, via StackAttributeModifiersEvent. ADD_VALUE soma, ADD_MULTIPLIED_BASE incide sobre a base e ADD_MULTIPLIED_TOTAL sobre o total. StepFunction não constante: N=round((max−min)/step), magnitude=min+int(N×(L+0.5/N))×step; passo default 0,01. L é nível interno, não XP nem chance. Resultado final depende do atributo, clamps e consumidor downstream; não presumir equivalência a dano, resistência ou mana efetivos.

## Custos, estado e validação

Não é cast; sem mana, cooldown ou recurso consumível próprio. Equipamento e regras de raridade pertencem ao host; não há runtime, adapter ou hook implementado. Falta comprovar cadeia de consumo específica do atributo e publicar certificado individual. Ancient e mods opcionais são condicionais; carregamento e identidade binária não verificados.
