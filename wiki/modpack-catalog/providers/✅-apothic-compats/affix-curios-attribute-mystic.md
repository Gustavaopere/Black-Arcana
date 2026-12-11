# Affix Curios Attribute Mystic

**Estado:** ✅ contrato técnico estático certificado; NO_MUTATION; hook e QA físico não verificados.


## Identidade

Apothic Compats 0.2.4.2; JAR apothic_compats-0.2.4.2.jar; SHA-1 `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; CF 8483936. Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21. Source `ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4`; Apothic Attributes 2.10.1 e Apotheosis 8.8.0 declarados. Registro dinâmico apotheosis:affix. Regular e ancient são perfis de dados distintos, não casts separados.

## `apothic_compats:curios/attribute/mystic`

- [JSON pinado](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/curios/attribute/mystic.json), blob `e00c4644f5ae5c59469b3522f85a14808bdbeece`.
- Atributo `lodestone:magic_damage`; operação `add_value`; codec `apotheosis:attribute`.
- Condições `[{"type":"neoforge:mod_loaded","modid":"malum"}]`; definição `{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.
- Categorias `["apothic_compats:scythe"]`.

| Raridade | Magnitude |
|---|---|
| apotheosis:common | 1 a 3; step 0.01 |
| apotheosis:uncommon | 2 a 4; step 0.01 |
| apotheosis:rare | 3 a 5; step 0.01 |
| apotheosis:epic | 4 a 6; step 0.01 |
| apotheosis:mythic | 5 a 7; step 0.01 |

## `apothic_compats:curios/attribute/ancient/mystic`

- [JSON pinado](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/curios/attribute/ancient/mystic.json), blob `0b6d117ab429ba7f54206c141b6683190d9995d7`.
- Atributo `lodestone:magic_damage`; operação `add_multiplied_base`; codec `apotheosis:attribute`.
- Condições `[{"type":"neoforge:mod_loaded","modid":"curios"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"},{"type":"neoforge:mod_loaded","modid":"malum"}]`; definição `{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.
- Categorias `["apothic_compats:back","apothic_compats:belt","apothic_compats:body","apothic_compats:bracelet","apothic_compats:charm","apothic_compats:curio","apothic_compats:feet","apothic_compats:hands","apothic_compats:head","apothic_compats:necklace","apothic_compats:ring","apothic_compats:brooch","apothic_compats:rune","apothic_compats:an_focus"]`.

| Raridade | Magnitude |
|---|---|
| ancientreforging:ancient | 0.35 a 0.55; step 0.01 |

## Causalidade, targeting, fórmula

[AttributeAffix.java 8.8.0](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AttributeAffix.java), blob c5740cb1f25040d9b941cc4a6a47d10318997dba: canApplyTo rejeita NONE e exige categoria/raridade elegíveis. AdventureEvents.affixModifiers(StackAttributeModifiersEvent) → AffixInstance.addModifiers → AttributeAffix.addModifiers → ModifierInst.build: ID da instância, magnitude e operação, grupo de slots da categoria. Retorna se categoria NONE ou atributo nulo. Nível L da stack e raridade persistem em apotheosis:affixes/rarity; geração normal [0,1), estado persistido admite até 2. StepFunction [Placebo 9.9.2](https://github.com/Shadows-of-Fire/Placebo/blob/d0ca04e61ff805461fbc957e38f3f3741e18cdae/src/main/java/dev/shadowsoffire/placebo/util/StepFunction.java) blob 00b0659c44e7c625aaf78fc3c03b2684f763706c: passo default .01, N=round((max−min)/step), magnitude=min+int(N×(L+.5/N))×step; constante não depende de L; não clampa L em 1. Passos negativos preservados. Peso efetivo max(0,weight+round(luck×quality)), não chance absoluta.

[Composição de Curios 2.10.1](../✅-apothic-attributes/systems/curios-modifier-composition.md): CurioAttributeModifierEvent HIGH → CuriosCompat.stackAttrModifierCompat procura primeiro CurioEquipmentSlot por identifier; sem mapeamento não adapta. Com grupo correspondente publica StackAttributeModifiersEvent e aplica entradas cujo grupo contém slot. [Evidência addon](EVIDENCE-CURIOS-9.6.1.md): ModLootCategories registra grupos e predicados por tag ou ICurio, prioridade 1000; override/primeiro candidato válido em Apotheosis. Tag/ID não garantem classificação final ou slot disponível. Alvo = portador/equipamento no slot elegível. B=base+ΣADD_VALUE; C=B×(1+ΣADD_MULTIPLIED_BASE); final clamp host(C×Π(1+ADD_MULTIPLIED_TOTAL)). Magnitude não equivale ao valor final.


## Consumidor final e limites

Divergência real: regular está no diretório curios mas categoria exclusiva apothic_compats:scythe, gate malum e ADD_VALUE; ancient usa 14 categorias Curios, gates curios+ancientreforging+malum e ADD_MULTIPLIED_BASE. Não normalizar nem presumir erro corrigido. Regular segue elegibilidade de scythe, não evento Curios. Consumidor final delimitado abaixo; sem paridade binária.

## Custos, estado, integração e validação

Não é cast/ação independente; sem mana, cooldown, duração, charges ou custo próprio. Loot/reforja e estado do item pertencem a Apotheosis; equip/slot a Curios. Curios 9.6.1 declarado exige NeoForge [21.1.265,) na fonte; loader declarado 21.1.250. Comportamento condicionado ao carregamento compatível. Ancient exige ancientreforging (ausente da modlist consultada); não assumir variante ativa. Fonte pinada, hashes dos blobs e consumidores reutilizados; sem paridade binária, QA física ou config instalada. NO_MUTATION / NOT_VERIFIED / NOT_TESTED; fail-closed. Reproduzir git show da revisão e caminhos indicados. Não reexecutar efeito nativo.

## Fechamento do consumidor — Lodestone 1.8.2

MAGIC_DAMAGE base 0, [0,2048], syncable; ADD_VALUE soma, ADD_MULTIPLIED_BASE escala base após aditivos, sem criar dano sobre zero isolado. Post originalDamage>0, causing LivingEntity, c:can_trigger_magic_damage, atributo >0 e alvo vivo solicita minecraft:magic(M), com M×getAttackStrengthScale(0) para Player salvo tag de exceção; zera invulnerableTime, não confere retorno hurt. Pre mágico pode aplicar resistência/proficiência; não duplicar solicitação nativa. Scythe MAINHAND: Rebound captura M lançamento e solicita voodoo após hit elegível; Ascension lê M e aplica multiplicadores nativos. Ambos podem integrar trigger Post stock; não presumir soma garantida nem substituir snapshot por atributo atual. Custos/CD nativos na evidência. Regular scythe ADD_VALUE; Ancient Curios ADD_MULTIPLIED_BASE; não equivalentes.

[Evidência de registro, fórmulas, tags, eventos, blobs e limites](EVIDENCE-LODESTONE-ATTRIBUTES-1.8.2.md). Condicionado à classificação/slot e dependências; sem paridade JAR, launch, config efetiva, hook mutador ou QA. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
