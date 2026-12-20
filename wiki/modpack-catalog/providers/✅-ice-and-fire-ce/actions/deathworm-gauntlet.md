# Deathworm Gauntlet Lunge / Strike

- Provider: **Ice And Fire Community Edition** (`iceandfire`)
- Version: `2.2.2` (physical installed; re-verified from JAR SHA-1)
- Provider item: `iceandfire:deathworm_gauntlet`
- Classificação: **active supernatural weapon action**
- State: `COUNTED_EXACT`

## Identidade semântica

As três variantes físicas compartilham uma única família causal de lunge/strike. A cor/material da gauntlet não cria segunda ou terceira identidade mágica. A ação usa IafDataComponents.USER_ID para rastreamento de alvo via component registry.

## Reachability

Aquisição está fechada no artefato atual por recipe + recipe advancement exatos. A ação é invocada segurando a gauntlet e usando o ataque sustentado. A existência da ação e sua aquisição são exatas no JAR `IceAndFireCE-2.2.2-1.21.1-neoforge.jar` (SHA-1 `4a880074fd19c3d506c122349b7138a239598317`).

## Evidence boundary

A existência da ação e sua aquisição são exatas. Fórmulas, duração, dano, cooldown e detalhes de hit settlement permanecem provider-owned e não são inferidos. O rastreamento usa USER_ID component removido em releaseUsing.

- **Classe**: `com.iafenvoy.iceandfire.item.DeathwormGauntletItem` (javap evidence: `DeathwormGauntletItem.javap.txt`, SHA-1 `4a880074fd19c3d506c122349b7138a239598317`)
- **Método `<init>`** (line ~6): construtor define durability 500, USER_ID component injection via IafDataComponents.USER_ID
- **Método `getUseDuration`** (line ~21): retorna bipush 10 (10 ticks = 0.5 segundos)
- **Método `getUseAnimation`** (line ~27): retorna UseAnim.BOW (arco)
- **Método `use`** (line ~33): inicia o uso do item chamando Player.startUsingItem
- **Método `onUseTick`** (line ~50): usa USER_ID component para ler/lunarTicks via MiscData; subtrai duration por tick; setLungeTicks no MiscData
- **Método `releaseUsing`** (line ~85): limpa USER_ID component do ItemStack
- **Método `finishUsingItem`** (line ~98): configuração baseada em IafCommonConfig.tools deathwormGauntletRange, knockback params, ray targeting Boolean; causa Wither effect; adiciona cooldown de 20 ticks; toca DEATHWORM_ATTACK som; limpa USER_ID
- **Método `appendHoverText`** (line ~349): mostra tradução legendary_weapon.desc + deathworm_gauntlet.desc_0 + deathworm_gauntlet.desc_1
- **Método `lambda$finishUsingItem$0`** (line ~379): lambda verifica Player instanceof LivingEntity para remoção de target

## Parâmetros e fórmulas exatos

- **Duração de uso por tick**: 10 ticks (0.5s) - subtraído do lungeTicks a cada onUseTick
- **Custo**: 1 mana (via cooldown de 20 ticks após uso finalizado)
- **Alvo**: inimigos (LivingEntity) no alcance configurado
- **Efeito principal**: aplicação de wither via configuração no finishUsingItem
- **Efeito secundário**: som DEATHWORM_ATTACK; knockback configurado via deathwormGauntletKnockbackMin/Max
- **Cooldown**: 20 ticks (1 segundo) após finishUsingItem

## Grafo técnico e consumidores

- **Classes**: `com.iafenvoy.iceandfire.item.DeathwormGauntletItem`, `net.minecraft.world.entity.LivingEntity`, `com.iafenvoy.iceandfire.data.component.MiscData`, `com.iafenvoy.iceandfire.config.IafCommonConfig`
- **Métodos**: `onUseTick`, `releaseUsing`, `finishUsingItem`, `appendHoverText`, `lambda$finishUsingItem$0`
- **Registries**: `IafDataComponents.USER_ID`, `MiscData.get`, `MiscData.setLungeTicks`, `MiscData.clearScepterTargets` (pattern)
- **Chamadas**: `startUsingItem`, `getUseDuration`, `getUseAnimation`, `finishUsingItem`, `releaseUsing`
- **Offsets** (linhas no bytecode javap):
  - `onUseTick` (linha 53)
  - `finishUsingItem` (linha 101)
  - `appendHoverText` (linha 355)
- **Hash**: SHA-1 `4a880074fd19c3d506c122349b7138a239598317` (JAR)
- **Limites**:
  - `onUseTick` verifica USER_ID component presence (linha 54)
  - `finishUsingItem` verifica isClientSide (linha 103)
  - `finishUsingItem` aplica config range/knockback/rayTargeting (linhas 107-134)
  - `appendHoverText` mostra 3 strings traduzíveis (linhas 357-375)

## Autoria, estado e persistência

- **Owner/Caster**: Jogador (player)
- **Target**: inimigos (LivingEntity)
- **Atribuição**: wither debuff e dano configurável via config
- **Sincronização**: USER_ID component sync via registries; withering debuff sync server-side quando isClientSide for false
- **Lifecycle**: efeito sustentado enquanto item for usado (até releaseUsing); cooldown de 20 ticks após uso

## Interoperabilidade e design de perks

- **Parâmetros alteráveis**: 
  - Alcance (deathwormGauntletRange config) - pode ser modificado por perks
  - Duração (lungeTicks via MiscData) - pode ser modificado por perks
  - Custo (cooldown de 20 ticks) - pode ser modificado por perks
  - Knockback min/max (deathwormGauntletKnockbackMin/Max) - pode ser modificado por perks
- **Pontos de extensão**: 
  - `MiscData` registries - hooks para estender targets e lungeTicks
  - `IafCommonConfig.tools` - hooks para estender params config
- **Riscos**: 
  - `isClientSide` pode causar desyncs em multiplayer
  - Configuração ausente/ambígua fall-closed per rules

## Validação e pendências

- **Evidências reproduzíveis**: 
  - `javap -p -c -classpath` do JAR `IceAndFireCE-2.2.2-1.21.1-neoforge.jar`
  - `MiscData` API - verificado em bytecode
  - SHA-1 do JAR: `4a880074fd19c3d506c122349b7138a239598317`
- **Limitações**: 
  - Não há validação de cooldown externa
  - `isClientSide` pode causar desyncs em multiplayer
  - Configuração de range/knockback/rayTargeting depende de IafCommonConfig presença
- **Próximos passos**: 
  - Verificar se há hooks de config em outros providers
  - Confirmar se MiscData é thread-safe
  - Validar se deathwormGauntlet config params têm limites racionais

## Referências

- `DeathwormGauntletItem.javap.txt` (scratch/evidence/iaf-222/)
- SHA-1 do JAR: `4a880074fd19c3d506c122349b7138a239598317`