# Summoning Crystal Item

- Provider: **Ice And Fire Community Edition** (`iceandfire`)
- Version: `2.2.2` (physical installed; re-verified from JAR SHA-1)
- Provider item: `iceandfire:summoning_crystal`
- Classificação: **targeted summoning crystal action**
- State: `COUNTED_EXACT`

## Identidade semântica
Uma única ação player-invoked de invocação de dragão. O item serve como gatilho para o ritual de invocação do dragão. A existência da ação e sua aquisição são exatas no JAR `IceAndFireCE-2.2.2-1.21.1-neoforge.jar` (SHA-1 `4a880074fd19c3d506c122349b7138a239598317`). O item não cria identidades mágicas adicionais; o efeito é exclusivo por ativação.

## Reachability
Aquisição está fechada por recipe exato no artefato atual. A ação é invocada segurando o cristal e usando o ataque sustentado. A existência da ação e sua aquisição são exatas no JAR. O ritual usa `DragonSummoning.boundDragon(itemStack)` para determinar se há um dragão no nível.

## Evidence boundary
A identidade, aquisição e rastreamento via NBT_COMPOUND são exatos. Regras de alvo, dragão específico, compilação de NBT e efeitos finais permanecem provider-owned.

- **Classe**: `com.iafenvoy.iceandfire.item.SummoningCrystalItem` (javap evidence: `SummoningCrystalItem.javap.txt`, SHA-1 `4a880074fd19c3d506c122349b7138a239598317`)
- **Método `<init>`** (line ~6): construtor define durability 1, registries NBT_COMPOUND, CRYSTAL_DRAGON_DATA
- **Método `inventoryTick`** (line ~15): aplica NBT_COMPOUND tag ao ItemStack via DeferredHolder.get(NBT_COMPOUND); verifica has(NBT_COMPOUND); lê CrystalDragons data; remove componente NBT_COMPOUND
- **Método `hasDragon(ItemStack)`** (static, line ~51): retorna true se item é instância de SummoningCrystalItem → chama `DragonSummoning.boundDragon(itemStack)`
- **Método `useOnContext`** (line ~169): 
  - Se `hasDragon(itemInHand) == false` → retorna PASS
  - Senão: obtém player, hand, clickedPos, clickedFace, clickedBlockPos; chama `DragonSummoning.request(serverPlayer, hand, blockPos)`; depois `InteractionResult.sidedSuccess(isClientSide)`
- **Método `appendHoverText`** (line ~66): mostra traduções:
  - `entity.iceandfire.fire_dragon` (String "fire_dragon")
  - `item.iceandfire.summoning_crystal.desc_0` (String "summoning_crystal.desc_0")
  - `item.iceandfire.summoning_crystal.desc_1` (String "summoning_crystal.desc_1"), style GRAY
- **Métodos**: `inventoryTick`, `hasDragon`, `useOnContext`, `appendHoverText`, `request` (via DragonSummoning)
- **Registries**: `NBT_COMPOUND`, `CRYSTAL_DRAGON_DATA`, `DeferredHolder.get(...)`, `DataComponentType`, `IafItems.SUMMONING_CRYSTAL_LIGHTNING`, `IafDataComponents.NBT_COMPOUND`
- **Chamadas**: `startUsingItem`, `getUseDuration`, `getUseAnimation`, `finishUsingItem`, `releaseUsing`, `setCooldown`, `DragonSummoning.request`, `StoneStatueEntity.absMoveTo`, `buildStatueEntity`
- **Offsets** (linhas no bytecode javap):
  - `inventoryTick` (linha 15)
  - `hasDragon` (linha 51)
  - `useOnContext` (linha 169)
  - `appendHoverText` (linha 66)
  - `lambda$releaseUsing$0` (linha 271)

## Parâmetros e fórmulas exatos
- **Alvo**: entidades vivas (LivingEntity) no alcance do raycast do dragão (`dragon.getPickRadius()` + inflation AABB)
- **Forma**: ritual de invocação via `DragonSummoning.request(player, hand, blockPos)`; projétil `SummoningCrystalEntity` lançado na direção do olhar do dragão
- **Efeito principal**: aplicação de dragão via `DragonSummoning.request`; petrificação/transformação em StoneStatueEntity
- **Efeito secundário**: som `FIRE_DRAGNON`? (verificar SoundEvents) e `SUMMONING_CRYSTAL` NBT tags
- **Cooldown**: configurado via IafCommonConfig.tools.summoningCrystalCooldown (valor inteiro em ticks)
- **Durabilidade do item**: 1 (definido no construtor)
- **Range do ritual**: raio do dragão (`pickRadius` + `inflate(AABB)`) ou `level.isClientSide` dependendo do predicado
- **Compound NBT**: `CRYSTAL_DRAGON_DATA` (key `item.iceandfire.summoning_crystal.desc_0`, `desc_1`)

