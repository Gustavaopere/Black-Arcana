# Extração e reaproveitamento de encantamentos

**✅ Contrato técnico estático delimitado à fonte oficial 1.6.2.** `technical_perk_dossier: 1`.

## 1. Identidade e proveniência

Apothic Enchanting 1.6.2, mod ID `apothic_enchanting`, Minecraft 1.21.1, Java 21. Itens `apothic_enchanting:scrap_tome`, `apothic_enchanting:improved_scrap_tome` e `apothic_enchanting:extraction_tome`, implementados por `ScrappingTomeItem`, `ImprovedScrappingTomeItem` e `ExtractionTomeItem`. Raridades registradas UNCOMMON, RARE e EPIC, respectivamente. JAR publicado `ApothicEnchanting-1.21.1-1.6.2.jar`, CurseForge `1063926/8797650`, SHA-1 `2623af251d3ddeae1d8e710afa76afe753834bab`, confirmado no artefato local. O snapshot físico histórico declara NeoForge 21.1.248 e Placebo 9.9.2.

Fonte oficial fixa `00fbcf00a2f42701645daf8906e54f67ec65a5dc`. [Escopo N2](../EXACT-1.6.2-N2-SCOPE.md), [evidência N2](../EXACT-1.6.2-N2-EVIDENCE.json), [proveniência](../EVIDENCE-AND-PROVENANCE.md). A prova é estática de fonte com identidade de artefato, sem equivalência integral de corpos compilados ou execução física.

## 2. Ativação e condições

O `AnvilUpdateEvent` chega a `ApothEnchEvents.anvilEvent`. Depois dos ramos de Prismatic Web e bigorna com ferro, a ordem é scrap, improved e extraction, com retorno no primeiro handler aceito. Cada um exige tomo da sua classe à direita, tomo não encantado e stack esquerda encantada. A classe de item à esquerda é livre nesse teste; o nome local `weapon` não restringe a armas.

As três classes devolvem `false` em `isEnchantable`, portanto não usam encantamento normal de mesa. Seus handlers não acrescentam checagem explícita de lado, distância, equipe ou cooldown. A entrega e a liquidação dos eventos pertencem ao menu de bigorna/NeoForge. Tomo já encantado recusa a operação especial e volta ao processamento que o host permitir.

## 3. Efeitos primários e secundários

Os três caminhos produzem um `minecraft:enchanted_book` com os níveis originais dos IDs selecionados e fixam material consumido em um tomo. Scrap escolhe um subconjunto de IDs. Improved e extraction transferem todos os IDs obtidos por `EnchantmentHelper.getEnchantmentsForCrafting`. Não filtram maldições nem compatibilidade nessa cópia.

Scrap e improved não têm callback próprio de devolução do item esquerdo. Extraction também atende `AnvilRepairEvent`, com as mesmas admissões. Nesse evento, retira todos os encantamentos da stack esquerda e a entrega de volta ao jogador. `giveItem` deixa cair a stack se o jogador morreu ou é ServerPlayer desconectado; para jogador vivo, insere de volta apenas pelo inventário de ServerPlayer. Não reconstrói um item limpo, preservando os demais dados da stack que o host forneceu. Dano a entidades, efeitos de status e área de terreno não se aplicam.

## 4. Parâmetros, fórmulas e receitas

Se `n` é o número de IDs encantados na esquerda, os custos definidos no evento são os seguintes. A soma dos níveis não entra nessas fórmulas.

| Tomo | IDs preservados | Custo de bigorna | Material à direita |
| --- | --- | --- | --- |
| `scrap_tome` | `ceil(n/2)` | `6 × ceil(n/2)` | 1 |
| `improved_scrap_tome` | `n` | `10 × n` | 1 |
| `extraction_tome` | `n` | `16 × n` | 1 |

Scrap redefine o gerador `java.util.Random` com semente `1831 XOR hashCode(ResourceKey)` de cada ID e `XOR player.getEnchantmentSeed()`, removendo chaves aleatórias até atingir o tamanho. A prévia é vinculada a essas entradas e à enumeração de chaves da implementação. Não há nova rolagem declarada por tick, probabilidade igual demonstrada entre todos os subconjuntos ou custo em mana.

