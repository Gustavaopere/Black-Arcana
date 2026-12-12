# Prateleiras de filtro, estabilidade e tesouro

**Apothic Enchanting 1.6.2 · Nível 2 · contrato técnico estático.**

As três prateleiras abaixo implementam `api.EnchantmentStatBlock` no JAR 1.6.2, com comportamento que excede os 26 registros de dados de prateleira. O consumidor é `EnchantmentTableStats.gatherStats`, no entorno válido da [mesa](table-statistics.md).

| Bloco | Eterna / teto | Quanta / Arcana | Efeito e alvo |
| --- | ---: | ---: | --- |
| `apothic_enchanting:filtering_shelf` | 1 por livro elegível / 30 | 0 / 1 por livro elegível | `FilteringShelfTile` lista os livros. `isEnchantedBook` exige `minecraft:enchanted_book` com uma única entrada. O holder dessa entrada vai à blacklist da mesa. `canInsert` usa a tag `bookshelf_books`, que também permite entradas sem efeito de filtro. |
| `apothic_enchanting:geode_shelf` | 10 / 60 | −15 / 0 | `GeodeShelfBlock.providesStability` retorna true, mudando a distribuição de Quanta. O bloco tem orientação horizontal, enquanto esses getters retornam constantes. |
| `apothic_enchanting:treasure_shelf` | 10 / 70 | −15 / −15 | `TreasureShelfBlock.allowsTreasure` retorna true. A seleção pode incluir a tag de tesouro, sujeita a verificação de item, compatibilidade e blacklist. |

Os getters de Geode e Treasure retornam 5 de bônus bruto e o registry aplica a conversão ×2. Para Filtering o bônus bruto é 0,5 por livro. Os valores da tabela são contribuições ao agregador com o carregamento stock. Um datapack pode fornecer novos valores numéricos pelo registro. Blacklist, estabilidade e tesouro são lidos em consultas separadas da API do bloco.

O filtro tem persistência de inventário e sincronização por `FilteringShelfTile`. Inserção e remoção alteram o estado usado nas leituras posteriores. As três prateleiras requerem colocação no alcance geométrico da mesa. Consultá-las não gasta livros, bloco, mana, XP ou cooldown. A montagem não causa dano ou projétil.

Para perks, os limites úteis são a seleção por holder, as duas flags booleanas e os valores de Eterna/Quanta/Arcana. Apothic Enchanting permanece responsável pela combinação e pelo gasto do menu. A interação com automação, posições e recarga fica para QA. [Escopo e reprodução](../EXACT-1.6.2-N2-SCOPE.md) · [Selo](../EXACT-1.6.2-N2-EVIDENCE.json) · [FilteringShelfBlock](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/objects/FilteringShelfBlock.java)
