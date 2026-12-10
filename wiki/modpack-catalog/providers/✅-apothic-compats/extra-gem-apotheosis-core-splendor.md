# Extra Gem Apotheosis Core Splendor

**✅ Contrato técnico estático certificado — aplicação condicionada** — recurso de bônus adicional de Apothic Compats 0.2.4.2, não nova gema stock.

## Identidade e parâmetros

Gema alvo `apotheosis:core/splendor`; registry dinâmico `extra_gem_bonuses`; codec `apotheosis:extra_gem_bonus`. Source `ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4`; JAR declarado SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75, SHA-256 não verificado.

### `apothic_compats:curios/apotheosis/core/splendor`

[JSON upstream](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/extra_gem_bonuses/curios/apotheosis/core/splendor.json) — blob `f6a42e86d8ca34d2bc18a9664aba9342fb08ad2c`. Condições: `[{"type":"neoforge:mod_loaded","modid":"curios"}]`.

- Tipo `apotheosis:attribute`; classe `{"key":"curios","types":["apothic_compats:hands","apothic_compats:bracelet","apothic_compats:ring","apothic_compats:body","apothic_compats:back","apothic_compats:belt","apothic_compats:feet","apothic_compats:head","apothic_compats:necklace","apothic_compats:charm","apothic_compats:curio","apothic_compats:brooch","apothic_compats:rune","apothic_compats:an_focus"]}`.
- Parâmetros exatos: `{"attribute":"apothic_attributes:healing_received","operation":"add_multiplied_total","values":{"cracked":0.05,"chipped":0.1,"flawed":0.15,"normal":0.25,"flawless":0.35,"perfect":0.45}}`.

### `apothic_compats:malum/apotheosis/core/splendor`

[JSON upstream](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/extra_gem_bonuses/malum/apotheosis/core/splendor.json) — blob `87ee8f239cc90d92fff6daa0aa1ddb6992e3a508`. Condições: `[{"type":"neoforge:mod_loaded","modid":"malum"}]`.

- Tipo `apotheosis:attribute`; classe `{"key":"malum_weapon","types":["apothic_compats:scythe","apothic_compats:staff"]}`.
- Parâmetros exatos: `{"attribute":"malum:spirit_spoils","operation":"add_value","values":{"cracked":1,"chipped":2,"flawed":3,"normal":4,"flawless":5,"perfect":6}}`.

## Contrato e limites

[Seleção e consumidores compartilhados](EVIDENCE-EXTRA-GEM-BONUSES-8.8.0.md). Cada categoria aceita apenas um bônus por gema; AttributeBonus usa mapa de pureza discreto e operação nativa; MultiAttrBonus emite modificadores indexados, quando aplicável. Não somar categorias ou extrapolar purezas. Consumidores finais comprovados abaixo. Dependências e configuração efetiva não presumidas. Sem custo, cast ou cooldown próprio quando tipo atributo; sockets e pureza pertencem ao host. STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Confronto com gema stock 8.8.0

[JSON base](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/gems/core/splendor.json), blob `df5380aee2702874b3c100a49a5df03ce839d237`; unique=false, min_purity=cracked; categorias stock `apotheosis:helmet, apotheosis:chestplate, apotheosis:leggings, apotheosis:boots, apotheosis:melee_weapon, apotheosis:trident, apotheosis:bow, apotheosis:breaker`. Classes extras acima disjuntas entre si e das categorias base por IDs stock. Não prova coexistência com datapacks alheios. A pureza efetiva é elevada ao mínimo da gema base; mapas não contêm valores implícitos. Unique limita repetição da mesma gema em sockets válidos do mesmo item, não do jogador inteiro.

## Consumidores finais — Splendor

Curios aplica ADD_MULTIPLIED_TOTAL à cura recebida; base 1, se isolado resulta 1+m (m da pureza). No LivingHealEvent HIGH o host multiplica cura solicitada pelo atributo efetivo, cancela se <=0. Malum staff/scythe, ADD_VALUE Spirit Spoils: +1..6 ao atributo efetivo; piso antes de ModifySpiritSpoilsEvent, cada unidade positiva resultante aumenta um count de tipo aleatório da lista de espíritos existente. Gatilho LivingDeathEvent, exclusões e fallback de atacante conforme evidência. Não garante drops de todo alvo.

[Prova dos consumidores Malum/AA e encantamentos virtuais](EVIDENCE-MALUM-GEM-CONSUMERS-1.8.2.md). [Seleção e custos de sockets](EVIDENCE-EXTRA-GEM-BONUSES-8.8.0.md). Perfis stock disjuntos e pureza efetiva preservados; Curios depende de carregamento compatível. Sem QA física, SHA-256 ou mutação.
