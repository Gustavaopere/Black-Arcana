# Extra Gem Apotheosis Core Tyrannical

**⚠️ Parcial/condicionado** — recurso de bônus adicional de Apothic Compats 0.2.4.2, não nova gema stock.

## Identidade e parâmetros

Gema alvo `apotheosis:core/tyrannical`; registry `apotheosis:extra_gem_bonus`. Source `ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4`; JAR declarado SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75, SHA-256 não verificado.

### `apothic_compats:curios/apotheosis/core/tyrannical`

[JSON upstream](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/extra_gem_bonuses/curios/apotheosis/core/tyrannical.json) — blob `9cda866cc73896d56e3c2153fef389f5fbb86308`. Condições: `[{"type":"neoforge:mod_loaded","modid":"curios"}]`.

- Tipo `apotheosis:multi_attribute`; classe `{"key":"curios","types":["apothic_compats:hands","apothic_compats:bracelet","apothic_compats:ring","apothic_compats:body","apothic_compats:back","apothic_compats:belt","apothic_compats:feet","apothic_compats:head","apothic_compats:necklace","apothic_compats:charm","apothic_compats:curio","apothic_compats:brooch","apothic_compats:rune","apothic_compats:an_focus"]}`.
- Parâmetros exatos: `{"desc":"bonus.apotheosis:multi_attr.desc.and","modifiers":[{"attribute":"apothic_attributes:experience_gained","operation":"add_multiplied_base","values":{"cracked":0.1,"chipped":0.15,"flawed":0.2,"normal":0.35,"flawless":0.5,"perfect":0.65}},{"attribute":"minecraft:generic.luck","operation":"add_value","values":{"cracked":-1,"chipped":-2,"flawed":-3,"normal":-4,"flawless":-5,"perfect":-7}}]}`.

## Contrato e limites

[Seleção e consumidores compartilhados](EVIDENCE-EXTRA-GEM-BONUSES-8.8.0.md). Cada categoria aceita apenas um bônus por gema; AttributeBonus usa mapa de pureza discreto e operação nativa; MultiAttrBonus emite modificadores indexados, quando aplicável. Não somar categorias ou extrapolar purezas. Pendente: validar categorias contra definição stock e consumidor final de cada atributo ou efeito. Dependências e configuração efetiva não presumidas. Sem custo, cast ou cooldown próprio quando tipo atributo; sockets e pureza pertencem ao host. STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
