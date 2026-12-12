# Inspeção do gerador no item, no mundo e no JEI

**Apothic Spawners 1.4.0** · `apothic_spawners` · consulta de estatísticas e receitas · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21
`ApothicSpawners-1.21.1-1.4.0.jar` · SHA-1 `b3be29751daea738e691db8949cce079e5aae3be`

“Modificação de Gerador” é o título oficial da categoria em `assets/apothic_spawners/lang/pt_br.json`. O nome desta ficha é descritivo. A consulta lê três fontes diferentes. **Shift** mostra os dados do item, **Ctrl** no Jade mostra os dados fornecidos para o bloco apontado e **JEI** descreve receitas disponíveis no cliente. Uma linha do JEI, isoladamente, não confirma nenhuma alteração no mundo.

O alvo nativo é `minecraft:spawner`. Os plugins Jade e JEI têm o mesmo identificador `apothic_spawners:spawner` em APIs distintas. A categoria JEI é `apothic_spawners:spawner_modifiers` e o tipo de receita é `apothic_spawners:spawner_modifier`. A [modlist][mods] declara Jade 15.10.6+neoforge e JEI 19.76.1.484 Beta. A análise cobre o código que Apothic Spawners oferece a essas APIs.

## Item do inventário e bloco apontado

| Entrada | Condições, leitura e resultado |
|---|---|
| [Nome do item][item] | `ApothSpawnerItem.getName(ItemStack)` lê `DataComponents.BLOCK_ENTITY_DATA`, copia a tag e procura `SpawnData.entity.id` em `BuiltInRegistries.ENTITY_TYPE` (@1–62). Dados ausentes, tipo nulo, resolução para porco com texto diferente de `minecraft:pig` ou exceção levam ao nome herdado. Com tipo válido, traduz a descrição em `item.apothic_spawners.spawner`. O ramo @97–202 usa verde escuro para `AMBIENT` e `CREATURE`, vermelho para `MONSTER`, azul para `WATER_AMBIENT`, `UNDERGROUND_WATER_CREATURE`, `WATER_CREATURE` e `AXOLOTLS`, branco para os demais. Não percorre os potenciais ponderados. |
| [Tooltip do item][hover] | O host `BlockItem.appendHoverText` delega ao bloco. `ApothSpawnerBlock.appendHoverText(ItemStack, TooltipContext, List<Component>, TooltipFlag)` só acrescenta linhas se existir `BLOCK_ENTITY_DATA`. Sem Shift (@10), inclui a dica `shift_stats` em cinza (@83). Com Shift, cria uma `ApothSpawnerTile` temporária em `BlockPos.ZERO` com estado padrão, chama `CustomData.loadInto` usando os registries do contexto (@56), descarta o booleano (@59) e gera linhas (@73). No host, dados sem alteração ou falha de carga podem retornar falso, com tentativa de restauração em caso de exceção. Ler um valor padrão na tela não comprova sucesso da desserialização. |
| [Jade][jade] | `SpawnerHwylaPlugin` implementa `IWailaPlugin`, `IServerDataProvider<BlockAccessor>` e `IBlockComponentProvider`. Registra dados para `ApothSpawnerTile` e componente para `ApothSpawnerBlock`. Em `appendServerData(CompoundTag, BlockAccessor)`, o servidor verifica o tipo da entidade de bloco e chama `saveAdditional` (@33). Em `appendTooltip(ITooltip, BlockAccessor, IPluginConfig)`, `Screen.hasControlDown()` (@0) seleciona a visualização. Sem a tecla, inclui `ctrl_stats` (@66). Com ela, recria o tile temporário em zero, lê `getServerData()` (@27), chama `loadAdditional` (@41) com registries do nível e gera linhas (@57). A tecla controla a apresentação. O produtor de dados não consulta essa tecla. |

O Jade transporta o resultado da [serialização do tile](persistence.md) pela sua API. O payload de [configuração](configuration.md) do provider tem outra função. Cada leitura trabalha com um retrato temporário, sem associar o leitor ao criador do bloco ou gravar progresso por jogador, dimensão ou sessão.

## Como se formam as linhas

[SpawnerStats.generateTooltip(ApothSpawnerTile, Consumer<Component>)][stats] percorre o registry `apothic_spawners:spawner_stat`, com 16 entradas próprias. Chama `getTooltip` (@30) e só entrega ao consumidor texto cujo `getString()` não seja vazio (@44–53). Os nomes e descrições usam as chaves `stat.apothic_spawners.<id>` e o sufixo `.desc`.

- Os seis `VanillaStat` mostram o inteiro em decimal, inclusive nos valores padrão. A interface conserva ticks para os atrasos.
- [CustomStat.getTooltip][custom] compara a **identidade das referências** com o padrão (`if_acmpne` em @9). Uma chave ausente devolve o próprio padrão e a linha é omitida. Um `Float` distinto com valor igual a 1 pode mostrar [vida inicial](../stats/initial-health.md) de 100% após restauração. A presença da linha não mede o efeito de uma perk.
- Nos dez personalizados, `BooleanStat` apresenta o nome em verde escuro quando passa pelo filtro. `LevelStat` formata [Echoing](../stats/echoing.md) por `enchantment.level.<valor absoluto>` e antepõe o sinal de menos aos negativos. `PercentageStat` multiplica a fração por 100, usa `ItemAttributeModifiers.ATTRIBUTE_MODIFIER_FORMAT` (`#.##`, `Locale.ROOT`, até duas casas decimais) e acrescenta o símbolo de porcentagem. A precisão visual não é a precisão usada pelo consumidor do valor.

