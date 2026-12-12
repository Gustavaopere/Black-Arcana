# Tomos tipados e regras de bigorna

**✅ Contrato técnico estático delimitado à fonte oficial 1.6.2.** `technical_perk_dossier: 1`.

## 1. Identidade e proveniência

Apothic Enchanting 1.6.2, mod ID `apothic_enchanting`, Minecraft 1.21.1, Java 21. `TomeItem` representa nove itens de seleção tipada. A mesma ficha cobre `apothic_enchanting:prismatic_web` e as regras comuns de `ApothEnchEvents.anvilEvent`, `AnvilMenuMixin` e `client.AnvilScreenMixin`. JAR publicado `ApothicEnchanting-1.21.1-1.6.2.jar`, CurseForge `1063926/8797650`, SHA-1 `2623af251d3ddeae1d8e710afa76afe753834bab`, confirmado no artefato local. O snapshot físico histórico declara NeoForge 21.1.248 e Placebo 9.9.2.

Fonte oficial fixa `00fbcf00a2f42701645daf8906e54f67ec65a5dc`. [Escopo N2](../EXACT-1.6.2-N2-SCOPE.md), [evidência N2](../EXACT-1.6.2-N2-EVIDENCE.json) e [proveniência](../EVIDENCE-AND-PROVENANCE.md). A prova limita-se à fonte e à identidade do artefato; equivalência integral compilada e execução física permanecem separadas.

## 2. Ativação e condições

Cada `TomeItem` estende `BookItem`, registra a si mesmo em `ApothicEnchanting.TYPED_BOOKS` e aceita aplicação de livro pela bigorna somente quando a stack tem quantidade um. `isPrimaryItemFor` consulta `Enchantment.isPrimaryItem` sobre seu item representante. `other_tome`, representado por AIR, aceita somente IDs recusados por todos os outros tomos registrados nessa lista. É uma avaliação dinâmica do registry, sem lista fixa de IDs ou garantia de exclusividade entre os oito representantes.

No caminho de mesa, `ApothEnchantmentHelper.getAvailableEnchantmentResults` filtra por `stack.isPrimaryItemFor`, depois respeita níveis e janelas de poder de `EnchantmentInfo`. A mesa continua responsável por seleção, estatísticas, XP e material. A implementação própria de `applyEnchantments` converte a stack em `minecraft:enchanted_book` e aplica a lista selecionada. Usar um tomo que já esteja encantado também devolve um livro encantado com os mesmos encantamentos e quantidade; sem encantamento, o uso retorna PASS. Esses métodos não acrescentam guarda explícita de lado.

## 3. Efeitos primários e secundários

Tomos filtram a seleção e viram livros. Não aplicam seus representantes ao jogador, não causam dano e não concedem um efeito de status. A tag stock `apothic_enchanting:tomes` inclui os nove tipados e os três tomos de [extração/reaproveitamento](extraction-and-scrapping.md), permitindo seu uso nas receitas que pedem essa tag.

Na bigorna, stack esquerda encantada mais `prismatic_web` à direita produz uma cópia da esquerda removendo todos os Holders da tag `minecraft:curse`, preservando os demais encantamentos e dados da cópia. O ramo fixa custo 30 e material um, inclusive quando o conjunto não contém maldições, e retorna antes dos demais ramos.

O ramo seguinte aceita quantidade um de `minecraft:chipped_anvil` ou `minecraft:damaged_anvil` à esquerda e item da tag `c:storage_blocks/iron` à direita. O código escolhe literalmente `chipped_anvil → damaged_anvil` e `damaged_anvil → anvil`, usa `transmuteCopy`, custo 5 e material um. A direção da primeira transformação é registrada conforme a fonte. Depois vêm os três handlers de tomos de extração, documentados na ficha própria.

## 4. Parâmetros, fórmulas e receitas

Todos os IDs da tabela têm namespace `apothic_enchanting`. As receitas stock usam livros e os ingredientes indicados, com disposição definida no JSON por ID.

| ID | Representante de seleção | Ingredientes de uma receita | Saída |
| --- | --- | --- | --- |
| `helmet_tome` | `minecraft:diamond_helmet` | 5 livros e 1 blaze rod | 5 |
| `chestplate_tome` | `minecraft:diamond_chestplate` | 8 livros e 1 blaze rod | 8 |
| `leggings_tome` | `minecraft:diamond_leggings` | 7 livros e 1 blaze rod | 7 |
| `boots_tome` | `minecraft:diamond_boots` | 4 livros e 1 blaze rod | 4 |
| `weapon_tome` | `minecraft:diamond_sword` | 2 livros e 1 blaze powder | 2 |
| `pickaxe_tome` | `minecraft:diamond_pickaxe` | 3 livros, 1 blaze rod e 1 stick | 3 |
| `fishing_tome` | `minecraft:fishing_rod` | 2 livros, 1 blaze rod e 2 sticks | 2 |
| `bow_tome` | `minecraft:bow` | 3 livros, 1 blaze rod e 2 sticks | 3 |
| `other_tome` | AIR, complemento dos demais | 6 livros e 1 blaze rod, sem forma | 6 |

