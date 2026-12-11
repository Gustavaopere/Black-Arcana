# Affix Armor Attribute Abjured

**Estado:** ✅ contrato técnico estático certificado; NO_MUTATION; hook e QA físico não verificados.

## Identidade

Apothic Compats 0.2.4.2 / Minecraft 1.21.1 / NeoForge. Fonte `ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4`; SHA-1 da release `46d3699a4af63531fe84c69fdd2623fbe71fbc75`. Regular e ancient são IDs distintos de dados, agrupados nesta ficha sem pressupor equivalência ou ativação.

## `apothic_compats:armor/attribute/abjured`

- [Fonte JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/armor/attribute/abjured.json), blob `5dde6a79abb040711fb2109151d70d8a69b06746`.
- Codec `apotheosis:attribute`; atributo `lodestone:magic_resistance`; operação `add_multiplied_base`.
- Categorias: `["apotheosis:helmet","apotheosis:chestplate","apotheosis:leggings","apotheosis:boots"]`; condições: `[{"type":"neoforge:mod_loaded","modid":"malum"}]`.
- Definição: `{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Magnitude |
|---|---|
| apotheosis:uncommon | 0.05–0.15; step 0.01 |
| apotheosis:rare | 0.15–0.25; step 0.01 |
| apotheosis:epic | 0.25–0.35; step 0.01 |
| apotheosis:mythic | 0.35–0.45; step 0.01 |

## `apothic_compats:armor/attribute/ancient/abjured`

- [Fonte JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/armor/attribute/ancient/abjured.json), blob `60d9ec83aac93402870597496c477e7f87ef62c2`.
- Codec `apotheosis:attribute`; atributo `lodestone:magic_resistance`; operação `add_multiplied_base`.
- Categorias: `["apotheosis:helmet","apotheosis:chestplate","apotheosis:leggings","apotheosis:boots"]`; condições: `[{"type":"neoforge:mod_loaded","modid":"malum"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`.
- Definição: `{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Magnitude |
|---|---|
| ancientreforging:ancient | 0.45–0.55; step 0.01 |

## Comportamento, targeting e limites

[AttributeAffix.java, Apotheosis 8.8.0](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AttributeAffix.java), blob `c5740cb1f25040d9b941cc4a6a47d10318997dba`: canApplyTo exclui NONE, requer categoria elegível (ou conjunto vazio) e raridade presente. addModifiers retorna se categoria NONE ou atributo nulo; caso contrário emite modificador identificado pela instância, operação e valor em L para slots da categoria, via StackAttributeModifiersEvent. ADD_VALUE soma, ADD_MULTIPLIED_BASE incide sobre a base e ADD_MULTIPLIED_TOTAL sobre o total. StepFunction não constante: N=round((max−min)/step), magnitude=min+int(N×(L+0.5/N))×step; passo default 0,01. L é nível interno, não XP nem chance. Resultado final depende do atributo, clamps e consumidor downstream; não presumir equivalência a dano, resistência ou mana efetivos.

## Custos, estado e validação

Não é cast; sem mana, cooldown ou recurso consumível próprio. Equipamento e regras de raridade pertencem ao host; não há runtime, adapter ou hook implementado. Cadeia de consumo específica delimitada abaixo. Ancient e mods opcionais são condicionais; carregamento e identidade binária não verificados.

## Fechamento do consumidor — Lodestone 1.8.2

MAGIC_RESISTANCE base 1, [0,2048], syncable. Portador elegível é alvo do dano. Pre Lodestone usa originalDamage>0, c:is_magic e causing LivingEntity para publicar D'=D_original/max(R,0.01)×P (P efetivo atacante se presente). Sem causing living divisão não publicada. ADD_MULTIPLIED_BASE altera R: R=1.2 implica D/1.2 antes de P, não redução linear de 20%. Outros listeners podem alterar valor; não HP perdido.

[Evidência de registro, fórmulas, tags, eventos, blobs e limites](EVIDENCE-LODESTONE-ATTRIBUTES-1.8.2.md). Condicionado à classificação/slot e dependências; sem paridade JAR, launch, config efetiva, hook mutador ou QA. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
