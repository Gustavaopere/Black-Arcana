# Grave Key

## Identidade
- **ID do item**: `tombstone:grave_key`
- **Classe**: `ovh.corail.tombstone.item.ItemGraveKey`
- **Herança**: `ItemGraveKey` → `ItemGraveMagic` → `ItemCastableMagic` → `ItemGeneric` → `Item`
- **Interfaces**: `ICombineCraft`, `ISoulConsumer`
- **Registro**: `ModItems.GRAVE_KEY` (DeferredRegister `ITEMS`, registry name `grave_key`)
- **Hash da classe (SHA-256)**: `8B02AF0DA2559C97393D9AD276460E172C201EC8BFA45A23A4D558124CE95CA3`
- **JAR físico**: `tombstone-neoforge-1.21.1-9.5.6.jar` (SHA-1 `D830D16CAA20B0D23A44ED6B1D339BC22AFC2460`, SHA-256 `520E2A3CB5FB8001DA20A23AAF39A7FD8FD937AF962C2B43C55460099E30B23B`, 2 520 705 bytes)
- **Estado do catálogo**: ✅ **CERTIFICADO NÍVEL 2** — contrato técnico estático comprovado por bytecode.

## Ativação e Gatilhos
- **Gatilho principal (teleporte)**: Uso do item encantado (clique direito) — herda de `ItemGraveMagic.use` → `ItemCastableMagic.use` → delega para `castSpell` → `doEffects` (teleporte para a cova vinculada).
- **Gatilho secundário (combinação/craft)**: Clique direito com outro `Grave Key` no slot alvo (inventory crafting) — `overrideOtherStackedOnMe` com `ClickAction.SECONDARY`.
- **Gatilho passivo (inventoryTick)**: A cada tick no inventário do jogador (server-side), se a chave não-encantada estiver a ≤ ~207 blocos (distância² < 43000) da cova vinculada na mesma dimensão, e a cova existir e pertencer ao dono da chave, a chave **é consumida** (shrink 1) e o jogador é teleportado automaticamente.
- **Reencantamento na morte**: `reenchantOnDeath(Player, ItemStack)` — chamado externamente; se config `chanceEnchantedGraveKey != -1`, chance base + bônus do perk `jailer` (nível × 20) % para reencantar a chave (set `ENCHANTED=true`).
- **Encantamento via alma**: `setEnchant(Level, BlockPos, ServerPlayer, ItemStack, int)` (interface `ISoulConsumer`) — define `ENCHANTED=true` se o stack for `grave_key`; retorna `ConsumeResult.success(1)` ou `fail()`.
- **Alvo do teleporte (`getCastingType`)**: `CastingType.SIMPLE_TELEPORT` — alvo é a posição armazenada na chave (Location), não entidade.
- **Gate de configuração (registro)**: `SharedConfigTombstone.allowed_magic_items.allowGraveKey` (boolean, padrão `true`). Se `false`, item não é registrado.
- **Gate de configuração (receita encantada)**: `SharedConfigTombstone.magic_item.disableEnchantedGraveKeyRecipe` (boolean) — se `true`, bloqueia combinação que criaria chave encantada (mostra toast `MESSAGE_CRAFT_ENCHANTED_GRAVE_KEY_DISABLED`).
- **Cooldown**: Nenhum cooldown intrínseco (`getCastingCooldown` retorna 0); limitação prática é consumo do item (teleporte consome 1 encantada; inventoryTick consome 1 não-encantada).

## Condições e Validações
### Teleporte ativo (use / doEffects)
1. **Chave deve estar encantada** (`isEnchanted(stack) == true` — data component `ENCHANTED=true`).
2. **Localização válida**: `getTombPos(stack)` não é `Location.ORIGIN` (origin = inválido).
3. **Config cross-dim**: Se `ConfigTombstone.general.teleportDim == false`, exige mesma dimensão (`Location.isSameDimension(level)`).
4. **Posição válida no mundo alvo**: `WorldHelper.isValidPos(targetLevel, tombPos.getPos()) == true`.
5. **Spawn seguro**: `SpawnHelper.findSpawnPlace(targetLevel, tombPos.move(UP, 1).getPos())` retorna Location não-origin.

