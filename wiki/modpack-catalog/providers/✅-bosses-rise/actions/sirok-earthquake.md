# Sirok Gauntlet — Earthquake

- Estado: `COUNTED_EXACT` / contrato estático nível 2 (SHA-exato).

## 1) Identidade e proveniência
- Provider: **Bosses'Rise** (`block_factorys_bosses`), versão `2.1.2`, MC 1.21.1 / NeoForge javafml [4,).
- JAR: `block_factorys_bosses-2.1.2-neo-1.21.1.jar`, SHA-1 `249a5f2ba43fd341d4a2831691c154d92aa5a12d`, SHA-256 `9e230bd509e7aeb3af4c08125db0340734c0179d83483649a16e45c0ea085e8c`.
- Owner item: `block_factorys_bosses:sandworm_gauntlet` (`net.unusual.block_factorys_bosses.item.SandwormGauntletItem`).
- Tipo: modo selecionado por uso em bloco + hold tick action.
- Descrição funcional: seleciona modo `earthquake` (crouch+face UP) e, durante hold, gera colunas de areia periódicas.

## 2) Ativação, causalidade e condições
- Seleção de modo: `onItemUseFirst(ItemStack, UseOnContext)` — se player != null, crouching e face == `Direction.UP`, chama `OperationMode.set(stack,"earthquake")` e retorna PASS.
- `use`: default mode `poison_barrage` quando null; se `earthquake` chama `onEarthquakeStart(stack)`; inicia uso (CONSUME).
- `onEarthquakeStart`: aplica `DataComponents.ATTRIBUTE_MODIFIERS` com MOVEMENT_SPEED e JUMP_STRENGTH `ADD_VALUE -Infinityd` (key `ATTRIBUTE_KEY_FREEZE`, slot ANY).
- `onUseTick`: só servidor (`ServerLevel`); se modo earthquake chama `onUseTickWithEarthquake`.
- `onUseTickWithEarthquake`: `useTick = getUseDuration-remaining`; `elapsed = useTick-30`; retorna se elapsed < 0 ou `elapsed % 20 != 0`. Custa `hurtAndBreak(10, serverLevel, living, consumer)`. Busca `LivingEntity` em `AABB.ofSize(position,28.0,8.0,28.0)` excluindo self; escolhe até 4 posições (alvos aleatórios + preenchimento aleatório raio 3..14, ângulo 2*pi). Para cada: `SandColumnEntity.spawnSandColumn(serverLevel, pos, 0, living)`.
- `releaseUsing`/`endUse`: limpa OperationMode e remove modificadores freeze.

## 3) Efeitos primários e secundários
- Primário: invocação periódica de `SandColumnEntity` (colunas de areia/terremoto).
- Secundários: imobilização do usuário (-Infinity MOVEMENT_SPEED/JUMP_STRENGTH) durante modo; custo de durabilidade 10 por pulso.
- Cleanup: `endUse` e `onDroppedByPlayer` removem modo/modificadores.

## 4) Parâmetros e fórmulas exatos
- Delay inicial: 30 ticks. Intervalo: 20 ticks.
- Durabilidade por pulso: 10.
- AABB: 28.0 x 8.0 x 28.0.
- Máx. colunas por pulso: 4.
- Raio aleatório: `3.0 + random.nextFloat()*11.0` (3..14). Ângulo: `random.nextFloat()*6.2831855f`.
- `spawnSandColumn(serverLevel, Vec3, 0, living)`.
- Freeze: MOVEMENT_SPEED/JUMP_STRENGTH ADD_VALUE -Infinity (ATTRIBUTE_KEY_FREEZE).
- `getUseDuration()=72000`, `getUseAnimation()=BOW`.

## 5) Grafo técnico e consumidores
- Classe: `SandwormGauntletItem`.
- Métodos: `onItemUseFirst`, `use`, `onUseTick`, `onUseTickWithEarthquake`, `onEarthquakeStart`, `endUse`, `onDroppedByPlayer`.
- Calls: `OperationMode.get/set/isMode`, `ItemStack.hurtAndBreak`, `ServerLevel.getEntitiesOfClass`, `SandColumnEntity.spawnSandColumn`, `DataComponents.ATTRIBUTE_MODIFIERS`.
- Recurso: `entities/sandworm.json`.

## 6) Autoria, estado e persistência
- Owner: living passado ao `spawnSandColumn`.
- Estado: OperationMode no ItemStack; modificadores de atributo temporários no ItemStack. Sem persistência própria além do item.

## 7) Interoperabilidade e design de perks
- Superfície observável: delay 30, intervalo 20, count 4, raio 14/3, durabilidade 10, AABB 28x8x28, -Infinity.
- Sem hook público verificado; mixin em `onUseTickWithEarthquake`/`spawnSandColumn` seria ponto de intervenção.
- Risco: altera AABB/count/ownership; -Infinity imobiliza caster.

## 8) Validação e pendências
- Evidência: `javap -classpath ... -private -c -s net.unusual.block_factorys_bosses.item.SandwormGauntletItem` no JAR SHA-1 exato.
- Limites: dano/efeito interno de `SandColumnEntity` NÃO VERIFICADO; proteção de blocos/claims NÃO VERIFICADA; QA físico ausente.
