# Ars Additions 21.3.0 — dossiê bytecode SHA-exato: sistemas restantes (oito objetos de `systems/`)

- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY** (somente contrato técnico estático).
- Artefato: `ars_additions-1.21.1-21.3.0.jar`, 1.458.261 bytes, SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f`, SHA-256 `e634a3f0c39cd38007608cce1974a7c9bbad7d8202bfb6c75f17c2901f362c9b`. Hash confirmado novamente com `hashlib` sobre o arquivo físico autorizado em `MODS_PATH.txt`.
- Minecraft 1.21.1 / NeoForge / Java 21 (`javap -version` → `21.0.12`). Fonte histórica preservada: `Jarva/Ars-Additions@91f102a90dc058cf40e4eac5a67a881e48b856b4` (**não** é a autoridade desta auditoria).
- Escopo: os oito objetos restantes de `systems/` — Advanced Dominion Wand, Bulk Scribing, Enchanting Wixie, Local Weather Infrastructure, Memory Crystal, Spellweave, Structure Locator e Warp Index/Stabilized/Nexus. Com os três objetos do [dossiê de persistência](EXACT-21.3.0-SYSTEMS-PERSISTENCE-BYTECODE-CONTRACTS.md), fecha o recorte observado de 11/11 fichas `systems/`.
- Estado: ✅ contrato estático concluído para os oito objetos; ⛔ hook mutador `NOT_VERIFIED`; ⚠️ QA físico `NOT_TESTED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.

## 1. Método e reprodução

Toda afirmação material abaixo vem de `javap -classpath <JAR> -p -c -s <classe>` executado sobre o JAR cujo SHA-1 é o indicado, de `javap -v` quando necessário para `BootstrapMethods`, e de leitura read-only de JSONs dentro do mesmo ZIP. Os dumps completos ficam em `scratch/ars-additions-2130-evidence-systems/` (fora da publicação), com nomes `javap-<fqcn>.txt`; consolidações locais de auditoria ficam em `scratch/audit-automationdump.txt`, `scratch/audit-wixiedump.txt`, `scratch/audit-bulkscribingdump.txt` e `scratch/audit-support-automationdump.txt`. Offsets citados são offsets de bytecode javap, não números de linha de dump.

Comando de reprodução (exemplo, Wand):

```powershell
javap -classpath "C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\ars_additions-1.21.1-21.3.0.jar" -p -c -s com.github.jarva.arsadditions.common.item.AdvancedDominionWand
```

Leitura de recurso (exemplo):

```powershell
py -3 -c "import zipfile; print(zipfile.ZipFile(r'C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\ars_additions-1.21.1-21.3.0.jar').read('data/ars_additions/recipe/bulk_scribing/bulk_scriber.json').decode('utf-8'))"
```

Ars Nouveau `5.13.5` (`ars_nouveau-1.21.1-5.13.5.jar`) foi consultado somente leitura para fixar assinaturas de classes-pai/interfaces citadas (`IWandable`, `WixieCauldronTile`, `IScribeable`, `ANFakePlayer`); a autoria das afirmações continua ancorada no bytecode do Ars Additions.

## 2. Advanced Dominion Wand — `ars_additions:advanced_dominion_wand`

Classe: `com.github.jarva.arsadditions.common.item.AdvancedDominionWand extends net.minecraft.world.item.Item`.

### 2.1 `AdvancedDominionData` (ledger transportado no item)

Classe: record `com.github.jarva.arsadditions.common.item.data.AdvancedDominionData`, componente `AddonDataComponentRegistry.ADVANCED_DOMINION_DATA`.

- Componentes, nesta ordem: `Optional<BlockPos> pos`, `Optional<ResourceKey<Level>> level`, `Optional<Integer> entityId`, `LinkOrder linkOrder`, `LinkCount linkCount` (construtor, offsets 0-31).
- `fromItemStack` (offsets 0-38): `ItemStack.getOrDefault(componente, novo AdvancedDominionData(empty, empty, empty, FIRST, SINGLE))`. O default é **`FIRST`/`SINGLE`**, não uma leitura nula.
- `fromPos` (offsets 0-20): `Optional.of(pos)`, `Optional.of(level)`, `Optional.empty()` para entidade; preserva `linkOrder`/`linkCount` recebidos.
- `fromEntity` (offsets 0-26): `Optional.empty()` para pos, `Optional.of(level)`, `Optional.of(Entity.getId())` para entidade (id numérico, não UUID).
- Codec fields (offsets 4-87): `Pos`, `Level`, `StoredEntity`, `LinkOrder`, `LinkCount`.
- `clear()` (offsets 0-24) zera os três `Optional` e **preserva** `linkOrder`/`linkCount`; `toggleLinkOrder()` e `toggleLinkCount()` reconstruem o record trocando apenas o respectivo enum.
- `LinkOrder`: `FIRST`, `SECOND`; chaves `tooltip.ars_additions.advanced_dominion_wand.order.first` e `.order.second`; `toggle()` alterna por `ordinal() % 2`.
- `LinkCount`: `SINGLE`, `MULTI`; chaves `tooltip.ars_additions.advanced_dominion_wand.count.single` e `.count.multi`; `toggle()` alterna por `ordinal() % 2`.
- `write(ItemStack)` (offsets 0-11): `ItemStack.set(componente, this)`; devolve o próprio record.

