# Extra Gem Apotheosis Core Tyrannical

**✅ Contrato técnico estático delimitado — source pinado, condicionado a dependências/configuração** — recurso de bônus adicional de Apothic Compats 0.2.4.2, não nova gema stock.

## Identidade e parâmetros

Gema alvo `apotheosis:core/tyrannical`; registry dinâmico `extra_gem_bonuses`; codec `apotheosis:extra_gem_bonus`. Source `ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4`; JAR declarado SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75, SHA-256 não verificado.

### `apothic_compats:curios/apotheosis/core/tyrannical`

[JSON upstream](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/extra_gem_bonuses/curios/apotheosis/core/tyrannical.json) — blob `9cda866cc73896d56e3c2153fef389f5fbb86308`. Condições: `[{"type":"neoforge:mod_loaded","modid":"curios"}]`.

- Tipo `apotheosis:multi_attribute`; classe `{"key":"curios","types":["apothic_compats:hands","apothic_compats:bracelet","apothic_compats:ring","apothic_compats:body","apothic_compats:back","apothic_compats:belt","apothic_compats:feet","apothic_compats:head","apothic_compats:necklace","apothic_compats:charm","apothic_compats:curio","apothic_compats:brooch","apothic_compats:rune","apothic_compats:an_focus"]}`.
- Parâmetros exatos: `{"desc":"bonus.apotheosis:multi_attr.desc.and","modifiers":[{"attribute":"apothic_attributes:experience_gained","operation":"add_multiplied_base","values":{"cracked":0.1,"chipped":0.15,"flawed":0.2,"normal":0.35,"flawless":0.5,"perfect":0.65}},{"attribute":"minecraft:generic.luck","operation":"add_value","values":{"cracked":-1,"chipped":-2,"flawed":-3,"normal":-4,"flawless":-5,"perfect":-7}}]}`.

## Contrato e limites

[Seleção e consumidores compartilhados](EVIDENCE-EXTRA-GEM-BONUSES-8.8.0.md). Cada categoria aceita apenas um bônus por gema; AttributeBonus usa mapa de pureza discreto e operação nativa; MultiAttrBonus emite modificadores indexados, quando aplicável. Não somar categorias ou extrapolar purezas. Dependências e configuração efetiva não presumidas. Sem custo, cast ou cooldown próprio quando tipo atributo; sockets e pureza pertencem ao host. STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Confronto com gema stock 8.8.0

[JSON base](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/gems/core/tyrannical.json), blob `3b0b4dc6e8863183a1f300d7ff44e82087d7a364`; unique=true, min_purity=cracked; categorias stock `apotheosis:melee_weapon, apotheosis:trident, apotheosis:chestplate, apotheosis:leggings, apotheosis:shield, apotheosis:boots, apotheosis:bow`. Classes extras acima disjuntas entre si e das categorias base por IDs stock. Não prova coexistência com datapacks alheios. A pureza efetiva é elevada ao mínimo da gema base; mapas não contêm valores implícitos. Unique limita repetição da mesma gema em sockets válidos do mesmo item, não do jogador inteiro.

## Consumidor final — contrato estático de fonte

MultiAttrBonus emite ambos os atributos por salts distintos; mapas de pureza coincidentes. EXPERIENCE_GAINED ADD_MULTIPLIED_BASE, base1 [0,1000], AttributeEvents.blockBreak(BlockDropsEvent) exige breaker LivingEntity; mobXp(LivingExperienceDropEvent) exige attackingPlayer; XP'=(int)(XP*atributo), não modifica orbes existentes. LUCK ADD_VALUE negativo, base0 [-1024,1024], Player.getLuck, GenContext.forPlayerAtPos lê sorte viva; forLoot usa sorte do contexto. TieredWeights w+round(luck*q), filtros peso positivo; vanilla LootPool rolls+floor(bonusRolls*luck) e EntryBase max(0,floor(w+q*luck)). Não garantia de loot. [Experienced](affix-curios-attribute-experienced.md) · [Lucky](affix-curios-attribute-lucky.md).

B=base+ΣADD_VALUE; C=B*(1+ΣADD_MULTIPLIED_BASE); final=clamp(C*Π(1+ADD_MULTIPLIED_TOTAL)), não usar magnitude como resultado direto. [Cadeia sockets/equipamento](EVIDENCE-EXTRA-GEM-BONUSES-8.8.0.md): AdventureEvents.affixModifiers → SocketHelper.getGems → SocketedGems.addModifiers → GemInstance.addModifiers → codec AttributeBonus/MultiAttrBonus, grupo de slots da categoria; CurioAttributeModifierEvent adapta para StackAttributeModifiersEvent conforme [evidência Curios](EVIDENCE-CURIOS-9.6.1.md) e [AA 2.10.1](../✅-apothic-attributes/systems/curios-modifier-composition.md). Sem cast, mana, charges, CD, duração ou alvo externo próprios; socketing recipe consome gema por fluxo nativo, helper retorna cópia. Configuração/artefato físico não comprovados, Curios condicionado ao carregamento compatível. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
