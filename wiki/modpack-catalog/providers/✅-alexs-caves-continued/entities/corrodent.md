# Corrodent

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático N2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

`alexscaves:corrodent` (`CorrodentEntity extends Monster`), MONSTER, 0.9 × 0.9, ovo `alexscaves:spawn_egg_corrodent`. Implementa `ICustomCollisions`, `IAnimatedEntity`, `CullingBoundsEntity` e `ACMultipartOwner` (multipart: cabeça + cauda `CorrodentTailEntity`). Ver [registro de criaturas](../EXACT-ENTITY-REGISTRY-1.0.10.md). Artefato: `alexscaves-1.0.10-neoforge+1.21.1.jar` (CurseForge 1645389, arquivo 8856293; 75.279.314 bytes; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`). Classe `f337f8f0433783e4606d60d0b690adcd5e6069c6f691924eb09dcf8ef106c58d` (idêntica ao 1.1.3; comparação `equal`).

## 2. Ativação, causalidade e condições

- Surgimento natural: `checkMonsterSpawnRules`; `RegisterSpawnPlacements` CORRODENT em `ON_GROUND`/`MOTION_BLOCKING_NO_LEAVES` com `checkCorrodentSpawnRules`. No bioma `forlorn_hollows`: spawner `minCount 3`, `maxCount 4`, `weight 90`, `charge 0.4`, `energy_budget 0.1`.
- Goals (ordem de prioridade): `FloatGoal` (0), `CorrodentFearLightGoal` (1), `CorrodentAttackGoal` (2), `CorrodentDigRandomlyGoal` (2), `RandomStrollGoal` (7, speed 1.0, 20 s), `LookAtPlayerGoal` (8, Player, 15.0 f), `RandomLookAroundGoal` (9). Objetivos de alvo: `HurtByTargetGoal` (1), `MobTarget3DGoal` (2, Player, 0).
- Gatilho de escavação: o `CorrodentAttackGoal` só entra em estado de escavação (`burrowing`) quando o alvo está vivo, `fleeLightFor ≤ 0`, no chão, dentro de `bbWidth`+1 do alvo e em alcance de `canReach`; então fixa `burrowCheckTime`/evasão e `burrowing=true` (com 1/20 de chance por tick na transição).
- Gatilho de medo de luz: `CorrodentFearLightGoal` (prioridade 1) define `fleeLightFor=50` ao detectar luz forte acima, fazendo o corrodent fugir e desistir da escavação (`burrowing=false`, `evadeFor=0`).
- Atributos: `MOVEMENT_SPEED 0.25`, `MAX_HEALTH 16.0`, `ARMOR 2.0`, `ATTACK_DAMAGE 3.0`.

## 3. Efeitos primários e secundários

- `tick()`: `digProgress`/`fearProgress` rampa 0↔5 f (passo 1 f). Ao interromper a escavação a partir de `digProgress == 5` toca `CORRODENT_DIG_STOP` e reverte. Na transição terra→escavação, `digPitch` vai a 90°; `timeDigging > 40` libera (sai do estado). Movimento de escavação: deslocamento em Y `+0.35d` ou vertical `0.1`/−0.08; transmissão `entity event 77`; partículas de escavação no cliente via `ACCompat.addParticleForced` (`BLOCK`, 4×0.75^n de offset); luz da superfície acima via `calculateLightAbovePosition`. Durante a escavação, ignora dano de queda e sons de passo, e fica sem gravidade.
- `getCorrosionAmount`: `10 − dist²` se o bloco estiver a `dist ≤ 10` e for `canDig` e ar/substituível; senão `−1`.
- `canDigBlock` = `ACTagRegistry.CORRODENT_BLOCKS_DIGGING` OU (fluido vazio E `canOcclude`).
- `calculateFallDamage` = dano vanilla − 5. `isInvulnerableTo` `IN_WALL` = true (pode atravessar blocos por corrosão).
- A cauda (multipart) segue a cabeça com `trailTransformations` (buffer circular de 64).
- Sons: `CORRODENT_IDLE`, `CORRODENT_HURT`, `CORRODENT_DEATH`, `CORRODENT_DIG_STOP`. Animação: `ANIMATION_BITE` (15 ticks).

## 4. Parâmetros e fórmulas

- Atributos: `MOVEMENT_SPEED 0.25`, `MAX_HEALTH 16.0`, `ARMOR 2.0`, `ATTACK_DAMAGE 3.0` (fábrica `lambda$static$57`, offset 684).
- `getCorrosionAmount`: `10 − d²` para `d ≤ 10` com `canDigBlock` e ar/substituível, senão −1.
- `calculateFallDamage`: `vanilla − 5`. `fleeLightFor`/`timeDigging` iniciados em 0 no construtor; `burrowing`/`burrowCheckTime`/`evadeFor` no `CorrodentAttackGoal`; `evadeFor` recebe `60 + random(40)`.
- Dados sincronizados: `DIGGING` (bool), `AFRAID` (bool), `DIG_PITCH` (float).
- Classes internas e auxiliares:
  - `DiggingMoveControl` (estende `MoveControl`): velocidade `1.0` se `timeDigging ≥ 40`, senão `0.25`; `isWalkable` sempre true.
  - `DiggingNodeEvaluator` (estende `FlyNodeEvaluator`): `BLOCKED` para LAVA/OPEN/WATER/WATER_BORDER/DANGER_OTHER/DAMAGE_FIRE/DANGER_POWDER_SNOW; `WALKABLE` se `isSafeDig` e `y ≥ minBuild`.
  - `Navigator` (estende `FlyingPathNavigation(0.8 f, 10.0 f)`): `isStableDestination` = bloco vazio OU `isSafeDig`.
- Loot: `corrodent_teeth` 0–1 + `coarse_dirt` 0–2, ambos com `looting` 0–1.
- Avanço: `defeat_corrodent` (pai `discover_forlorn_hollows`, ícone `corrodent_teeth`, critério `player_killed_entity` `alexscaves:corrodent`).

## 5. Grafo técnico

- `CorrodentEntity` → multipart (`isMultipartEntity=true`, `getParts` retorna `allParts`; `setId` → `acAssignPartIds`; `trailTransformations` anel 64) → `CorrodentTailEntity`.
- `CorrodentAttackGoal` → `canUse` (alvo vivo E `fleeLightFor≤0`) → `tick()` (escavação/ataque/evasão) → sons `CORRODENT_*`, evento 77, partículas `BLOCK`.
- `CorrodentFearLightGoal` (prio 1) → `fleeLightFor=50` → inibe escavação.
- Navegação: `Navigator` + `DiggingMoveControl` + `DiggingNodeEvaluator` + `switchNavigator()`.
- Spawn: `checkMonsterSpawnRules` + `checkCorrodentSpawnRules`; bioma `forlorn_hollows`.
- Tags: `forsaken_ignores`, `moth_dust_enrages`.
- Paridade 1.1.3 (todas IDENTICAL): `CorrodentEntity` `f337f8f0...`, `CorrodentEntity$DiggingMoveControl` `fe0a82eb...`, `CorrodentEntity$DiggingNodeEvaluator` `f48c08f1...`, `CorrodentEntity$Navigator` `746ef430...`, `CorrodentAttackGoal` `bb22fcc6...`, `CorrodentDigRandomlyGoal` `d24d0fcf...`, `CorrodentFearLightGoal` `72e57df6...`, `MobTarget3DGoal` `8a11ca3c...`.

## 6. Autoria, estado e persistência

- Registro: `ACEntityRegistry` (`lambda$static$57`, `sized 0.9×0.9`; ovo offset 4058). Classe `f337f8f0...` = 1.1.3 (comparação `equal`). Estados persistidos via `SynchedEntityData` (DIGGING, AFRAID, DIG_PITCH). `NO_MUTATION`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`.

## 7. Interoperabilidade e pontos para perks

- Bloco de corrosão: `ACTagRegistry.CORRODENT_BLOCKS_DIGGING` — ponto de perk para interação com blocos/tags.
- Medo de luz: `fleeLightFor` e `CorrodentFearLightGoal` — ponto para perks de luz/cegueira.
- Escavação/evasão: `burrowing`, `evadeFor`, `timeDigging`, `digProgress` — pontos para perks de combate/ataque.
- Multipart + evento 77 + partículas `BLOCK` — pontos para percepção visual e física.
- Sons `CORRODENT_IDLE/HURT/DEATH/DIG_STOP` — pontos para perks de áudio/redução.
- Dados sincronizados `DIGGING`/`AFRAID`/`DIG_PITCH` — pontos para leitura em runtime.

## 8. Validação e pendências

- Nomes de classes/sons/goals verificados em `trace-batch1.txt` (fail-closed). Contrato N2 no escopo declarado: ✅. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`. Sem pendência técnica material para o contrato estático.
