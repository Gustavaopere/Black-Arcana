# Apotheosis — resolução de categoria, delta 8.8.0/8.9.0 e limites Twilight

Apotheosis 8.9.0, Minecraft 1.21.1 / NeoForge / Java 21. Fonte oficial 7dd7cec26830074f1745529eb8f1f533092733d0; JAR físico anteriormente identificado SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e. Modlist publicada #030 ainda declara 8.8.0, SHA-1 1e4837fcaf24fe73dba1082656736d872690b303; o mesmo código de resolução e os mesmos dados stock foram comprovados na fonte 8.8.0 e825cd9dcb9a6fff5e163659812ff32390e343a6. Sem nova equivalência binária.

## Provas fixadas

Repositório Shadows-of-Fire/Apotheosis, revisões e825cd9dcb9a6fff5e163659812ff32390e343a6 (8.8.0) e 7dd7cec26830074f1745529eb8f1f533092733d0 (8.9.0). Comparação direta de blobs/corpos de fonte e JSON, sem transferência de grau de prova física. Reproduzir via git rev-parse REV:PATH e git show REV:PATH. Base Java src/main/java/dev/shadowsoffire/apotheosis/.

| Caminho | Blob 8.8.0 | Blob 8.9.0 |
|---|---|---|
| loot/LootCategory.java | ad198894e7937b776f5cb21f4724fef94f4073f9 | ad198894e7937b776f5cb21f4724fef94f4073f9 |
| Apoth.java | 7a26c869e82ba1376746dffa7c5a4822d19fd3f2 | 8d769dc50cccffe83e668564c94b743c0dbbdd35 |
| src/generated/resources/data/apotheosis/data_maps/item/loot_category_overrides.json | d2f4ce2837117ad5bbcb713ab0273ccf1ba14a48 | d2f4ce2837117ad5bbcb713ab0273ccf1ba14a48 |
| socket/gem/bonus/special/FrozenDropsBonus.java | df11573184498b9704809f89ac1c8f35b3976ba3 | df11573184498b9704809f89ac1c8f35b3976ba3 |
| src/main/resources/data/apotheosis/tags/item/cannot_be_duplicated.json | 98b6e41b88c031c29ac333b75381932e237a4f41 | 98b6e41b88c031c29ac333b75381932e237a4f41 |
| src/generated/resources/data/apotheosis/gems/twilight/queen.json | f646a64d349249760a40b29bd172151950c9afb6 | f646a64d349249760a40b29bd172151950c9afb6 |

Corpo de LootCategories e declaração LOOT_CATEGORY_OVERRIDES cotejados em ambas revisões; iguais no recorte. Registry, predicados e escolha documentados em [Loot Category Resolution](mechanics/loot-category-resolution.md). Consumidor host auxiliar: [AttributeModifiersComponent.java](https://github.com/Soumeh/1.21.1-Deobfuscated/blob/414d16968de22d168f6b636a9e8d1f80401161d7/minecraft/src/net/minecraft/component/type/AttributeModifiersComponent.java), blob d92cf7ddd425da79cc2a26d764d9731096c2028d, espelho Yarn 1.21.1; applyOperations é referência do método compute na nomenclatura Mojmap. Não prova paridade binária do host ativo. Fórmula sequencial não seleciona tipo de atributo, apenas slot.

## Complemento Queen

Tag stock `apotheosis:cannot_be_duplicated` tem replace=false, único valor declarado `occultism:soul_shattered` required=false. A composição efetiva pode incorporar outros datapacks. FrozenDropsBonus.modifyLoot exige Mob e DIRECT_ATTACKING_ENTITY ServerPlayer; critério coldDamageTaken/maxHealth >=0.55F no corpo, não 75% alegados no Javadoc. Aumento proporcional e parte fracionária, preenchimento de stack e cópias adicionais como na ficha Queen; stack com tag é ignorada. Os blobs iguais confirmam a mesma regra da fonte nas duas versões. Esta lacuna específica foi resolvida, mas a ficha continua parcial devido a consumidor Twilight Forest de escudos/Frosted e ausência de versão instalada comprovada.

## Delimitação de dependências

gradle.properties 8.8.0 (dc603fcb1e058c0f1f422e343bd20ca7ee87b168) e 8.9.0 (0248f2cb8ba8cc93bc72293271b3c3133c3ca1a0) fixam twilightFileId=5983260 e gatewaysVersion=5.1.0; build.gradle 8.9.0 (cd1d51d3dec4263af441413acfc85314ade60ce1) usa localImplementation para essas dependências. São versões de desenvolvimento, não prova de presença/versão no modpack. A modlist publicada (blob 333c985699cd54cf0a7b622ff4d531f144507d73) não identifica Twilight Forest ou Gateways to Eternity; manter dependências condicionais sem promoção. Inspeção anterior identificou 8.9.0 físico em 04/12, mas modlist ainda bloqueia explicitamente upgrade Apothic Compats por Apotheosis 8.9.0. Conservar ambos estados e não alterar outro repo.

Recorte 255→256 por um mecanismo independente; dez Twilight parciais. Sem fechamento de universo. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
