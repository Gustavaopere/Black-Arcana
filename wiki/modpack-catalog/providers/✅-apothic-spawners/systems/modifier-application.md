# Aplicação de modificadores de gerador

**Apothic Spawners 1.4.0** · `apothic_spawners:spawner_modifier` · tipo e serializador de receita · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21
`ApothicSpawners-1.21.1-1.4.0.jar` · SHA-1 `b3be29751daea738e691db8949cce079e5aae3be`

Leitura funcional da equipe. Uma interação sobre o bloco aplica uma lista ordenada de mudanças. O protocolo permite várias por receita. As [32 receitas nativas](../modifiers/INDEX.md) fazem uma cada. Os [16 atributos](../stats/INDEX.md) têm identidade e consumidores próprios.

## Entrada do host

No servidor 21.1.250, `ServerPlayerGameMode.useItemOn` (linhas 337–379) verifica o bloco habilitado e o cancelamento de `RightClickBlock`. Espectadores seguem a via de menu. Se permitido, `onItemUseFirst` pode consumir a ação. Com uso secundário e ao menos uma pilha, o bloco pode ser ignorado, salvo bypass das duas mãos ou autorização explícita de `useBlock`. Uma negativa explícita impede o caminho. `BlockBehaviour.BlockStateBase.useItemOn` (751–755) ainda permite cancelar `UseItemOnBlockEvent` na fase BLOCK.

Quando a interação consome a ação, o host dispara `ITEM_USED_ON_BLOCK` com uma cópia anterior ao consumo. É uma segunda observação do mesmo uso para fins de Mastery. No retorno `PASS_TO_DEFAULT_BLOCK_INTERACTION`, só a mão principal tenta `useWithoutItem`. O cooldown do item consultado adiante pelo host pertence ao caminho posterior de uso do item.

## Resolução e aplicação

