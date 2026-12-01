# Ars Additions 21.3.0 — dossiê bytecode SHA-exato: subsistema de persistência (XP Jar, Ender Source, Handy Haversack)

- Contrato: **STATIC_TECHNICAL_CATALOG_ONLY** (somente contrato técnico estático).
- Artefato: `ars_additions-1.21.1-21.3.0.jar`, 1.458.261 bytes, SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f`, SHA-256 `e634a3f0c39cd38007608cce1974a7c9bbad7d8202bfb6c75f17c2901f362c9b`.
- Minecraft 1.21.1 / NeoForge / Java 21. Fonte histórica preservada: `Jarva/Ars-Additions@91f102a90dc058cf40e4eac5a67a881e48b856b4` (não é a autoridade desta auditoria).
- Escopo: três objetos do diretório `systems/` (`xp-jar.md`, `ender-source.md`, `handy-haversack.md`). Os demais objetos `systems/` permanecem ❌/🟡 e fora deste dossiê.
- Estado: ✅ contrato estático concluído para os três objetos; ⛔ hook mutador `NOT_VERIFIED`; ⚠️ QA físico `NOT_TESTED`; `mutation=NO_MUTATION`; `provider_universe_closed=false`.

## 1. Método e reprodução

Toda afirmação material abaixo vem de `javap -classpath <JAR> -p -c -s <classe>` executado sobre o JAR cujo SHA-1 é o indicado, e de leitura read-only de JSONs dentro do mesmo ZIP. Os dumps completos ficam em `scratch/ars-additions-2130-evidence-systems/` (fora da publicação), com nomes `javap-<fqcn>.txt`. Offsets citados são offsets de bytecode javap (não números de linha de dumps).

Comando de reprodução (exemplo, XP Jar):

```powershell
javap -classpath "C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\ars_additions-1.21.1-21.3.0.jar" -p -c -s com.github.jarva.arsadditions.common.item.XPJar
```

Classe-pai direta `VoidJar` foi despejada de `ars_nouveau-1.21.1-5.13.5.jar` (também somente leitura) apenas para fixar a semântica do parâmetro `int` de `preConsume`; o contrato publicado continua ancorado no JAR do Ars Additions.

## 2. XP Jar — `ars_additions:xp_jar`

Classe: `com.github.jarva.arsadditions.common.item.XPJar extends com.hollingsworth.arsnouveau.common.items.VoidJar`.

- Construtor (offsets 0-4): apenas `invokespecial VoidJar."<init>":()V`; nenhuma propriedade adicional declarada na classe.
- `preConsume(Player, ItemStack, ItemStack, int)` — descriptor `(Lnet/minecraft/world/entity/player/Player;Lnet/minecraft/world/item/ItemStack;Lnet/minecraft/world/item/ItemStack;I)V`:
  - offsets 0-17: lê `AddonDataComponentRegistry.XP_JAR_REMAINDER` com `getOrDefault(..., iconst_0)` e converte para `int` (`remainder`);
  - offsets 19-24: `iload 4` (`amount` repassado pelo `VoidJar`) + `remainder` → `total` (`istore 6`);
  - offsets 26-33: `Player.giveExperiencePoints(total / 2)` — `iconst_2` + `idiv` (divisão inteira);
  - offsets 34-48: grava `XP_JAR_REMAINDER = total % 2` (`irem`) no mesmo `ItemStack`.
- Evidência de contexto (classe-pai, `VoidJar`): `use` invoca `preConsume(player, stack, stack, count)` nos offsets 48-51 e o `preConsume` da pai, nos offsets 14-24, faria `ManaCap.addMana(5.0d * count)`. `XPJar` **substitui** esse método: o contrato observável é XP vanilla, não mana; não se afirma que a pai ainda é chamada.
- “XP vanilla” é `Player.giveExperiencePoints`; não é Source, mana, Mastery, XP de RPG Skill Tree nem progressão Black Arcana.
- Receita no ZIP (`recipe/apparatus/xp_jar.json`): `ars_nouveau:enchanting_apparatus`, reagent `minecraft:glass_bottle`, pedestais `ars_nouveau:allow_scroll`, `minecraft:furnace`, `minecraft:cobblestone`, tag `minecraft:coals`, `minecraft:lapis_lazuli`, `sourceCost: 0`, resultado `ars_additions:xp_jar` ×1. `recipe/clear_xp_jar.json`: `minecraft:crafting_shapeless` com o próprio item → o próprio item ×1.
- Limite: a classe não declara tick, cooldown, ledger próprio, AOE ou duração. A aceitação em execução do `giveExperiencePoints` e o teor de `XP_JAR_REMAINDER` em jogo não foram testados.

## 3. Ender Source — `ars_additions:ender_source_jar`

### 3.1 `EnderSourceData` (ledger do provedor)

Classe: `com.github.jarva.arsadditions.server.storage.EnderSourceData extends net.minecraft.world.level.saveddata.SavedData`.

- Campo canônico: `public HashMap<UUID, Integer> source`.
- `create()` constrói a instância; `load(CompoundTag, HolderLookup.Provider)` reconstrói o mapa a partir de NBT.
- `getData(MinecraftServer)` cria a `SavedData.Factory` com id `ender_source_data` (constante `ldc #130`).
- `getSource(MinecraftServer, UUID)` usa `getData(server).source.computeIfAbsent(uuid, lambda$getSource$0)`; o lambda retorna `iconst_0` → **0** quando o owner não possui entrada. É uma leitura que **insere** a entrada 0 no mapa (sem chamar `setDirty`), não um `getOrDefault`.
- `setSource(MinecraftServer, UUID, int)` (offsets 0-25): se `valor == getSource(server, uuid)` retorna sem gravar (`if_icmpeq 25`); caso contrário chama `update(uuid, valor)` (`HashMap.put` + `setDirty()`) e então `com.github.jarva.arsadditions.server.sync.SourceJarSync.updateSourceLevel(server, uuid)`.
- `save(CompoundTag, ...)` persiste o mapa. Estado é servidor-side por `SavedData`; não é Black Arcana persistence.

