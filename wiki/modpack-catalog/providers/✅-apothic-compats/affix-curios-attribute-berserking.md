# Affix Curios Attribute Berserking

**✅ Contrato técnico estático delimitado — source pinado e SHA-1 da release; condicionado a Curios/config.**

## Identidade

Apothic Compats 0.2.4.2; JAR apothic_compats-0.2.4.2.jar; SHA-1 `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; CF 8483936. Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21. Source `ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4`; Apothic Attributes 2.10.1 e Apotheosis 8.8.0 declarados. Registro dinâmico apotheosis:affix. Regular e ancient são perfis de dados distintos de um mesmo mecanismo, não casts separados.

## `apothic_compats:curios/attribute/berserking`

- [JSON pinado](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/curios/attribute/berserking.json), blob `1a9fc22dd70a6c681a38cf20e13ff145bce38823`.
- Atributo `apothic_attributes:overheal`; operação `add_value`; codec `apotheosis:attribute`.
- Condições `[{"type":"neoforge:mod_loaded","modid":"curios"}]`; definição `{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.
- Categorias `["apothic_compats:back","apothic_compats:belt","apothic_compats:body","apothic_compats:bracelet","apothic_compats:charm","apothic_compats:curio","apothic_compats:feet","apothic_compats:hands","apothic_compats:head","apothic_compats:necklace","apothic_compats:ring","apothic_compats:brooch","apothic_compats:rune","apothic_compats:an_focus"]`.

| Raridade | Magnitude |
|---|---|
| apotheosis:common | 0.1–0.2; step 0.01 (default) |
| apotheosis:uncommon | 0.1–0.25; step 0.01 (default) |
| apotheosis:rare | 0.15–0.3; step 0.01 (default) |
| apotheosis:epic | 0.2–0.4; step 0.01 (default) |
| apotheosis:mythic | 0.35–0.5; step 0.01 (default) |

## `apothic_compats:curios/attribute/ancient/berserking`

- [JSON pinado](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/curios/attribute/ancient/berserking.json), blob `5700c08d796b7a6b1a6e7ebb91be2fac701b85f7`.
- Atributo `apothic_attributes:overheal`; operação `add_value`; codec `apotheosis:attribute`.
- Condições `[{"type":"neoforge:mod_loaded","modid":"curios"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`; definição `{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.
- Categorias `["apothic_compats:back","apothic_compats:belt","apothic_compats:body","apothic_compats:bracelet","apothic_compats:charm","apothic_compats:curio","apothic_compats:feet","apothic_compats:hands","apothic_compats:head","apothic_compats:necklace","apothic_compats:ring","apothic_compats:brooch","apothic_compats:rune","apothic_compats:an_focus"]`.

| Raridade | Magnitude |
|---|---|
| ancientreforging:ancient | 0.4–0.55; step 0.01 (default) |

## Causalidade, targeting, fórmula

[AttributeAffix.java 8.8.0](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AttributeAffix.java), blob c5740cb1f25040d9b941cc4a6a47d10318997dba: canApplyTo rejeita NONE e exige categoria/raridade elegíveis. AdventureEvents.affixModifiers(StackAttributeModifiersEvent) → AffixInstance.addModifiers → AttributeAffix.addModifiers → ModifierInst.build: ID da instância, magnitude e operação, grupo de slots da categoria. Retorna se categoria NONE ou atributo nulo. Nível L da stack e raridade persistem em apotheosis:affixes/rarity; geração normal [0,1), estado persistido admite até 2. StepFunction do [Placebo 9.9.2](https://github.com/Shadows-of-Fire/Placebo/blob/d0ca04e61ff805461fbc957e38f3f3741e18cdae/src/main/java/dev/shadowsoffire/placebo/util/StepFunction.java) blob 00b0659c44e7c625aaf78fc3c03b2684f763706c: default passo .01; N=round((max−min)/step); magnitude=min+int(N×(L+.5/N))×step; constante não depende de L; não clampa L em 1. Peso efetivo max(0,weight+round(luck×quality)), não chance absoluta.

Curios/AA 2.10.1: [composição de Curios](../✅-apothic-attributes/systems/curios-modifier-composition.md) CurioAttributeModifierEvent HIGH → CuriosCompat.stackAttrModifierCompat procura primeiro CurioEquipmentSlot por identifier; sem mapeamento não adapta. Com grupo correspondente publica StackAttributeModifiersEvent e aplica entradas cujo grupo contém slot. [Evidência do addon](EVIDENCE-CURIOS-9.6.1.md): ModLootCategories registra grupos e predicados por tag ou ICurio, prioridade 1000; override/primeiro candidato válido em Apotheosis. Tag/ID não garantem classificação final ou slot disponível. Alvo = portador/equipamento no slot elegível, não entidade externa. Composição host: B=base+ΣADD_VALUE; C=B×(1+ΣADD_MULTIPLIED_BASE); final clamp host(C×Π(1+ADD_MULTIPLIED_TOTAL)). Não presumir efeito de cada fonte sobre o total.

## Consumidor final e limites

[Overheal 2.10.1](../✅-apothic-attributes/attributes/overheal.md): PercentageAttribute base 0, [0,10], sync. AttributeEvents.recordPreDamageHealth(LivingDamageEvent.Pre) LOWEST registra HP anterior; lifeStealOverheal(LivingDamageEvent.Post) requer directEntity LivingEntity e fonte física (physical e não is_non_physical). d=min(newDamage, HP anterior); se overheal>0 e absorção atual <0,5×maxHP, chama apoth_setInternalAbsorption(min(0,5×maxHP, absorção+d×overheal)) após lifesteal. Não exige cura excedente, não cria cura direta, mana ou reserva BA.

## Custos, estado, integração e validação

Não é cast/ação independente; sem mana, cooldown, duração, charges ou custo próprio. Loot/reforja e estado do item pertencem a Apotheosis; equip/slot a Curios. Curios 9.6.1 declarado exige NeoForge [21.1.265,) na fonte, loader declarado 21.1.250; comportamento condicionado ao carregamento compatível. Ancient exige ancientreforging (ausente da modlist consultada); não assumir variante ativa. Fonte pinada, hashes dos blobs e consumidores reutilizados; sem paridade binária/QA física/config instalada. NO_MUTATION / NOT_VERIFIED / NOT_TESTED; fail-closed. Reproduzir git show da revisão e caminhos indicados, observar atributo e categoria, não reexecutar o efeito nativo.
