# Caramel Cube

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático N2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

`alexscaves:caramel_cube` (`CaramelCubeEntity extends Monster`), MONSTER, 0.8 × 0.8 (tamanho pequeno fixo; fábrica `lambda$static$71`), ovo `alexscaves:spawn_egg_caramel_cube`. Ver [registro de criaturas](../EXACT-ENTITY-REGISTRY-1.0.10.md). Artefato: `alexscaves-1.0.10-neoforge+1.21.1.jar` (CurseForge 1645389, arquivo 8856293; 75.279.314 bytes; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`). Classe `8b2d804f4526ed380c0378077f22aad6ece1442aec6bb0ee7bb752090644e914` (idêntica ao 1.1.3; comparação `equal`).

## 2. Ativação, causalidade e condições

- Surgimento natural: `checkMonsterSpawnRules` (não há `RegisterSpawnPlacements` próprio; o spawn usa as regras padrão de `Monster`). No bioma `candy_cavity`: `minCount 2`, `maxCount 3`, `weight 40`, `charge 0.9`, `energy_budget 0.15`.
- Goals (ordem de prioridade): `FloatGoal` (1), `AttackGoal` (2), `RandomDirectionGoal` (3), `KeepOnJumpingGoal` (4). Objetivos de alvo: `NearestAttackableTargetGoal` Player (1, 10 blocos, `minVertical 1`, `maxVertical 0`, filtro `dy ≤ 4`), `NearestAttackableTargetGoal` Husk (3).
- Gatilho de ataque: o `AttackGoal` exige `HAS_JUMPED` e `onGround`, com alcance `bbWidth + 0.25` e cooldown 5 ticks; ao atacar toca `CARAMEL_CUBE_ATTACK`.
- Posse pela `LicowitchEntity`: `POSSESSOR_LICOWITCH_ID` (default −1); quando possuído, `shouldDropLoot=false` e `canAttack=false` contra amigáveis da licowitch.
- Atributos base: `MOVEMENT_SPEED 0.25`, `MAX_HEALTH 4.0`, `ATTACK_DAMAGE 2.0`.

## 3. Efeitos primários e secundários

- `finalizeSpawn`: `nextInt(3)+1` → `setSlimeSize` (clamp 0–2); tamanhos fixos `SMALL 0.8` / `MEDIUM 1.5` / `LARGE 3.5`.
- `getJumpPower`: 0.3 f (tamanho 2), 0.1 f (tamanho 1), senão 0. Partícula `CARAMEL_DROP` em +0.15 Y.
- `calculateFallDamage`: vanilla − 5.
- Ao morrer: divide-se em 2 (tamanho pequeno) ou 2–3 (tamanhos maiores) filhos de tamanho −1.
- Ao levar dano: `spawnMeltedCaramel` gera `size+1` entidades `MELTED_CARAMEL` (despawn `40·(size+1)` ticks, via `ACCompat.createEntity` + `addFreshEntity`).
- Sons de dano/morte/pulo: `getSquishSound` (`CARAMEL_CUBE_SMALL` se `size < 2`, senão `CARAMEL_CUBE_BIG`); som de ataque: `CARAMEL_CUBE_ATTACK`.
- XP: 2. Efeito `HUNGER` permitido.

## 4. Parâmetros e fórmulas

- Atributos escalados por tamanho: `MAX_HEALTH = 4 + 2·size`, `MOVEMENT_SPEED = 0.25 + 0.1·size`, `ATTACK_DAMAGE = 2 + 2·size`; dimensões fixas por tamanho (`SMALL 0.8` / `MEDIUM 1.5` / `LARGE 3.5`).
- `getJumpPower`: 0.3 f (2), 0.1 f (1), senão 0.
- `calculateFallDamage`: vanilla − 5.
- Dados sincronizados: `SIZE` (int), `WANTS_TO_JUMP` (bool), `HAS_JUMPED` (bool), `POSSESSOR_LICOWITCH_ID` (int, default −1).
- Loot: `alexscaves:caramel` 0–2 + `looting` 0–1.
- Classes internas: `AttackGoal` (cooldown 5, alcance `bbWidth+0.25`), `FloatGoal`, `RandomDirectionGoal`, `KeepOnJumpingGoal`, `MoveHelper`.

## 5. Grafo técnico

- `CaramelCubeEntity` → `finalizeSpawn  → `setSlimeSize` → atributos/dimensões/jump/sound.
- `AttackGoal` → `HAS_JUMPED` + `onGround` → `CARAMEL_CUBE_ATTACK` (ataque).
- Dano → `spawnMeltedCaramel` → `MELTED_CARAMEL` (derretidos).
- Morte → divisão em filhos (`size−1`).
- Spawn: bioma `candy_cavity`; ovo `alexscaves:spawn_egg_caramel_cube`.
- Tag: `candy_mobs` (não quebra açúcar ao andar).
- Paridade 1.1.3 (todas IDENTICAL): `CaramelCubeEntity` `8b2d804f...`, `CaramelCubeEntity$AttackGoal` `90ad800c...`, `CaramelCubeEntity$FloatGoal` `5cd35782...`, `CaramelCubeEntity$KeepOnJumpingGoal` `dd35bc28...`, `CaramelCubeEntity$MoveHelper` `7e900092...`, `CaramelCubeEntity$RandomDirectionGoal` `784f9133...`.

## 6. Autoria, estado e persistência

- Registro: `ACEntityRegistry` (`lambda$static$71`; ovo offset 4200). Classe `8b2d804f...` = 1.1.3 (comparação `equal`). Estados persistidos via `SynchedEntityData` (SIZE, WANTS_TO_JUMP, HAS_JUMPED, POSSESSOR_LICOWITCH_ID). `NO_MUTATION`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`.

## 7. Interoperabilidade e pontos para perks

- Posse pela licowitch: `POSSESSOR_LICOWITCH_ID` — ponto de perk para mecânica de possessão/criatura companheira.
- Divisão em filhos e derretidos (`MELTED_CARAMEL`) — ponto para perks de morte/dano.
- `SIZE`/`WANTS_TO_JUMP`/`HAS_JUMPED` — pontos de leitura em runtime.
- Loot `alexscaves:caramel` — ponto para perks de loot.
- Tag `candy_mobs` — ponto para perks de interação com açúcar.

## 8. Validação e pendências

- Nomes de classes/sons/goals verificados em `trace-batch1.txt` (fail-closed). Contrato N2 no escopo declarado: ✅. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`. Sem pendência técnica material para o contrato estático.
