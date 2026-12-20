# Gorgon Head Stone Gaze

- Provider: **Ice And Fire Community Edition** (`iceandfire`)
- Version: `2.2.2` (physical installed; re-verified from JAR SHA-1)
- Provider item: `iceandfire:gorgon_head`
- Classificação: **targeted stone gaze action**
- State: `COUNTED_EXACT`

## Identidade semântica
Uma única família player-invoked associada à Gorgon Head. O efeito de petrificação (stone gaze) aplicado ao alvo é consequência da mesma raiz causal. A ação consome carga do item e rastreia o uso via componente ACTIVE. O efeito de petrificação não cria identidades mágicas adicionais; a aplicação de stone gaze é única por ativação.

## Reachability
Aquisição está fechada no artefato atual por recipe exato no artefato atual. A ação é invocada segurando a cabeça da gorgon e usando o ataque sustentado (BOW use anim). A existência da ação e sua aquisição são exatas no JAR `IceAndFireCE-2.2.2-1.21.1-neoforge.jar` (SHA-1 `4a880074fd19c3d506c122349b7138a239598317`).

## Evidence boundary
A identidade e aquisição são exatas. Regras de alvo, duração, área, cooldown e efeitos finais permanecem provider-owned. O efeito de petrificação é aplicado via StoneStatueEntity.buildStatueEntity.

- **Classe**: `com.iafenvoy.iceandfire.item.GorgonHeadItem` (javap evidence: `GorgonHeadItem.javap.txt`, SHA-1 `4a880074fd19c3d506c122349b7138a239598317`)
- **Método `<init>`** (line ~6): construtor define durability 1, component ACTIVE injection via IafDataComponents.ACTIVE
- **Método `getUseDuration`** (line ~14): retorna 72000 ticks (constante fixa)
- **Método `getUseAnimation`** (line ~19): retorna UseAnim.BOW (animação de arco)
- **Método `releaseUsing`** (line ~24): dispara efeito de petrificação baseado no raycast do olhar; aplica cooldown configurado via IafCommonConfig.tools.gorgonHeadCooldown
- **Método `use`** (line ~227): inicia o uso do item chamando Player.startUsingItem; define componente ACTIVE via IafDataComponents.ACTIVE
- **Método `onUseTick`** (line ~250): return imediato (no-op)
- **Método `appendHoverText`** (line ~254): mostra tradução item.iceandfire.legendary_weapon.desc (apenas uma linha, GRAY)
- **Método `lambda$releaseUsing$0`** (line ~271): predicate de filtro para entidades petrificáveis

## Parâmetros e fórmulas exatos
- **Duração de uso**: 72000 ticks (1 hora) via getUseDuration
- **Custo**: não aplicável diretamente; cooldown via config após uso
- **Alvo**: entidades vivas (LivingEntity) no alcance do gaze raycast (32.0d blocks)
- **Forma**: raycast gaze (32.0d range) aplicando petrificação
- **Efeito principal**: petrificação via StoneStatueEntity.buildStatueEntity (conversão em estátua)
- **Efeito secundário**: som TURN_STONE; cooldown configurado via IafCommonConfig.tools.gorgonHeadCooldown
- **Cooldown**: configurado via IafCommonConfig.tools.gorgonHeadCooldown (valor inteiro em ticks)
- **Durabilidade do item**: 1 (definido no construtor)
- **Range do gaze**: 32.0d blocks (ldc2_w double 32.0d no releaseUsing)
- **Dano gorgon**: float 2.1474836E9f via IafDamageTypes.causeGorgonDamage aplicado a Players