### 2.2 Identidade, radial e preview

- Construtor (offsets 0-11): `AddonItemRegistry.defaultItemProperties().stacksTo(1)`; nenhum `Rarity`, cooldown ou duração próprios declarados.
- `static {}` (offsets 0-18): `MULTI_LINK_PREVIEW_COLOR = new ParticleColor(100, 200, 255)` — cor do preview, não um efeito de gameplay.
- `getRadialMenuSlots` (offsets 0-123): três slots em ordem — `TOGGLE_ORDER`, `CLEAR`, `TOGGLE_COUNT`. `lambda$getRadialMenuProvider$0` (offsets 0-39) envia `PacketUpdateAdvancedDominionWand(slot.ordinal())` ao servidor; o `TYPE` do pacote é `ars_additions:set_advanced_wand_mode` (constante `ldc #112` no `static {}` do pacote).
- `inventoryTick` (offsets 0-76): chama a pai e exige `getGameTime() % 5 == 0` (`ldc2_w #127 // long 5l`, `lrem`). No cliente, com `Player` e `linkCount == MULTI`, chama `handleClientPreview` e retorna. No servidor, exige `ServerPlayer`; se `pos`+`level` ou `entityId`+`level` existem, resolve a origem via `getServerLevel` e envia `HighlightAreaPacket(IWandable.getWandHighlight(new ArrayList()), 10)` ao jogador (offsets 102-324).
- `handleClientPreview` (offsets 0-247): exige shift e `Minecraft.hitResult` não nulo; para `HitResult.Type.BLOCK` usa `MultiTargetUtil.findConnectedBlocks`, para `ENTITY` usa `MultiTargetUtil.findNearbyEntities`; chama `ClientInfo.highlightPosition(lista, 10)` apenas se a lista não está vazia. É apresentação cliente, sem gravação de estado.
- `MultiTargetUtil.findConnectedBlocks` (offsets 0-206): se o bloco clicado é ar, devolve `List.of(pos)`; caso contrário faz BFS 6-vizinhança (`Direction.values()`), aceitando somente blocos do **mesmo `Block`**, com `HashSet` de visitados e limite `sipush 1000` no tamanho da lista de saída. `findNearbyEntities(Level, LivingEntity)` chama a sobrecarga com raio `16.0d` (`ldc2_w #121`).

### 2.3 Binding de origem (`useOn` e `interactLivingEntity`)

- `useOn`, cliente (offsets 36-107): quando `level.isClientSide`, shift pressionado, `level.isPresent()` e `linkCount == MULTI`, calcula `findConnectedBlocks` no bloco clicado e envia `PacketMultiTargetConnection(List<BlockPos>, List.of(), context.getHand())` ao servidor; retorna `SUCCESS`. A lista de candidatos do cliente **não** é autoridade.
- `useOn`, servidor (offsets 108-315):
  - exige `ServerLevel`; sem jogador delega a `Item.useOn`;
  - com shift e sem `pos`/`entityId`, grava `fromPos(clickedPos, serverLevel.dimension(), linkOrder, linkCount)` no componente, envia `ars_nouveau.dominion_wand.position_set` e retorna `SUCCESS` (offsets 145-222);
  - com `level` presente e `SINGLE`, converte o `BlockEntity` clicado em `IWandable` **se implementar** (caso contrário `null`) e chama `attemptConnection(server, data, player, Triple.of(iwandable, null, clickedPos))`; em `SUCCESS` envia `chat.ars_additions.advanced_dominion_wand.link_success` (offsets 223-309);
  - fora desses ramos, delega a `Item.useOn` (offsets 310-315).