Receita stock de scrap usa oito `minecraft:book` ao redor de uma `minecraft:anvil` e produz oito tomos. Infusão de um scrap produz quatro improved com Eterna ≥45, Quanta 25–50 e Arcana ≥35. Infusão de um improved produz quatro extraction com Eterna ≥60, Quanta 25–75 e Arcana ≥45. Os máximos `-1` de Eterna/Arcana significam ausência desses limites no leitor de requisitos. O settlement da infusão pertence ao [escopo compartilhado](../EXACT-1.6.2-N2-SCOPE.md); valores stock não comprovam datapacks implantados.

## 5. Grafo técnico, alvos e consumidores

`Ench.Items` → `ApothEnchEvents.anvilEvent` → `updateAnvil` da variante → `AnvilUpdateEvent.setOutput/setCost/setMaterialCost` → liquidação pelo host. Para extraction, `ApothEnchEvents.repairEvent` → `ExtractionTomeItem.updateRepair` → `setEnchantments(EMPTY)` → `giveItem`. Os alvos são as duas entradas e o jogador da bigorna. Não há caster, owner de projétil, destino no mundo ou mecanismo de perk próprio.

O custo acima é o valor em níveis apresentado ao host. `AnvilMenuMixin.apoth_chargeOptimalLevels` redireciona a chamada de débito de níveis para `EnchantmentUtils.chargeExperience(player, EnchantmentUtils.getTotalExperienceForLevel(custo))` do Placebo. A função efetiva de XP e o contrato de consumo/devolução dependem dessa biblioteca e do host. [Tomos e bigorna](typed-tomes-and-anvil.md) registra a alteração do limite e essa fronteira.

## 6. Autoria, estado e persistência

Encantamentos pertencem às stacks de entrada/saída e ao registry carregado. O scrap mantém um gerador estático que é semeado novamente para a prévia; não há saldo persistente, contador de usos ou attachment por jogador. A seed de encantamento vem do jogador. `updateAnvil` prepara o resultado sem gravar diretamente no inventário original; a mutação explícita de extraction ocorre no evento de tomada/reparo entregue pelo host.

Nenhum método próprio declara thread, fila, rollback ou idempotência de liquidação. Compatibilidade com outros ouvintes, cancelamento e ordem global do evento exigem validação no perfil real. Uma integração deve preservar a decisão final do host e impedir execução duplicada de um callback homologado futuramente.

## 7. Interoperabilidade, custos e validação

Os eventos e tipos de item são pontos concretos de observação, sem contrato de perk de Black Arcana. Preservar custos nativos, seleção por ID, perda/devolução e autoria do inventário. Sem cooldown, carga ou recurso de cast próprio. `STATIC_TECHNICAL_CATALOG_ONLY`, `NO_MUTATION`, hook `NOT_VERIFIED`, QA física `NOT_TESTED`.

Fontes imutáveis — [ScrappingTomeItem.java](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/objects/ScrappingTomeItem.java), `updateAnvil`; [ImprovedScrappingTomeItem.java](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/objects/ImprovedScrappingTomeItem.java), `updateAnvil`; [ExtractionTomeItem.java](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/objects/ExtractionTomeItem.java), `updateAnvil/updateRepair/giveItem`; [ApothEnchEvents.java](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/ApothEnchEvents.java), `anvilEvent/repairEvent`; [AnvilMenuMixin.java](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/mixin/AnvilMenuMixin.java); [Ench.java](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/Ench.java); receitas [scrap](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/generated/resources/data/apothic_enchanting/recipe/scrap_tome.json), [improved](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/resources/data/apothic_enchanting/recipe/infusion/improved_scrap_tome.json) e [extraction](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/resources/data/apothic_enchanting/recipe/infusion/extraction_tome.json).

QA pendente inclui prévia/tomada com cada variante, maldições, encantamentos armazenados, custo efetivo de XP, inventário cheio, morte/desconexão e outros ouvintes de bigorna. O catálogo não executa esses ensaios nem promove automaticamente a integração.