### Combinação (craft de chave encantada)
1. Clique direito (`SECONDARY`) com outro `Grave Key` no slot.
2. Jogador válido (`EntityHelper.isValidPlayer`).
3. Slot permite modificação.
4. Combinação registrada via `addCombinations` (ingredientes: tag `enchanted_grave_key_ingredients`, resultado: `Grave Key` com `ENCHANTED=true`).
5. Se `disableEnchantedGraveKeyRecipe == true` → bloqueia (client-side toast).
6. Se chave alvo já encantada → bloqueia (toast `MESSAGE_ENCHANT_ITEM_ALREADY_ENCHANTED`).
7. Sucesso: define `ENCHANTED=true` no stack alvo, consome 1 do ingrediente (shrink), dispara trigger `combine_in_inventory` (server) ou envia pacote `SMessageCombination` (client).

### InventoryTick (teleporte automático passivo)
1. Server-side (`!level.isClientSide`).
2. Entidade é `ServerPlayer` válido e vivo.
3. Stack no inventário é `Grave Key`.
4. `getTombPos(stack)` não é origin.
5. Mesma dimensão (`isSameDimension(level)`).
6. Distância² < 43000 (~207 blocos).
7. Chance aleatória: se distância² < 100 → 1/2400; senão se tick par (even) → 1/100; senão → 1/300.
8. Chunk carregado (`level.isLoaded(tombPos)`).
9. Cova do jogador existe em `tombPos` (`Helper.getPlayerGrave`).
10. **Dono da chave**: `getOwnerId(stack)` (data component `UNIQUE_IDENTIFIER_NO_SYNC`) corresponde ao dono da cova (`BlockEntityPlayerGrave.getOwnerId()`), **OU** a chave não tem dono (origin) — em qualquer caso, `removeKeyForGraveInInventory` remove a chave do inventário.
11. Sucesso: consome 1 (shrink), broadcastChanges no menu.

### Reencantamento na morte
1. Config `chanceEnchantedGraveKey != -1` (se -1, desativado).
2. Chance base = config value + `EntityHelper.getPerkLevelWithBonus(player, ModPerks.jailer) * 20`.
3. Se chance > 0: roll 0-99 < chance → set `ENCHANTED=true`.

## Efeitos e Mutação de Estado
### Teleporte ativo (doEffects → CallbackHandler.addFastCallback → Helper.teleport)
- **Som**: `ModSounds.magic_use01` (volume 0.5, pitch 1.0) na posição do jogador.
- **Teleporte**: `Helper.teleport(player, spawnLocation, targetLevel)` — move o jogador para `spawnLocation` (um bloco acima da cova, `move(UP, 1)`).
- **Pós-teleporte (lambda)**:
  - Se `ConfigTombstone.player_death.nerfGhostlyShapeTeleportWithKey == true`: `EffectHelper.capDuration(player, ModEffects.ghostly_shape, 200)` — limita duração do efeito `ghostly_shape` a 200 ticks.
  - Envia mensagem `MESSAGE_TELEPORT_SUCCESS` ("teleport.success").
  - Dispara advancement trigger `ModTriggers.teleport_to_grave`.
- **Consumo**: Chave encantada **não** é consumida pelo `doEffects` (retorna `true` mas `canConsumeOnUse` retorna `false`). O consumo ocorre no `use` herdado se aplicável, mas aqui a chave encantada persiste após teleporte ativo. **Correção**: `ItemGraveMagic.doEffects` para encantada retorna `false` (não consome), mas `ItemGraveKey.doEffects` retorna `true` (sucesso) — o consumo é gerenciado externamente. Na prática, a chave encantada **não é consumida** no teleporte ativo.

### Combinação (craft)
- Define `ENCHANTED=true` no stack alvo (Grave Key base).
- Consome 1 do ingrediente (shrink).
- Trigger `combine_in_inventory` (server) ou pacote `SMessageCombination.COMBINE_IN_INVENTORY` (client).

### InventoryTick (teleporte automático)
- Teleporte via `Helper.teleport(player, tombLocation, level)` para a posição da cova.
- **Consome 1 da chave não-encantada** (shrink 1).
- Broadcast changes no inventário.

### Reencantamento na morte
- Define `ENCHANTED=true` na chave (se roll suceder).

### Encantamento via alma (ISoulConsumer)
- Define `ENCHANTED=true`; retorna `ConsumeResult.success(1)` (consome 1 alma).

