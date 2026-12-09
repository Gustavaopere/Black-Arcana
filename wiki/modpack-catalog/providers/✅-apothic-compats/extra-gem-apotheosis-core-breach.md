# Extra Gem Apotheosis Core Breach

**✅ Contrato técnico estático delimitado — source pinado, condicionado a dependências/configuração** — recurso de bônus adicional de Apothic Compats 0.2.4.2, não nova gema stock.

## Identidade e parâmetros

Gema alvo `apotheosis:core/breach`; registry dinâmico `extra_gem_bonuses`; codec `apotheosis:extra_gem_bonus`. Source `ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4`; JAR declarado SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75, SHA-256 não verificado.

### `apothic_compats:curios/apotheosis/core/breach`

[JSON upstream](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/extra_gem_bonuses/curios/apotheosis/core/breach.json) — blob `14af549b4c76692c86acc81bab25464d330cda9b`. Condições: `[{"type":"neoforge:mod_loaded","modid":"curios"}]`.

- Tipo `apotheosis:attribute`; classe `{"key":"curios","types":["apothic_compats:hands","apothic_compats:bracelet","apothic_compats:ring","apothic_compats:body","apothic_compats:back","apothic_compats:belt","apothic_compats:feet","apothic_compats:head","apothic_compats:necklace","apothic_compats:charm","apothic_compats:curio","apothic_compats:brooch","apothic_compats:rune","apothic_compats:an_focus"]}`.
- Parâmetros exatos: `{"attribute":"minecraft:generic.armor_toughness","operation":"add_value","values":{"cracked":1,"chipped":1.5,"flawed":2,"normal":2.5,"flawless":3,"perfect":5}}`.

### `apothic_compats:malum/apotheosis/core/breach`

[JSON upstream](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/extra_gem_bonuses/malum/apotheosis/core/breach.json) — blob `7bc01ef52290d049f9c5cf999247d35282e0092b`. Condições: `[{"type":"neoforge:mod_loaded","modid":"malum"}]`.

- Tipo `apotheosis:attribute`; classe `{"key":"malum_weapon","types":["apothic_compats:scythe","apothic_compats:staff"]}`.
- Parâmetros exatos: `{"attribute":"apothic_attributes:armor_shred","operation":"add_value","values":{"cracked":0.02500000037252903,"chipped":0.05000000074505806,"flawed":0.07500000298023224,"normal":0.15000000596046448,"flawless":0.25,"perfect":0.4000000059604645}}`.

## Contrato e limites

[Seleção e consumidores compartilhados](EVIDENCE-EXTRA-GEM-BONUSES-8.8.0.md). AttributeBonus emite modificadores na categoria do item socketado; mapa de pureza discreto. Operações nativas ADD_VALUE, ADD_MULTIPLIED_BASE, ADD_MULTIPLIED_TOTAL não são intercambiáveis. Não criar gema nova nem somar classes conflitantes. dependências e configuração efetiva não presumidas. Sem custo, cast ou cooldown próprio quando tipo atributo; estado do socket e pureza pertence ao host. STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Confronto com gema stock 8.8.0

[JSON base](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/gems/core/breach.json), blob `f0481c3e5f71b3b0269893e9e440714a2afbda7b`; unique=true, min_purity=cracked; categorias stock `apotheosis:melee_weapon, apotheosis:trident, apotheosis:breaker, apotheosis:shears, apotheosis:bow`. Classes extras acima disjuntas entre si e das categorias base por IDs stock. Não prova coexistência com datapacks alheios. A pureza efetiva é elevada ao mínimo da gema base; mapas não contêm valores implícitos. Unique limita repetição da mesma gema em sockets válidos do mesmo item, não do jogador inteiro.

## Consumidor final — contrato estático de fonte

Curios ARMOR_TOUGHNESS ADD_VALUE, base 0, faixa vanilla [0,20], Apotheosis 8.8.0 solicita teto 100; LivingEntity.getDamageAfterArmorAbsorb não BYPASSES_ARMOR; AA 2.10.1 default R=min(.02*T,.6), reduz eficácia de shred/pierce, não soma T à armadura. Malum ARMOR_SHRED ADD_VALUE, base 0 [0,2], causador LivingEntity, s>.001: X'=X*(1−s*(1−R)), antes de pierce. Armadura residual X>0: dano D*a/(a+X), a=10 se D<20 senão 10+(D−20)/2; X≤0: D*(1+.015*(-X)), defaults configuráveis. [Toughness](../✅-apotheosis/affixes/shield/attribute/steel_touched.md#registro-histórico-preservado--versão-880) · [Armor Shred](../✅-apothic-attributes/attributes/armor-shred.md).

B=base+ΣADD_VALUE; C=B*(1+ΣADD_MULTIPLIED_BASE); final=clamp(C*Π(1+ADD_MULTIPLIED_TOTAL)), não usar magnitude como resultado direto. [Cadeia sockets/equipamento](EVIDENCE-EXTRA-GEM-BONUSES-8.8.0.md): AdventureEvents.affixModifiers → SocketHelper.getGems → SocketedGems.addModifiers → GemInstance.addModifiers → codec AttributeBonus/MultiAttrBonus, grupo de slots da categoria; CurioAttributeModifierEvent adapta para StackAttributeModifiersEvent conforme [evidência Curios](EVIDENCE-CURIOS-9.6.1.md) e [AA 2.10.1](../✅-apothic-attributes/systems/curios-modifier-composition.md). Sem cast, mana, charges, CD, duração ou alvo externo próprios; socketing recipe consome gema por fluxo nativo, helper retorna cópia. Configuração/artefato físico não comprovados, Curios condicionado ao carregamento compatível. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
