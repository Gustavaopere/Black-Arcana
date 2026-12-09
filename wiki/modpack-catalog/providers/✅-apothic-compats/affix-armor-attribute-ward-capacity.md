# Affix Armor Attribute Ward Capacity

**Estado:** ⚠️ parcial — perfil regular/ancient e consumidor nativo comprovados; consumidor final e certificado pendentes. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Identidade e versão

Apothic Compats 0.2.4.2, mod ID apothic_compats, Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21. JAR apothic_compats-0.2.4.2.jar, CF 8483936, SHA-1 `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; source `ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4`. Apotheosis 8.8.0 declarado; build original addon 8.6.0. Regular e ancient têm IDs de dados distintos e são agrupados por perfil funcional sem presumir equivalência ou ativação.

## `apothic_compats:armor/attribute/ward_capacity`

- [Fonte JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/armor/attribute/ward_capacity.json), blob `6169da46940a43dcc50306074f7544a8df9a594e`.
- Codec `apotheosis:attribute`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"}]`.
- Categorias de item: `["apotheosis:helmet","apotheosis:chestplate","apotheosis:leggings","apotheosis:boots"]`; definição: `{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.
- Atributo `malum:soul_ward_capacity`; operação `add_value`.

| Raridade | Magnitude |
|---|---|
| apotheosis:uncommon | 3 (constante) |
| apotheosis:rare | 6 (constante) |
| apotheosis:epic | 9 (constante) |
| apotheosis:mythic | 12 (constante) |

## `apothic_compats:armor/attribute/ancient/ward_capacity`

- [Fonte JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/armor/attribute/ancient/ward_capacity.json), blob `df353f4c09a577d09f1dcc5075c82b3c8e5f7e47`.
- Codec `apotheosis:attribute`; condições `[{"type":"neoforge:mod_loaded","modid":"malum"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`.
- Categorias de item: `["apotheosis:helmet","apotheosis:chestplate","apotheosis:leggings","apotheosis:boots"]`; definição: `{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.
- Atributo `malum:soul_ward_capacity`; operação `add_value`.

| Raridade | Magnitude |
|---|---|
| ancientreforging:ancient | 15 (constante) |

## Comportamento, targeting e parâmetros

[AttributeAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AttributeAffix.java), blob `c5740cb1f25040d9b941cc4a6a47d10318997dba`: canApplyTo(ItemStack,LootCategory,LootRarity) rejeita NONE e exige categoria permitida (ou conjunto vazio) e raridade registrada. addModifiers(AffixInstance,StackAttributeModifiersEvent) retorna se categoria NONE/atributo nulo; emite modificador com inst.makeUniqueId(), operação e StepFunction.get(L), para slots da categoria. ADD_VALUE soma ao valor base da cadeia; ADD_MULTIPLIED_BASE acrescenta fração da base da fase multiplicativa, não um multiplicador direto do efeito final. Atributo e clamp nativos permanecem autoridade do host. Não é ataque, cura ou magia independente.

L é nível interno da instância de affix, não XP. StepFunction e parâmetros de raridade são autoridade Placebo/Apotheosis; valores constantes/intervalos e passos explicitados acima. Passos omitidos dependem do codec stock; não inferir valor final de dano/atributo/efeito sem consumidor específico.

## Custos, estado e interoperabilidade

Sem mana, charges ou cast próprio. Sem cooldown próprio. Custos nativos de equipamento/ataque/quebra continuam aplicáveis. Persistência de affix/raridade/nível pertence ao item e ao host. Ponto de leitura: instância, categoria, atributo/efeito e parâmetros. Sem hook homologado; não alterar runtime ou criar duplicata de recurso. Ancient exige ancientreforging e mod-alvo; não presumir presença. Fonte e blobs reproduzíveis via git show no commit fixado. Sem identidade binária ou QA física; falta cadeia material do atributo do host correspondente, incluindo condições e efeitos downstream, antes de certificação.
