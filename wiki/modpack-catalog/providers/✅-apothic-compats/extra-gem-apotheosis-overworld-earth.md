# Extra Gem Apotheosis Overworld Earth

**✅ Contrato técnico estático certificado — aplicação condicionada** — recurso de bônus adicional de Apothic Compats 0.2.4.2, não nova gema stock.

## Identidade e parâmetros

Gema alvo `apotheosis:overworld/earth`; registry dinâmico `extra_gem_bonuses`; codec `apotheosis:extra_gem_bonus`. Source `ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4`; JAR declarado SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75, SHA-256 não verificado.

### `apothic_compats:curios/apotheosis/overworld/earth`

[JSON upstream](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/extra_gem_bonuses/curios/apotheosis/overworld/earth.json) — blob `865bb8ef3bbfd16a6f694913202efe9c115c3a61`. Condições: `[{"type":"neoforge:mod_loaded","modid":"curios"}]`.

- Tipo `apotheosis:attribute`; classe `{"key":"curios","types":["apothic_compats:hands","apothic_compats:bracelet","apothic_compats:ring","apothic_compats:body","apothic_compats:back","apothic_compats:belt","apothic_compats:feet","apothic_compats:head","apothic_compats:necklace","apothic_compats:charm","apothic_compats:curio","apothic_compats:brooch","apothic_compats:rune","apothic_compats:an_focus"]}`.
- Parâmetros exatos: `{"attribute":"apothic_attributes:mining_speed","operation":"add_multiplied_base","values":{"flawed":0.1,"normal":0.15,"flawless":0.2,"perfect":0.3}}`.

### `apothic_compats:malum/apotheosis/overworld/earth`

[JSON upstream](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/extra_gem_bonuses/malum/apotheosis/overworld/earth.json) — blob `ce3162ab1d3f33341e49396a19eb415be3b70520`. Condições: `[{"type":"neoforge:mod_loaded","modid":"malum"}]`.

- Tipo `apotheosis:enchantment`; classe `"apothic_compats:scythe"`.
- Parâmetros exatos: `{"enchantment":"malum:rebound","mode":"existing","values":{"flawed":1,"normal":2,"flawless":3,"perfect":4}}`.
- Tipo `apotheosis:enchantment`; classe `"apothic_compats:staff"`.
- Parâmetros exatos: `{"enchantment":"malum:capacitor","mode":"existing","values":{"flawed":1,"normal":2,"flawless":3,"perfect":4}}`.

## Contrato e limites

[Seleção e consumidores compartilhados](EVIDENCE-EXTRA-GEM-BONUSES-8.8.0.md). Cada categoria aceita apenas um bônus por gema; AttributeBonus usa mapa de pureza discreto e operação nativa; MultiAttrBonus emite modificadores indexados, quando aplicável. Não somar categorias ou extrapolar purezas. Consumidores finais comprovados abaixo. Dependências e configuração efetiva não presumidas. Sem custo, cast ou cooldown próprio quando tipo atributo; sockets e pureza pertencem ao host. STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Confronto com gema stock 8.8.0

[JSON base](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/gems/overworld/earth.json), blob `f7974e9defe5f8d90662533a628e95aaf88d3c4a`; unique=true, min_purity=flawed; categorias stock `apotheosis:melee_weapon, apotheosis:trident, apotheosis:chestplate, apotheosis:leggings, apotheosis:breaker, apotheosis:shears`. Classes extras acima disjuntas entre si e das categorias base por IDs stock. Não prova coexistência com datapacks alheios. A pureza efetiva é elevada ao mínimo da gema base; mapas não contêm valores implícitos. Unique limita repetição da mesma gema em sockets válidos do mesmo item, não do jogador inteiro.

## Consumidores finais — Earth

Curios MINING_SPEED ADD_MULTIPLIED_BASE: isolado sobre base1 resulta 1+m, BreakSpeed HIGH multiplica newSpeed. Foice/staff EXISTING adiciona magnitude 1..4 somente ao encantamento efetivo positivo. Rebound controla cooldown de retorno C=120−35(L−1) ou (C+30)×2 maelstrom; fórmula não clampa C, não confundir com cooldown de spell. Capacitor usa atributo charge_capacity linear L em mainhand, B=3×floor(capacidade), não substitui dívida/custo. O limite de nível do JSON não limita diretamente o nível virtual; Mutable cap255; fallback persistido sem lookup.

[Prova dos consumidores Malum/AA e encantamentos virtuais](EVIDENCE-MALUM-GEM-CONSUMERS-1.8.2.md). [Seleção e custos de sockets](EVIDENCE-EXTRA-GEM-BONUSES-8.8.0.md). Perfis stock disjuntos e pureza efetiva preservados; Curios depende de carregamento compatível. Sem QA física, SHA-256 ou mutação.
