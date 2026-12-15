# Undying Tentacle — Ghost Tentacle Summon

- Estado: `COUNTED_EXACT` / contrato estático nível 2 (SHA-exato).

## 1) Identidade e proveniência
- Provider: **Bosses'Rise** (`block_factorys_bosses`), versão `2.1.2`, MC 1.21.1 / NeoForge.
- JAR SHA-1 `249a5f2ba43fd341d4a2831691c154d92aa5a12d`; SHA-256 `9e230bd509e7aeb3af4c08125db0340734c0179d83483649a16e45c0ea085e8c`.
- Owner item: `block_factorys_bosses:undying_tentacle` (`UndyingTentacleItem`).
- Tipo: ação de summon por uso secundário carregado.
- Descrição funcional: carrega e invoca até 4 Ghost Tentacles (N/E/S/W) com owner do jogador.

## 2) Ativação, causalidade e condições
- `use` com secondary use: startUsingItem, triggerAnim `summon_start`, server-side animação player `ATTACK_AND_HOLD` e som `UNDYING_TENTACLE_CHARGING`.
- `finishUsingItem` (duração 40): triggerAnim `summon_end`. Se `ServerPlayer`, tenta `spawnGhost` para NORTH/EAST/SOUTH/WEST.
- Se nenhum spawn: cooldown 10 e retorna. Se sucesso: swing, cooldown 40, animação LAND (12 ticks), som `UNDYING_TENTACLE_SMASH_GROUND`, knockup de entidades próximas (AABB inflate 3.0; se distância < 3.0 adiciona +3.0 Y ao deltaMovement).
- `spawnGhost`: posição 3.0 blocos na direção; verifica `noBlockCollision` para AABB de `GhostTentacleEntity`; se colide retorna false. Cria entidade, seta owner UUID, moveTo, addFreshEntity, triggerAnim spawn, `skipDropExperience()`, true.
- `releaseUsing`: triggerAnim `summon_end`; se ServerPlayer cooldown 40 e animação SPIKE_THROW (9 ticks).

## 3) Efeitos primários e secundários
- Primário: invocação de `GhostTentacleEntity`(s) com owner UUID.
- Secundários: sons (charging/smash ground), animações (summon_start/end/spawn/LAND/SPIKE_THROW), cooldown 40/10, knockup próximo.

## 4) Parâmetros e fórmulas exatos
- Duração de carga: 40 ticks.
- Distância de spawn: 3.0 blocos por direção cardinal.
- Tentativas: 4 direções (N,E,S,W).
- Cooldown: 40 ticks (sucesso/release), 10 ticks (falha total).
- AABB knockup: inflate 3.0. Condição: distância < 3.0f => deltaMovement.y += 3.0.

## 5) Grafo técnico e consumidores
- Classe: `UndyingTentacleItem`.
- Métodos: `use`, `finishUsingItem`, `releaseUsing`, `spawnGhost`, `playSound`.
- Entidade: `GhostTentacleEntity` (owner UUID).
- Sons: `UNDYING_TENTACLE_CHARGING`, `UNDYING_TENTACLE_SMASH_GROUND`.

## 6) Autoria, estado e persistência
- Owner UUID setado na entidade summon. Persistência/vida da entidade é do provider/entity system.

## 7) Interoperabilidade e design de perks
- Superfície observável: 4 direções, distância 3.0, cooldowns 40/10, AABB 3.0, knockup +3.0Y.
- Sem hook público verificado. Risco: summons/ownership afetam combate e IA.

## 8) Validação e pendências
- Evidência: `javap -classpath ... -private -c -s net.unusual.block_factorys_bosses.item.UndyingTentacleItem` no JAR SHA-1 exato.
- Limites: AI/vida/dano da `GhostTentacleEntity` NÃO VERIFICADO; QA físico ausente.
