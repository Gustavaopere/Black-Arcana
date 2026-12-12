# Improved Scrap Tome

**Apothic Enchanting 1.6.2 · Nível 2 · contrato técnico estático.**

Receita `apothic_enchanting:infusion/improved_scrap_tome`, serializer `apothic_enchanting:infusion`. A entrada é `apothic_enchanting:scrap_tome` e a saída declarada é `apothic_enchanting:improved_scrap_tome` ×4.

| Estatística da mesa | Mínimo inclusivo | Máximo inclusivo |
| --- | ---: | ---: |
| Eterna | 45 | aberto |
| Quanta | 25 | 50 |
| Arcana | 35 | aberto |

`InfusionRecipe.matches` aplica a condição de ingrediente e as três faixas. Eterna é a leitura efetiva do jogador no menu. A terceira opção troca uma stack de entrada unitária pela saída. O menu limita o nível mostrado a `min(custoAnteriorDaOferta, 45)` quando a receita é a selecionada. A liquidação usa o cálculo de XP da terceira opção e 3 unidades de combustível (`Tags.Items.ENCHANTING_FUELS`) fora do criativo. `InfusionRecipe.assemble` copia a saída do JSON. Esta rota não aplica o patch de componentes da entrada.

A receita opera sobre a stack da mesa. Não define dano, entidade, área, alcance adicional ou cooldown. Apothic Enchanting mantém a seleção, o custo, o resultado e o sinal de conclusão. Uma integração de perks precisa separar disponibilidade por stats, confirmação pelo jogador e troca efetiva da stack. Hooks mutadores, datapacks e QA em jogo seguem pendentes. [Contrato do sistema](../systems/infusion-recipes.md)

O JSON exato está em `data/apothic_enchanting/recipe/infusion/improved_scrap_tome.json`. [Escopo e reprodução](../EXACT-1.6.2-N2-SCOPE.md) · [Selo binário](../EXACT-1.6.2-N2-EVIDENCE.json) · [JSON da versão publicada](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/resources/data/apothic_enchanting/recipe/infusion/improved_scrap_tome.json)
