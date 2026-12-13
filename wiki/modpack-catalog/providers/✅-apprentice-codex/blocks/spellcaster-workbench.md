# Spellcaster Workbench

**`apprenticecodex:spellcaster_workbench`** · bloco e item · ItemRegistry e BlockRegistry. Nome oficial de `assets/apprenticecodex/lang/en_us.json` (`block.apprenticecodex.spellcaster_workbench`). Interpretação funcional em português — a bancada transforma itens, remove uma magia como pergaminho e permite ajustes individuais sem conjurá-la.

Apprentice's Codex (`apprenticecodex`) 1.0.1.1, entrada #038. Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21. Artefato publicado `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`. Instalação declarada. Dependência de referência Iron's Spells 'n Spellbooks 3.16.4.

**✅ Contrato técnico estático concluído · nível 2**
`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`

## Operação e limites

A receita de fabricação em grade `data/apprenticecodex/recipe/spellcaster_workbench.json` produz 1 por operação. Padrão ` M /SSS/FAF` com A = `irons_spellbooks:arcane_ingot`, F = `#minecraft:wooden_fences`, M = `irons_spellbooks:magic_cloth`, S = `#minecraft:wooden_slabs`.

### Menu e precedência das operações

`SpellcasterWorkbench.useWithoutItem` sinaliza sucesso no cliente. O servidor abre `SpellcasterWorkbenchMenu` com `ContainerLevelAccess` do bloco. `stillValid` delega ao teste nativo de posição e bloco. As três entradas 0–2 são temporárias por menu. A saída 3 rejeita inserção. `selectedIconIndex` começa em −1 e é sincronizado como `DataSlot`. `clickMenuButton` valida o índice e interpreta o bit 30 como preenchimento repetido. No cliente atualiza a previsão. No servidor `handleRecipeSelection` tenta completar a receita corrente compatível ou devolve os itens e planeja novos lotes com espaço e materiais. Selecionar o ícone não entrega o produto.

`slotsChanged` recalcula a saída. `getActiveResult` usa esta ordem, refletida em `handleResultTake` ao retirar o produto.

1. Receita registrada que combina com as pilhas.
2. Extração por fragmento. Uma tentativa reconhecida que falha produz saída vazia, encerrando a procura.
3. Imbuição dinâmica de cartas.
4. Expansão do grimório.
5. Troca do modo da manopla.
6. Alternância das partículas do frasco.

`onTake` opera sobre cópia. Na saída por Shift, `quickMoveStack` exige transferência integral antes de chamar `handleResultTake`. A chamada a `onCraftedBy` pode preceder a revalidação do consumo. Nem a previsão nem esse callback isolado comprovam o desconto de todas as entradas. Ao fechar o menu, `removed` descarta a prévia e usa `clearContainer` para devolver as entradas. Não há estoque persistente do bloco nessa rota.

### Receitas e custos

O tipo `apprenticecodex:spellcaster_workbench` de `RecipeRegistry` possui 18 arquivos no JAR em `data/apprenticecodex/recipe/spellcaster_workbench/`. O menu filtra por `ProcessingRecipeDenylist`, agrupa os ícones após ordenar por prioridade crescente, chave do produto e ID da receita. `getActiveRecipe` tenta primeiro o grupo selecionado e depois a lista habilitada do gerenciador. `SpellcasterWorkbenchRecipe.findMatchingSlots` exige três ingredientes. A busca recursiva sem ordem usa uma posição distinta por ingrediente, respeitando a quantidade. `consumeRecipeIngredients` desconta essas quantidades, devolve os resíduos por unidade consumida e o menu encaminha resultados adicionais ao inventário.

- São 14 receitas de produção e reaproveitamento para as sete famílias de [recursos de conjuração](../implements/spellcaster-rounds.md), uma de [Anti-Mana Arrow](../materials/anti-mana-arrow.md) e três de [Luminous Device](../tools/luminous-device.md). `add_luminous_device_upgrade` impede repetir a mesma melhoria. `clean` usa catalisador e material por tags. `enhanced_mage_light` e `mana_wizardlamp` exigem o pergaminho correspondente de Mage Light ou Wizardlamp, nível mínimo 1. Esta rota consome o pergaminho da receita.
- `buildDynamicRecipeGroups` converte N papéis aceitos ou N cartas da própria espécie com um catalisador em N cartas imbuídas. N vale 16 para [Spell Invoke Card](spell-invoke-card.md) ou 8 para [Spell Autonomy Card](spell-autonomy-card.md), ambos configuráveis de 1 a 64. A magia do índice 0 de um `Scroll` deve passar por `canImbueSpell`. A terceira entrada, o pergaminho de referência, fica na bancada. `consumeDynamicRecipeIngredients` desconta só a base e o catalisador.
- Uma expansão consome um [Archivist’s Grimoire](../tools/archivists-grimoire.md) com `canUpgrade` positivo e uma unidade de cada grupo `archivists_grimoire_row_upgrade_catalysts` e `archivists_grimoire_row_upgrade_materials`. A saída é o resultado de `createUpgradeResult`. Já [Scrollcaster Gauntlet](../tools/scrollcaster-gauntlet.md) ou [Spellcaster’s Flask](../tools/spellcasters-flask.md) exigem uma única posição ocupada. Consome-se uma unidade em troca da cópia alterada por `copyWithToggledCastMode` ou `copyWithToggledEffectParticles`.