- `interactLivingEntity` (offsets 0-256): espelha o fluxo para entidades.
  - exige `ServerLevel` e shift; sem origem (`pos` e `entityId` vazios) grava `fromEntity(serverLevel.dimension(), livingEntity, linkOrder, linkCount)`, envia `ars_nouveau.dominion_wand.stored_entity` e `SUCCESS` (offsets 47-115);
  - com `level` e `MULTI`, envia `PacketRequestEntitySearch(livingEntity.getId(), hand)` ao cliente (offsets 116-161);
  - com `level` e `SINGLE`, chama `attemptConnection(..., Triple.of(iwandableDaEntidadeOuNull, livingEntity, null))` e notifica `link_success` somente se `SUCCESS` (offsets 162-246);
  - fora desses ramos, delega a `Item.interactLivingEntity`.

### 2.4 Resolução da origem e callbacks (`getWandable`, `attemptConnection`)

- `getWandable(ServerLevel, Optional<BlockPos>, Optional<Integer>)` (offsets 0-138):
  - se `pos` presente: `level.getBlockEntity(pos)`; se for `IWandable`, devolve `Triple.of(iwandable, null, pos)`; caso contrário `Triple.of(null, null, pos)`;
  - senão, se `entityId` presente: `level.getEntity(id)`; se for `LivingEntity`, devolve `Triple.of(iwandableOuNull, livingEntity, null)`;
  - senão `Triple.of(null, null, null)`.
- `attemptConnection(MinecraftServer, AdvancedDominionData, Player, Triple)` (offsets 0-227): falha (`InteractionResult.FAIL`) se `level` vazio ou se `server.getLevel(level)` retorna `null` (offsets 0-38). Também falha se **nenhum** dos dois lados — origem resolvida ou destino recebido — implementa `IWandable` (offsets 115-128). `linkOrder == FIRST` (`iconst_1` em 139) decide a orientação: com `FIRST`, o destino recebe `onFinishedConnectionLast` e a origem `onFinishedConnectionFirst`; com `SECOND`, inverte (offsets 146-224). `Direction` passado aos callbacks é sempre `null`. Retorna `SUCCESS` ao final (offsets 224-227).
- `getServerLevel(ServerLevel, ResourceKey<Level>)` (offsets 0-8): apenas `level.getServer().getLevel(key)`.
- `appendHoverText` (offsets 0-240): retorna se o componente não existe; sempre adiciona `tooltip.ars_additions.advanced_dominion_wand.link_order` e `.link_count`; se `pos`+`level` existem adiciona `tooltip.ars_additions.warp_index.bound` com X/Y/Z e `ResourceKey.location().toString()`; caso contrário adiciona `chat.ars_additions.warp_index.unbound` com os keybinds `key.sneak`, `key.use` e `LangUtil.container()`.

### 2.5 Revalidação servidor do multi-target (`PacketMultiTargetConnection`)

TYPE: `ars_additions:multi_target_connection` (`ldc_w #259 // String multi_target_connection` no `static {}`). Record com `List<BlockPos> blockPositions`, `List<Integer> entityIds`, `InteractionHand hand`.

`lambda$handleData$1` (offsets 0-627) — guardas em ordem, todas com `return` silencioso:

1. `IPayloadContext.player().level()` deve ser `ServerLevel` (offsets 0-30);
2. `blockPositions.size() + entityIds.size() <= 1000` (`sipush 1000`, `if_icmple 61`, offsets 31-60);
3. `player.getItemInHand(hand).getItem()` deve ser `AdvancedDominionWand` (offsets 61-82);
4. `AdvancedDominionData.fromItemStack(stack).level()` deve estar presente (offsets 83-101);
5. `server.getLevel(storedLevel)` deve existir (offsets 102-131).

Para cada bloco candidato (offsets 183-349): `player.distanceToSqr(x+0.5, y+0.5, z+0.5) <= 16384.0d` (**128 blocos**), `BlockUtil.destroyRespectsClaim(player, serverLevel, pos)` deve ser `true`, e pelo menos um dos lados (origem ou `BlockEntity` destino) deve ser `IWandable`. Para cada entidade candidata (offsets 350-521): `serverLevel.getEntity(id)` deve ser `LivingEntity`, `distanceToSqr(entity) <= 16384.0d`, `destroyRespectsClaim` na `blockPosition()` da entidade e o mesmo requisito `IWandable` de pelo menos um lado.

`performConnection` (offsets 300-355 do dump) invoca os callbacks de `IWandable` com a orientação ditada por `linkOrder` e devolve `boolean`. A contagem de sucesso (`iconst_0`/`iinc`, offsets 180-181 e 344) e a contagem de candidatos aceitos (offsets 320, 616, 688) alimentam as mensagens `multi_link_success` (sucesso > 0), `multi_link_failed` (nenhum sucesso, mas algum candidato aceito), `multi_link_not_wandable` (nenhum candidato aceito, mas lista não vazia) e `multi_link_no_targets` (listas vazias). Essas mensagens são **observação**, não autorização adicional.

