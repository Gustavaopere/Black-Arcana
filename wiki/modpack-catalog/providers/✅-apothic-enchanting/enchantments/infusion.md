# Infusion — identidade sentinela

**Apothic Enchanting 1.6.2** · `apothic_enchanting:infusion` · `STATIC_TECHNICAL_CATALOG_ONLY`

Esta ficha cobre o encantamento usado como marcador interno do fluxo de infusão. A implementação o cria na lista selecionada quando encontra um match de receita na terceira opção de encantamento da mesa. A definição do encantamento e o sistema de receitas são identidades técnicas distintas sob o provider. [Recurso imutável][json] · [Bootstrap da sentinela][bootstrap].

## Definição e consumo do marcador

| Campo do recurso | Valor |
|---|---|
| Itens suportados | conjunto vazio `[]` |
| Slots declarados | `any` |
| Nível máximo | 1 |
| Peso | 1 |
| Custos mínimo e máximo de seleção | 0 |
| `anvil_cost` | 0 |
| Payload `effects` | ausente |

`Ench.Enchantments.INFUSION` é a chave usada por `ApothEnchantmentMenu.getEnchantmentList`. Com `enchantSlot==2` e match presente, o método limpa a lista e acrescenta um `EnchantmentInstance` de Infusion nível 1. O consumidor do clique testa o primeiro encantamento para reconhecer esse marcador e encaminha o resultado ao fluxo de receita. Essas chamadas demonstram sua função de sentinela. A definição vazia não atribui efeitos de combate ao portador nem um alvo vivo, dano, projétil, cura, status ou duração próprios. [Criação da sentinela][selection] · [Reconhecimento pelo menu][dispatch].

## Custo, integração e recorte

Os zeros são campos do encantamento sentinela. Custos de XP/lápis, requisitos da mesa, consumo de ingredientes e resultado efetivo pertencem ao contrato do sistema de infusão. Esta ficha não deriva gratuidade da receita a partir desses zeros. O [contrato de execução](../systems/infusion-recipes.md) cobre as [19 receitas](../infusions/INDEX.md).

O menu Apothic mantém a autoridade da seleção e do resultado. Black Arcana e RPG Skill Tree não devem conceder a sentinela como magia, reinterpretar `any` como elegibilidade normal de todo item, ou reproduzir a operação do menu. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `mutation=NO_MUTATION`. O recorte N2 desta ficha é a identidade e o uso do marcador. [Escopo N2](../EXACT-1.6.2-N2-SCOPE.md) · [Evidência reproduzível](../EXACT-1.6.2-N2-EVIDENCE.json).

## Validação delimitada

O JAR publicado `ApothicEnchanting-1.21.1-1.6.2.jar`, SHA-1 `2623af251d3ddeae1d8e710afa76afe753834bab`, contém o JSON byte-idêntico ao generated resource do pin `00fbcf00a2f42701645daf8906e54f67ec65a5dc`, SHA-256 `36d1e406c1ec174277a5356a4897250ca81ed009b8a62e423002a50b03bf28bd`. Em `getEnchantmentList(ItemStack,int,int)`, os anchors compilados são índice de opção 2 em `@84–85`, match em `@90`, limpeza em `@95`, chave INFUSION em `@113`, nível 1 em `@119`, construção em `@120` e adição em `@123`. Reload, sincronização da seleção e transação de receita permanecem eixos de QA do sistema, sem ampliar o marcador para outra identidade semântica.

[json]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/generated/resources/data/apothic_enchanting/enchantment/infusion.json#L1-L20
[bootstrap]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/data/ApothEnchantmentProvider.java#L315-L324
[selection]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/table/ApothEnchantmentMenu.java#L263-L271
[dispatch]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/table/ApothEnchantmentMenu.java#L140-L147