## Receitas e informações condicionais no JEI

[SpawnerJEIPlugin.registerRecipes(IRecipeRegistration)][jei] obtém no nível do cliente as receitas daquele tipo (@20), ordena por `RecipeHolder.id().compareNamespaced` em ordem decrescente, extrai os valores e registra a lista (@59). A ordem visual é independente da [seleção por ingredientes e mão auxiliar](modifier-application.md). Considerar os datapacks ativos, inclusive as sobreposições de Apotheosis. A lista se refere ao momento de registro.

[SpawnerCategory.setRecipe][category] apresenta o ingrediente principal (@17) e inclui o secundário (@50) se for diferente de `Ingredient.EMPTY`. Registra um gerador como catalisador e saída invisíveis para busca. A saída indexada não concede um segundo item. Em `draw`, sem tela o método retorna antes das dicas. Com tela, indica a mão, o uso no bloco e a preservação do insumo auxiliar quando `consumesOffhand()` é falso (@251).

- Para cada mudança, lê `StatModifier.getFormattedValue()` (@481). Em `ADD`, os booleanos aparecem como `+` ou `−`. O prefixo positivo numérico exige `Number.intValue() > 0` (@596). Assim, no [inverso de vida inicial](../modifiers/initial-health-inverse.md), o valor positivo 0,05 aparece como 5% sem prefixo positivo. Os limites mínimo e máximo só entram na dica de uma soma numérica quando presentes (@978–1143). Em `SET`, apresenta o valor numérico ou o estado ligado/desligado.
- Para [Toque Suave](silk-touch.md), nível −1 seleciona a informação de coleta desativada (@93), zero solicita `info.apothic_spawners.always_drop` (@139) e os demais usam o nome com nível se o holder estiver presente (@175). **Divergência de tradução** — os arquivos `en_us.json` e `pt_br.json` do JAR fornecem `info.apothic_spawners.spawner.always_drop`, com segmento adicional. A exibição depende dos recursos carregados. Esse texto não governa a coleta.
- Para cada `SpawnEggItem` registrado, inclui [Captura](../enchantments/capturing.md) com `capturingDropChance × 100` no mesmo formato decimal (@236–262). O padrão 0,005 resulta em 0,5% por nível. A inclusão da informação não testa a [tag de exclusão](entity-selection.md) nem garante um drop.

## Autoridade, integração e validação

As APIs Jade e JEI permitem apresentar comparações. Os pontos observáveis são `generateTooltip`, `registerRecipes` e `draw`. Uma hipótese para Enshrouded é separar o valor salvo, a mudança prevista pela receita e qualquer bônus aprovado pelo servidor. Black Arcana só deve propagar um resultado validado pelo provider. RPG Skill Tree decide perks e Mastery. Não creditar consultas, redesenhos, solicitações Jade ou registros repetidos após reload. O provider preserva a autoridade de aplicação e a consulta não autoriza escrita em NBT.

Custos, cargas, nível de uso, cooldown, alcance próprio, área, duração, dano, projétil, invocação e autoria de combate são **N/A**. A inspeção recebe um item, bloco ou receita já selecionado pela interface e produz componentes de texto, sem ação de combate ou alteração do gerador real.

Conferidos os offsets do JAR, as chaves de idioma e os consumidores mapeados do host. [Procedimento e escopo](../EXACT-1.4.0-N2-SCOPE.md) · [Hashes e métodos](../EXACT-1.4.0-N2-EVIDENCE.json). Para repetir no diretório do artefato, com JDK 21 e Bash, executar

```bash
jar=ApothicSpawners-1.21.1-1.4.0.jar
javap -p -c -s -classpath "$jar" dev.shadowsoffire.apothic_spawners.{block.ApothSpawner{Block,Item},stats.{SpawnerStats,CustomStat},compat.{SpawnerHwylaPlugin,SpawnerJEIPlugin,SpawnerCategory}}
unzip -p "$jar" 'assets/apothic_spawners/lang/??_??.json' | grep 'always_drop'
```

**NÃO VERIFICADO** em jogo — testar o mesmo gerador antes e depois de coleta e recolocação, Ctrl versus Shift, retorno a 100% de vida inicial, tradução com nível zero, receitas ativas após reload e sincronização em dois clientes com configurações diferentes.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`

[mods]: https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/ebc94bc01367bcb02a0364cfbfc33b4d4c6f78bd/PROJECT-INSTRUCTIONS/modlist/modlist.md#L1370-L1372
[item]: https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/block/ApothSpawnerItem.java#L29-L54
[hover]: https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/block/ApothSpawnerBlock.java#L140-L152
[jade]: https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/compat/SpawnerHwylaPlugin.java#L23-L58
[stats]: https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/stats/SpawnerStats.java#L50-L57
[custom]: https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/stats/CustomStat.java#L26-L29
[jei]: https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/compat/SpawnerJEIPlugin.java#L33-L76
[category]: https://github.com/Shadows-of-Fire/Apothic-Spawners/blob/d3bc0b40d46bee476fc770f8e4e44a1c35ecddd3/src/main/java/dev/shadowsoffire/apothic_spawners/compat/SpawnerCategory.java#L66-L162
