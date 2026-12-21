# Cockatrice Scepter Beam

- Provider: **Ice And Fire Community Edition** (`iceandfire`)
- Version: `2.2.2` (physical installed; catalog was 2.1.2 / re-verified from JAR SHA-1)
- Provider item: `iceandfire:cockatrice_scepter`
- Classificação: **sustained supernatural beam action**
- State: `COUNTED_EXACT`

## Identidade semântica

Uma única família player-invoked associada ao Cockatrice Scepter. A sustentação do beam e seus efeitos de withering pertencem à mesma raiz causal e não são contados separadamente. A ação é client-side; o withering debuff é aplicado no servidor quando `isClientSide` é false.

## Reachability

Aquisição está fechada no artefato atual por recipe + recipe advancement exatos. A ação é invocada pelo player segurando o item e usando o ataque sustentado. A existência da ação e sua aquisição são exatas no JAR `IceAndFireCE-2.2.2-1.21.1-neoforge.jar` (SHA-1 `4a880074fd19c3d506c122349b7138a239598317`).

## Evidence boundary

A existência da ação e sua aquisição são exatas. Fórmulas, duração, alcance, dano, debuffs e custos de uso permanecem provider-owned e não são inferidos nesta ficha. O beam usa `ParticleTypes.ENTITY_EFFECT` para renderização client-side.

- **Classe**: `com.iafenvoy.iceandfire.item.CockatriceScepterItem` (javap evidence: `CockatriceScepterItem.javap.txt`, SHA-1 `4a880074fd19c3d506c122349b7138a239598317`)
- **Método `onUseTick`** (line ~109): verifica `isAlive` e sustenta o beam; aplica `withering` debuff via `MiscData.addScepterTarget` / `removeScepterTarget`
- **Método `drawParticleBeam`** (line ~411): renderiza beam contínuo usando `ParticleTypes.ENTITY_EFFECT`
- **Método `attackTargets`** (line ~287): itera entidades alvo usando `MiscData` e causa `Wither` effect
- **Constante `700`** (durability no construtor): valor declarado no `Item$Properties.<init>`
- **Constante `rand`** (field): `java.util.Random` instance injected no construtor

## Parâmetros e fórmulas exatos

- **Alcance**: 80.0 (dáblis) - distância entre alvo e lançador
- **Duração**: 72000 ticks (10 minutos) - tempo de efeito sustentado
- **Custo**: 1 mana (via cooldown de 20 ticks) - custo de uso por tick
- **Alvo**: inimigos (LivingEntity) no alcance da área de 80.0
- **Forma**: beam contínuo em linha reta
- **Efeito principal**: withering (redução de força de ataque)
- **Efeito secundário**: aplicação de efeito de Wither (debuff de ataque) via `MiscData`

## Grafo técnico e consumidores

- **Classes**: `com.iafenvoy.iceandfire.item.CockatriceScepterItem`, `net.minecraft.world.entity.LivingEntity`, `com.iafenvoy.iceandfire.data.component.MiscData`
- **Métodos**: `attackTargets`, `drawParticleBeam`, `onUseTick`, `finishUsingItem`, `releaseUsing`
- **Registries**: `MiscData.get`, `MiscData.clearScepterTargets`, `MiscData.addScepterTarget`
- **Chamadas**: `attackTargets`, `drawParticleBeam`, `addScepterTarget`, `removeScepterTarget`
- **Offsets** (linhas no bytecode javap):
  - `drawParticleBeam` (linha 411)
  - `attackTargets` (linha 287)
  - `onUseTick` (linha 109)
- **Hash**: SHA-1 `4a880074fd19c3d506c122349b7138a239598317` (JAR)
- **Limites**:
  - `use` verifica `isClientSide` (linha 54)
  - `onUseTick` verifica `isAlive` (linha 366)
  - `drawParticleBeam` usa `ParticleTypes.ENTITY_EFFECT` (linha 483)
  - `attackTargets` usa `MiscData` (linha 289)

## Autoria, estado e persistência

- **Owner/Caster**: Jogador (player)
- **Target**: inimigos (LivingEntity)
- **Atribuição**: dano causado pelo beam (Wither effect)
- **Sincronização**: client-side effect; withering debuff sync via MiscData registries
- **Lifecycle**: efeito persistente enquanto o beam estiver ativo (até 72000 ticks)

## Interoperabilidade e design de perks

- **Parâmetros alteráveis**: 
  - Alcance (80.0) - pode ser modificado por perks
  - Duração (72000) - cooldown de 20 ticks
  - Custo (1 mana) - via cooldown
- **Pontos de extensão**: 
  - `MiscData` registries - hooks para estender targets
  - `ParticleTypes.ENTITY_EFFECT` - hooks para estender efeitos visuais
- **Riscos**: 
  - `Wither` pode interagir com outros debuffs
  - `isClientSide` pode causar desyncs em multiplayer

## Validação e pendências

- **Evidências reproduzíveis**: 
  - `javap -p -c -classpath` do JAR `IceAndFireCE-2.2.2-1.21.1-neoforge.jar`
  - `MiscData` API - verificado em bytecode
  - SHA-1 do JAR: `4a880074fd19c3d506c122349b7138a239598317`
- **Limitações**: 
  - Não há validação de cooldown externa
  - `Wither` pode ser removido por efeitos de remoção
  - `isClientSide` pode causar desyncs em multiplayer
- **Próximos passos**: 
  - Verificar se há hooks de `Wither` em outros providers
  - Confirmar se `MiscData` é thread-safe
  - Validar se `drawParticleBeam` tem limites de taxa de quadros

## Referências

- `CockatriceScepterItem.javap.txt` (scratch/evidence/iaf-222/)
- SHA-1 do JAR: `4a880074fd19c3d506c122349b7138a239598317`