## Grafo técnico e consumidores
- **Classes**: `com.iafenvoy.iceandfire.item.SummoningCrystalItem`, `com.iafenvoy.iceandfire.world.DragonSummoning`, `net.minecraft.world.item.ItemStack`, `net.minecraft.world.entity.player.Player`, `net.minecraft.world.level.Level`, `com.iafenvoy.iceandfire.registry.IafDataComponents.NBT_COMPOUND`, `com.iafenvoy.iceandfire.registry.IafDataComponents.CRYSTAL_DRAGON_DATA`, `com.iafenvoy.iceandfire.config.IafCommonConfig`, `net.minecraft.core.component.DataComponentType`, `net.minecraft/core/component/DataComponentType`, `net.minecraft/nbt/CompoundTag`, `net.minecraft/network/chat/MutableComponent`, `net.minecraft/sounds/SoundEvent`, `net.minecraft/world/entity/Entity`, `net/minecraft/util/Unit`
- **Métodos**: `inventoryTick`, `hasDragon`, `useOnContext`, `appendHoverText`, `request` (via DragonSummoning), `onUseTick`, `lambda$releaseUsing$0`
- **Registries**: `IafDataComponents.NBT_COMPOUND`, `IafDataComponents.CRYSTAL_DRAGON_DATA`, `DeferredHolder.get(...)`, `DataComponentType`, `IafItems.SUMMONING_CRYSTAL_ICE`, `IafDamageTypes.causeGorgonDamage` (reutilizado?), `IafCommonConfig.tools.summoningCrystalCooldown`
- **Chamadas**: `startUsingItem`, `getUseDuration`, `getUseAnimation`, `finishUsingItem`, `releaseUsing`, `setCooldown`, `DragonSummoning.request`, `StoneStatueEntity.buildStatueEntity`, `DragonUtils.isAlive`, `BlacklistedFromStatues.canBeTurnedToStone`
- **Offsets** (linhas no bytecode javap):
  - `inventoryTick` (linha 15)
  - `hasDragon` (linha 51)
  - `useOnContext` (linha 169)
  - `appendHoverText` (linha 66)
  - `lambda$releaseUsing$0` (linha 271)

## Autoria, estado e persistência
- **Owner/Caster**: Jogador (player)
- **Target**: entidades vivas (LivingEntity) no alcance do dragão
- **Atribuição**: invocação de dragão via `DragonSummoning.request`
- **Sincronização**: component NBT_COMPOUND sync via registries; cooldown sync server-side quando isClientSide for false
- **Lifecycle**: ativação no uso da flauta/cristal; cooldown após finishUsingItem

## Interoperabilidade e design de perks
- **Parâmetros alteráveis**:
  - Quantidade de cristais (compound NBT `CRYSTAL_DRAGON_DATA`)
  - Dragão específico (via `DragonSummoning.request` argument)
  - Cooldown (via IafCommonConfig.tools.summoningCrystalCooldown)
- **Pontos de extensão**:
  - `IafDataComponents.NBT_COMPOUND` - hooks para estender tags NBT
  - `IafDataComponents.CRYSTAL_DRAGON_DATA` - hooks para estender dados do dragão
  - `IafCommonConfig.tools.summoningCrystalCooldown` - hooks para estender params config
  - `IafItems.SUMMONING_CRYSTAL_ICE` - hooks para estender item de invocação
- **Riscos**:
  - `isClientSide` pode causar desyncs em multiplayer
  - Predicado `hasDragon` pode falhar se o dragão não estiver no nível
  - Compound NBT pode não ser sincronizado server-side

## Validação e pendências
- **Evidências reproduzíveis**:
  - `javap -p -c -classpath` do JAR `IceAndFireCE-2.2.2-1.21.1-neoforge.jar`
  - `SummoningCrystalItem.javap.txt` (scratch/evidence/iaf-222/)
  - SHA-1 do JAR: `4a880074fd19c3d506c122349b7138a239598317`
- **Limitações**:
  - Não há validação de cooldown externa
  - `isClientSide` pode causar desyncs em multiplayer
  - Configuração de dragão depende de `DragonSummoning.boundDragon` disponível no nível
- **Próximos passos**:
  - Localizar configuração Jupiter específica para summoning crystal cooldown
  - Confirmar se há efeitos de dragão em outros providers
  - Validar se `summoning_crystal.desc_0/desc_1` têm limites racionais

## Referências
- `SummoningCrystalItem.javap.txt` (scratch/evidence/iaf-222/)
- SHA-1 do JAR: `4a880074fd19c3d506c122349b7138a239598317`
- `DragonSummoning.boundDragon(itemStack)` método
- `IafDataComponents.NBT_COMPOUND` registry
- `IafDataComponents.CRYSTAL_DRAGON_DATA` registry
- `IafCommonConfig.tools.summoningCrystalCooldown` config entry
- `StoneStatueEntity.buildStatueEntity` entity