### 3.2 `EnderSourceJarTile`

Classe: `...common.block.tile.EnderSourceJarTile extends SourceJarTile implements ITickable`.

- Construtor: `owner = null`, `registered = false`; `OWNER_UUID_TAG = "owner_uuid"` (bloco `static {}`).
- `tick()` (offsets 19-83): exige `level != null`, `!level.isClientSide`, `getGameTime() % 20 == 0`, `!registered` e `owner != null`; então lê `EnderSourceData.getSource(server, owner)`, chama `setSource(valor)`, registra a posição com `SourceJarSync.addPosition(level, worldPosition)` e marca `registered = true`. Período de sincronização: **20 ticks**.
- `setSource(int)` (offsets 0-44): em servidor com owner, grava `EnderSourceData.setSource(server, owner, valor)`; em seguida delega a `SourceJarTile.setSource(valor)` (valor local do jar).
- `getSource()` (offsets 0-43): em servidor com owner, chama `EnderSourceData.getSource(server, owner)` e descarta o retorno (`pop`); retorna sempre `SourceJarTile.getSource()` (valor local). Não se afirma que o retorno do ledger substitui o valor local neste método.
- `canAcceptSource()` e `canAcceptSource(int)`: retornam `false` quando `owner == null`; caso contrário delegam ao `SourceJarTile`. `getTooltip` só chama a pai quando `owner != null`.
- `saveAdditional`/`loadAdditional`: gravam/leem `owner_uuid` via `putUUID`/`getUUID` e delegam ao `SourceJarTile`.

### 3.3 `EnderSourceJar` (bloco) e `EnderSourceJarItem`

- `EnderSourceJar.setPlacedBy(...)`: chama a pai e, se `placer != null`, faz `tile.setOwner(placer.getUUID())` (offsets 43-46). Owner = UUID da entidade colocadora.
- `EnderSourceJarItem.inventoryTick(...)`: somente servidor; `getGameTime() % 10 == 0` (offsets 8-21); lê `BlockFillContents.get(stack)` e `EnderSourceData.getSource(server, entity.getUUID())`; se diferentes, grava `DataComponentRegistry.BLOCK_FILL_CONTENTS` com `new BlockFillContents(valorCompartilhado)` (offsets 22-64). Período de atualização do item: **10 ticks**. O item é uma *view* do pool compartilhado do owner, não um tanque independente.
- Receita no ZIP (`recipe/apparatus/ender_source_jar.json`): reagent `ars_nouveau:source_jar`, pedestais 4× `minecraft:ender_pearl` + 4× `minecraft:popped_chorus_fruit`, `sourceCost: 0`, resultado ×1.
- Limite: o pool é **Source**, não mana do jogador nem recurso Black Arcana. `SourceJarSync` (networking) e `SourceJarTile` (capacidade Ars) são a fronteira funcional; não foram perseguidos além do necessário para o contrato. Config efetiva e aceitação em jogo: `NÃO VERIFICADOS`.