### 2.6 Aquisição e limites

- `recipe/apparatus/advanced_dominion_wand.json`: `ars_nouveau:enchanting_apparatus`, reagent `ars_nouveau:dominion_wand`, pedestais `minecraft:amethyst_block` + 2× `minecraft:gold_ingot`, `sourceCost: 0`, `keepNbtOfReagent: false`, resultado ×1.
- `recipe/clear_advanced_dominion_wand.json`: `minecraft:crafting_shapeless`, ingrediente o próprio item, resultado o próprio item ×1.
- Limite: `onFinishedConnection*` é callback do provedor em `IWandable`; a classe não declara dano, lançamento de feitiço, XP, Source sinks próprios, cooldown ou duração. Aceitação em execução dos callbacks, conteúdo de `getWandHighlight`, sincronização networking e QA físico: **NÃO VERIFICADOS**.

## 3. Enchanting Wixie — `ars_additions:enchanting_wixie_cauldron`

`ars_additions.mixins.json` declara `required: true`, `minVersion: 0.8`, `compatibilityLevel: JAVA_17`, `injectors.defaultRequire: 1`, e inclui `wixie.CraftingManagerMixin`, `wixie.WixieCauldronAccessor`, `wixie.WixieCauldronMixin` e `wixie.WixieCharmMixin`. A presença dos mixins é prova de configuração declarada no JAR; a aplicação efetiva em runtime não foi testada.

### 3.1 Transformação do bloco

- `WixieCharmMixin.useOnBlock` (offsets 0-83): exige `ServerPlayer`; se o bloco clicado é `com.hollingsworth.arsnouveau.common.block.EnchantingApparatusBlock`, chama `level.setBlockAndUpdate(pos, AddonBlockRegistry.WIXIE_ENCHANTING.get().defaultBlockState())`, faz `CallbackInfoReturnable.setReturnValue(SUCCESS)` e dispara `Triggers.WIXIE_ENCHANTING_APPARATUS.trigger(player)`. Se o jogador não é servidor ou o bloco não é apparatus, retorna sem alterar o desfecho.
- `AddonBlockRegistry` fixa `WIXIE_ENCHANTING` e `WIXIE_ENCHANTING_TILE` com o nome `enchanting_wixie_cauldron` no namespace `ars_additions`.
- `loot_table/blocks/enchanting_wixie_cauldron.json`: pool único, `survives_explosion`, item `ars_nouveau:enchanting_apparatus`, `rolls: 1.0`. Ou seja, a quebra devolve o apparatus original, não um item próprio do addon.

### 3.2 Tile e lookup de receitas

- `EnchantingWixieCauldronTile extends WixieCauldronTile`: construtor (offsets 0-14) chama a pai e cria `GeckoLibUtil.createInstanceCache`; `getType()` devolve `WIXIE_ENCHANTING_TILE`; `getRecipesForStack` (offsets 0-8) delega integralmente a `EnchantingApparatusRecipeWrapper.fromStack(stack, this.level)`. Os métodos de animação (`registerControllers`, `predicate`, `static {}` com `floating`/`enchanting`) são apresentação GeckoLib e não alteram o contrato de crafting.
- `EnchantingApparatusRecipeWrapper.fromStack` (offsets 0-284): consulta `RECIPE_CACHE` por `Item`; se ausente, itera `server.getRecipeManager().getRecipes()`, filtra `EnchantingApparatusRecipe`, e:
  - para `EnchantmentRecipe` (offsets 127-221): exige que `enchantmentKey` resolva a um `Holder.Reference` vinculado e que `EnchantmentHelper.getEnchantmentsForCrafting(stack).getLevel(holder) == enchantLevel`; nesse caso **não** adiciona o reagent separadamente;
  - para apparatus comum (offsets 224-251): exige `recipe.result().getItem() == stack.getItem()` e adiciona `recipe.reagent()` à lista de pedestais;
  - chama `MultiRecipeWrapper.addRecipe(pedestais, result, recipe)` e grava no cache ao final. Sem servidor (`getServer() == null`), devolve wrapper vazio (offsets 39-47).
- `getItemsNeeded` (offsets 0-419): para `EnchantmentRecipe`, monta `FilterableItemHandler` a partir das capacidades `Capabilities.ItemHandler.BLOCK` dos `getInventories()` do `WixieCauldronTile`, usa `InventoryManager.findItem` com o predicado `lambda$getItemsNeeded$0` (offsets 352-373: aceita `Items.BOOK` ou `recipe.doesReagentMatch(new ApparatusRecipeInput(stack, List.of(), null), serverLevel, null)`), copia o stack encontrado, converte `BOOK` em `ENCHANTED_BOOK`, aplica `ItemEnchantments$Mutable.set(enchantmentKey, enchantLevel)` e sobrescreve `SingleRecipe.outputStack`. Depois delega a `MultiRecipeWrapper.getItemsNeeded` e concatena as listas. Se não encontra slot/handler ou o holder não está vinculado, devolve `null`.

