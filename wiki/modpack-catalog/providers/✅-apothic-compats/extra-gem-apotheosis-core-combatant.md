# Extra Gem Apotheosis Core Combatant

**✅ Contrato técnico estático delimitado — source pinado, condicionado a dependências/configuração** — recurso de bônus adicional de Apothic Compats 0.2.4.2, não nova gema stock.

## Identidade e parâmetros

Gema alvo `apotheosis:core/combatant`; registry dinâmico `extra_gem_bonuses`; codec `apotheosis:extra_gem_bonus`. Source `ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4`; JAR declarado SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75, SHA-256 não verificado.

### `apothic_compats:curios/apotheosis/core/combatant`

[JSON upstream](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/extra_gem_bonuses/curios/apotheosis/core/combatant.json) — blob `e2f1ca99a61382769785d91420c7d38ad85a7fbe`. Condições: `[{"type":"neoforge:mod_loaded","modid":"curios"}]`.

- Tipo `apotheosis:attribute`; classe `{"key":"curios","types":["apothic_compats:hands","apothic_compats:bracelet","apothic_compats:ring","apothic_compats:body","apothic_compats:back","apothic_compats:belt","apothic_compats:feet","apothic_compats:head","apothic_compats:necklace","apothic_compats:charm","apothic_compats:curio","apothic_compats:brooch","apothic_compats:rune","apothic_compats:an_focus"]}`.
- Parâmetros exatos: `{"attribute":"apothic_attributes:crit_chance","operation":"add_multiplied_total","values":{"flawed":0.25,"normal":0.3,"flawless":0.35,"perfect":0.4}}`.

### `apothic_compats:malum/apotheosis/core/combatant`

[JSON upstream](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/extra_gem_bonuses/malum/apotheosis/core/combatant.json) — blob `57881c5392e1792978a5b79b57f2e8cc4aca8f24`. Condições: `[{"type":"neoforge:mod_loaded","modid":"malum"}]`.

- Tipo `apotheosis:attribute`; classe `"apothic_compats:staff"`.
- Parâmetros exatos: `{"attribute":"apothic_attributes:projectile_damage","operation":"add_value","values":{"cracked":0.1,"chipped":0.2,"flawed":0.3,"normal":0.4,"flawless":0.5,"perfect":0.6}}`.

## Contrato e limites

[Seleção e consumidores compartilhados](EVIDENCE-EXTRA-GEM-BONUSES-8.8.0.md). AttributeBonus emite modificadores na categoria do item socketado; mapa de pureza discreto. Operações nativas ADD_VALUE, ADD_MULTIPLIED_BASE, ADD_MULTIPLIED_TOTAL não são intercambiáveis. Não criar gema nova nem somar classes conflitantes. dependências e configuração efetiva não presumidas. Sem custo, cast ou cooldown próprio quando tipo atributo; estado do socket e pureza pertence ao host. STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Confronto com gema stock 8.8.0

[JSON base](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/gems/core/combatant.json), blob `81d2b30b9e21a864ddfd13f631024d52ccdb86d3`; unique=true, min_purity=cracked; categorias stock `apotheosis:bow, apotheosis:trident, apotheosis:chestplate, apotheosis:leggings, apotheosis:melee_weapon`. Classes extras acima disjuntas entre si e das categorias base por IDs stock. Não prova coexistência com datapacks alheios. A pureza efetiva é elevada ao mínimo da gema base; mapas não contêm valores implícitos. Unique limita repetição da mesma gema em sockets válidos do mesmo item, não do jogador inteiro.

## Consumidor final — contrato estático de fonte

Curios CRIT_CHANCE ADD_MULTIPLIED_TOTAL, base .05 [0,10]; AA LivingIncomingDamageEvent HIGH causador LivingEntity, exclui cannot_critically_strike; enquanto RNG da vítima≤C e M>1, soma D original*(M−1), C−=1, M*=.85. Malum PROJECTILE_DAMAGE ADD_VALUE, base1 [0,10]; AttributeEvents.projDmg HIGHEST exige directEntity Projectile e causing LivingEntity, D*=atributo atual do owner, não snapshot; bolts staff têm esse par de entidades, sujeito aos gates nativos. [Intricate](affix-curios-attribute-intricate.md) · [Projectile Damage](../✅-apothic-attributes/attributes/projectile-damage.md) · [Staff](EVIDENCE-MALUM-STAFF-1.8.2.md).

B=base+ΣADD_VALUE; C=B*(1+ΣADD_MULTIPLIED_BASE); final=clamp(C*Π(1+ADD_MULTIPLIED_TOTAL)), não usar magnitude como resultado direto. [Cadeia sockets/equipamento](EVIDENCE-EXTRA-GEM-BONUSES-8.8.0.md): AdventureEvents.affixModifiers → SocketHelper.getGems → SocketedGems.addModifiers → GemInstance.addModifiers → codec AttributeBonus/MultiAttrBonus, grupo de slots da categoria; CurioAttributeModifierEvent adapta para StackAttributeModifiersEvent conforme [evidência Curios](EVIDENCE-CURIOS-9.6.1.md) e [AA 2.10.1](../✅-apothic-attributes/systems/curios-modifier-composition.md). Sem cast, mana, charges, CD, duração ou alvo externo próprios; socketing recipe consome gema por fluxo nativo, helper retorna cópia. Configuração/artefato físico não comprovados, Curios condicionado ao carregamento compatível. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
