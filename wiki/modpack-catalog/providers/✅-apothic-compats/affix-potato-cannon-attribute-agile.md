# Affix Potato Cannon Attribute Agile

**Estado:** ✅ contrato técnico estático de fonte — perfil stock; ancient condicional, sem QA ou paridade binária.

## Identidade

Apothic Compats 0.2.4.2, JAR apothic_compats-0.2.4.2.jar; SHA-1 46d3699a4af63531fe84c69fdd2623fbe71fbc75, CF 8483936. Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21. Fonte ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4; Apotheosis 8.8.0, AA 2.10.1, Placebo 9.9.2, Create 6.0.10. Registro apotheosis:affix; regular e ancient IDs distintos, não casts. Ancient Reforging ausente na modlist pinada. [Consumo Create](EVIDENCE-POTATO-CANNON-6.0.10.md).

## `apothic_compats:potato_cannon/attribute/agile`

- [JSON pinado](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/potato_cannon/attribute/agile.json), blob `bb81e99864a0c2c54b63c3fabbca97441c92c974`.
- Codec `apotheosis:attribute`; atributo `apothic_attributes:draw_speed`, operação `add_multiplied_total`.
- Tipos/categorias `["apothic_compats:potato_cannon"]`, condições `[{"type":"neoforge:mod_loaded","modid":"create"}]`, definição `{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Magnitude |
|---|---|
| apotheosis:common | 0.2 a 0.4; step 0.01 |
| apotheosis:uncommon | 0.2 a 0.4; step 0.01 |
| apotheosis:rare | 0.3 a 0.5; step 0.01 |
| apotheosis:epic | 0.5 a 0.6; step 0.01 |
| apotheosis:mythic | 0.5 a 0.65; step 0.01 |

## `apothic_compats:potato_cannon/attribute/ancient/agile`

- [JSON pinado](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/potato_cannon/attribute/ancient/agile.json), blob `1dba573cdd6b1a960877859f7ae5a6e0a5e5282d`.
- Codec `apotheosis:attribute`; atributo `apothic_attributes:draw_speed`, operação `add_multiplied_total`.
- Tipos/categorias `["apothic_compats:potato_cannon"]`, condições `[{"type":"neoforge:mod_loaded","modid":"create"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`, definição `{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Magnitude |
|---|---|
| ancientreforging:ancient | 1 a 1.5; step 0.01 |

## Causalidade, targeting e parâmetros

[AttributeAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AttributeAffix.java), blob c5740cb1f25040d9b941cc4a6a47d10318997dba: canApplyTo rejeita NONE, exige categoria/raridade elegíveis. addModifiers(AffixInstance,StackAttributeModifiersEvent) usa cat.getSlots(), ID único da instância, valor StepFunction e operação, retorna se NONE/atributo nulo. ADD_MULTIPLIED_TOTAL multiplica total composto por (1+m), não soma porcentagem ao dano diretamente. Categoria Potato Cannon MAINHAND. Atributo depende do equipamento atual, não efeito intrínseco fixado no disparo.

[ALObjects](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/api/ALObjects.java), blob 18d281a8f884d5f5034b00ce30952e27523e4af3: draw_speed base1 faixa [0,4]. [AttributeEvents.drawSpeed(LivingEntityUseItemEvent.Tick)](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/impl/AttributeEvents.java), blob 9d20549dbbba4270ac9462a9401e71002c387968: Player, ProjectileWeaponItem/TridentItem, altera duração restante de uso com t=draw_speed−1, offsets negativos para aceleração/positivos para redução. Porém PotatoCannonItem.use dispara de imediato e usa reloadTicks em applyCooldown, sem startUsingItem; não existe consumo de draw_speed nesse caminho stock. O modificador é real, mas não prova efeito na cadência deste canhão. Não converter em redução de reload. Pode afetar outros consumidores do atributo enquanto equipado, conforme slots e eventos reais.

[StepFunction Placebo 9.9.2](https://github.com/Shadows-of-Fire/Placebo/blob/d0ca04e61ff805461fbc957e38f3f3741e18cdae/src/main/java/dev/shadowsoffire/placebo/util/StepFunction.java), blob 00b0659c44e7c625aaf78fc3c03b2684f763706c: N=round((max−min)/step), m=min+int(N×(L+.5/N))×step; getInt trunca; default step .01; constante independente de L. L normal [0,1), persistido até 2. Peso relativo, não chance absoluta.

## Custos, estado e interoperabilidade

Não é spell/cast autônomo; sem mana ou charges próprias. CD de efeito conforme dados e CDR do receptor; recarga/munição/desgaste de arma pertencem ao Create, affixes/raridade ao Apotheosis. [Consumo Create](EVIDENCE-POTATO-CANNON-6.0.10.md) delimita snapshot, autoria, gates e lifecycle. Não duplicar aplicação/dano/recovery ou alterar arma/estado/cooldown. NO_MUTATION / NOT_VERIFIED / NOT_TESTED; fail-closed. Sem SHA-256, equivalência binária ou configuração instalada demonstrados. Reproduzir git show dos caminhos/revisões.