### 3.3 Saída explícita (`IWixieOutputStorage` + `CraftingManagerMixin`)

- `IWixieOutputStorage` expõe `ars_additions$getOutputStorage(): BlockPos` e `ars_additions$setOutputStorage(BlockPos): void`.
- `WixieCauldronMixin` implementa esses métodos sobre o campo `ars_additions$finishedStorage` e ainda:
  - `onFinishedConnectionFirst(BlockPos, LivingEntity, Player)` (offsets 0-85): exige `pos != null` e `level != null`; exige capacidade `ItemHandler.BLOCK` na posição; se a posição é igual à armazenada, limpa e envia `chat.ars_additions.wixie_cauldron.storage.cleared`; caso contrário grava `pos.immutable()` e envia `chat.ars_additions.wixie_cauldron.storage.set`; chama `updateBlock()`. A face/direção recebida pelo callback é ignorada.
  - `clearStoragePosition` (offsets 0-21): limpa o campo e notifica `storage.cleared`.
  - `addTooltipLine` (offsets 0-19): se há storage, adiciona `tooltip.ars_additions.wixie_cauldron.storage`.
  - `addWandHighlight` (offsets 0-24): se há storage, adiciona `ColorPos.centered(pos, ParticleColor.TO_HIGHLIGHT)`.
  - `saveStoragePosition` (offsets 0-21): NBT `FinishedStorage` via `NbtUtils.writeBlockPos`, somente quando o campo não é nulo.
  - `loadStoragePosition` (offsets 0-17): `NbtUtils.readBlockPos(tag, "FinishedStorage").orElse(null)`.
  - `WixieCauldronAccessor` expõe apenas `getStackBeingCrafted(): ItemStack`.
- `CraftingManagerMixin.onCompleteCraft` (offsets 0-296): quando a tile é `IWixieOutputStorage`, o `Entity` é `ItemEntity`, e `getOutputStorage() != null`, pega `itemEntity.getItem()`; se vazio, chama a operação original (`Operation.call`). Se `level.getCapability(ItemHandler.BLOCK, storagePos, null)` é `null`, limpa o storage e chama a operação original. Caso contrário monta `new FilterableItemHandler(handler, InvUtil.filtersOnTile(tile))`, `new InventoryManager(List.of(filtered))`, e chama `insertStack(stack)`:
  - se o remainder **não** está vazio (offsets 199-238), faz `itemEntity.setItem(remainder)` e chama a operação original — o restante segue o fluxo vanilla de item caído;
  - se o remainder está vazio, e `level` é `ServerLevel`, chama `spawnFlyingItem(serverLevel, storagePos, tile.getBlockPos(), stack.copy())` e retorna `true` sem chamar a operação original.
- `spawnFlyingItem` (offsets 0-157): guarda `NearbyPlayerCache.isPlayerNearby(storagePos, serverLevel, 64)` — **64 blocos** em torno do destino —; se falha, retorna sem spawn. Caso contrário cria `EntityFlyingItem` com origem no bloco da Wixie (`+0.5`, jitter `ParticleUtil.inRange(-0.25, 0.25)`) e destino no storage (`+0.5`, mesmo jitter), grava o stack em `HELD_ITEM` e chama `addFreshEntity`. É apresentação; a liquidação é a inserção no handler.

### 3.4 Limites da Wixie

A cadeia auditada para: charm → troca de bloco → tile → wrapper de receitas → inventário/filtros da Ars → conclusão de craft → storage opcional → visual. O ciclo base da Wixie (`tick`, consumo de Source, filtros em síntese) permanece propriedade da Ars Nouveau e não foi reimplementado. Config efetiva, aplicação dos mixins em runtime, aceitação real da inserção e QA físico: **NÃO VERIFICADOS**.

## 4. Bulk Scribing — `ars_additions:bulk_scribing` / `ars_additions:bulk_scriber`

Classe: `com.github.jarva.arsadditions.common.recipe.imbuement.BulkScribingRecipe` (record com campo `ResourceLocation id`).

