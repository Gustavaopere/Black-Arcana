# Ender Library

**Apothic Enchanting 1.6.2 · Nível 2 · contrato técnico estático.**

Receita `apothic_enchanting:infusion/ender_library`, serializer `apothic_enchanting:keep_nbt_infusion`. A entrada é `apothic_enchanting:library` e a saída declarada é `apothic_enchanting:ender_library` ×1.

| Estatística da mesa | Mínimo inclusivo | Máximo inclusivo |
| --- | ---: | ---: |
| Eterna | 100 | 100 |
| Quanta | 45 | 50 |
| Arcana | 100 | 100 |

`InfusionRecipe.matches` aplica a condição de ingrediente e as três faixas. Eterna é a leitura efetiva do jogador no menu. A terceira opção troca uma stack de entrada unitária pela saída. O menu limita o nível mostrado a `min(custoAnteriorDaOferta, 100)` quando a receita é a selecionada. A liquidação usa o cálculo de XP da terceira opção e 3 unidades de combustível (`Tags.Items.ENCHANTING_FUELS`) fora do criativo. `KeepNBTInfusionRecipe.assemble` aplica e valida o patch de componentes da entrada na cópia da saída. Os componentes da biblioteca são tratados pelo consumidor nativo.

A receita opera sobre a stack da mesa. Não define dano, entidade, área, alcance adicional ou cooldown. Apothic Enchanting mantém a seleção, o custo, o resultado e o sinal de conclusão. Uma integração de perks precisa separar disponibilidade por stats, confirmação pelo jogador e troca efetiva da stack. Hooks mutadores, datapacks e QA em jogo seguem pendentes. [Contrato do sistema](../systems/infusion-recipes.md)

O JSON exato está em `data/apothic_enchanting/recipe/infusion/ender_library.json`. [Escopo e reprodução](../EXACT-1.6.2-N2-SCOPE.md) · [Selo binário](../EXACT-1.6.2-N2-EVIDENCE.json) · [JSON da versão publicada](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/resources/data/apothic_enchanting/recipe/infusion/ender_library.json)
