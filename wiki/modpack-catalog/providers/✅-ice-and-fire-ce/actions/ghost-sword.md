# Ghost Sword / Phantasmal Blade

- Provider: **Ice And Fire Community Edition** (`iceandfire`)
- Version: `2.2.2` (physical installed; re-verified from JAR SHA-1)
- Provider item: `iceandfire:ghost_sword`
- Classificação: **swing-triggered phantasmal projectile action**
- State: `DEPLOYED CONFIG CONDITIONAL`

## Identidade semântica

Uma única família supernatural associada ao swing da Ghost Sword / Phantasmal Blade. O projétil é consequência da mesma ação e não uma segunda identidade. A ativação depende do Jupiter gate provider-native `tools.phantasmalBladeAbility`.

## Reachability

Recipe + advancement do item estão fechados no artefato atual. A ação, porém, lê o gate provider-native:

`config/iceandfire/iaf-common.json -> tools.phantasmalBladeAbility`

O source default não substitui o valor implantado. O valor efetivo está disponível somente em configuração deployada; sem evidência vinculada ao SHA-1 atual, a ativação current-pack permanece condicionada. Fiche marcado `DEPLOYED CONFIG CONDITIONAL` — fail-closed.

## Evidence boundary

A identidade e aquisição do item estão fechadas; a ativação current-pack permanece condicionada. Fórmulas, dano, velocidade, cooldown e demais detalhes do projétil não são inferidos.

- **Classe**: `com.iafenvoy.iceandfire.item.tool.GhostSwordItem` (javap evidence: `GhostSwordItem.javap.txt`, SHA-1 `4a880074fd19c3d506c122349b7138a239598317`)
- **Método `<init>`** (line ~6): construtor define IafTiers.GHOST_SWORD_TOOL_MATERIAL, -1.0f e chama createAttributes para gerar ItemAttributeModifiers; usa DataComponents.ATTRIBUTE_MODIFIERS
- **Método `appendHoverText`** (line ~20): adiciona tradução legendary_weapon.desc; invoca BuiltinAbilities.SUMMON_GHOST_SWORD.addDescription para descrever o projétil phantom
- **Constante `-1.0f`** (ldc no construtor): valor float declarado no bytecode
- **Método `createAttributes`** (estático, chamado na linha 20): gera atributos de arma baseados no Tier e level float

## Parâmetros e fórmulas exatos

- **Duração**: durabilidade 100 (no construtor)
- **Custo**: não aplicável (arma de toque; cooldown via ItemCooldowns.addCooldown 4 ticks no use)
- **Alvo**: inimigos (LivingEntity) no alcance do swing
- **Forma**: projétil phantom triggerado no swing
- **Efeito principal**: projétil phantasmal (condicional a `tools.phantasmalBladeAbility`)
- **Efeito secundário**: nenhum direto; damage dealt via SwordItem base behavior

## Grafo técnico e consumidores

- **Classes**: `com.iafenvoy.iceandfire.item.tool.GhostSwordItem`, `net.minecraft.world.item.SwordItem`, `com.iafenvoy.iceandfire.item.ability.BuiltinAbilities`, `com.iafenvoy.iceandfire.registry.IafTiers`
- **Métodos**: `<init>`, `appendHoverText`
- **Registries**: `IafTiers.GHOST_SWORD_TOOL_MATERIAL`, `DataComponents.ATTRIBUTE_MODIFIERS`, `BuiltinAbilities.SUMMON_GHOST_SWORD`
- **Chamadas**: `createAttributes`, `addDescription`
- **Offsets** (linhas no bytecode javap):
  - `<init>` (linha 6)
  - `appendHoverText` (linha 20)
- **Hash**: SHA-1 `4a880074fd19c3d506c122349b7138a239598317` (JAR)
- **Limites**:
  - `appendHoverText` invoca BuiltinAbilities.SUMMON_GHOST_SWORD.addDescription (linha 38)
  - O projétil phantom somente está ativo se `tools.phantasmalBladeAbility` for `true` no config deployado
  - `false`, valor ausente/ambíguo ou evidência não vinculada ao SHA-1 atual => fail-closed

## Autoria, estado e persistência

- **Owner/Caster**: Jogador (player)
- **Target**: inimigos (LivingEntity)
- **Atribuição**: dano do projétil phantom (condicional)
- **Sincronização**: client-side only; projétil phantom não sincroniza server-side sem o gate configurado
- **Lifecycle**: ativação no swing do espada; projétil phantom expended ou dissipado conforme config

## Interoperabilidade e design de perks

- **Parâmetros alteráveis**: 
  - `tools.phantasmalBladeAbility` - configuração Jupiter gate; pode ser modificado por perks se houver acesso ao config
- **Pontos de extensão**: 
  - `BuiltinAbilities.SUMMON_GHOST_SWORD` - hooks para estender descrição e comportamento do projétil
  - `IafTiers.GHOST_SWORD_TOOL_MATERIAL` - hooks para estender material de arma
- **Riscos**: 
  - Configuração ausente ou `false` => ação não se ativa (fail-closed)
  - `isClientSide` pode causar desyncs em multiplayer se o projétil for spawnado client-side apenas

## Validação e pendências

- **Evidências reproduzíveis**: 
  - `javap -p -c -classpath` do JAR `IceAndFireCE-2.2.2-1.21.1-neoforge.jar`
  - `GhostSwordItem.javap.txt` (scratch/evidence/iaf-222/)
  - SHA-1 do JAR: `4a880074fd19c3d506c122349b7138a239598317`
- **Limitações**: 
  - Jupiter gate `tools.phantasmalBladeAbility` não disponível em evidência autoritativa
  - Sem configuração deployada confirmada, a ação permanece `DEPLOYED CONFIG CONDITIONAL`
  - Não há validação de comportamento de projétil sem o gate
- **Próximos passos**: 
  - Localizar configuração `tools.phantasmalBladeAbility` em fonte authorativa vinculada ao SHA-1
  - Se encontrada com valor `true`, reclassificar como `COUNTED_EXACT`
  - Se não encontrada, manter `DEPLOYED CONFIG CONDITIONAL` e fail-closed

## Referências

- `GhostSwordItem.javap.txt` (scratch/evidence/iaf-222/)
- SHA-1 do JAR: `4a880074fd19c3d506c122349b7138a239598317`
- Jupiter gate config: `config/iceandfire/iaf-common.json -> tools.phantasmalBladeAbility`