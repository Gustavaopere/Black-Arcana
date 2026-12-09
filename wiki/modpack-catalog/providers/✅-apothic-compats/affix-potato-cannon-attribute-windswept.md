# Affix Potato Cannon Attribute Windswept

**Estado:** ✅ contrato técnico estático de fonte — perfil stock; ancient condicional, sem QA ou paridade binária.

## Identidade

Apothic Compats 0.2.4.2, JAR apothic_compats-0.2.4.2.jar; SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75, CF 8483936. Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21. Fonte ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4; Apotheosis 8.8.0, AA 2.10.1, Placebo 9.9.2, Create 6.0.10. Registro apotheosis:affix; regular e ancient IDs distintos, não casts. Ancient Reforging ausente na modlist pinada. [Consumo Create](EVIDENCE-POTATO-CANNON-6.0.10.md).

## `apothic_compats:potato_cannon/attribute/windswept`

- [JSON pinado](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/potato_cannon/attribute/windswept.json), blob `1ee6fbefbc05c7cdb613c26f25f071f5ba5264ea`.
- Codec `apotheosis:attribute`; atributo `minecraft:generic.movement_speed`, operação `add_multiplied_total`.
- Tipos/categorias `["apothic_compats:potato_cannon"]`, condições `[{"type":"neoforge:mod_loaded","modid":"create"}]`, definição `{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Magnitude |
|---|---|
| apotheosis:common | 0.15 a 0.25; step 0.01 |
| apotheosis:uncommon | 0.15 a 0.3; step 0.01 |
| apotheosis:rare | 0.15 a 0.3; step 0.01 |
| apotheosis:epic | 0.15 a 0.35; step 0.01 |
| apotheosis:mythic | 0.2 a 0.4; step 0.01 |

## `apothic_compats:potato_cannon/attribute/ancient/windswept`

- [JSON pinado](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/potato_cannon/attribute/ancient/windswept.json), blob `214f8efb2dc13d4bd7b1ee7bb868c27cd96a8717`.
- Codec `apotheosis:attribute`; atributo `minecraft:generic.movement_speed`, operação `add_multiplied_total`.
- Tipos/categorias `["apothic_compats:potato_cannon"]`, condições `[{"type":"neoforge:mod_loaded","modid":"create"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`, definição `{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Magnitude |
|---|---|
| ancientreforging:ancient | 0.4 a 0.8; step 0.01 |

## Causalidade, targeting e parâmetros

[AttributeAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AttributeAffix.java), blob c5740cb1f25040d9b941cc4a6a47d10318997dba: canApplyTo rejeita NONE, exige categoria/raridade elegíveis. addModifiers(AffixInstance,StackAttributeModifiersEvent) usa cat.getSlots(), ID único da instância, valor StepFunction e operação, retorna se NONE/atributo nulo. ADD_MULTIPLIED_TOTAL multiplica total composto por (1+m), não soma porcentagem ao dano diretamente. Categoria Potato Cannon MAINHAND. Atributo depende do equipamento atual, não efeito intrínseco fixado no disparo.

Atributo vanilla minecraft:generic.movement_speed, modificador em portador elegível, operação ADD_MULTIPLIED_TOTAL; consumo por movimentação normal do portador, não velocity do projétil. O nome Windswept não significa propelir munição. Valor final composto/clamp do atributo depende de demais modificadores e estado; sem mudança explícita no movimento do projétil ou na recarga.

[StepFunction Placebo 9.9.2](https://github.com/Shadows-of-Fire/Placebo/blob/d0ca04e61ff805461fbc957e38f3f3741e18cdae/src/main/java/dev/shadowsoffire/placebo/util/StepFunction.java), blob 00b0659c44e7c625aaf78fc3c03b2684f763706c: N=round((max−min)/step), m=min+int(N×(L+.5/N))×step; getInt trunca; default step .01; constante independente de L. L normal [0,1), persistido até 2. Peso relativo, não chance absoluta.

## Custos, estado e interoperabilidade

Não é spell/cast autônomo; sem mana ou charges próprias. CD de efeito conforme dados e CDR do receptor; recarga/munição/desgaste de arma pertencem ao Create, affixes/raridade ao Apotheosis. [Consumo Create](EVIDENCE-POTATO-CANNON-6.0.10.md) delimita snapshot, autoria, gates e lifecycle. Não duplicar aplicação/dano/recovery ou alterar arma/estado/cooldown. NO_MUTATION / NOT_VERIFIED / NOT_TESTED; fail-closed. Sem SHA-256, equivalência binária ou configuração instalada demonstrados. Reproduzir git show dos caminhos/revisões.