`prismatic_web` tem receita ` P /PCP/ P `, quatro `minecraft:prismarine_shard` e um `minecraft:cobweb`, saída um. Os dados não fixam a configuração/datapack efetivo do modpack.

`AnvilMenuMixin` substitui a constante 40 em `AnvilMenu.createResult` por `Integer.MAX_VALUE`, com `require=0` nessa injeção. `AnvilScreenMixin` altera o limite visual correspondente no cliente. Isso remove o limiar usual de “caro demais” nos pontos modificados, sem conceder XP ou assegurar que todos os outros limites do host desapareçam. Em `onTake`, a chamada de `Player.giveExperienceLevels` é redirecionada para Placebo, que recebe `getTotalExperienceForLevel(custo)` e `chargeExperience`. O débito solicitado é XP para o custo nominal, não uma promessa de subtrair diretamente aquele número de níveis do estado atual.

## 5. Grafo técnico, alvos e consumidores

`Ench.Items` → `TomeItem.isPrimaryItemFor` → `ApothEnchantmentHelper.getAvailableEnchantmentResults` → seleção nativa da mesa → `ApothEnchantmentMenu.clickMenuButton` → `Item.applyEnchantments` da variante. `EnchantableItem.selectEnchantments` é uma extensão real para seleção determinística com o random fornecido; `TomeItem` herda sua implementação neutra. A conversão do item acontece pelo método do item consumido pelo menu.

`ApothEnchEvents.anvilEvent` prepara os resultados especiais; `AnvilMenu`/NeoForge validam e liquidam a operação. Os mixins alteram consumidores host e não publicam uma API de perk. Placebo mantém a implementação de débito de XP, fora dos corpos próprios aqui delimitados. Os alvos são stacks, registry e jogador da operação; não há targeting de entidade ou geometria de área.

## 6. Autoria, estado e persistência

A lista `TYPED_BOOKS` é estado estático de registro, preenchido pelos construtores. O representante é uma stack própria de cada tipo. Encantamentos e demais componentes pertencem à stack nativa e ao livro resultante; os ramos de cópia não criam attachment ou saldo paralelo. `TomeItem.use` cria o livro e copia os encantamentos; não promete preservar todos os outros componentes do tomo. `applyEnchantments` usa `transmuteCopy`, cujo comportamento final depende do host.

Não há scheduler, timer, projétil, salvamento por UUID ou cooldown próprio nesses caminhos. A validade da tela, a tomada final do resultado, materiais e XP continuam sujeitos ao host e aos ouvintes ativos. Reload do registry e interferência de mods exigem ensaio separado.

## 7. Interoperabilidade, custos e validação

Preservar a seleção por representante, os custos de mesa/bigorna e a liquidação nativa. Um adaptador futuro pode observar os IDs e a extensão `EnchantableItem`; não deve escrever na lista estática ou invocar mixins como API homologada. Sem recurso de cast Black Arcana, mana, charge ou cooldown próprio. `STATIC_TECHNICAL_CATALOG_ONLY`, `NO_MUTATION`, hook `NOT_VERIFIED`, QA física `NOT_TESTED`.

Fontes imutáveis — [TomeItem.java](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/objects/TomeItem.java), `isBookEnchantable/isPrimaryItemFor/use/applyEnchantments`; [Ench.java](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/Ench.java); [ApothEnchEvents.java](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/ApothEnchEvents.java), `anvilEvent`; [ApothEnchantmentHelper.java](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/table/ApothEnchantmentHelper.java), `getAvailableEnchantmentResults`; [ApothEnchantmentMenu.java](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/table/ApothEnchantmentMenu.java), `clickMenuButton`; [EnchantableItem.java](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/api/EnchantableItem.java); [AnvilMenuMixin.java](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/mixin/AnvilMenuMixin.java); [AnvilScreenMixin.java](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/mixin/client/AnvilScreenMixin.java); [EnchRecipeProvider.java](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/data/EnchRecipeProvider.java), `genRecipes`; [tag tomes](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/generated/resources/data/apothic_enchanting/tags/item/tomes.json) e [receita Prismatic Web](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/generated/resources/data/apothic_enchanting/recipe/prismatic_web.json).

QA pendente inclui cada representante e `other_tome`, conversão de tomo encantado, quantidade na bigorna, remoção de maldições, as duas transformações de bigorna e débito real em custos acima de 39. A inspeção estática não executa esses ensaios.