- `AddonRecipeRegistry` fixa `BULK_SCRIBING_RECIPE_ID = "bulk_scribing"` no namespace `ars_additions`, além de `BULK_SCRIBING_TYPE` e `BULK_SCRIBING_SERIALIZER`.
- `recipe/bulk_scribing/bulk_scriber.json` contém somente `{"type": "ars_additions:bulk_scribing", "id": "ars_additions:bulk_scriber"}` — uma instância genérica; o comportamento é da classe, não de uma saída fixa em JSON.
- `Serializer.codec()` usa `RecordCodecBuilder` com o campo `ResourceLocation.CODEC` sob a chave `id`; `streamCodec()` usa `ResourceLocation.STREAM_CODEC` (offsets 435-462 do `static {}`).

### 4.1 `matches` (offsets 0-95)

1. `ImbuementTile.getPedestalItems().size()` deve ser **exatamente 1** (`if_icmpeq 24`, caso contrário `false`);
2. `findScriber(tile)` deve encontrar um pedestal que passe `isScriber`;
3. o item do pedestal deve implementar `ItemCasterProvider` e `getSpellCaster(stack)` deve devolver caster com `Spell.isEmpty() == false` (offsets 58-106);
4. o item no centro (`ImbuementTile.stack`) deve:
   - se implementa `ItemCasterProvider`: `getSpellCaster(stack) != null` e `Spell.equals(sourceSpell) == false` (offsets 107-166); ou
   - se não implementa `ItemCasterProvider`: implementar `IScribeable` (offsets 167-174).

`findScriber` (offsets 0-25) usa `stream().filter(this::isScriber).findFirst()`. `isScriber` (offsets 0-31) aceita exatamente `SpellBook`, `SpellParchment` ou `ManipulationEssence` (`instanceof` nas classes concretas da Ars).

### 4.2 Custo e liquidação

- `getSourceCost` (offsets 0-62): se há scriber que implementa `ItemCasterProvider`, devolve `Spell.getCost()`; caso contrário devolve `sipush 1000`. O fallback **existe no bytecode**, mas `matches` já rejeita o estado sem caster válido; portanto o custo normal é o da spell do pedestal.
- `assemble(ImbuementTile, HolderLookup.Provider)` (offsets 0-232):
  - copia `ImbuementTile.stack` (offsets 0-7);
  - se o resultado é `Items.BLANK_PARCHMENT`, substitui por `new ItemStack(Items.SPELL_PARCHMENT)` (offsets 8-40) — conversão direta de item, sem algo próprio;
  - exige que o item destino implemente `IScribeable`, que `tile.getLevel()` seja `ServerLevel` e que `findScriber` esteja presente (offsets 41-106);
  - cria `ANFakePlayer.getPlayer(serverLevel)`, coloca o stack do scriber em `MAIN_HAND` e chama `IScribeable.onScribe(level, tile.getBlockPos(), fakePlayer, MAIN_HAND, resultStack)` (offsets 108-141);
  - **o `boolean` devolvido por `onScribe` é descartado (`pop`, offset 146)** e o método devolve `resultStack` (offsets 147-148). A ficha não afirma que a aceitação foi bem-sucedida em execução.
- `canCraftInDimensions(int, int)` retorna `iconst_0` (`false`, offsets 0-1) — contrato do recipe type, não uma restrição de dimensão implementada nesta classe.
- `getResultItem` retorna `ItemStack.EMPTY` (offsets 0-3): o resultado é dinâmico e vem de `assemble`.
- `getCraftingStartedText`, `getCraftingText` e `getCraftingProgressText` apenas montam Components (`chat.ars_additions.imbued_spell_parchment.scribing_started`, `tooltip.ars_additions.imbued_spell_parchment.scribing`, `.scribing_progress` com estilo `ChatFormatting.GOLD`). `getCraftingStartedText` e o fallback de `getCraftingText` **chamam `assemble` apenas para obter `getHoverName()`**; isso é montagem de texto, não um segundo assentamento de craft nesta classe.
- Limite: nenhuma cópia manual de NBT de spell, nenhum `Source` gasto por esta classe além do `getSourceCost` devolvido ao chamador, nenhum XP/Mastery, nenhum hook de mutação homologado. Aceitação de `onScribe`, consumo efetivo de Source pelo `ImbuementTile` da Ars e QA físico: **NÃO VERIFICADOS**.

## 5. Local Weather Infrastructure — `ars_additions:local_weather_status` (dormante)

Classes: `...common.data.WeatherStatus`, `...setup.registry.AddonAttachmentRegistry.LOCAL_WEATHER`, `...setup.networking.SendLocalWeatherStatus`.

