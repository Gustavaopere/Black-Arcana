# Affix Curios Attribute Abjured

**Estado:** ✅ contrato técnico estático certificado; NO_MUTATION; hook e QA físico não verificados.

## Identidade

Apothic Compats 0.2.4.2; JAR apothic_compats-0.2.4.2.jar; SHA-1 `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; CF 8483936. Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21. Source `ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4`; Apothic Attributes 2.10.1 e Apotheosis 8.8.0 declarados. Registro dinâmico apotheosis:affix. Regular e ancient são perfis de dados distintos de um mesmo mecanismo, não casts separados.

## `apothic_compats:curios/attribute/abjured`

- [JSON pinado](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/curios/attribute/abjured.json), blob `a58fbcab9b2b3f48817c53266bde1537cb2946b0`.
- Atributo `lodestone:magic_resistance`; operação `add_multiplied_base`; codec `apotheosis:attribute`.
- Condições `[{"type":"neoforge:mod_loaded","modid":"curios"},{"type":"neoforge:mod_loaded","modid":"malum"}]`; definição `{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.
- Categorias `["apothic_compats:back","apothic_compats:belt","apothic_compats:body","apothic_compats:bracelet","apothic_compats:charm","apothic_compats:curio","apothic_compats:feet","apothic_compats:hands","apothic_compats:head","apothic_compats:necklace","apothic_compats:ring","apothic_compats:brooch","apothic_compats:rune","apothic_compats:an_focus"]`.

| Raridade | Magnitude |
|---|---|
| apotheosis:uncommon | 0.05–0.1; step 0.01 (default) |
| apotheosis:rare | 0.1–0.15; step 0.01 (default) |
| apotheosis:epic | 0.15–0.2; step 0.01 (default) |
| apotheosis:mythic | 0.2–0.25; step 0.01 (default) |

## `apothic_compats:curios/attribute/ancient/abjured`

- [JSON pinado](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/curios/attribute/ancient/abjured.json), blob `28412020569e53ed831c34b758f4e48d18ba754c`.
- Atributo `lodestone:magic_resistance`; operação `add_multiplied_base`; codec `apotheosis:attribute`.
- Condições `[{"type":"neoforge:mod_loaded","modid":"curios"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"},{"type":"neoforge:mod_loaded","modid":"malum"}]`; definição `{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.
- Categorias `["apothic_compats:back","apothic_compats:belt","apothic_compats:body","apothic_compats:bracelet","apothic_compats:charm","apothic_compats:curio","apothic_compats:feet","apothic_compats:hands","apothic_compats:head","apothic_compats:necklace","apothic_compats:ring","apothic_compats:brooch","apothic_compats:rune","apothic_compats:an_focus"]`.

| Raridade | Magnitude |
|---|---|
| ancientreforging:ancient | 0.25–0.35; step 0.01 (default) |

## Causalidade, targeting, fórmula

[AttributeAffix.java 8.8.0](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AttributeAffix.java), blob c5740cb1f25040d9b941cc4a6a47d10318997dba: canApplyTo rejeita NONE e exige categoria/raridade elegíveis. AdventureEvents.affixModifiers(StackAttributeModifiersEvent) → AffixInstance.addModifiers → AttributeAffix.addModifiers → ModifierInst.build: ID da instância, magnitude e operação, grupo de slots da categoria. Retorna se categoria NONE ou atributo nulo. Nível L da stack e raridade persistem em apotheosis:affixes/rarity; geração normal [0,1), estado persistido admite até 2. StepFunction do [Placebo 9.9.2](https://github.com/Shadows-of-Fire/Placebo/blob/d0ca04e61ff805461fbc957e38f3f3741e18cdae/src/main/java/dev/shadowsoffire/placebo/util/StepFunction.java) blob 00b0659c44e7c625aaf78fc3c03b2684f763706c: default passo .01; N=round((max−min)/step); magnitude=min+int(N×(L+.5/N))×step; constante não depende de L; não clampa L em 1. Peso efetivo max(0,weight+round(luck×quality)), não chance absoluta.

Curios/AA 2.10.1: [composição de Curios](../✅-apothic-attributes/systems/curios-modifier-composition.md) CurioAttributeModifierEvent HIGH → CuriosCompat.stackAttrModifierCompat procura primeiro CurioEquipmentSlot por identifier; sem mapeamento não adapta. Com grupo correspondente publica StackAttributeModifiersEvent e aplica entradas cujo grupo contém slot. [Evidência do addon](EVIDENCE-CURIOS-9.6.1.md): ModLootCategories registra grupos e predicados por tag ou ICurio, prioridade 1000; override/primeiro candidato válido em Apotheosis. Tag/ID não garantem classificação final ou slot disponível. Alvo = portador/equipamento no slot elegível, não entidade externa. Composição host: B=base+ΣADD_VALUE; C=B×(1+ΣADD_MULTIPLIED_BASE); final clamp host(C×Π(1+ADD_MULTIPLIED_TOTAL)). Não presumir efeito de cada fonte sobre o total.

## Consumidor final e limites

Registro, faixa e consumidores delimitados abaixo; sem reutilização de implementação Malum.

## Custos, estado, integração e validação

Não é cast/ação independente; sem mana, cooldown, duração, charges ou custo próprio. Loot/reforja e estado do item pertencem a Apotheosis; equip/slot a Curios. Curios 9.6.1 declarado exige NeoForge [21.1.265,) na fonte, loader declarado 21.1.250; comportamento condicionado ao carregamento compatível. Ancient exige ancientreforging (ausente da modlist consultada); não assumir variante ativa. Fonte pinada, hashes dos blobs e consumidores reutilizados; sem paridade binária/QA física/config instalada. NO_MUTATION / NOT_VERIFIED / NOT_TESTED; fail-closed. Reproduzir git show da revisão e caminhos indicados, observar atributo e categoria, não reexecutar o efeito nativo.

## Fechamento do consumidor — Lodestone 1.8.2

MAGIC_RESISTANCE base 1, [0,2048], syncable. Portador elegível é alvo do dano. Pre Lodestone usa originalDamage>0, c:is_magic e causing LivingEntity para publicar D'=D_original/max(R,0.01)×P (P efetivo atacante se presente). Sem causing living divisão não publicada. ADD_MULTIPLIED_BASE altera R: R=1.2 implica D/1.2 antes de P, não redução linear de 20%. Outros listeners podem alterar valor; não HP perdido.

[Evidência de registro, fórmulas, tags, eventos, blobs e limites](EVIDENCE-LODESTONE-ATTRIBUTES-1.8.2.md). Condicionado à classificação/slot e dependências; sem paridade JAR, launch, config efetiva, hook mutador ou QA. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
