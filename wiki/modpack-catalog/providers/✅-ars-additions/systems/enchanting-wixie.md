# Enchanting Wixie — `ars_additions:enchanting_wixie_cauldron`

Status: `CATÁLOGO TÉCNICO ESTÁTICO CONCLUÍDO (SHA_EXACT_BINARY_BEHAVIOR) / HOOK MUTADOR NÃO VERIFICADO / QA FÍSICO NÃO TESTADO`

- Provider: **Ars Additions** (`ars_additions`)
- Versão: `21.3.0` (Minecraft 1.21.1 / NeoForge / Java 21)
- JAR exato: `ars_additions-1.21.1-21.3.0.jar`, 1458261 bytes, SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f`
- Classes: `...mixin.wixie.WixieCharmMixin`, `...common.recipe.wixie.EnchantingApparatusRecipeWrapper`, `...mixin.wixie.CraftingManagerMixin`, `...mixin.wixie.WixieCauldronMixin`, `...common.util.IWixieOutputStorage`, `...common.block.tile.EnchantingWixieCauldronTile`
- Suporte: Ars Nouveau `WixieCauldronTile`, `FilterableItemHandler`/`FilterSet`, `InventoryManager`, `InvUtil.filtersOnTile`, `NearbyPlayerCache`, `Capabilities.ItemHandler.BLOCK`
- Fonte histórica preservada: `Jarva/Ars-Additions@91f102a90dc058cf40e4eac5a67a881e48b856b4`
- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY**

## 1. Identidade e proveniência

`ars_additions:enchanting_wixie_cauldron` é um bloco obtido por transformação de um `EnchantingApparatusBlock` do Ars Nouveau. Não é uma identidade única isolada: o bloco, a tile `EnchantingWixieCauldronTile`, o wrapper de recipe e os mixins são facetas do mesmo subsistema. Evidência: [dossiê](../EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md) §3; dumps `javap-com.github.jarva.arsadditions.mixin.wixie.WixieCharmMixin.txt`, `...CraftingManagerMixin.txt`, `...WixieCauldronMixin.txt`, `javap-com.github.jarva.arsadditions.common.recipe.wixie.EnchantingApparatusRecipeWrapper.txt`, `javap-com.github.jarva.arsadditions.common.util.IWixieOutputStorage.txt`.

## 2. Ativação, causalidade e condições

- `WixieCharmMixin.useOnBlock` (offsets 13-48): exige `player instanceof ServerPlayer` (senão `return`); se `level.getBlockState(pos).getBlock()` é `EnchantingApparatusBlock`, troca por `AddonBlockRegistry.WIXIE_ENCHANTING` (`EnchantingWixieCauldron.defaultBlockState()` via `setBlockAndUpdate`), chama `CallbackInfoReturnable.setReturnValue(SUCCESS)` e dispara `Triggers.WIXIE_ENCHANTING_APPARATUS`. É transformação de bloco do provedor, não recipe de crafting.
- `EnchantingWixieCauldronTile` estende `WixieCauldronTile` e troca a busca de recipe por `EnchantingApparatusRecipeWrapper`: `findMatchingRecipe` varre o recipe manager por `EnchantingApparatusRecipe` com o output pedido; para `EnchantmentRecipe`, compara `getLevel(holder)` com `enchantLevel` (offsets 135-221). `getItemsNeeded` acrescenta o reagent para recipes comuns e usa `MultiRecipeWrapper.getItemsNeeded` como fallback (offsets 392-407).
- `CraftingManagerMixin.onCompleteCraft` só atua se a tile é `IWixieOutputStorage` e a entidade é `ItemEntity`. Sem storage, sem item ou sem capability no alvo, chama a operação original (`Operation.call`).

## 3. Efeitos primários e secundários

Assentamento observável: ao completar craft, o output é inserido no contêiner vinculado, não solto no mundo. Com handler presente, `new InventoryManager(List.of(new FilterableItemHandler(handler, InvUtil.filtersOnTile(tile)))).insertStack(stack)`: se sobra (`!isEmpty()`), o remainder volta para o `ItemEntity`; se inseriu tudo, `spawnFlyingItem` é chamado somente em `ServerLevel` (offsets 174-271). Se o handler desaparece, `setOutputStorage(null)` limpa o alvo e o fluxo normal de item é restaurado (offsets 122-159). O flying item é apresentação; a inserção é o assentamento. Não há mana/Source/XP próprios além do ciclo Ars base.

## 4. Parâmetros e fórmulas exatas

- Transformação: exige `ServerPlayer` + bloco `EnchantingApparatusBlock`; resultado `SUCCESS`; advancement `WIXIE_ENCHANTING_APPARATUS`.
- `EnchantmentRecipe`: nível atual no input deve ser **igual** a `enchantLevel` (`if_icmpeq`, offsets 210-221).
- Inserção: `FilterableItemHandler(handler, InvUtil.filtersOnTile(tile))` + `InventoryManager(List.of(handler)).insertStack(stack)`; remainder reposto no ItemEntity.
- `spawnFlyingItem` (offsets 0-10): `NearbyPlayerCache.isPlayerNearby(pos, serverLevel, 64)` — visual apenas com jogador a **64 blocos**; `EntityFlyingItem` em `pos.above()`.
- Storage persistido: campo `ars_additions$finishedStorage: BlockPos`, NBT `FinishedStorage` via `NbtUtils.writeBlockPos/readBlockPos`; alvo precisa expor `Capabilities.ItemHandler.BLOCK`.
- Exposição: `IWandable` + `IWixieOutputStorage` injetados na tile base; configurável pelo Dominion Wand normal/Advanced.
- N/A para AOE, duração, tier e custo Source próprio no uso.

## 5. Grafo técnico e consumidores

`WixieCharm.useOnBlock` (mixin) → troca de bloco → `EnchantingWixieCauldronTile` → `EnchantingApparatusRecipeWrapper` (recipe manager Ars) → `CraftingManager` → `CraftingManagerMixin.onCompleteCraft` → `IWixieOutputStorage.getOutputStorage` → `Level.getCapability(ItemHandler.BLOCK)` → `FilterableItemHandler` → `InventoryManager.insertStack` → `ItemEntity`/`spawnFlyingItem`. A cadeia para no capability do contêiner e no visual; o ciclo base de crafting/filtros permanece com Ars Nouveau.

## 6. Autoria, estado e persistência

Owner é o jogador que transformou o bloco e quem configura o alvo via Wand. Estado: `ars_additions$finishedStorage: BlockPos` persistido em NBT do block entity sob a chave `FinishedStorage`; o filtro vem de `InvUtil.filtersOnTile(tile)` (provedor). Não há ledger paralelo, cooldown próprio, contador independente nem hook homologado. A remoção do capability é tratada como invalidação do alvo, não como erro.

## 7. Interoperabilidade e design de perks

Pontos observáveis: bloco transformado, `FinishedStorage`, `IWandable`/`IWixieOutputStorage`, inserção com filtro, remainder e o visual condicionado a 64 blocos. Um perk não deve duplicar inserção de item, consumir ingredientes/source uma segunda vez, nem inferir crédito de produção mágica a partir da entidade visual. `mutating_hook=NOT_VERIFIED`; `mutation=NO_MUTATION` (fail-closed); `runtime_dispatch=NOT_VERIFIED`.

## 8. Validação e pendências

Segunda leitura confirmou: `WixieCharmMixin` com `ServerPlayer` + `EnchantingApparatusBlock` + `SUCCESS` + trigger; `EnchantingApparatusRecipeWrapper` com `EnchantmentRecipe` e comparação de nível; `CraftingManagerMixin.onCompleteCraft` com as três saídas antecipadas, `setOutputStorage(null)`, `FilterableItemHandler`/`InventoryManager`, remainder e `spawnFlyingItem` com raio 64; `WixieCauldronMixin` com `FinishedStorage` e capability. Não verificados: aceitação em jogo da inserção, teor dos filtros, manifesto de mixins além do necessário e QA físico. `provider_universe_closed=false`; o recorte observado `systems/` fecha em 11/11 neste lote, sem fechar o universo do provider.

Auditoria SHA-exata (2026-11-29): [dossiê](../EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md) §3, `javap -p -s -c -constants` no JAR SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f`. Sem QA físico, hook homologado ou implementação na main.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CONTRATO TÉCNICO ESTÁTICO CONCLUÍDO; ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo.

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | `enchanting_wixie_cauldron` com tile, wrapper e mixins no JAR SHA-exato. | [dossiê](../EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md) §3; dumps `Wixie*` |
| Comportamento | Transformação por Wixie Charm; inserção no storage com filtro; remainder. | [dossiê](../EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md) §3 |
| Parâmetros e escala | Nível igual ao `enchantLevel`; visual a 64 blocos; NBT `FinishedStorage`. | [dossiê](../EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md) §3 |
| Alvo, área, duração | Alvo com `ItemHandler.BLOCK`; 64 blocos só para visual; N/A para duração. | Esta ficha, seções 2-4 |
| Custos e aprendizagem | Sem Source/XP próprios no uso; ciclo Ars permanece autoridade. | Esta ficha, seção 4 |
| Integração e autoridade | Capability e filtro do provedor; sem ledger paralelo nem hook homologado. | Esta ficha, seções 5-7 |
| Grau de validação | Bytecode SHA-exato; runtime, filtros e QA pendentes. | [dossiê](../EXACT-21.3.0-SYSTEMS-AUTOMATION-BYTECODE-CONTRACTS.md) §1, §3 |

`evidence_grade=SHA_EXACT_BINARY_BEHAVIOR`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.

## Consumidor em Ars Nouveau 5.14.0

`CraftingManagerMixin.onCompleteCraft` @194–211 chama `InventoryManager.insertStack`. O host @2–9 passa `false` para `insertStackWithReference` e devolve a sobra. Quando não vazia, ela volta à entidade por `ItemEntity.setItem`. Validar destino parcialmente ocupado antes de computar produção. A tentativa de inserção não prova que toda a pilha chegou.

[Conferência do JAR 21.3.0 e do host Ars Nouveau 5.14.0](../HOST-GLYPH-IDS-EXACT-5.14.0.md). `STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`.