- `WeatherStatus` é enum com `NONE`, `CLEAR`, `RAIN`, `SNOW`, `THUNDER` (5 valores) e `StringRepresentable`/`BY_ID`.
- `setWeatherStatus(ChunkWatchEvent.Watch)` (offsets 5-21): lê `FMLEnvironment.production`; se `true`, grava `LOCAL_WEATHER = NONE` no chunk. Em produção, o estado é forçado para `NONE`.
- `getRainLevel`/`getPrecipitation` leem o estado do attachment, mas o manifesto `ars_additions.mixins.json` do JAR não contém mixin de weather e a implementação `mixin/weather/WeatherMixins.java` está comentada na fonte histórica.

Conclusão: plumbing de attachment/payload registrado, **dormante no caminho de produção 21.3.0**; não é contrato de controle de clima por chunk. Se ativar em versão futura, reabrir auditoria SHA-exata.

## 6. Memory Crystal — `ars_additions:memory_crystal`

Classes: `...common.item.MemoryCrystal`, `...common.item.data.MemoryCrystalData` (+ `MemorySlot`), `...common.memory.MemoryHandlerRegistry`, `...setup.networking.PacketMemoryCrystalAction`, `...setup.registry.AddonAttachmentRegistry`.

- `MemoryCrystalData.MAX_SLOTS = 10` (`public static final int`, `iconst`→`bipush 10`). `normalizeSlots` cria `ArrayList(10)`, copia `Math.min(size, 10)` entradas e completa com `MemorySlot.EMPTY` até 10; `clampSelectedSlot` devolve 0 para índice < 0 e limita o superior a 10. `Codec`/`StreamCodec` estáticos; dado é persistent + network.
- `MemoryHandlerRegistry.register` é público; os cinco handlers instalados na passada estática são Turret, Starbuncle, Rune, Spell Sensor e Item Detector (dumps `javap-...handlers/*.txt` e `MemoryHandlerRegistry.txt`). Cada payload carrega um `HandlerID`; ids desconhecidos não são coagidos silenciosamente.
- `PacketMemoryCrystalAction` valida a ação no servidor; `handler id`, `slot` e tipo de ação são campos do payload. Shift-interação salva/carrega estado via handler registrado; seleção/lock via UI radial.

Aquisição: **sem recipe** `memory_crystal` no ZIP 21.3.0 (somente assets/loot tables) — acquisition permanece `UNPROVEN`, não inventada. Limite: transferência de configuração do provedor; não desserializar NBT alheio como spell Black Arcana.

## 7. Spellweave — `ars_additions:spellweave`

Classes: `...mixin.spellweave.EnchantmentMixin`, `...mixin.spellweave.AlterationTableMixin`, `...mixin.spellweave.PerkRegistryMixin`; recursos `data/ars_additions/enchantment/spellweave.json` e `recipe/apparatus/spellweave_1/2/3.json`.

- Enchantment JSON: `weight: 30`, `max_level: 3`, `anvil_cost: 2`, `slots: ["armor"]`, `supported_items: "#minecraft:enchantable/armor"`, `min_cost base 3 / per_level 1`, `max_cost base 4 / per_level 2`.
- `EnchantmentMixin` adiciona guarda `isSupportedItem`: rejeita armor com `ARMOR_PERKS` nativo e itens na tag `spellweave_incompatible`.
- `AlterationTableMixin`: verifica armor; recusa sobrescrever `ARMOR_PERKS` nativo salvo se `OVERRIDE_PERKS` já marcado (offsets 48-76); lê nível de Spellweave e limita ao range de `PerkSlot.PERK_SLOTS` (offsets 76-102); grava `OVERRIDE_PERKS = true` (`iconst_1`, offsets 203-213) e atualiza `ARMOR_PERKS` com `setTier(level - 1)` (`isub iconst_1`, offsets 214-232). Se incompatível, remove Spellweave em vez de deixar override inválido.
- `PerkRegistryMixin` fornece o layout de override a partir dos `PerkSlot` registrados.
- Aquisição (`recipe/apparatus/spellweave_1/2/3.json`): **10.000 / 20.000 / 30.000 Source**, respectivamente; insumos lidos do ZIP (Blank Thread + Magebloom Fiber×4 + Source Gem Block + Diamond Block + Lapis×2; Blaze Rod-tag×2 + Diamond×2 + Lapis + Source Gem Block; Ender Pearl-tag×2 + Chorus Fruit + Wilden Tribute + Diamond×3 + Lapis).

Limite: ponte Ars Additions → Ars Nouveau perk; não reinterpretar níveis como RPG perk points nem duplicar Threads/modificadores.

## 8. Structure Locator — `ars_additions:locate_structure`

Classes: `...common.recipe.LocateStructureRecipe` (+ `Serializer`), `...common.ritual.RitualLocateStructure`, `...server.util.LocateUtil`/`AsyncLocator`, `...setup.config.ServerConfig`.