## Grafo técnico e consumidores
- **Classes**: `com.iafenvoy.iceandfire.item.GorgonHeadItem`, `com.iafenvoy.iceandfire.entity.StoneStatueEntity`, `com.iafenvoy.iceandfire.entity.util.BlacklistedFromStatues`, `com.iafenvoy.iceandfire.registry.tag.IafEntityTags`, `net.minecraft.world.entity.player.Player`, `net.minecraft.world.item.ItemStack`, `com.iafenvoy.iceandfire.registry.IafSounds`, `com.iafenvoy.iceandfire.registry.IafDamageTypes`, `com.iafenvoy.iceandfire.config.IafCommonConfig`, `net.minecraft.world.item.ItemCooldowns`
- **Métodos**: `use`, `releaseUsing`, `getUseDuration`, `getUseAnimation`, `appendHoverText`, `onUseTick`, `lambda$releaseUsing$0`
- **Registries**: `IafSounds.TURN_STONE`, `IafDataComponents.ACTIVE`, `IafDamageTypes.causeGorgonDamage`, `IafEntityTags.IMMUNE_TO_GORGON_STONE`, `IafCommonConfig.tools.gorgonHeadCooldown`
- **Chamadas**: `startUsingItem`, `getUseDuration`, `getUseAnimation`, `finishUsingItem`, `releaseUsing`, `setCooldown`, `StoneStatueEntity.buildStatueEntity`
- **Offsets** (linhas no bytecode javap):
  - `use` (linha 227)
  - `releaseUsing` (linha 24)
  - `appendHoverText` (linha 254)
  - `lambda$releaseUsing$0` (linha 271)
- **Hash**: SHA-1 `4a880074fd19c3d506c122349b7138a239598317` (JAR)
- **Limites**:
  - `use` verifica componente ACTIVE antes de prosseguir (linha 233)
  - `releaseUsing` verifica isClientSide antes de aplicar petrificação (linha 168)
  - `lambda$releaseUsing$0` verifica BlacklistedFromStatues.canBeTurnedToStone (linha 287)
  - `appendHoverText` mostra 1 string traduzível (linhas 263-267)
  - Players recebem dano gorgon antes de petrificação (linhas 293-305)

## Autoria, estado e persistência
- **Owner/Caster**: Jogador (player)
- **Target**: entidades vivas (LivingEntity) no alcance do gaze
- **Atribuição**: petrificação via StoneStatueEntity.buildStatueEntity
- **Sincronização**: component ACTIVE sync via registries; cooldown sync server-side quando isClientSide for false
- **Lifecycle**: ativação no uso da cabeça (até releaseUsing); cooldown de gorgonHeadCooldown ticks após uso

## Interoperabilidade e design de perks
- **Parâmetros alteráveis**:
  - `gorgonHeadCooldown` - configuração Jupiter gate; pode ser modificado por perks
  - Alcance do gaze (32.0d) - configurável via IafCommonConfig
  - Efeito de petrificação - parâmetros de configuração
- **Pontos de extensão**:
  - `IafDataComponents.ACTIVE` - hooks para estender tracking de uso
  - `IafCommonConfig.tools` - hooks para estender params config
  - `IafEntityTags.IMMUNE_TO_GORGON_STONE` - hooks para estender tags de imunidade
- **Riscos**:
  - `isClientSide` pode causar desyncs em multiplayer
  - Configuração ausente/ambígua fall-closed per rules
  - `lambda$releaseUsing$0` predicate pode filtrar entidades incorretamente

## Validação e pendências
- **Evidências reproduzíveis**:
  - `javap -p -c -classpath` do JAR `IceAndFireCE-2.2.2-1.21.1-neoforge.jar`
  - `GorgonHeadItem.javap.txt` (scratch/evidence/iaf-222/)
  - SHA-1 do JAR: `4a880074fd19c3d506c122349b7138a239598317`
- **Limitações**:
  - Não há validação de cooldown externa
  - `isClientSide` pode causar desyncs em multiplayer
  - Configuração de cooldown depende de IafCommonConfig presença
- **Próximos passos**:
  - Localizar configuração Jupiter específica para gorgon head cooldown
  - Confirmar se há efeitos de petrificação em outros providers
  - Validar se gorgon head config params têm limites racionais

## Referências
- `GorgonHeadItem.javap.txt` (scratch/evidence/iaf-222/)
- SHA-1 do JAR: `4a880074fd19c3d506c122349b7138a239598317`
- `IafSounds.TURN_STONE` registry
- `IafDataComponents.ACTIVE` registry
- `IafDamageTypes.causeGorgonDamage` registry
- `IafEntityTags.IMMUNE_TO_GORGON_STONE` tag registry
- `IafCommonConfig.tools.gorgonHeadCooldown` config entry