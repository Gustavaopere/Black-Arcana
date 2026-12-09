# Extra Gem Apotheosis Twilight Forest

**✅ Contrato técnico estático delimitado — source pinado, condicionado a dependências/configuração** — recurso de bônus adicional de Apothic Compats 0.2.4.2, não nova gema stock.

## Identidade e parâmetros

Gema alvo `apotheosis:twilight/forest`; registry dinâmico `extra_gem_bonuses`; codec `apotheosis:extra_gem_bonus`. Source `ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4`; JAR declarado SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75, SHA-256 não verificado.

### `apothic_compats:curios/apotheosis/twilight/forest`

[JSON upstream](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/extra_gem_bonuses/curios/apotheosis/twilight/forest.json) — blob `e2f3d2e88be3f7ecccc810fca282011fd943823b`. Condições: `[{"type":"neoforge:mod_loaded","modid":"curios"},{"type":"neoforge:mod_loaded","modid":"twilightforest"}]`.

- Tipo `apotheosis:attribute`; classe `{"key":"curios","types":["apothic_compats:hands","apothic_compats:bracelet","apothic_compats:ring","apothic_compats:body","apothic_compats:back","apothic_compats:belt","apothic_compats:feet","apothic_compats:head","apothic_compats:necklace","apothic_compats:charm","apothic_compats:curio","apothic_compats:brooch","apothic_compats:rune","apothic_compats:an_focus"]}`.
- Parâmetros exatos: `{"attribute":"apothic_attributes:crit_damage","operation":"add_multiplied_base","values":{"flawed":0.15000000596046448,"normal":0.25,"flawless":0.3499999940395355,"perfect":0.5}}`.

## Contrato e limites

[Seleção e consumidores compartilhados](EVIDENCE-EXTRA-GEM-BONUSES-8.8.0.md). Cada categoria aceita apenas um bônus por gema; pureza discreta e categoria do item socketado. AttributeBonus emite modificador, MobEffectBonus usa alvo conforme enum e cooldown por receptor/ID da gema quando aplicável; outros codecs exigem validação específica. Não somar categorias ou extrapolar purezas. Dependências e configuração efetiva não presumidas. Sem cast/mana próprios; custos, estado e cooldown efetivos dependem do codec. STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Confronto com gema stock 8.8.0

[JSON base](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/gems/twilight/forest.json), blob `2a6e74d0eaf9cecd596eeac12deb80f1a3e1c8db`; unique=true, min_purity=flawed; categorias stock `apotheosis:melee_weapon, apotheosis:trident, apotheosis:bow, apotheosis:shield, apotheosis:breaker, apotheosis:chestplate`; condição mod_loaded twilightforest. Classes extras acima disjuntas entre si e das categorias base por IDs stock. Não prova coexistência com datapacks alheios. A pureza efetiva é elevada ao mínimo da gema base; mapas não contêm valores implícitos. Unique limita repetição da mesma gema em sockets válidos do mesmo item, não do jogador inteiro.

## Consumidor final — contrato estático de fonte

CRIT_DAMAGE base1.5 [1,100], operação exata acima. AA apothCriticalStrike HIGH causador LivingEntity, fora de cannot_critically_strike; enquanto RNG vítima≤C e M>1 soma D original*(M−1), C−=1, M*=.85. vanillaCritDmg CriticalHitEvent HIGH, isVanillaCritical, multiplier=max(anterior,M). Não garante crítico nem dano final. [Crit Damage](../✅-apothic-attributes/attributes/crit-damage.md).

B=base+ΣADD_VALUE; C=B*(1+ΣADD_MULTIPLIED_BASE); final=clamp(C*Π(1+ADD_MULTIPLIED_TOTAL)), não usar magnitude como resultado direto. [Cadeia sockets/equipamento](EVIDENCE-EXTRA-GEM-BONUSES-8.8.0.md): AdventureEvents.affixModifiers → SocketHelper.getGems → SocketedGems.addModifiers → GemInstance.addModifiers → codec AttributeBonus/MultiAttrBonus, grupo de slots da categoria; CurioAttributeModifierEvent adapta para StackAttributeModifiersEvent conforme [evidência Curios](EVIDENCE-CURIOS-9.6.1.md) e [AA 2.10.1](../✅-apothic-attributes/systems/curios-modifier-composition.md). Sem cast, mana, charges, CD, duração ou alvo externo próprios; socketing recipe consome gema por fluxo nativo, helper retorna cópia. Configuração/artefato físico não comprovados, Curios condicionado ao carregamento compatível. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
