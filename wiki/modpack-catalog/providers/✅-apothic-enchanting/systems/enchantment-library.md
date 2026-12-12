# Biblioteca de encantamentos

**✅ Contrato técnico estático delimitado à fonte oficial 1.6.2.** `technical_perk_dossier: 1`.

## 1. Identidade e proveniência

Apothic Enchanting 1.6.2, mod ID `apothic_enchanting`, Minecraft 1.21.1, Java 21. Os blocos, itens e block entities `apothic_enchanting:library` e `apothic_enchanting:ender_library` compartilham `EnchLibraryBlock`, `EnchLibraryTile` e menu `apothic_enchanting:library`. JAR publicado `ApothicEnchanting-1.21.1-1.6.2.jar`, CurseForge `1063926/8797650`, SHA-1 `2623af251d3ddeae1d8e710afa76afe753834bab`, confirmado no artefato local desta revisão. O snapshot físico histórico declara NeoForge 21.1.248 e Placebo 9.9.2. Fonte oficial fixa `00fbcf00a2f42701645daf8906e54f67ec65a5dc`.

[Escopo N2](../EXACT-1.6.2-N2-SCOPE.md), [evidência N2](../EXACT-1.6.2-N2-EVIDENCE.json) e [proveniência](../EVIDENCE-AND-PROVENANCE.md). O contrato descreve a fonte e a identidade do artefato. Equivalência completa de corpos compilados e execução do modpack exigem validação própria.

## 2. Ativação e condições

`EnchLibraryBlock.useWithoutItem` abre o menu via Placebo `MenuUtil.openGui`. `stillValid` exige block entity presente e não removida e distância quadrática do jogador às coordenadas inteiras do bloco estritamente menor que 256. A biblioteca não consulta XP, mana, Eterna ou equipe para depositar ou retirar encantamentos.

O slot 0 aceita somente um `minecraft:enchanted_book`. Seu callback deposita no servidor e esvazia o slot; o som de mesa é um efeito cliente. O slot 1 aceita um livro encantado de saída. Um clique com esse slot vazio cria um livro de saída, sem cobrar um livro vazio. O slot 2 aceita um item como filtro visual. Esse filtro usa `supportsEnchantment` na tela e não participa de `canExtract`.

## 3. Efeitos primários e secundários

O depósito soma pontos separadamente para cada Holder de encantamento do livro e registra o maior nível recebido, limitado pela variante. O livro inserido pelo menu é consumido, inclusive quando há pontos excedentes. Pontos além do limite são descartados; o nível aprendido permanece quando os pontos acabam.

O clique normal incrementa em um o nível do ID selecionado no livro de saída. Shift calcula o maior nível financiável e limita pelo maior nível aprendido e pelo limite da variante. A biblioteca combina IDs no livro sem aplicar nesse caminho o filtro de compatibilidade usado pela seleção da mesa. Não causa dano, status, projétil, invocação ou alteração de terreno além do próprio bloco e dos itens manipulados.

## 4. Parâmetros, fórmulas e receitas

Para nível inteiro `L`, `P(L) = (int) 2^(L-1)`; no nível ausente zero, a conversão resulta em zero. O depósito usa `min(cap, pontos + P(L))`, com guarda que converte resultado inteiro negativo em `cap`. O nível aprendido recebe `min(limite, max(aprendido, L))`.

| Variante | Limite de nível | Limite de pontos por ID |
| --- | --- | --- |
| `library` | 16 | 32.768 |
| `ender_library` | 31 | 1.073.741.824 |

Para passar de `C` a `T`, a admissão exige `aprendido >= T` e `pontos >= P(T)-P(C)`. A extração recusa stack vazia e `T == C`, aplica o nível e atualiza `pontos = max(0, pontos-P(T)+P(C))`. No menu, Shift usa `min(getMax(ID), 1 + (int)(ln(pontos+P(C))/ln(2)))`. São os cálculos do caminho normal, sem contrato adicional para parâmetros externos ou dados persistidos inválidos.

