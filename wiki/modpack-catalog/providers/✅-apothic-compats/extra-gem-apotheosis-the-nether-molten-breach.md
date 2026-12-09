# Extra Gem Apotheosis The Nether Molten Breach

**⚠️ Parcial/condicionado** — recurso de bônus adicional de Apothic Compats 0.2.4.2, não nova gema stock.

## Identidade e parâmetros

Gema alvo `apotheosis:the_nether/molten_breach`; registry dinâmico `extra_gem_bonuses`; codec `apotheosis:extra_gem_bonus`. Source `ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4`; JAR declarado SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75, SHA-256 não verificado.

### `apothic_compats:curios/apotheosis/the_nether/molten_breach`

[JSON upstream](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/extra_gem_bonuses/curios/apotheosis/the_nether/molten_breach.json) — blob `c5d8bc6e2ce5a6fb5a6eea8a24c7f6a4aeff1d7b`. Condições: `[{"type":"neoforge:mod_loaded","modid":"curios"}]`.

- Tipo `apotheosis:damage_reduction`; classe `{"key":"curios","types":["apothic_compats:hands","apothic_compats:bracelet","apothic_compats:ring","apothic_compats:body","apothic_compats:back","apothic_compats:belt","apothic_compats:feet","apothic_compats:head","apothic_compats:necklace","apothic_compats:charm","apothic_compats:curio","apothic_compats:brooch","apothic_compats:rune","apothic_compats:an_focus"]}`.
- Parâmetros exatos: `{"damage_type":"fire","values":{"flawed":0.025,"normal":0.05,"flawless":0.075,"perfect":0.1}}`.

## Contrato e limites

[Seleção e consumidores compartilhados](EVIDENCE-EXTRA-GEM-BONUSES-8.8.0.md). Cada categoria aceita apenas um bônus por gema; pureza discreta e categoria do item socketado. AttributeBonus emite modificador, MobEffectBonus usa alvo conforme enum e cooldown por receptor/ID da gema quando aplicável; outros codecs exigem validação específica. Não somar categorias ou extrapolar purezas. Pendente: validar categorias contra definição stock e consumidor final de cada atributo ou efeito. Dependências e configuração efetiva não presumidas. Sem cast/mana próprios; custos, estado e cooldown efetivos dependem do codec. STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Confronto com gema stock 8.8.0

[JSON base](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/gems/the_nether/molten_breach.json), blob `f1a6440f4c6191c8ef1e5d9415982e9509683c2b`; unique=true, min_purity=flawed; categorias stock `apotheosis:melee_weapon, apotheosis:trident, apotheosis:bow, apotheosis:shield, apotheosis:chestplate, apotheosis:leggings, apotheosis:breaker, apotheosis:shears`. Classes extras acima disjuntas entre si e das categorias base por IDs stock. Não prova coexistência com datapacks alheios. A pureza efetiva é elevada ao mínimo da gema base; mapas não contêm valores implícitos. Unique limita repetição da mesma gema em sockets válidos do mesmo item, não do jogador inteiro.
