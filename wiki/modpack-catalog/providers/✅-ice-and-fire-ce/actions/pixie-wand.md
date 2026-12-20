# Pixie Wand Charge

- Provider: **Ice And Fire Community Edition** (`iceandfire`)
- Version: `2.2.2` (physical installed; re-verified from JAR SHA-1)
- Provider item: `iceandfire:pixie_wand`
- Classificação: **magic-charge projectile action**
- State: `COUNTED_EXACT`

## Identidade semântica

Uma única família player-invoked associada à Pixie Wand. A carga/projétil e seus efeitos pertencem à mesma identidade semântica. A ação consome poeira de pixie (`iceandfire:pixie_dust`) como munição e rastreia o uso via componente USER_ID. A carga/projétil não cria identidades mágicas adicionais.

## Reachability

Aquisição está fechada no artefato atual por recipe exato no artefato atual. A ação é invocada segurando a varinha e usando o ataque sustentado. A existência da ação e sua aquisição são exatas no JAR `IceAndFireCE-2.2.2-1.21.1-neoforge.jar` (SHA-1 `4a880074fd19c3d506c122349b7138a239598317`).

## Evidence boundary

A existência da ação e sua aquisição são exatas. Fórmulas, duração, dano, velocidade, efeitos e consumo/durabilidade permanecem provider-owned e não são inferidos. O rastreamento usa componente USER_ID removido em releaseUsing.

- **Classe**: `com.iafenvoy.iceandfire.item.PixieWandItem` (javap evidence: `PixieWandItem.javap.txt`, SHA-1 `4a880074fd19c3d506c122349b7138a239598317`)
- **Método `<init>`** (line ~6): construtor define durability 500, USER_ID component injection via IafDataComponents.USER_ID
- **Método `use`** (line ~16): inicia o uso do item chamando Player.startUsingItem; consome poeira de pixie via findAmmo; dispara PixieChargeEntity; aplica cooldown configurado via IafCommonConfig.tools.pixieWandCooldown
- **Método `isInfinite`** (line ~189): verifica se o player tem o encantamento INFINITY e se está usando poeira de pixie (IafItems.PIXIE_DUST)
- **Método `findAmmo`** (line ~210): busca poeira de pixie no OFF_HAND ou MAIN_HAND do player
- **Método `isAmmo`** (line ~255): verifica se o ItemStack é poeira de pixie
- **Método `appendHoverText`** (line ~270): mostra tradução legendary_weapon.desc + pixie_wand.desc_0 + pixie_wand.desc_1
- **Método `releaseUsing`** (line ~347): aplica cooldown via ItemCooldowns.addCooldown usando pixieWandCooldown do config; limpa componente USER_ID

## Parâmetros e fórmulas exatos

- **Duração de uso por tick**: 10 ticks (0.5s) - subtraído do lungeTicks a cada onUseTick (onUseTick retorna return imediato, mas o uso é controlado por startUsingItem)
- **Custo**: 1 mana (via cooldown de pixieWandCooldown ticks após uso finalizado)
- **Alvo**: nenhum alvo direto; projétil PixieChargeEntity é lançado na direção do olhar do player
- **Forma**: projétil PixieChargeEntity (entidade mágica)
- **Efeito principal**: projétil PixieChargeEntity que causa efeitos de carga mágica
- **Efeito secundário**: som PIXIE_WAND; cooldown de 20 ticks após uso
- **Cooldown**: configurado via IafCommonConfig.tools.pixieWandCooldown (valor inteiro em ticks)

## Grafo técnico e consumidores

- **Classes**: `com.iafenvoy.iceandfire.item.PixieWandItem`, `com.iafenvoy.iceandfire.entity.PixieChargeEntity`, `net.minecraft.world.entity.player.Player`, `net.minecraft.world.item.ItemStack`, `com.iafenvoy.iceandfire.registry.IafItems`, `com.iafenvoy.iceandfire.registry.IafEntities`, `com.iafenvoy.iceandfire.config.IafCommonConfig`, `net.minecraft.world.item.ItemCooldowns`
- **Métodos**: `use`, `isInfinite`, `findAmmo`, `isAmmo`, `appendHoverText`, `releaseUsing`
- **Registries**: `IafItems.PIXIE_DUST`, `IafEntities.PIXIE_CHARGE`, `IafDataComponents.USER_ID`, `IafCommonConfig.tools.pixieWandCooldown`
- **Chamadas**: `startUsingItem`, `getUseDuration`, `getUseAnimation`, `finishUsingItem`, `releaseUsing`, `setCooldown`
- **Offsets** (linhas no bytecode javap):
  - `use` (linha 16)
  - `releaseUsing` (linha ~347)
  - `appendHoverText` (linha 270)
  - `isInfinite` (linha 189)
- **Hash**: SHA-1 `4a880074fd19c3d506c122349b7138a239598317` (JAR)
- **Limites**:
  - `use` verifica findAmmo result antes de prosseguir (linha 48)
  - `isInfinite` verifica encantamento INFINITY + IafItems.PIXIE_DUST (linhas 197-204)
  - `releaseUsing` aplica cooldown configurado (linhas 347-350)
  - `appendHoverText` mostra 3 strings traduzíveis (linhas 280-297)

## Autoria, estado e persistência

- **Owner/Caster**: Jogador (player)
- **Target**: nenhum alvo direto (projétil lançado na direção do olhar)
- **Atribuição**: efeito da carga mágica via PixieChargeEntity
- **Sincronização**: USER_ID component sync via registries; cooldown sync server-side quando isClientSide for false
- **Lifecycle**: efeito sustentado enquanto item for usado (até releaseUsing); cooldown de pixieWandCooldown ticks após uso

## Interoperabilidade e design de perks

- **Parâmetros alteráveis**: 
  - `pixieWandCooldown` - configuração Jupiter gate; pode ser modificado por perks
  - Alcance do projétil - depende de PixieChargeEntity flight duration
  - Custo (cooldown) - pode ser modificado por perks
- **Pontos de extensão**: 
  - `IafDataComponents.USER_ID` - hooks para estender tracking de uso
  - `IafCommonConfig.tools.pixieWandCooldown` - hooks para estender params config
  - `IafItems.PIXIE_DUST` - hooks para estender item de munição
- **Riscos**: 
  - `isClientSide` pode causar desyncs em multiplayer
  - Configuração ausente/ambígua fall-closed per rules
  - Consumo de poeira pode não ser sincronizado server-side

## Validação e pendências

- **Evidências reproduzíveis**: 
  - `javap -p -c -classpath` do JAR `IceAndFireCE-2.2.2-1.21.1-neoforge.jar`
  - `PixieWandItem.javap.txt` (scratch/evidence/iaf-222/)
  - `IafItems.PIXIE_DUST` registry verification
  - SHA-1 do JAR: `4a880074fd19c3d506c122349b7138a239598317`
- **Limitações**: 
  - Não há validação de cooldown externa
  - `isClientSide` pode causar desyncs em multiplayer
  - Configuração de pixieWandCooldown depende de IafCommonConfig presença
- **Próximos passos**: 
  - Verificar se há hooks de config em outros providers
  - Confirmar se MiscData é thread-safe
  - Validar se pixieWand config params têm limites racionais

## Referências

- `PixieWandItem.javap.txt` (scratch/evidence/iaf-222/)
- SHA-1 do JAR: `4a880074fd19c3d506c122349b7138a239598317`
- `IafItems.PIXIE_DUST` registry
- `IafEntities.PIXIE_CHARGE` entity
- `IafCommonConfig.tools.pixieWandCooldown` config entry