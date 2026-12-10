# Extra Gem Apotheosis Core Lightning

**✅ Contrato técnico estático certificado** — recurso de bônus adicional de Apothic Compats 0.2.4.2, não nova gema stock.

## Identidade e parâmetros

Gema alvo `apotheosis:core/lightning`; registry dinâmico `extra_gem_bonuses`; codec `apotheosis:extra_gem_bonus`. Source `ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4`; JAR declarado SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75, SHA-256 não verificado.

### `apothic_compats:curios/apotheosis/core/lightning`

[JSON upstream](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/extra_gem_bonuses/curios/apotheosis/core/lightning.json) — blob `567535429a9ac512ea0866506c2501956f6e319b`. Condições: `[{"type":"neoforge:mod_loaded","modid":"curios"}]`.

- Tipo `apotheosis:attribute`; classe `{"key":"curios","types":["apothic_compats:hands","apothic_compats:bracelet","apothic_compats:ring","apothic_compats:body","apothic_compats:back","apothic_compats:belt","apothic_compats:feet","apothic_compats:head","apothic_compats:necklace","apothic_compats:charm","apothic_compats:curio","apothic_compats:brooch","apothic_compats:rune","apothic_compats:an_focus"]}`.
- Parâmetros exatos: `{"attribute":"minecraft:player.sneaking_speed","operation":"add_multiplied_total","values":{"cracked":0.05,"chipped":0.1,"flawed":0.15,"normal":0.2,"flawless":0.25,"perfect":0.3}}`.

## Contrato e limites

[Seleção e consumidores compartilhados](EVIDENCE-EXTRA-GEM-BONUSES-8.8.0.md). AttributeBonus emite modificadores na categoria do item socketado; mapa de pureza discreto. Operações nativas ADD_VALUE, ADD_MULTIPLIED_BASE, ADD_MULTIPLIED_TOTAL não são intercambiáveis. Não criar gema nova nem somar classes conflitantes. Categorias stock confrontadas e consumidor final delimitado abaixo; dependências e configuração efetiva não presumidas. Sem custo, cast ou cooldown próprio quando tipo atributo; estado do socket e pureza pertence ao host. STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Confronto com gema stock 8.8.0

[JSON base](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/gems/core/lightning.json), blob `678ef131c370f8451fb73262f461dc4d9f2bb863`; unique=false, min_purity=cracked; categorias stock `apotheosis:bow, apotheosis:breaker, apotheosis:shears, apotheosis:leggings, apotheosis:boots`. Classes extras acima disjuntas entre si e das categorias base por IDs stock. Não prova coexistência com datapacks alheios. A pureza efetiva é elevada ao mínimo da gema base; mapas não contêm valores implícitos. Unique limita repetição da mesma gema em sockets válidos do mesmo item, não do jogador inteiro.

## Fechamento N2 — consumidor final

Curios: player.sneaking_speed base .3 [0,1], ADD_MULTIPLIED_TOTAL. LocalPlayer lê atributo e passa fator a input.tick(isMovingSlowly,f), KeyboardInput multiplica eixos por f se slowDown; NeoForge onMovementInputUpdate posterior. Com base .3 sem outros modifiers, perfect .30 dá .39 como fator de input, não m/s. Uso de item sem passageiro aplica multiplicador .2 subsequente; demais listeners podem alterar. Não garante stealth.

[Evidência dos atributos vanilla e integrações](EVIDENCE-EXTRA-GEM-ATTRIBUTE-CONSUMERS-1.21.1.md). [Seleção e custos](EVIDENCE-EXTRA-GEM-BONUSES-8.8.0.md). Gema base 8.8.0 confrontada; bônus adicional não gema nova. Sem paridade binária, launch, config efetiva, hook ou QA; NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