Receita stock de `library`, padrão `CSC/STS/CSC`, usa quatro `minecraft:ender_chest`, quatro itens da tag `apothic_enchanting:infused_shelves` e uma `minecraft:enchanting_table`, produzindo uma biblioteca. A infusão `ender_library` transforma uma biblioteca em uma Ender Library, preserva componentes via `keep_nbt_infusion` e exige Eterna 100, Quanta 45–50 e Arcana 100. Datapacks efetivos podem alterar essas receitas.

## 5. Grafo técnico, alvos e consumidores

`Ench.Blocks/Items/Tiles/Menus` → `EnchLibraryBlock` → `EnchLibraryContainer` → `depositBook` ou `onButtonClick` → `canExtract/extractEnchant`. O botão resolve um ID numérico no registry de encantamentos da sessão; Holder ausente encerra a operação. O bit alto carrega Shift. A tela executa uma previsão local e envia Placebo `ButtonClickPayload`; autenticação do menu, entrega e thread pertencem ao consumidor Placebo e ao host, sem homologação neste contrato.

`ApothicEnchanting.caps` registra `Capabilities.ItemHandler.BLOCK` para ambas as block entities. O handler oferece um slot lógico, inserção de livro encantado com quantidade no máximo um e simulação; inserção efetiva deposita, devolvendo resto vazio. `getStackInSlot` e `extractItem` sempre retornam vazio. `getItemHandler(Direction)` não diferencia faces. Automação é uma entrada de depósito, sem retirada automática nesse handler.

## 6. Autoria, estado e persistência

Os mapas `points` e `maxLevels` pertencem à block entity por Holder de encantamento. Não existe vínculo de dono/jogador, saldo compartilhado por dimensão ou custo associado a Black Arcana. `saveEnchData` persiste compostos `points` e `levels` com chaves de IDs completos. O carregamento resolve o registry e ignora IDs não encontrados; não acrescenta normalização geral dos valores lidos.

Depósito e extração marcam o bloco como alterado e enviam atualização aos jogadores próximos; extração só envia pelo ramo servidor. `onDataPacket` recarrega os mapas e notifica os menus inscritos. Ao fechar, o menu remove o listener no servidor e chama `clearContainer` para os três slots temporários. Clone e drop do bloco salvam os dados no item; colocação restaura `BLOCK_ENTITY_DATA`; troca por outro bloco remove a block entity. A biblioteca melhorada mantém o armazenamento no bloco individual.

## 7. Interoperabilidade, custos e validação

O custo nativo é o livro depositado e os pontos retirados. Não há cooldown, canalização, carga, mana ou XP próprio. A capability é uma superfície real de automação; mapas mutáveis e métodos internos não constituem hook de perk homologado. Preservar a operação no servidor, as admissões do menu, o saldo e a persistência nativos. `STATIC_TECHNICAL_CATALOG_ONLY`, `NO_MUTATION`, hook `NOT_VERIFIED`, QA física `NOT_TESTED`.

Fontes imutáveis — [EnchLibraryTile.java](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/library/EnchLibraryTile.java), métodos `depositBook`, `extractEnchant`, `canExtract`, `levelToPoints`, `saveEnchData`, `loadEnchData` e `EnchLibItemHandler`; [EnchLibraryContainer.java](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/library/EnchLibraryContainer.java), `initCommon`, `onButtonClick`, `stillValid`, `removed`; [EnchLibraryBlock.java](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/library/EnchLibraryBlock.java); [EnchLibraryScreen.java](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/library/EnchLibraryScreen.java), `mouseClicked/isAllowedByItem`; [ApothicEnchanting.java](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/ApothicEnchanting.java), `caps`; [Ench.java](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/Ench.java); receitas [library](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/resources/data/apothic_enchanting/recipe/library.json) e [ender_library](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/resources/data/apothic_enchanting/recipe/infusion/ender_library.json).

Validar separadamente depósito/limite por ID, retirada normal/Shift, fechamento, automação simulada/efetiva, drop/recolocação e reload com registry efetivo. O catálogo não executa esses ensaios nem concede certificação de integração.
