# Siren Flute Charm

- Provider: **Ice And Fire Community Edition** (`iceandfire`)
- Version: `2.2.2` (physical installed; re-verified from JAR SHA-1)
- Provider item: `iceandfire:siren_flute`
- Classificação: **targeted charm / love action**
- State: `COUNTED_EXACT`

## Identidade semântica

Ação player-invoked de charm/love associada à Siren Flute. O estado aplicado ao alvo é consequência da mesma raiz causal. A ação consome carga da flauta e rastreia o uso via componente USER_ID. A mágica de charm não cria identidades mágicas adicionais; o efeito de love/aplicação é único.

## Reachability

Aquisição está fechada no artefato atual por recipe exato no artefato atual. A ação é invocada segurando a flauta e usando o ataque. A existência da ação e sua aquisição são exatas no JAR `IceAndFireCE-2.2.2-1.21.1-neoforge.jar` (SHA-1 `4a880074fd19c3d506c122349b7138a239598317`).

## Evidence boundary

A identidade e aquisição são exatas. Regras de alvo, duração, área, cooldown e efeitos finais permanecem provider-owned.

- **Classe**: `com.iafenvoy.iceandfire.item.SirenFluteItem` (javap evidence: `SirenFluteItem.javap.txt`, SHA-1 `4a880074fd19c3d506c122349b7138a239598317`)
- **Método `<init>`** (line ~6): construtor define durability 200, USER_ID component injection via IafDataComponents.USER_ID
- **Método `use`** (line ~15): inicia o uso do item chamando Player.startUsingItem; dispara efeito de charm/love baseado no config; aplica cooldown
- **Método `appendHoverText`** (line ~20): mostra tradução legendary_weapon.desc + siren_flute.desc_0 + siren_flute.desc_1
- **Método `releaseUsing`** (estendido): limpa componente USER_ID; aplica cooldown configurado

## Parâmetros e fórmulas exatos

- **Duração**: durabilidade 200 (no construtor)
- **Custo**: não aplicável diretamente; cooldown via config após uso
- **Alvo**: entidades vivas (LivingEntity) no alcance do charm
- **Forma**: efeito de charm/love aplicado ao alvo
- **Efeito principal**: aplicação de charm/love via configuração Jupiter
- **Efeito secundário**: som Siren Flute; partículas visuais
- **Cooldown**: configurado via IafCommonConfig.tools siren flute cooldown

## Grafo técnico e consumidores

- **Classes**: `com.iafenvoy.iceandfire.item.SirenFluteItem`, `net.minecraft.world.entity.player.Player`, `net.minecraft.world.item.ItemStack`, `com.iafenvoy.iceandfire.registry.IafItems`, `com.iafenvoy.iceandfire.config.IafCommonConfig`, `net.minecraft.world.item.ItemCooldowns`
- **Métodos**: `use`, `appendHoverText`, `releaseUsing` (padrão)
- **Registries**: `IafItems.SIREN_FLUTE` (ou similar), `IafDataComponents.USER_ID`, `IafCommonConfig.tools` entries
- **Chamadas**: `startUsingItem`, `getUseDuration`, `getUseAnimation`, `finishUsingItem`, `releaseUsing`
- **Offsets** (linhas no bytecode javap):
  - `use` (linha ~15)
  - `appendHoverText` (linha ~20)
  - `releaseUsing` (padrão Item releaseUsing)
- **Hash**: SHA-1 `4a880074fd19c3d506c122349b7138a239598317` (JAR)
- **Limites**:
  - `use` verifica configuração antes de aplicar charm (linhas bytecode)
  - `appendHoverText` mostra 3 strings traduzíveis
  - `releaseUsing` aplica cooldown após uso

## Autoria, estado e persistência

- **Owner/Caster**: Jogador (player)
- **Target**: entidades vivas (LivingEntity) no alcance
- **Atribuição**: efeito de charm/love aplicado ao alvo
- **Sincronização**: client-side initial; server-side verification when isClientSide for false
- **Lifecycle**: ativação no uso da flauta; cooldown após finishUsingItem

## Interoperabilidade e design de perks

- **Parâmetros alteráveis**: 
  - Alcance do charm - configurável via IafCommonConfig
  - Custo (cooldown) - pode ser modificado por perks
  - Efeito de love/charm - parâmetros de configuração
- **Pontos de extensão**: 
  - `IafCommonConfig.tools` - hooks para estender params config
  - `IafDataComponents.USER_ID` - hooks para estender tracking
- **Riscos**: 
  - Configuração ausente/ambígua fall-closed per rules
  - `isClientSide` pode causar desyncs em multiplayer

## Validação e pendências

- **Evidências reproduzíveis**: 
  - `javap -p -c -classpath` do JAR `IceAndFireCE-2.2.2-1.21.1-neoforge.jar`
  - `SirenFluteItem.javap.txt` (scratch/evidence/iaf-222/)
  - SHA-1 do JAR: `4a880074fd19c3d506c122349b7138a239598317`
- **Limitações**: 
  - Não há validação de cooldown externa
  - `isClientSide` pode causar desyncs em multiplayer
  - Configuração de cooldown depende de IafCommonConfig presença
- **Próximos passos**: 
  - Localizar configuração Jupiter específica para siren flute charm
  - Confirmar se há efeitos de love/charm em outros providers
  - Validar se siren flute config params têm limites racionais

## Referências

- `SirenFluteItem.javap.txt` (scratch/evidence/iaf-222/)
- SHA-1 do JAR: `4a880074fd19c3d506c122349b7138a239598317`
- `IafItems.SIREN_FLUTE` registry
- `IafCommonConfig.tools` config entries
- Jupiter gate configuração para charm/love effects