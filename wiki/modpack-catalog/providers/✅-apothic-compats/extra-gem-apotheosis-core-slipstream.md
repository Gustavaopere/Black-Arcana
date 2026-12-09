# Extra Gem Apotheosis Core Slipstream

**✅ Contrato técnico estático delimitado — source pinado, condicionado a dependências/configuração** — recurso de bônus adicional de Apothic Compats 0.2.4.2, não nova gema stock.

## Identidade e parâmetros

Gema alvo `apotheosis:core/slipstream`; registry dinâmico `extra_gem_bonuses`; codec `apotheosis:extra_gem_bonus`. Source `ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4`; JAR declarado SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75, SHA-256 não verificado.

### `apothic_compats:curios/apotheosis/core/slipstream`

[JSON upstream](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/extra_gem_bonuses/curios/apotheosis/core/slipstream.json) — blob `f11002e2f3faba1351d2ee693c824086ffeb4b63`. Condições: `[{"type":"neoforge:mod_loaded","modid":"curios"}]`.

- Tipo `apotheosis:attribute`; classe `{"key":"curios","types":["apothic_compats:hands","apothic_compats:bracelet","apothic_compats:ring","apothic_compats:body","apothic_compats:back","apothic_compats:belt","apothic_compats:feet","apothic_compats:head","apothic_compats:necklace","apothic_compats:charm","apothic_compats:curio","apothic_compats:brooch","apothic_compats:rune","apothic_compats:an_focus"]}`.
- Parâmetros exatos: `{"attribute":"minecraft:generic.movement_speed","operation":"add_multiplied_total","values":{"cracked":0.1,"chipped":0.15,"flawed":0.2,"normal":0.25,"flawless":0.3,"perfect":0.35}}`.

### `apothic_compats:malum/apotheosis/core/slipstream`

[JSON upstream](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/extra_gem_bonuses/malum/apotheosis/core/slipstream.json) — blob `d003f2e7689e7f3d36731c84a9443de18b10a038`. Condições: `[{"type":"neoforge:mod_loaded","modid":"malum"}]`.

- Tipo `apotheosis:attribute`; classe `"apothic_compats:staff"`.
- Parâmetros exatos: `{"attribute":"malum:charge_duration","operation":"add_value","values":{"cracked":-1,"chipped":-2,"flawed":-3,"normal":-4,"flawless":-5,"perfect":-6}}`.
- Tipo `apotheosis:attribute`; classe `"apothic_compats:scythe"`.
- Parâmetros exatos: `{"attribute":"minecraft:generic.attack_speed","operation":"add_multiplied_base","values":{"cracked":0.1,"chipped":0.15,"flawed":0.25,"normal":0.35,"flawless":0.45,"perfect":0.6}}`.

## Contrato e limites

[Seleção e consumidores compartilhados](EVIDENCE-EXTRA-GEM-BONUSES-8.8.0.md). Cada categoria aceita apenas um bônus por gema; AttributeBonus usa mapa de pureza discreto e operação nativa; MultiAttrBonus emite modificadores indexados, quando aplicável. Não somar categorias ou extrapolar purezas. Dependências e configuração efetiva não presumidas. Sem custo, cast ou cooldown próprio quando tipo atributo; sockets e pureza pertencem ao host. STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Confronto com gema stock 8.8.0

[JSON base](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/gems/core/slipstream.json), blob `5920aabc99a985a4b2a1d2a913690b022013de4b`; unique=true, min_purity=cracked; categorias stock `apotheosis:bow, apotheosis:breaker, apotheosis:shears, apotheosis:boots`. Classes extras acima disjuntas entre si e das categorias base por IDs stock. Não prova coexistência com datapacks alheios. A pureza efetiva é elevada ao mínimo da gema base; mapas não contêm valores implícitos. Unique limita repetição da mesma gema em sockets válidos do mesmo item, não do jogador inteiro.

## Consumidor final — contrato estático de fonte

Curios MOVEMENT_SPEED ADD_MULTIPLIED_TOTAL, base genérica .7, player .1 [0,1024], movimento solo speed*.21600002/friction³, demais ramos nativos distintos. Staff CHARGE_DURATION ADD_VALUE, base0 [0,2048], T=20*atributo efetivo; use T≤0 dispara pct1 servidor, onUseTick release se T≤0; caso positivo pct=min(T,72000−remaining)/T; fullyCharged=72000−ceil(T). Não modifica recovery ou capacidade. Scythe ATTACK_SPEED ADD_MULTIPLIED_BASE, base4 [0,1024]; recuperação 20/S ticks, h=clamp((ticker+.5)/(20/S),0,1), dano base ×(.2+.8h²); não tempo de conjuração. [Curios Windswept](affix-curios-attribute-windswept.md) · [Staff Agile](affix-staff-ranged-attribute-agile.md) · [Scythe Graceful](affix-scythe-attribute-graceful.md).

B=base+ΣADD_VALUE; C=B*(1+ΣADD_MULTIPLIED_BASE); final=clamp(C*Π(1+ADD_MULTIPLIED_TOTAL)), não usar magnitude como resultado direto. [Cadeia sockets/equipamento](EVIDENCE-EXTRA-GEM-BONUSES-8.8.0.md): AdventureEvents.affixModifiers → SocketHelper.getGems → SocketedGems.addModifiers → GemInstance.addModifiers → codec AttributeBonus/MultiAttrBonus, grupo de slots da categoria; CurioAttributeModifierEvent adapta para StackAttributeModifiersEvent conforme [evidência Curios](EVIDENCE-CURIOS-9.6.1.md) e [AA 2.10.1](../✅-apothic-attributes/systems/curios-modifier-composition.md). Sem cast, mana, charges, CD, duração ou alvo externo próprios; socketing recipe consome gema por fluxo nativo, helper retorna cópia. Configuração/artefato físico não comprovados, Curios condicionado ao carregamento compatível. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