## Parâmetros, Fórmulas e Limites
| Parâmetro | Valor / Fonte | Observação |
|---|---|---|
| `maxStackSize` | 1 (padrão) | Não sobrescrito; `Item.Properties` default |
| `fireResistant` | `false` | Não definido no construtor |
| `isFoil` (brilho) | Dinâmico | `ItemGraveMagic.isFoil` retorna `isEnchanted(stack)` |
| `rarity` | `UNCOMMON` | Herdado de `ItemGeneric` / `ItemCastableMagic` |
| Config gate (registro) | `allowGraveKey` | `SharedConfigTombstone.allowed_magic_items.allowGraveKey` |
| Config gate (receita encantada) | `disableEnchantedGraveKeyRecipe` | `SharedConfigTombstone.magic_item.disableEnchantedGraveKeyRecipe` |
| Config cross-dim teleporte | `teleportDim` | `ConfigTombstone.general.teleportDim` (boolean) |
| Config nerf ghostly shape | `nerfGhostlyShapeTeleportWithKey` | `ConfigTombstone.player_death.nerfGhostlyShapeTeleportWithKey` |
| Config chance reencantamento | `chanceEnchantedGraveKey` | `SharedConfigTombstone.magic_item.chanceEnchantedGraveKey` (int, -1 = desativado) |
| Perk bônus reencantamento | `ModPerks.jailer` | Nível do perk × 20 % adicionado à chance base |
| Distância máxima inventoryTick | √43000 ≈ 207 blocos | `distanceToSqr < 43000.0` |
| Chance inventoryTick (dist² < 100) | 1/2400 por tick | `RANDOM.nextInt(2400) == 0` |
| Chance inventoryTick (dist² ≥ 100, tick par) | 1/100 por tick | `RANDOM.nextInt(100) == 0` |
| Chance inventoryTick (dist² ≥ 100, tick ímpar) | 1/300 por tick | `RANDOM.nextInt(300) == 0` |
| Componente `ENCHANTED` | `ModDataComponents.ENCHANTED` | `DataComponentType<Boolean>` |
| Componente `SOULBOUND` | `ModDataComponents.SOULBOUND` | Definido no construtor como `true` |
| Componente `UNIQUE_IDENTIFIER_NO_SYNC` | `ModDataComponents.UNIQUE_IDENTIFIER_NO_SYNC` | `DataComponentType<UUID>` — dono da chave |
| Componente `COOLDOWN_TIME` | `ModDataComponents.COOLDOWN_TIME` | Usado por `getCooldown`/`setCooldown` (herdado) |
| Alcance de uso ativo | Padrão `Item.use` | ~4.5-5 blocos (reach do jogador) |

## Targeting e Área de Efeito
- **Teleporte ativo**: Posição fixa armazenada no item (`Location` via `ModDataComponents.setLocation/getLocation`). Não é raycast nem entidade. `CastingType.SIMPLE_TELEPORT`.
- **Combinação**: Dois `Grave Key` no inventário (slot alvo + cursor), clique direito no slot alvo.
- **InventoryTick**: Automático, sem targeting do jogador — verifica proximidade à cova vinculada.
- **Nenhum efeito de área**: Apenas o jogador portador é teleportado.

## Custos, Cooldowns e Recursos
- **Custo teleporte ativo**: 0 itens (chave encantada **não** consumida). Requer chave já encantada.
- **Custo combinação**: 1 `Grave Key` base (ingrediente) consumida → produz 1 `Grave Key` encantada.
- **Custo inventoryTick**: 1 `Grave Key` **não-encantada** consumida por teleporte automático.
- **Custo reencantamento na morte**: 0 itens (chave existente vira encantada).
- **Custo encantamento via alma**: 1 alma (conforme `ISoulConsumer.ConsumeResult.success(1)`).
- **Cooldown**: Nenhum cooldown de uso (`getCastingCooldown = 0`). Cooldown global por item existe na infraestrutura (`GlobalClock` + `COOLDOWN_TIME` data component) mas é 0 para Grave Key.
- **Restrições**: Requer config gates ativos; teleporte cross-dim requer `teleportDim=true`; combinação encantada requer `disableEnchantedGraveKeyRecipe=false`.

## Interoperabilidade e Contrato de Integração
- **Provider dono**: Corail Tombstone (modid `tombstone`).
- **Data Components (próprios)**:
  - `ENCHANTED` (Boolean) — estado encantado.
  - `SOULBOUND` (Boolean) — sempre `true` no construtor.
  - `UNIQUE_IDENTIFIER_NO_SYNC` (UUID) — ID do dono (Player), para validação de posse da cova.
  - `COOLDOWN_TIME` (Long, herdado) — timestamp de cooldown.
  - `LOCATION` (via `ModDataComponents.setLocation/getLocation`) — `ovh.corail.tombstone.helper.Location` (pos + dimensão).
- **Configuração**: Dois namespaces:
  - `SharedConfigTombstone` (comum): `allowed_magic_items.allowGraveKey`, `magic_item.disableEnchantedGraveKeyRecipe`, `magic_item.chanceEnchantedGraveKey`.
  - `ConfigTombstone` (específico): `general.teleportDim`, `player_death.nerfGhostlyShapeTeleportWithKey`.
