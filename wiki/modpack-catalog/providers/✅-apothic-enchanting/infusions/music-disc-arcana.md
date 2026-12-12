# Music Disc Arcana

**Apothic Enchanting 1.6.2 · Nível 2 · contrato técnico estático.**

Receita `apothic_enchanting:infusion/music_disc_arcana`, serializer `apothic_enchanting:infusion`. A entrada é Tag `#minecraft:creeper_drop_music_discs` e a saída declarada é `apothic_enchanting:music_disc_arcana` ×1.

| Estatística da mesa | Mínimo inclusivo | Máximo inclusivo |
| --- | ---: | ---: |
| Eterna | 10 | aberto |
| Quanta | 0 | aberto |
| Arcana | 40 | aberto |

`InfusionRecipe.matches` aplica a condição de ingrediente e as três faixas. Eterna é a leitura efetiva do jogador no menu. A terceira opção troca uma stack de entrada unitária pela saída. O menu limita o nível mostrado a `min(custoAnteriorDaOferta, 10)` quando a receita é a selecionada. A liquidação usa o cálculo de XP da terceira opção e 3 unidades de combustível (`Tags.Items.ENCHANTING_FUELS`) fora do criativo. `InfusionRecipe.assemble` copia a saída do JSON. Esta rota não aplica o patch de componentes da entrada.

As três receitas usam a mesma tag de discos. O comparador dá prioridade ao maior mínimo de Eterna e não define desempate adicional entre os dois mínimos 10. O disco de saída é item de jukebox.

A receita opera sobre a stack da mesa. Não define dano, entidade, área, alcance adicional ou cooldown. Apothic Enchanting mantém a seleção, o custo, o resultado e o sinal de conclusão. Uma integração de perks precisa separar disponibilidade por stats, confirmação pelo jogador e troca efetiva da stack. Hooks mutadores, datapacks e QA em jogo seguem pendentes. [Contrato do sistema](../systems/infusion-recipes.md)

O JSON exato está em `data/apothic_enchanting/recipe/infusion/music_disc_arcana.json`. [Escopo e reprodução](../EXACT-1.6.2-N2-SCOPE.md) · [Selo binário](../EXACT-1.6.2-N2-EVIDENCE.json) · [JSON da versão publicada](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/resources/data/apothic_enchanting/recipe/infusion/music_disc_arcana.json)