1. [ASObjects](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/ASObjects.java) registra tipo e serializador. O mesmo nome no registro de critérios identifica um [gatilho distinto](progression.md). `ApothicSpawners.regs(NewRegistryEvent)` registra `apothic_spawners:spawner_stat`. A tabela de receitas do nível e o registro de atributos são entradas distintas.
2. [ApothSpawnerBlock.useItemOn(ItemStack,BlockState,Level,BlockPos,Player,InteractionHand,BlockHitResult)](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/block/ApothSpawnerBlock.java#L111-L137) lê a outra mão (@27). Requer `ApothSpawnerTile` no bloco apontado. `mainhand` corresponde à pilha usada. O alcance é o da interação autorizada pelo host. Não exige nível, mana, XP, proprietário, sinal ou jogador próximo adicional. Bloqueios anteriores por região, evento ou permissão podem impedir a entrada.
3. [SpawnerModifier.findMatch(tile,stack,otherStack)](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/modifiers/SpawnerModifier.java#L135-L145) consulta `getAllRecipesFor`, extrai `RecipeHolder.value`, ordena (@41), testa e toma a primeira (@59). `matches(ApothSpawnerTile,ItemStack,ItemStack)` verifica `Ingredient.test` na primeira e, se `offHand != Ingredient.EMPTY`, na outra. A sobrecarga de grade retorna falso, sem produto de crafting. O comparador prioriza a restrição de segunda mão. Quando ambas exigem a segunda, devolve −1 até na ordem trocada. Não há desempate confiável por ID para sobreposições de datapacks. A ordem visual do [JEI](inspection.md) é outra.
4. Encontrada a receita, `SpawnerModifier.apply` percorre todos os `StatModifier` (@35) e chama `tile.setChanged()` para cada sucesso (@44). Um único sucesso basta. Não há rollback da lista. Sem tile, sem match ou todos falsos, retorna `PASS_TO_DEFAULT_BLOCK_INTERACTION` (@144), sem testar uma segunda receita. Uma inversa válida, mas já no limite, pode assim impedir a direta.
5. A execução de `apply` (@66) precede o teste de `isClientSide` (@73). Em sucesso o cliente retorna `SUCCESS` local. No servidor, salvo criativo, `shrink(1)` na pilha usada (@93) e também na oposta (@107) somente se `consumes_offhand`. Nenhuma das 32 consome quartzo. Seguem `ModifierTrigger.trigger` com o ServerPlayer (@122), `sendBlockUpdated(pos,state,state,3)` (@131), `hasBeenModified=true` (@137) e sucesso. Não inferir a ordem de chegada do pacote pela ordem das chamadas.
6. O bloco mantém o resultado, sem vínculo de proprietário ao autor do clique. [Persistência](persistence.md) e [ciclo do gerador](spawn-cycle.md) tratam recarga, coleta, contadores, aplicação em futuras entidades e falhas de admissão. Dano direto, projétil, recarga e duração do modificador são N/A nesta operação sobre estado.

## Operações e limites

[StatModifier.apply(ApothSpawnerTile)](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/modifiers/StatModifier.java#L36-L59) recebe o tipo pelo registro, `value` obrigatório, limites opcionais e `mode` padrão `add`. Para números, a operação aditiva soma primeiro, aplica o piso se presente e depois o teto se presente. Os limites pertencem à receita. A inversa não restaura uma fotografia do valor inicial.

| Caminho | Resultado e teste de sucesso |
|---|---|
| `add` → `VanillaStat` | Inteiros, operandos no domínio de short de −32768 a 32767. O setter escreve no campo int. Compara as referências após reler (@39), há perda de largura ao salvar em short se dados externos excederem o intervalo. |
| `add` → `LevelStat` | Inteiros via `Codec.INT`, comparação de referências em @42. Echoing nativo usa 0 a 3. |
| `add` → `PercentageStat` | Codec de −1 a 1, escreve e testa diferença absoluta maior que 0,0001F. A alteração próxima do limite pode ser gravada em memória e reportada como falha. |
| `add` → `BooleanStat` | Atribui o booleano literal e testa desigualdade de valor (@32). Nenhum toggle implícito. |
| `set` | Compara identidade em @81. Referência idêntica retorna falso. Caso contrário `setValue` em @97 e sucesso, sem usar os limites opcionais de `add`. |

Os getters vanilla fazem boxing. Dois valores 1600 em objetos distintos podem contar como alteração mesmo com o atraso saturado. A mesma cautela vale para receitas externas `set` com inteiros fora do cache e instâncias distintas de Float. Testar o valor antes e depois em um único servidor.

**Transporte.** `SpawnerModifier.CODEC` pede `mainhand` não vazio, `offhand` opcional vazio, consumo secundário padrão falso e lista `stat_changes`. O [Serializer](https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/modifiers/SpawnerModifier.java#L146-L181) envia os dois ingredientes, booleano e tamanho via `writeByte` (@45), lido com sinal em `readByte` (@41). Cada alteração usa ID da stat e NBT via codec específico. Não extrapolar a simetria acima de 127 alterações. Este fluxo distribui definições de receita. O estado da tile tem via separada.

## Precedência no modpack

O [Apotheosis 8.8.0 declarado](../EXACT-1.4.0-N2-SCOPE.md) publica 32 arquivos nos mesmos caminhos `data/apothic_spawners/recipe/spawner_modifiers/…`, com `neoforge:false` e tipo nominal `apotheosis:malice`. No host, `FallbackResourceManager.listResources` substitui a entrada do mesmo caminho em ordem de pack. `FileToIdConverter.listMatchingResources` e `SimpleJsonResourceReloadListener.scanDirectory` entregam um recurso por caminho. `RecipeManager.apply` usa `Recipe.CONDITIONAL_CODEC` e pula o resultado vazio. Portanto, se prevalecer o arquivo com condição falsa, esse ID fica sem receita. Não há fallback ao JSON inferior nessa etapa.

O mesmo JAR traz 26 alternativas em `data/apotheosis/recipe/spawner_modifiers/`, condicionadas a `neoforge:mod_loaded` para `apothic_spawners`. São consumidores externos do serializador.

- Onze pares de runas `apotheosis:<família>_spawner_rune` cobrem os dez atributos customizados e `spawn_range`. Inversas pedem quartzo sem consumo. Os oito booleanos usam `set`. Echoing e Spawn Range mantêm as quantidades e limites originais. Initial Health usa passos de 0,16, com piso 0,2 na direta e teto 1 na inversa.
- Quatro receitas `tier/<tier>` usam `apotheosis:<tier>_spawner_upgrade_rune` e aplicam cinco atribuições `set` em sequência. O JSON não exige que o estado anterior pertença a um tier inferior. Uma aplicação bem-sucedida consome uma runa em sobrevivência mesmo com várias mudanças.

| Tier | Atraso mínimo e máximo em ticks | Tentativas | Vizinhos | Alcance de jogador em blocos |
|---|---|---|---|---|
| frontier | 150 e 600 | 7 | 12 | 24 |
| ascent | 100 e 400 | 10 | 18 | 32 |
| summit | 50 e 200 | 13 | 24 | 40 |
| pinnacle | 20 e 20 | 16 | 32 | 48 |

A lista efetiva de receitas após reload é **NÃO VERIFICADO** em jogo. Conferir os IDs carregados antes de escolher um modificador. A presença de um arquivo dentro do JAR não garante o uso de seu ingrediente.

## Integração e teste

A extensão real é o contrato de dados e de registro. `useItemOn`, `apply` e o gatilho de avanço são pontos observáveis, sem API aqui demonstrada para mutação por jogador. Uma hipótese de perk seria limitar o ganho de uma operação autorizada. Correlacionar autor, dimensão, posição e interação única, conferir a diferença efetiva e evitar crédito de Mastery por previsão local, atributo individual do mesmo lote ou simples obtenção de avanço. RPG Skill Tree controla a progressão, Black Arcana mantém seus custos e a política de mundo, Enshrouded apresenta o resultado.

Reproduzir com [JAR e roteiro](../EXACT-1.4.0-N2-SCOPE.md), conferindo os offsets em `javap -p -c -s -classpath "$JAR" dev.shadowsoffire.apothic_spawners.block.ApothSpawnerBlock` e os 58 hashes de modificadores externos no [manifesto](../EXACT-1.4.0-N2-EVIDENCE.json). Em servidor, testar packs em ambas as ordens, saturação, duas mãos, dois usuários, criativo, reload e alteração parcial dos cinco valores antes de conceder qualquer progressão.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