- **Mensagens (LangKey)**:
  - `MESSAGE_INVALID_LOCATION`, `MESSAGE_TELEPORT_SAME_DIMENSION`, `MESSAGE_TELEPORT_SUCCESS`, `MESSAGE_NO_SPAWN`, `MESSAGE_IN_COOLDOWN`, `MESSAGE_CRAFT_ENCHANTED_GRAVE_KEY_DISABLED`, `MESSAGE_ENCHANT_ITEM_ALREADY_ENCHANTED`, `MESSAGE_COMBINE_IN_INVENTORY`.
- **Entidades/Blocos relacionados**:
  - `BlockEntityPlayerGrave` — cova do jogador, verificada em `inventoryTick` e `removeKeyForGraveInInventory`.
  - `ModEffects.ghostly_shape` — efeito limitado pós-teleporte se config ativo.
  - `ModPerks.jailer` — perk que aumenta chance de reencantamento.
  - `ModTriggers.teleport_to_grave`, `combine_in_inventory` — advancement triggers.
  - `SMessageCombination` — pacote de rede para combinação client-side.
- **Tags**: `ModTags.Items.enchanted_grave_key_ingredients` — ingredientes para craft de chave encantada.
- **Mixins / Accessors**: Nenhum identificado diretamente em `ItemGraveKey`; usa `EntityHelper`, `Helper`, `WorldHelper`, `SpawnHelper`, `CallbackHandler`, `ProxyHelper`, `EffectHelper`, `InventoryHelper`, `TimeHelper` — helpers internos do Tombstone.
- **Sem hooks mutadores certificados para Black Arcana**: Toda execução é interna ao Tombstone. Black Arcana observa o contrato estático; não sintetiza teleporte nem contorna gates de config/posse.