## 4. Handy Haversack — `ars_additions:handy_haversack`

Classe: `com.github.jarva.arsadditions.common.item.HandyHaversack`; dado: `com.github.jarva.arsadditions.common.item.data.HaversackData`.

### 4.1 Estado serializado (`HaversackData`)

Campos finais: `GlobalPos pos`, `Direction side`, `Boolean active`, `List<ItemStack> items`, `Boolean loaded`. Serializadores `Codec` e `StreamCodec` estáticos. Métodos de transformação imutável: `toggle()`, `toggleLoaded()`, `add(ItemStack)`, `remove(ItemStack)`, `write(ItemStack)`; leituras `pos()`, `side()`, `active()`, `items()`, `loaded()`, `containsStack(ItemStack)`, `fromItemStack(ItemStack): Optional<HaversackData>`.

### 4.2 Binding (`HandyHaversack.useOn`)

- `isSecondaryUseActive() == false` → `InteractionResult.PASS` (shift obrigatório, offsets 0-10).
- Cliente → `CONSUME` (offsets 11-24); nenhum estado escrito no cliente.
- Servidor: exige `BlockEntity` no bloco clicado e capacidade `Capabilities.ItemHandler.BLOCK` resolvível na posição (offsets 25-66); então constrói `new HaversackData(new GlobalPos(level.dimension(), clickedPos), context.getClickedFace(), true, ...)` (offsets 69-98). O `side` gravado é a face clicada; o `active` é `iconst_1` (**true**).

### 4.3 Resolução fail-closed (`HaversackData.getItemHandler(Player)`)

Retorna `null` (sem acesso ao inventário remoto) se qualquer guarda falhar, nesta ordem:

1. `player.getServer() == null` (offsets 0-10);
2. `server.getLevel(pos.dimension()) == null` (11-28);
3. `!level.isLoaded(pos.pos())` (29-44);
4. `level.getBlockEntity(pos.pos()) == null` (45-64).

Se todas passam, devolve `new FilterableItemHandler(level.getCapability(Capabilities.ItemHandler.BLOCK, pos.pos(), side), FilterSet.forPosition(level, pos.pos()))` (offsets 65-104). Não há force-load: a dimensão e a posição precisam já existir/carregadas.

### 4.4 Transferência e observação

- `transportItem(...)` (offsets 0-85): jogador criativo → `true` sem transferência; ausência de `HaversackData` → `true`; `getItemHandler(player) == null` → `true` (fall-through, sem mover item). Caso contrário, usa `InventoryManager(List.of(handler)).insertStack(stack.copy())`, passa o remainder ao `Consumer` e retorna `true`. O resultado da inserção é decidido pelo provedor (Ars Nouveau `InventoryManager`/`FilterableItemHandler`).
- `inventoryTick(...)`: somente servidor, `getGameTime() % 10 == 0`, `HaversackData.fromItemStack(stack).ifPresent(lambda$inventoryTick$0(level, stack, data))`.
- `lambda$inventoryTick$0`: exige servidor e nível da dimensão; calcula `isLoaded(pos)`; se `data.loaded().booleanValue() != isLoaded`, chama `data.toggleLoaded()` e regrava no stack. É apenas registro do estado de carregamento a cada **10 ticks**; não carrega o chunk.
- Receitas no ZIP: `recipe/handy_haversack.json` — `minecraft:crafting_shaped`, padrão `sgs`/`mem`/`mmm`, `s=string`, `g=gold_ingot`, `m=purple_wool`, `e=ender_pearl`, resultado ×1. `recipe/clear_handy_haversack.json` — shapeless do próprio item → próprio item ×1.
- Limite: o provedor é dono do binding, do filtro e do resultado da inserção. Aceitação em execução do `insertStack`, conteúdo de `FilterSet` e QA físico: `NÃO VERIFICADOS`.

## 5. Fronteira de integração (comum aos três objetos)

Nada neste dossiê homologa hook mutador, runtime dispatch, QA físico, config efetiva, universo integral do provider ou implementação na main. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `perk_certification=NOT_CERTIFIED`; `runtime_dispatch=NOT_VERIFIED`; `mutation=NO_MUTATION`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `provider_universe_closed=false`. Autoauditoria é segunda leitura crítica própria, não revisão independente.