- `Recipe.matches/assemble` do vanilla retornam `false`/vazio; `RitualLocateStructure` consulta o registry do provedor e usa o matcher dedicado de itens.
- **15/15** recipes `data/ars_additions/recipe/locate_structure/*.json` no ZIP (o 16º arquivo em `/recipe/` é `ritual/ritual_locate_structure.json`, não uma recipe de localização).
- Defaults lidos de `LocateStructureRecipe$Serializer.CODEC` (`lambda$static$0`): `radius` = `optionalFieldOf("radius", 50)` (`bipush 50`, offsets 47-53); `skip_known_structures` = `optionalFieldOf("skip_known_structures", true)` (`iconst_1`, offsets 54-60). **Não** vêm de `ExplorationScrollData`.
- `LocateUtil.locateCenter` → `AsyncLocator.locate(...).then(...)`; resultado postado via `MinecraftServer.submit`. Pool: `ServerConfig.lambda$new$11` (`locating_threads`) com default **1**, mínimo 1, máximo **2147483647**, `worldRestart` (offsets 296-324).
- Sucesso emite Wayfinder com `wayfinder_data` e `LODESTONE_TRACKER` (`GlobalPos`); falha devolve augmentos/tablet como item entities.

Limite: posição encontrada não autoriza teleporte/force-load Black Arcana; QA de performance do locate real permanece pendente.

## 9. Warp Index / Stabilized / Warp Nexus

Classes: `...common.item.curios.WarpIndex`, `...common.item.curios.StabilizedWarpIndex`, `...common.block.WarpNexus`, `...common.block.tile.WarpNexusTile`, `...setup.networking.TeleportNexusPacket`, `...setup.registry.AddonAttachmentRegistry`.

- `WarpIndex.activateTerminal`: lê `WarpBindData.fromItemStack`, falha se `Optional.isEmpty()`; `canActivate` base exige `WarpBindData.isIn(level.dimension())` — **mesma dimensão** (`lambda$canActivate$1`, offsets 314-321); `activateTerminal` exige `level.isLoaded(pos)` (offsets 154-161, mensagem `out_of_range`) e bloco ainda esperado.
- `StabilizedWarpIndex.canActivate` é `iconst_1; ireturn` (offsets 10-14) — remove a checagem de dimensão, **sem** remover `isLoaded`/bloco válido de `activateTerminal`.
- Receitas no ZIP: `recipe/apparatus/warp_index.json` — reagent `ars_nouveau:mundane_belt`, pedestais `ars_nouveau:enchanters_eye`, `ars_nouveau:scryers_crystal`, `ars_nouveau:starbuncle_charm`, `ars_nouveau:bookwyrm_charm`, `sourceCost: 0`. `recipe/apparatus/stabilized_warp_index.json` — reagent `ars_additions:warp_index`, pedestais `minecraft:netherite_ingot`, `minecraft:nether_star`, `minecraft:ender_chest`, `sourceCost: 0`. **Correção:** o pedestal é `enchanters_eye`, não "Scry Caster".
- `AddonAttachmentRegistry.lambda$static$2` cria `new ItemStackHandler(9)` (`bipush 9`, offsets 61-67) = `WARP_NEXUS_INVENTORY`, attachment de **9 slots** do jogador.
- `TeleportNexusPacket.lambda$handleData$0` valida em `enqueueWork`: (1) `instanceof ServerPlayer` senão `return` (offsets 0-22); (2) `WarpNexusTile.getWarpNexus(level, pos).orElse(null) != null` (offsets 23-48); (3) `blockPosition().distToCenterSqr(pos center) <= BLOCK_INTERACTION_RANGE^2` (`Math.pow`, offsets 49-97); (4) `index >= 0 && index < handler.getSlots()` (offsets 98-129); (5) lê `WARP_SCROLL` do slot; (6) se `WarpNexus.REQUIRES_SOURCE` for `true`, `SourceUtil.takeSourceMultiple(pos, serverLevel, 5, 1000)` (`iconst_5`, `sipush 1000`, offsets 182-197) e teleporta só se não-nulo, senão mensagem `nomana`; se `false`, teleporta direto. **Correção:** o custo de Source está no packet, não em `WarpNexusTile`.
- Sem recipe de `warp_nexus` no ZIP (somente assets/loot table) — aquisição `UNPROVEN`.

Limite: teleporte é assentamento do provedor, validado no servidor; não repetir custo/cooldown nem force-load.

## 10. Fronteira de integração (comum aos oito objetos)

Nada neste dossiê homologa hook mutador, runtime dispatch, QA físico, config efetiva, universo integral do provider ou implementação na main. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `provider_universe_closed=false`. Autoauditoria é segunda leitura crítica própria, não revisão independente.
