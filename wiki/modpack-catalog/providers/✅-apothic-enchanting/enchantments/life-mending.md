# Life Mending

**Contrato técnico estático N2** · Apothic Enchanting **1.6.2** · ID `apothic_enchanting:life_mending` · efeito `apothic_enchanting:repair_with_hp`.

Desvia parte de uma cura recebida para reparar uma stack danificada escolhida pelo helper de equipamento. [Escopo N2](../EXACT-1.6.2-N2-SCOPE.md) · [Evidência reproduzível](../EXACT-1.6.2-N2-EVIDENCE.json)

## Registro e parâmetros

O [JSON publicado][resource] é byte a byte igual ao recurso do JAR `ApothicEnchanting-1.21.1-1.6.2.jar`, SHA-1 `2623af251d3ddeae1d8e710afa76afe753834bab`. A revisão oficial é `00fbcf00a2f42701645daf8906e54f67ec65a5dc`. O [bootstrap][bootstrap] vincula a chave ao efeito de reparo.

| Parâmetro publicado | Valor |
|---|---|
| Nível máximo do JSON | 3 |
| Itens suportados | `#minecraft:enchantable/durability` |
| Slot declarado | `any` |
| Exclusividade | `minecraft:mending` |
| Durabilidade por HP de cura | Adição exponencial `q(L)=2^(L−1)`, valores 1, 2 e 4 |
| Peso | 1 |
| Potência mínima de encantamento | `65+35(L−1)`, valores 65, 100 e 135 |
| Potência máxima | 200 |
| `anvil_cost` | 10 |

O JSON explicita expoente linear com base 0 e incremento 1. [`ExponentialLevelBasedValue.calculate`][exponential] calcula a potência e converte para float. O efeito não declara condição adicional. As [tags publicadas][tags] incluem Life Mending em `minecraft:curse` e `minecraft:non_treasure`. Níveis e funções de potência efetivos também passam pela [configuração do provider][config].

## Cura, escolha do item e fórmula

`ApothEnchEvents.healing(LivingHealEvent)` tem prioridade `LOW`. Retorna para `EntityType.ARMOR_STAND`, lado cliente e quantidade de cura `H≤0`. Usa `EnchantmentHelper.getRandomItemWith(REPAIR_WITH_HP, entidade, isDamaged)` para escolher **uma** stack danificada elegível. A seleção e os slots consultados pertencem ao helper do host. Esse caminho não implementa busca própria em todo o inventário ou em Curios. [Consumidor completo][consumer]

Na stack escolhida, a rotina acumula `REPAIR_WITH_HP` dos encantamentos e exige resultado `q>0`. Calcula, em float, custo por ponto de durabilidade `c=1/q`, reparo inteiro `R=min(floor(H/c), danoAtualDaStack)` e cura remanescente `H'=H−R×c`. Escreve `H'` no evento e reduz o dano da stack em `R`. Regrava o equipamento quando owner e slot do `EnchantedItemInUse` existem.

No padrão de nível 3, `q=4`. Uma cura solicitada de 1 HP e uma stack com 3 pontos de dano resultam em pedido de reparo 3 e cura remanescente 0,25 HP. Se `H<c`, o reparo inteiro é zero. A fórmula usa a cura presente no evento, sem considerar dano causado pelo portador, XP ou um limite próprio de cura por tick. [Cálculo e escritas][consumer]

## Custos, limites e integração

O recurso desviado é parte da **cura oferecida**. O handler não cria `DamageSource`, não retira HP atual e não altera a vida máxima. Também não cobra mana, XP ou cooldown. Atua sobre o portador da cura e a stack sorteada, sem alcance, área, projétil ou alvo ofensivo próprios.

O reparo e a alteração do evento são escritas sucessivas. O método não confirma o HP finalmente restaurado nem oferece rollback local caso outro listener posterior altere ou cancele a cura. Cura solicitada, valor remanescente e restauração aceita precisam ser distinguidos na atribuição de Mastery. O valor declarado `any` não comprova suporte a slots adicionais de outro mod.

Apothic Enchanting mantém a conversão e o item. RPG Skill Tree pode consultar taxa, custo e elegibilidade para planejamento. Black Arcana preserva sua causalidade e não deve emitir outro reparo ou outra cura para liquidar o mesmo evento. Um adapter mutador exige autoridade e remoção/stack de modifiers comprovadas para o perfil real.

## Validação

Source fixado, JSON empacotado idêntico e inspeção transitória do binário. Em `ApothEnchEvents.healing`, os gates estão em `@7–35` e a seleção em `@50`. Em `lambda$healing$5`, divisão por q em `@39`, piso em `@49`, limite pelo dano em `@56`, alteração da cura em `@73`, reparo em `@84` e regravação de slot em `@110`. `ExponentialLevelBasedValue.class` foi consultado para a fórmula. A verificação é deste recorte e não certifica reprodução integral do build.

`physical_qa=NOT_TESTED`, `mutating_hook=NOT_VERIFIED`, `perk_certification=NOT_CERTIFIED`, `mutation=NO_MUTATION`. QA do pack deve cobrir cura pequena, múltiplos itens danificados, stack quase reparada, equipamento em slots adicionais, cura alterada/cancelada e ordem de outros efeitos. [Limites comuns](../EXACT-1.6.2-N2-SCOPE.md)

[resource]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/generated/resources/data/apothic_enchanting/enchantment/life_mending.json#L1-L40
[bootstrap]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/data/ApothEnchantmentProvider.java#L226-L238
[exponential]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/enchantments/values/ExponentialLevelBasedValue.java#L12-L25
[tags]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/data/EnchTagsProvider.java#L23-L40
[config]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/EnchantmentInfo.java#L68-L85
[consumer]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/ApothEnchEvents.java#L173-L195
