# Extra Gem Apotheosis Overworld Royalty

**⚠️ Parcial/condicionado** — recurso de bônus adicional de Apothic Compats 0.2.4.2, não nova gema stock.

## Identidade e parâmetros

Gema alvo `apotheosis:overworld/royalty`; registry dinâmico `extra_gem_bonuses`; codec `apotheosis:extra_gem_bonus`. Source `ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4`; JAR declarado SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75, SHA-256 não verificado.

### `apothic_compats:curios/apotheosis/overworld/royalty`

[JSON upstream](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/extra_gem_bonuses/curios/apotheosis/overworld/royalty.json) — blob `4a70223133709c6a24f3fa6fe7f9460664627ddc`. Condições: `[{"type":"neoforge:mod_loaded","modid":"curios"}]`.

- Tipo `apotheosis:all_stats`; classe `{"key":"curios","types":["apothic_compats:hands","apothic_compats:bracelet","apothic_compats:ring","apothic_compats:body","apothic_compats:back","apothic_compats:belt","apothic_compats:feet","apothic_compats:head","apothic_compats:necklace","apothic_compats:charm","apothic_compats:curio","apothic_compats:brooch","apothic_compats:rune","apothic_compats:an_focus"]}`.
- Parâmetros exatos: `{"attributes":["minecraft:generic.max_health","minecraft:generic.knockback_resistance","minecraft:generic.movement_speed","minecraft:generic.attack_damage","minecraft:generic.attack_knockback","minecraft:generic.attack_speed","minecraft:generic.armor","minecraft:generic.armor_toughness","minecraft:generic.luck","minecraft:generic.step_height","minecraft:player.block_interaction_range","minecraft:player.entity_interaction_range","apothic_attributes:armor_pierce","apothic_attributes:armor_shred","apothic_attributes:arrow_damage","apothic_attributes:arrow_velocity","apothic_attributes:cold_damage","apothic_attributes:crit_chance","apothic_attributes:crit_damage","apothic_attributes:current_hp_damage","apothic_attributes:dodge_chance","apothic_attributes:experience_gained","apothic_attributes:fire_damage","apothic_attributes:ghost_health","apothic_attributes:healing_received","apothic_attributes:life_steal","apothic_attributes:mining_speed","apothic_attributes:overheal","apothic_attributes:prot_pierce","apothic_attributes:prot_shred","neoforge:swim_speed"],"operation":"add_multiplied_total","values":{"flawed":0.025,"normal":0.05,"flawless":0.075,"perfect":0.1}}`.

## Contrato e limites

[Seleção e consumidores compartilhados](EVIDENCE-EXTRA-GEM-BONUSES-8.8.0.md). Cada categoria aceita apenas um bônus por gema; AttributeBonus usa mapa de pureza discreto e operação nativa; MultiAttrBonus emite modificadores indexados, quando aplicável. Não somar categorias ou extrapolar purezas. Pendente: validar categorias contra definição stock e consumidor final de cada atributo ou efeito. Dependências e configuração efetiva não presumidas. Sem custo, cast ou cooldown próprio quando tipo atributo; sockets e pureza pertencem ao host. STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Confronto com gema stock 8.8.0

[JSON base](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/gems/overworld/royalty.json), blob `c0d78f19c780e41604ecf1c71887eaaeb6d4ae58`; unique=true, min_purity=flawed; categorias stock `apotheosis:helmet, apotheosis:breaker, apotheosis:bow, apotheosis:shield`. Classes extras acima disjuntas entre si e das categorias base por IDs stock. Não prova coexistência com datapacks alheios. A pureza efetiva é elevada ao mínimo da gema base; mapas não contêm valores implícitos. Unique limita repetição da mesma gema em sockets válidos do mesmo item, não do jogador inteiro.
