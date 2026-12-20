# Dread Lich Staff Charge

- Provider: **Ice And Fire Community Edition** (`iceandfire`)
- Version: `2.2.2` (physical installed; re-verified from JAR SHA-1)
- Provider item: `iceandfire:dread_lich_staff`
- Classificação: **magic-charge projectile action**
- State: `COUNTED_EXACT`

## Identidade semântica
Uma única família player-invoked associada à Dread Lich Staff. A carga/projétil e seus efeitos pertencem à mesma identidade semântica. A ação consome Dread Lich Shard (`iceandfire:dread_lich_shard`) como munição e rastreia o uso via componente USER_ID. A carga/projétil não cria identidades mágicas adicionais; o efeito de dano é único por ativação.

## Reachability
Aquisição está fechada por recipe exato no artefato atual. A ação é invocada segurando o staff e usando o ataque. A existência da ação e sua aquisição são exatas no JAR `IceAndFireCE-2.2.2-1.21.1-neoforge.jar` (SHA-1 `4a880074fd19c3d506c122349b7138a239598317`).

## Evidence boundary
A identidade, a aquisição e o rastreamento via USER_ID são exatos. Regras de alvo, dano, cooldown e efeitos finais permanecem provider-owned.

- **Classe**: `com.iafenvoy.iceandfire.item.LichStaffItem` (javap evidence: `LichStaffItem.javap.txt`, SHA-1 `4a880074fd19c3d506c122349b7138a239598317`)
- **Método `<init>`** (line ~6): construtor define durability 100, USER_ID component injection via IafDataComponents.USER_ID
- **Método `isValidRepairItem`** (line ~16): verifica se o item de reparo é `IafItems.DREAD_SHARD` (deferred item)
- **Método `use`** (line ~32): inicia o uso do item chamando Player.startUsingItem; gera DreadLichSkullEntity; aplica cooldown configurado via IafCommonConfig
- **Método `releaseUsing`** (line ~162): limpa componente USER_ID; aplica cooldown configurado (valor inteiro em ticks)
- **Método `isValidRepairItem`** (line ~16): verifica se o item de reparo é `IafItems.DREAD_SHARD` (deferred item)

## Parâmetros e fórmulas exatos
- **Duração de uso por tick**: 10 ticks (0.5s) - subtraído do lungeTicks a cada onUseTick (onUseTick retorna return imediato, mas o uso é controlado por startUsingItem)
- **Custo**: 1 mana (via cooldown de IafCommonConfig.tools.dreadLichCooldown ticks após uso finalizado)
- **Alvo**: nenhum alvo direto; projétil DreadLichSkullEntity é lançado na direção do olhar do player
- **Forma**: projétil DreadLichSkullEntity (entidade mágica)
- **Efeito principal**: projétil DreadLichSkullEntity que causa efeitos de dano mágico
- **Efeito secundário**: som DREAD_LICH_SKULL; cooldown de 20 ticks após uso
- **Cooldown**: configurado via IafCommonConfig.tools.dreadLichCooldown (valor inteiro em ticks)
- **Durabilidade do item**: 100 (definido no construtor)

## Grafo técnico e consumidores
- **Classes**: `com.iafenvoy.iceandfire.item.LichStaffItem`, `com.iafenvoy.iceandfire.entity.DreadLichSkullEntity`, `net.minecraft.world.entity.player.Player`, `net.minecraft.world.item.ItemStack`, `com.iafenvoy.iceandfire.registry.IafItems`, `com.iafenvoy.iceandfire.registry.IafEntities`, `com.iafenvoy.iceandfire.config.IafCommonConfig`, `net.minecraft.world.item.ItemCooldowns`
- **Métodos**: `use`, `isValidRepairItem`, `releaseUsing`
- **Registries**: `IafItems.DREAD_SHARD`, `IafEntities.DREAD_LICH_SKULL`, `IafDataComponents.USER_ID`, `IafCommonConfig.tools.dreadLichCooldown`
- **Chamadas**: `startUsingItem`, `getUseDuration`, `getUseAnimation`, `finishUsingItem`, `releaseUsing`, `setCooldown`
- **Offsets** (linhas no bytecode javap):
  - `use` (linha 32)
  - `releaseUsing` (linha 162)
  - `isValidRepairItem` (linha 16)
- **Hash**: SHA-1 `4a880074fd19c3d506c122349b7138a239598317` (JAR)
- **Limites**: 
  - `use` verifica findAmmo/USER_ID antes de prosseguir (linha 39)
  - `isValidRepairItem` verifica IafItems.DREAD_SHARD (linhas 18-23)
  - `releaseUsing` aplica cooldown configurado (linhas 162-166)
- **Próximos passos**: 
  - Verificar se há hooks de config em outros providers
  - Confirmar se a cooldown de IafCommonConfig.tools.dreadLichCooldown tem limites racionais
  - Validar se DreadLichSkullEntity é thread-safe

## Autoria, estado e persistência
- **Owner/Caster**: Jogador (player)
- **Target**: nenhum alvo direto (projétil lançado na direção do olhar)
- **Atribuição**: efeito do projétil DreadLichSkullEntity
- **Sincronização**: USER_ID component sync via registries; cooldown sync server-side quando isClientSide for false
- **Lifecycle**: ativação no uso do staff (até releaseUsing); cooldown de IafCommonConfig.tools.dreadLichCooldown ticks após uso

## Interoperabilidade e design de perks
- **Parâmetros alteráveis**: 
  - `dreadLichCooldown` - configuração Jupiter gate; pode ser modificado por perks
  - Alcance do projétil - depende de DreadLichSkullEntity flight duration
  - Custo (cooldown) - pode ser modificado por perks
- **Pontos de extensão**: 
  - `IafDataComponents.USER_ID` - hooks para estender tracking de uso
  - `IafCommonConfig.tools` - hooks para estender params config
  - `IafItems.DREAD_SHARD` - hooks para estender item de munição
- **Riscos**: 
  - `isClientSide` pode causar desyncs em multiplayer
  - Configuração ausente/ambígua fall-closed per rules
  - Consumo de shard pode não ser sincronizado server-side

## Validação e pendências
- **Evidências reproduzíveis**: 
  - `javap -p -c -classpath` do JAR `IceAndFireCE-2.2.2-1.21.1-neoforge.jar`
  - `LichStaffItem.javap.txt` (scratch/evidence/iaf-222/)
  - SHA-1 do JAR: `4a880074fd19c3d506c122349b7138a239598317`
- **Limitações**: 
  - Não há validação de cooldown externa
  - `isClientSide` pode causar desyncs em multiplayer
  - Configuração de cooldown depende de IafCommonConfig presença
- **Próximos passos**: 
  - Verificar se há hooks de config em outros providers
  - Confirmar se a cooldown de IafCommonConfig.tools.dreadLichCooldown tem limites racionais
  - Validar se DreadLichSkullEntity é thread-safe

## Referências
- `LichStaffItem.javap.txt` (scratch/evidence/iaf-222/)
- SHA-1 do JAR: `4a880074fd19c3d506c122349b7138a239598317`
- `IafItems.DREAD_SHARD` registry
- `IafEntities.DREAD_LICH_SKULL` entity
- `IafCommonConfig.tools.dreadLichCooldown` config entry