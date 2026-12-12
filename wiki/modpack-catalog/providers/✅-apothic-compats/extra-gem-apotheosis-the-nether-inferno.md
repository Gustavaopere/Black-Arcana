# Extra Gem Apotheosis The Nether Inferno

**✅ Contrato técnico estático certificado — aplicação condicionada** — recurso de bônus adicional de Apothic Compats 0.2.4.2, não nova gema stock.

## Identidade e parâmetros

Gema alvo `apotheosis:the_nether/inferno`; registry dinâmico `extra_gem_bonuses`; codec `apotheosis:extra_gem_bonus`. Source `ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4`; JAR declarado SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75, SHA-256 não verificado.

### `apothic_compats:curios/apotheosis/the_nether/inferno`

[JSON upstream](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/extra_gem_bonuses/curios/apotheosis/the_nether/inferno.json) — blob `5044462bedecf110bfc92e55a43ee535a3d1a43d`. Condições: `[{"type":"neoforge:mod_loaded","modid":"curios"}]`.

- Tipo `apotheosis:attribute`; classe `{"key":"curios","types":["apothic_compats:hands","apothic_compats:bracelet","apothic_compats:ring","apothic_compats:body","apothic_compats:back","apothic_compats:belt","apothic_compats:feet","apothic_compats:head","apothic_compats:necklace","apothic_compats:charm","apothic_compats:curio","apothic_compats:brooch","apothic_compats:rune","apothic_compats:an_focus"]}`.
- Parâmetros exatos: `{"attribute":"apothic_attributes:life_steal","operation":"add_value","values":{"cracked":0.05,"chipped":0.1,"flawed":0.15,"normal":0.2,"flawless":0.25,"perfect":0.45}}`.

### `apothic_compats:malum/apotheosis/the_nether/inferno`

[JSON upstream](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/extra_gem_bonuses/malum/apotheosis/the_nether/inferno.json) — blob `488ab2048017585a541337f5e794573fc0335a92`. Condições: `[{"type":"neoforge:mod_loaded","modid":"malum"}]`.

- Tipo `apotheosis:enchantment`; classe `{"key":"malum_weapon","types":["apothic_compats:scythe","apothic_compats:staff"]}`.
- Parâmetros exatos: `{"enchantment":"malum:spirit_plunder","values":{"flawed":1,"normal":2,"flawless":3,"perfect":4}}`.

## Contrato e limites

[Seleção e consumidores compartilhados](EVIDENCE-EXTRA-GEM-BONUSES-8.8.0.md). Cada categoria aceita apenas um bônus por gema; pureza discreta e categoria do item socketado. AttributeBonus emite modificador, MobEffectBonus usa alvo conforme enum e cooldown por receptor/ID da gema quando aplicável; outros codecs exigem validação específica. Não somar categorias ou extrapolar purezas. Consumidores finais comprovados abaixo. Dependências e configuração efetiva não presumidas. Sem cast/mana próprios; custos, estado e cooldown efetivos dependem do codec. STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Confronto com gema stock 8.8.0

[JSON base](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/gems/the_nether/inferno.json), blob `9c16ffc38322c54c19c6e119dd1e7afc4ca13b1c`; unique=true, min_purity=flawed; categorias stock `apotheosis:melee_weapon, apotheosis:trident, apotheosis:chestplate, apotheosis:breaker, apotheosis:helmet`; condição mod_loaded apothic_enchanting. Classes extras acima disjuntas entre si e das categorias base por IDs stock. Não prova coexistência com datapacks alheios. A pureza efetiva é elevada ao mínimo da gema base; mapas não contêm valores implícitos. Unique limita repetição da mesma gema em sockets válidos do mesmo item, não do jogador inteiro.

## Consumidores finais — Inferno

Curios LIFE_STEAL ADD_VALUE: somente dano físico com directEntity LivingEntity, heal(min(dano novo, HP anterior vítima) × S) se S>.001; depois multiplicador de cura. Malum scythe/staff: modo default SINGLE Spirit Plunder pode adicionar nível mesmo se ausente, 1..4 por pureza; atributo Spirit Spoils linear L em mainhand, sujeito à atualização de equipamento, piso/evento de bônus e escolha aleatória na coleta de espíritos. Não garante efeito do projétil nem multiplicação de todos os tipos de espírito.

[Prova dos consumidores Malum/AA e encantamentos virtuais](EVIDENCE-MALUM-GEM-CONSUMERS-1.8.2.md). [Seleção e custos de sockets](EVIDENCE-EXTRA-GEM-BONUSES-8.8.0.md). Perfis stock disjuntos e pureza efetiva preservados; Curios depende de carregamento compatível. Sem QA física, SHA-256 ou mutação.
