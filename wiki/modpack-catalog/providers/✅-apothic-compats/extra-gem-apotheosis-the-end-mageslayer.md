# Extra Gem Apotheosis The End Mageslayer

**⚠️ Parcial/condicionado** — recurso de bônus adicional de Apothic Compats 0.2.4.2, não nova gema stock.

## Identidade e parâmetros

Gema alvo `apotheosis:the_end/mageslayer`; registry dinâmico `extra_gem_bonuses`; codec `apotheosis:extra_gem_bonus`. Source `ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4`; JAR declarado SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75, SHA-256 não verificado.

### `apothic_compats:curios/apotheosis/the_end/mageslayer`

[JSON upstream](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/extra_gem_bonuses/curios/apotheosis/the_end/mageslayer.json) — blob `17e53bd4551c819d424331a73fd62a9210276ff8`. Condições: `[{"type":"neoforge:mod_loaded","modid":"curios"}]`.

- Tipo `apotheosis:attribute`; classe `{"key":"curios","types":["apothic_compats:hands","apothic_compats:bracelet","apothic_compats:ring","apothic_compats:body","apothic_compats:back","apothic_compats:belt","apothic_compats:feet","apothic_compats:head","apothic_compats:necklace","apothic_compats:charm","apothic_compats:curio","apothic_compats:brooch","apothic_compats:rune","apothic_compats:an_focus"]}`.
- Parâmetros exatos: `{"attribute":"minecraft:generic.knockback_resistance","operation":"add_value","values":{"cracked":0.15,"chipped":0.25,"flawed":0.35,"normal":0.45,"flawless":0.55,"perfect":0.7}}`.

### `apothic_compats:malum/apotheosis/the_end/mageslayer`

[JSON upstream](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/extra_gem_bonuses/malum/apotheosis/the_end/mageslayer.json) — blob `a5482f226d53eb79633cc2addceba2b5d9415c2e`. Condições: `[{"type":"neoforge:mod_loaded","modid":"malum"}]`.

- Tipo `apotheosis:multi_attribute`; classe `{"key":"malum_weapon","types":["apothic_compats:scythe","apothic_compats:staff"]}`.
- Parâmetros exatos: `{"desc":"bonus.apotheosis:multi_attr.desc.and","modifiers":[{"attribute":"malum:charge_duration","operation":"add_value","values":{"normal":-3,"flawless":-5,"perfect":-7}},{"attribute":"malum:charge_recovery_rate","operation":"add_multiplied_base","values":{"normal":-0.3,"flawless":-0.4,"perfect":-0.5}}]}`.

## Contrato e limites

[Seleção e consumidores compartilhados](EVIDENCE-EXTRA-GEM-BONUSES-8.8.0.md). Cada categoria aceita apenas um bônus por gema; pureza discreta e categoria do item socketado. AttributeBonus emite modificador, MobEffectBonus usa alvo conforme enum e cooldown por receptor/ID da gema quando aplicável; outros codecs exigem validação específica. Não somar categorias ou extrapolar purezas. Pendente: validar categorias contra definição stock e consumidor final de cada atributo ou efeito. Dependências e configuração efetiva não presumidas. Sem cast/mana próprios; custos, estado e cooldown efetivos dependem do codec. STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Confronto com gema stock 8.8.0

[JSON base](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/gems/the_end/mageslayer.json), blob `d510a9aca5c6c4c3c22a362293e52c2ac0051946`; unique=true, min_purity=normal; categorias stock `apotheosis:melee_weapon, apotheosis:trident, apotheosis:helmet, apotheosis:shield`. Classes extras acima disjuntas entre si e das categorias base por IDs stock. Não prova coexistência com datapacks alheios. A pureza efetiva é elevada ao mínimo da gema base; mapas não contêm valores implícitos. Unique limita repetição da mesma gema em sockets válidos do mesmo item, não do jogador inteiro.