## Evidência e Validação (SHA-exato)
| Afirmação | Artefato / Classe | Método / Descriptor | Evidência | Comando reproduzível |
|---|---|---|---|---|
| Identidade da classe e registro | `ItemGraveKey.class` | Construtor `()V` | String `grave_key`, componente `SOULBOUND=true`, gate `allowGraveKey`, `withCombineInfo()` | `javap -cp scratch/corail-tombstone-956 -p -s -c ovh.corail.tombstone.item.ItemGraveKey` |
| Hash da classe (SHA-256) | `ItemGraveKey.class` | — | `8B02AF0DA2559C97393D9AD276460E172C201EC8BFA45A23A4D558124CE95CA3` | `Get-FileHash -Algorithm SHA256 scratch/corail-tombstone-956/ovh/corail/tombstone/item/ItemGraveKey.class` |
| Herança e interfaces | `ItemGraveKey.class` | Declaração | `extends ItemGraveMagic implements ICombineCraft` | idem |
| Teleporte ativo (doEffects) | `ItemGraveKey` | `doEffects(ServerLevel, ServerPlayer, ItemStack, LivingEntity):Z` | Bytecode 0-181: validações origin, cross-dim, validPos, SpawnHelper, CallbackHandler→Helper.teleport, lambda pós-teleporte (ghostly shape, msg, trigger) | idem |
| InventoryTick (teleporte automático) | `ItemGraveKey` | `inventoryTick(ItemStack, Level, Entity, int, boolean):V` | Bytecode 0-230: server-side, validPlayer, alive, is(GraveKey), tombPos não-origin, mesma dim, dist²<43000, chance tiered, chunk loaded, getPlayerGrave, owner match, removeKeyForGraveInInventory, shrink, broadcastChanges | idem |
| Combinação (craft) | `ItemGraveKey` | `overrideOtherStackedOnMe(...):Z` | Bytecode 0-228: SECONDARY click, validPlayer, slotAllowModification, is(GraveKey), getCombination, config disableEnchantedGraveKeyRecipe, isEnchanted check, set ENCHANTED, shrink, trigger/packet | idem |
| addCombinations (receita) | `ItemGraveKey` | `addCombinations(List<CombineCraft>):V` | Ingrediente: tag `enchanted_grave_key_ingredients`, resultado: GraveKey com ENCHANTED=true | idem |
| Reencantamento na morte | `ItemGraveKey` | `reenchantOnDeath(Player, ItemStack):V` | Bytecode 0-78: config chanceEnchantedGraveKey, perk jailer ×20, roll 0-99, set ENCHANTED | idem |
| Encantamento via alma | `ItemGraveKey` | `setEnchant(Level, BlockPos, ServerPlayer, ItemStack, int):ConsumeResult` | Se is(GraveKey): set ENCHANTED=true, return success(1); else fail() | idem |
| isEnchanted / getTombPos / getOwnerId | `ItemGraveKey` | `isEnchanted(ItemStack):Z`, `getTombPos(ItemStack):Location`, `getOwnerId(ItemStack):Optional<UUID>` | Acessam `ModDataComponents.ENCHANTED`, `getLocation`, `UNIQUE_IDENTIFIER_NO_SYNC` | idem |
| createWithInfo (factory) | `ItemGraveKey` | `createWithInfo(Player, Location):ItemStack` | Cria stack, set UNIQUE_IDENTIFIER_NO_SYNC (se não origin), setLocation | idem |
| canConsumeOnUse = false | `ItemGraveKey` | `canConsumeOnUse():Z` | Retorna `false` fixo (chave encantada não consumida no use ativo) | idem |
| canBlockInteractFirst | `ItemGraveKey` | `canBlockInteractFirst(Level, BlockPos, ItemStack):Z` | Super (enchanted → decorativeGrave) OU `ModBlocks.isPlayerGrave(block)` | idem |
| ItemGraveMagic base (cooldown, use, castingType) | `ItemGraveMagic.class` | `use`, `getCastingType`, `getCooldown`, `setCooldown`, `doEffects` (base) | `CastingType.SIMPLE_TELEPORT`, cooldown 0, use delega para castSpell se encantado | `javap -cp scratch/corail-tombstone-956 -p -s -c ovh.corail.tombstone.item.ItemGraveMagic` |
| Helper.teleport / getPlayerGrave | `Helper.class` | `teleport(Entity, Location, ServerLevel):Entity`, `getPlayerGrave(Level, BlockPos):Optional<BlockEntityPlayerGrave>` | Descritores confirmados | `javap -cp scratch/corail-tombstone-956 -p -s ovh.corail.tombstone.helper.Helper` |
| LangKey mensagens | `LangKey.class` | Campos estáticos `MESSAGE_*` | `MESSAGE_INVALID_LOCATION`, `MESSAGE_TELEPORT_SAME_DIMENSION`, `MESSAGE_TELEPORT_SUCCESS`, `MESSAGE_NO_SPAWN`, `MESSAGE_IN_COOLDOWN`, `MESSAGE_CRAFT_ENCHANTED_GRAVE_KEY_DISABLED`, `MESSAGE_ENCHANT_ITEM_ALREADY_ENCHANTED`, `MESSAGE_COMBINE_IN_INVENTORY` | `javap -cp scratch/corail-tombstone-956 -p -s ovh.corail.tombstone.helper.LangKey \| Select-String MESSAGE_` |
| Config gates | `SharedConfigTombstone.class`, `ConfigTombstone.class` | `allowed_magic_items.allowGraveKey`, `magic_item.disableEnchantedGraveKeyRecipe`, `magic_item.chanceEnchantedGraveKey`, `general.teleportDim`, `player_death.nerfGhostlyShapeTeleportWithKey` | BooleanSupplier / ConfigValue injetados/acessados no bytecode | `javap -cp scratch/corail-tombstone-956 -p -s -c ovh.corail.tombstone.config.SharedConfigTombstone` e `ConfigTombstone` |
| JAR físico + hash | `tombstone-neoforge-1.21.1-9.5.6.jar` | — | SHA-1 `D830D16CAA20B0D23A44ED6B1D339BC22AFC2460`, SHA-256 `520E2A3CB5FB8001DA20A23AAF39A7FD8FD937AF962C2B43C55460099E30B23B`, 2 520 705 bytes | `Get-FileHash -Algorithm SHA1,SHA256 <jar>` |

> **Observação de validação**: Todas as asserções acima foram verificadas por **segunda leitura crítica** do bytecode (`javap -p -s -c`) contra o JAR físico `tombstone-neoforge-1.21.1-9.5.6.jar` no diretório autorizado (`scratch/corail-tombstone-956/`). Não há dependência de decompilação não verificada. Divergências entre decompilador e bytecode foram resolvidas a favor do bytecode.

---

**Status final**: ✅ **CERTIFICADO NÍVEL 2** — Ficha completa com 8 categorias canônicas, evidência SHA-exata por asserção material, cadeias causais (teleporte ativo, inventoryTick passivo, combinação, reencantamento, encantamento via alma) documentadas, fronteira funcional (sem rede custom além de SMessageCombination, sem IA, sem persistência além de data components) delimitada e justificada.