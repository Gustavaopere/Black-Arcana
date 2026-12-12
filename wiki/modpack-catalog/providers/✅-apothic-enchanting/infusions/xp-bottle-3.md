# XP Bottle 3

**Apothic Enchanting 1.6.2 · Nível 2 · contrato técnico estático.**

Receita `apothic_enchanting:infusion/xp_bottle_3`, serializer `apothic_enchanting:infusion`. A entrada é `minecraft:honey_bottle` e a saída declarada é `minecraft:experience_bottle` ×32.

| Estatística da mesa | Mínimo inclusivo | Máximo inclusivo |
| --- | ---: | ---: |
| Eterna | 100 | aberto |
| Quanta | 25 | aberto |
| Arcana | 25 | aberto |

`InfusionRecipe.matches` aplica a condição de ingrediente e as três faixas. Eterna é a leitura efetiva do jogador no menu. A terceira opção troca uma stack de entrada unitária pela saída. O menu limita o nível mostrado a `min(custoAnteriorDaOferta, 100)` quando a receita é a selecionada. A liquidação usa o cálculo de XP da terceira opção e 3 unidades de combustível (`Tags.Items.ENCHANTING_FUELS`) fora do criativo. `InfusionRecipe.assemble` copia a saída do JSON. Esta rota não aplica o patch de componentes da entrada.

As três receitas com garrafa de mel são candidatas no mesmo `findMatch`. Com Quanta e Arcana válidas, o mínimo de Eterna decrescente prioriza os resultados de 32, 8 e 1 garrafas.

A receita opera sobre a stack da mesa. Não define dano, entidade, área, alcance adicional ou cooldown. Apothic Enchanting mantém a seleção, o custo, o resultado e o sinal de conclusão. Uma integração de perks precisa separar disponibilidade por stats, confirmação pelo jogador e troca efetiva da stack. Hooks mutadores, datapacks e QA em jogo seguem pendentes. [Contrato do sistema](../systems/infusion-recipes.md)

As três [receitas de frasco de mel](../systems/infusion-recipes.md) competem pelo mesmo ingrediente. Quando várias forem elegíveis, prevalece a de maior Eterna mínima.

O JSON exato está em `data/apothic_enchanting/recipe/infusion/xp_bottle_3.json`. [Escopo e reprodução](../EXACT-1.6.2-N2-SCOPE.md) · [Selo binário](../EXACT-1.6.2-N2-EVIDENCE.json) · [JSON da versão publicada](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/resources/data/apothic_enchanting/recipe/infusion/xp_bottle_3.json)
