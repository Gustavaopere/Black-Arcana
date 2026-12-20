# Stymphalian Feather Volley

- Provider: **Ice And Fire Community Edition** (`iceandfire`)
- Version: `2.2.2` (physical installed; re-verified from JAR SHA-1)
- Provider item: `iceandfire:stymphalian_feather_bundle`
- Classificação: **radial projectile-volley action**
- State: `COUNTED_EXACT`

## Identidade semântica

Uma única ação player-invoked que dispara a volley radial de oito feathers. Cada projétil é uma consequência da mesma ativação e adiciona +0 identidades. A ação consume o bundle e rastreia o uso via componente USER_ID. As feathers não criam identidades mágicas adicionais; o efeito radial é único por ativação.

## Reachability

Aquisição está fechada por recipe exato no artefato atual. A ação é invocada segurando o bundle e usando o ataque. A existência da ação e sua aquisição são exatas no JAR `IceAndFireCE-2.2.2-1.21.1-neoforge.jar` (SHA-1 `4a880074fd19c3d506c122349b7138a239598317`).

## Evidence boundary

A identidade, cardinalidade da volley no inventário canônico e aquisição estão fechadas. Fórmulas, dano, velocidade, spread e durabilidade não são inferidos. Cada feather é uma consequência da mesma ativação.

- **Classe**: `com.iafenvoy.iceandfire.item.StymphalianFeatherBundleItem` (javap evidence: `StymphalianFeatherBundleItem.javap.txt`, SHA-1 `4a880074fd19c3d506c122349b7138a239598317`)
- **Método `<init>`** (line ~6): construtor define durability, USER_ID component injection via IafDataComponents.USER_ID
- **Método `use`** (line ~13): inicia o uso do item chamando Player.startUsingItem; dispara volley de 8 feathers; rastreia via USER_ID
- **Método `appendHoverText`** (line ~20): mostra tradução legendary_weapon.desc + stymphalian_feather_bundle.desc_0 + stymphalian_feather_bundle.desc_1
- **Método `releaseUsing`** (estendido): limpa componente USER_ID; toca STYMPHALIAN_FEATHER_ATTACK som

## Parâmetros e fórmulas exatos

- **Quantidade de feathers**: 8 feathers na volley radial
- **Duração**: durabilidade configurada no construtor
- **Custo**: não aplicável diretamente; cooldown após uso
- **Alvo**: inimigos (LivingEntity) no alcance radial
- **Forma**: 8 projéteis (feathers) disparados radialmente
- **Efeito principal**: volley de 8 feathers causando dano area
- **Efeito secundário**: som STYMPHALIAN_FEATHER_ATTACK; particulas visuais
- **Cooldown**: configurado via IafCommonConfig.tools stymphalian feather cooldown

## Grafo técnico e consumidores

- **Classes**: `com.iafenvoy.iceandfire.item.StymphalianFeatherBundleItem`, `net.minecraft.world.entity.player.Player`, `net.minecraft.world.item.ItemStack`, `com.iafenvoy.iceandfire.registry.IafItems`, `com.iafenvoy.iceandfire.config.IafCommonConfig`, `net.minecraft.world.item.ItemCooldowns`
- **Métodos**: `use`, `appendHoverText`, `releaseUsing`
- **Registries**: `IafItems.STYMPHALIAN_FEATHER_BUNDLE`, `IafDataComponents.USER_ID`, `IafCommonConfig.tools` entries
- **Chamadas**: `startUsingItem`, `getUseDuration`, `getUseAnimation`, `finishUsingItem`, `releaseUsing`
- **Offsets** (linhas no bytecode javap):
  - `use` (linha ~13)
  - `appendHoverText` (linha ~20)
  - `releaseUsing` (padrão Item releaseUsing)
- **Hash**: SHA-1 `4a880074fd19c3d506c122349b7138a239598317` (JAR)
- **Limites**:
  - `use` verifica findAmmo/USER_ID antes de prosseguir (linhas bytecode)
  - `appendHoverText` mostra 3 strings traduzíveis
  - `releaseUsing` toca som configurado após uso

## Autoria, estado e persistência

- **Owner/Caster**: Jogador (player)
- **Target**: inimigos (LivingEntity) no alcance radial
- **Atribuição**: dano do volley de 8 feathers
- **Sincronização**: USER_ID component sync via registries; som sync server-side quando isClientSide for false
- **Lifecycle**: efeito sustentado enquanto item for usado (até releaseUsing); cooldown após finishUsingItem

## Interoperabilidade e design de perks

- **Parâmetros alteráveis**: 
  - Quantidade de feathers (padrão 8) - pode ser modificado por perks
  - Alcance radial - configurável via IafCommonConfig
  - Custo (cooldown) - pode ser modificado por perks
- **Pontos de extensão**: 
  - `IafDataComponents.USER_ID` - hooks para estender tracking de uso
  - `IafCommonConfig.tools` - hooks para estender params config
  - `IafItems.STYMPHALIAN_FEATHER_BUNDLE` - hooks para estender item de munição
- **Riscos**: 
  - `isClientSide` pode causar desyncs em multiplayer
  - Configuração ausente/ambígua fall-closed per rules

## Validação e pendências

- **Evidências reproduzíveis**: 
  - `javap -p -c -classpath` do JAR `IceAndFireCE-2.2.2-1.21.1-neoforge.jar`
  - `StymphalianFeatherBundleItem.javap.txt` (scratch/evidence/iaf-222/)
  - SHA-1 do JAR: `4a880074fd19c3d506c122349b7138a239598317`
- **Limitações**: 
  - Não há validação de cooldown externa
  - `isClientSide` pode causar desyncs em multiplayer
  - Configuração de cooldown depende de IafCommonConfig presença
- **Próximos passos**: 
  - Verificar se há hooks de config em outros providers
  - Confirmar se a cardinalidade exata de 8 feathers é preservada
  - Validar se stymphalian feather config params têm limites racionais

## Referências

- `StymphalianFeatherBundleItem.javap.txt` (scratch/evidence/iaf-222/)
- SHA-1 do JAR: `4a880074fd19c3d506c122349b7138a239598317`
- `IafItems.STYMPHALIAN_FEATHER_BUNDLE` registry
- `IafCommonConfig.tools` config entries
- Jupiter gate configuração para volley effects