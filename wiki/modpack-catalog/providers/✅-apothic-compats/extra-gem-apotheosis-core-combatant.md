# Extra Gem Apotheosis Core Combatant

**⚠️ Parcial/condicionado** — recurso de bônus adicional de Apothic Compats 0.2.4.2, não nova gema stock.

## Identidade e parâmetros

Gema alvo `apotheosis:core/combatant`; registry `apotheosis:extra_gem_bonus`. Source `ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4`; JAR declarado SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75, SHA-256 não verificado.

### `apothic_compats:curios/apotheosis/core/combatant`

[JSON upstream](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/extra_gem_bonuses/curios/apotheosis/core/combatant.json) — blob `e2f1ca99a61382769785d91420c7d38ad85a7fbe`. Condições: `[{"type":"neoforge:mod_loaded","modid":"curios"}]`.

- Tipo `apotheosis:attribute`; classe `{"key":"curios","types":["apothic_compats:hands","apothic_compats:bracelet","apothic_compats:ring","apothic_compats:body","apothic_compats:back","apothic_compats:belt","apothic_compats:feet","apothic_compats:head","apothic_compats:necklace","apothic_compats:charm","apothic_compats:curio","apothic_compats:brooch","apothic_compats:rune","apothic_compats:an_focus"]}`.
- Parâmetros exatos: `{"attribute":"apothic_attributes:crit_chance","operation":"add_multiplied_total","values":{"flawed":0.25,"normal":0.3,"flawless":0.35,"perfect":0.4}}`.

### `apothic_compats:malum/apotheosis/core/combatant`

[JSON upstream](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/extra_gem_bonuses/malum/apotheosis/core/combatant.json) — blob `57881c5392e1792978a5b79b57f2e8cc4aca8f24`. Condições: `[{"type":"neoforge:mod_loaded","modid":"malum"}]`.

- Tipo `apotheosis:attribute`; classe `"apothic_compats:staff"`.
- Parâmetros exatos: `{"attribute":"apothic_attributes:projectile_damage","operation":"add_value","values":{"cracked":0.1,"chipped":0.2,"flawed":0.3,"normal":0.4,"flawless":0.5,"perfect":0.6}}`.

## Contrato e limites

[Seleção e consumidores compartilhados](EVIDENCE-EXTRA-GEM-BONUSES-8.8.0.md). AttributeBonus emite modificadores na categoria do item socketado; mapa de pureza discreto. Operações nativas ADD_VALUE, ADD_MULTIPLIED_BASE, ADD_MULTIPLIED_TOTAL não são intercambiáveis. Não criar gema nova nem somar classes conflitantes. Pendente: validar categorias contra a definição stock e consumidor final de cada atributo; dependências e configuração efetiva não presumidas. Sem custo, cast ou cooldown próprio quando tipo atributo; estado do socket e pureza pertence ao host. STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