### Spell Extract Shard

`apprenticecodex:spell_extract_shard` é o insumo da operação de extração. `getSpellExtractionAttempt` exige exatamente duas posições ocupadas, uma com o fragmento e outra com o item de origem. [SpellExtractionHelper.evaluate(ItemStack)](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/utility/SpellExtractionHelper.java) exclui `RevolvercastStaff` e `UniqueItem`. O alvo precisa de `ISpellContainer`. Se a [bancada de calibração](spell-calibration-bench.md) já puder extrair algum pergaminho (`canExtractAnyScroll` @57), esta operação recusa. Exige capacidade máxima (@80) e contagem ativa ambas iguais a 1, com magia válida no índice 0.

Para uma magia bloqueada, `allowLooting` @150 deve ser verdadeiro e o item deve pertencer a `#apprenticecodex:spell_dismantleable`. O recurso `data/apprenticecodex/tags/item/spell_dismantleable.json` fornece `minecraft:iron_sword`, `minecraft:diamond_sword` e `minecraft:netherite_sword`. A tag por si só não cria uma magia. `SpellCalibrationImbueHelper.createScroll` @174 usa `ISpellContainer.createScrollContainer` com a magia e seu nível. `consumeSpellExtractionInputs` reavalia os índices, o item e os componentes do resultado. O custo é uma unidade do alvo inteiro e um fragmento para obter um pergaminho. A extração não preserva a peça original.

N/A para dano, geometria de combate, duração de status, projétil, mana e cooldown próprios. A bancada altera pilhas e componentes no menu. A magia resultante usa o seu contrato quando lançada.

## Interoperabilidade

Receitas e tags são dados substituíveis. Os ramos dinâmicos usam os consumidores Java indicados. Uma perk de rendimento precisaria tratar de forma distinta catalisador, base e pergaminho preservado. Registrar no máximo uma raiz de Mastery por retirada confirmada, com jogador, menu e operação. Não atribuir um cast por magia copiada. Black Arcana preserva as políticas de mundo, RPG Skill Tree controla a progressão e Mastery e Enshrouded apresenta o resultado. Intervenção hipotética, sem implementação demonstrada. Manter a autoridade do servidor do provider e falhar fechado.

## Evidência e validação

[Escopo e comandos de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md) · [Manifesto e hashes](../EXACT-1.0.1.1-N2-EVIDENCE.json). No JAR publicado, reproduzir com `javap -c -p -s` sob `jp.aquafactory.apprenticecodex`. Os links apontam ao código da revisão de referência e os deslocamentos em bytes são locais ao método.

- [SpellcasterWorkbench](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/block/spellcasterworkbench/SpellcasterWorkbench.java) · `useWithoutItem(BlockState, Level, BlockPos, Player, BlockHitResult)` · 19 → `openMenu`.
- [SpellcasterWorkbenchMenu](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/block/spellcasterworkbench/SpellcasterWorkbenchMenu.java) · `getActiveResult()` · 27 → `assemble`, 32 → `getSpellExtractionAttempt`, 68 → `getActiveDynamicCraft`, 85 → `getActiveGrimoireUpgrade`, 105 → `getActiveGauntletCastModeToggle`, 125 → `getActiveFlaskParticleToggle`.
- [SpellcasterWorkbenchRecipe](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/recipe/spellcasterworkbench/SpellcasterWorkbenchRecipe.java) · `findMatchingSlots(SpellcasterWorkbenchRecipeInput)` · 41 → `matchesUnordered`.
- [SpellcasterWorkbenchMenu](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/block/spellcasterworkbench/SpellcasterWorkbenchMenu.java) · `handleResultTake(Player, ItemStack)` · 43 → `consumeRecipeIngredients`, 132 → `consumeSpellExtractionInputs`, 175 → `consumeDynamicRecipeIngredients`, 218 → `consumeGrimoireUpgradeInputs`, 264 → `consumeGauntletForCastModeToggle`, 311 → `consumeFlaskForParticleToggle`.
- [SpellcasterWorkbenchMenu](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/block/spellcasterworkbench/SpellcasterWorkbenchMenu.java) · `consumeSpellExtractionInputs(SpellcasterWorkbenchMenu$SpellExtractionCraft, ItemStack)` · 36 → `isSameItemSameComponents`, 50 → `shrinkInput`, 60 → `shrinkInput`.

`FlaskWorkbenchGameTests` cobre o ramo do frasco na fonte. Não há resultado de execução inferido pela presença da classe. Execução no pack, alterações locais de configuração ou datapack e QA física — **NÃO VERIFICADO**. Comparar inventário quase cheio, cliques rápidos, remoção do bloco, extração de item bloqueado com e sem tag, pergaminho preservado e recarga de receitas.
