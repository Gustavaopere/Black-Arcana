# Extra Gem Apotheosis Core Lunar

**✅ Contrato técnico estático certificado** — recurso de bônus adicional de Apothic Compats 0.2.4.2, não nova gema stock.

## Identidade e parâmetros

Gema alvo `apotheosis:core/lunar`; registry dinâmico `extra_gem_bonuses`; codec `apotheosis:extra_gem_bonus`. Source `ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4`; JAR declarado SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75, SHA-256 não verificado.

### `apothic_compats:curios/apotheosis/core/lunar`

[JSON upstream](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/extra_gem_bonuses/curios/apotheosis/core/lunar.json) — blob `72c851af02c584394e6ac11f0a15bec5b69db22f`. Condições: `[{"type":"neoforge:mod_loaded","modid":"curios"}]`.

- Tipo `apotheosis:attribute`; classe `{"key":"curios","types":["apothic_compats:hands","apothic_compats:bracelet","apothic_compats:ring","apothic_compats:body","apothic_compats:back","apothic_compats:belt","apothic_compats:feet","apothic_compats:head","apothic_compats:necklace","apothic_compats:charm","apothic_compats:curio","apothic_compats:brooch","apothic_compats:rune","apothic_compats:an_focus"]}`.
- Parâmetros exatos: `{"attribute":"minecraft:generic.luck","operation":"add_value","values":{"flawed":2,"normal":4,"flawless":6,"perfect":8}}`.

### `apothic_compats:malum/apotheosis/core/lunar`

[JSON upstream](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/extra_gem_bonuses/malum/apotheosis/core/lunar.json) — blob `caa6049ddb75fb0ddd6daf0b86ae2f43886de08d`. Condições: `[{"type":"neoforge:mod_loaded","modid":"malum"}]`.

- Tipo `apotheosis:attribute`; classe `{"key":"malum_weapon","types":["apothic_compats:scythe","apothic_compats:staff"]}`.
- Parâmetros exatos: `{"attribute":"lodestone:magic_proficiency","operation":"add_multiplied_base","values":{"cracked":0.15,"chipped":0.2,"flawed":0.25,"normal":0.3,"flawless":0.4,"perfect":0.5}}`.

## Contrato e limites

[Seleção e consumidores compartilhados](EVIDENCE-EXTRA-GEM-BONUSES-8.8.0.md). AttributeBonus emite modificadores na categoria do item socketado; mapa de pureza discreto. Operações nativas ADD_VALUE, ADD_MULTIPLIED_BASE, ADD_MULTIPLIED_TOTAL não são intercambiáveis. Não criar gema nova nem somar classes conflitantes. Categorias stock confrontadas e consumidor final delimitado abaixo; dependências e configuração efetiva não presumidas. Sem custo, cast ou cooldown próprio quando tipo atributo; estado do socket e pureza pertence ao host. STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Confronto com gema stock 8.8.0

[JSON base](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/gems/core/lunar.json), blob `f17e97b3a8d9a6b25b50439939245ac57f062980`; unique=false, min_purity=cracked; categorias stock `apotheosis:melee_weapon, apotheosis:trident, apotheosis:chestplate, apotheosis:leggings, apotheosis:boots`. Classes extras acima disjuntas entre si e das categorias base por IDs stock. Não prova coexistência com datapacks alheios. A pureza efetiva é elevada ao mínimo da gema base; mapas não contêm valores implícitos. Unique limita repetição da mesma gema em sockets válidos do mesmo item, não do jogador inteiro.

## Fechamento N2 — consumidor final

Curios: generic.luck base0 [-1024,1024], ADD_VALUE, Player.getLuck retorna atributo efetivo; loot de living atribuído ao jogador pode fornecer luck ao contexto, vanilla LeafEntry max(0,floor(weight+quality×luck)); Apotheosis usa round na seleção TieredWeights, não mesma fórmula. Malum weapon: MAGIC_PROFICIENCY base1 [0,2048], ADD_MULTIPLIED_BASE, Pre Lodestone originalDamage>0 e c:is_magic + causing living: D'=D_original/max(R,0.01)×P se ambos atributos presentes, fator 1 quando ausente. Não garante HP perdido; Malignant Conversion pode consumir proficiência. Sem proc independente.

[Evidência dos atributos vanilla e integrações](EVIDENCE-EXTRA-GEM-ATTRIBUTE-CONSUMERS-1.21.1.md). [Seleção e custos](EVIDENCE-EXTRA-GEM-BONUSES-8.8.0.md). Gema base 8.8.0 confrontada; bônus adicional não gema nova. Sem paridade binária, launch, config efetiva, hook ou QA; NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
