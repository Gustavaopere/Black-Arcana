# Extra Gem Apotheosis Core Ballast

**⚠️ Parcial/condicionado** — recurso de bônus adicional de Apothic Compats 0.2.4.2, não nova gema stock.

## Identidade e parâmetros

Gema alvo `apotheosis:core/ballast`; registry dinâmico `extra_gem_bonuses`; codec `apotheosis:extra_gem_bonus`. Source `ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4`; JAR declarado SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75, SHA-256 não verificado.

### `apothic_compats:curios/apotheosis/core/ballast`

[JSON upstream](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/extra_gem_bonuses/curios/apotheosis/core/ballast.json) — blob `d0fb944615705c4bc0b57713647e5b3fa1b8f233`. Condições: `[{"type":"neoforge:mod_loaded","modid":"curios"}]`.

- Tipo `apotheosis:attribute`; classe `{"key":"curios","types":["apothic_compats:hands","apothic_compats:bracelet","apothic_compats:ring","apothic_compats:body","apothic_compats:back","apothic_compats:belt","apothic_compats:feet","apothic_compats:head","apothic_compats:necklace","apothic_compats:charm","apothic_compats:curio","apothic_compats:brooch","apothic_compats:rune","apothic_compats:an_focus"]}`.
- Parâmetros exatos: `{"attribute":"minecraft:generic.attack_speed","operation":"add_multiplied_total","values":{"cracked":0.075,"chipped":0.1,"flawed":0.125,"normal":0.15,"flawless":0.175,"perfect":0.2}}`.

### `apothic_compats:malum/apotheosis/core/ballast`

[JSON upstream](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/extra_gem_bonuses/malum/apotheosis/core/ballast.json) — blob `019f1b6b8308f9b125a2d4ab26bcff7c8ae095e4`. Condições: `[{"type":"neoforge:mod_loaded","modid":"malum"}]`.

- Tipo `apotheosis:attribute`; classe `{"key":"malum_weapon","types":["apothic_compats:scythe","apothic_compats:staff"]}`.
- Parâmetros exatos: `{"attribute":"lodestone:magic_damage","operation":"add_value","values":{"cracked":1,"chipped":2,"flawed":3.5,"normal":5,"flawless":7,"perfect":10}}`.

## Contrato e limites

[Seleção e consumidores compartilhados](EVIDENCE-EXTRA-GEM-BONUSES-8.8.0.md). AttributeBonus emite modificadores na categoria do item socketado; mapa de pureza discreto. Operações nativas ADD_VALUE, ADD_MULTIPLIED_BASE, ADD_MULTIPLIED_TOTAL não são intercambiáveis. Não criar gema nova nem somar classes conflitantes. Pendente: validar categorias contra a definição stock e consumidor final de cada atributo; dependências e configuração efetiva não presumidas. Sem custo, cast ou cooldown próprio quando tipo atributo; estado do socket e pureza pertence ao host. STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Confronto com gema stock 8.8.0

[JSON base](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/gems/core/ballast.json), blob `d33fa0856ea060f4fde927578e78b123e8e26213`; unique=false, min_purity=cracked; categorias stock `apotheosis:melee_weapon, apotheosis:trident, apotheosis:breaker, apotheosis:shears, apotheosis:chestplate, apotheosis:leggings`. Classes extras acima disjuntas entre si e das categorias base por IDs stock. Não prova coexistência com datapacks alheios. A pureza efetiva é elevada ao mínimo da gema base; mapas não contêm valores implícitos. Unique limita repetição da mesma gema em sockets válidos do mesmo item, não do jogador inteiro.
