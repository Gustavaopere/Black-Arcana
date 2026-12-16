# Sirok Gauntlet — Poison Barrage

- Estado: `COUNTED_EXACT` / contrato estático nível 2 (SHA-exato).

## 1) Identidade e proveniência
- Provider: **Bosses'Rise** (`block_factorys_bosses`), versão `2.1.2`, MC 1.21.1 / NeoForge.
- JAR SHA-1 `249a5f2ba43fd341d4a2831691c154d92aa5a12d`; SHA-256 `9e230bd509e7aeb3af4c08125db0340734c0179d83483649a16e45c0ea085e8c`.
- Owner item: `block_factorys_bosses:sandworm_gauntlet` (`SandwormGauntletItem`).
- Tipo: ação carregada de release com projéteis.
- Descrição funcional: modo padrão `poison_barrage`; ao soltar, dispara rajada de projéteis de veneno.

## 2) Ativação, causalidade e condições
- `use`: default mode `poison_barrage` quando null; se poison_barrage chama `onPoisonBarrageStart`; inicia uso.
- `onPoisonBarrageStart`: adiciona MOVEMENT_SPEED `ADD_MULTIPLIED_BASE 0.5` (ATTRIBUTE_KEY_SLOW, ANY).
- `releaseUsing`: se modo poison_barrage chama `releaseUsingWithPoisonBarrage`; depois `endUse`.
- `releaseUsingWithPoisonBarrage`: `useTick = getUseDuration-remaining`; `count = getPoisonChargeCount(useTick)`; se <1 return; `force = getPoisonChargeForce(useTick)`; toca `SANDWORM_GAUNTLET_POISON_BARRAGE_RELEASE`; server-side cria/lança `PoisonSpitProjectileEntity` usando eyePos/viewVector e owner living.

## 3) Efeitos primários e secundários
- Primário: rajada de `PoisonSpitProjectileEntity`.
- Secundários: slow de movimento durante carga (x0.5 base); som de release; limpeza de modo/modificadores no `endUse`.

## 4) Parâmetros e fórmulas exatos
- `getPoisonChargeCount(tick) = clamp((tick - 3 + 7) / 10, 0, 4)` = clamp((tick+4)/10,0,4).
- `getPoisonChargeForce(tick) = clamp(0.5f + (tick - 7) / 5.0f, 0.5f, 1.0f)`.
- Slow de carga: MOVEMENT_SPEED ADD_MULTIPLIED_BASE 0.5.
- `getUseDuration()=72000`; `getUseAnimation()=BOW`.
- Dano/veneno/status do projétil: NÃO VERIFICADO (em `PoisonSpitProjectileEntity`).

## 5) Grafo técnico e consumidores
- Classe: `SandwormGauntletItem`.
- Métodos: `use`, `onPoisonBarrageStart`, `releaseUsing`, `releaseUsingWithPoisonBarrage`, `endUse`, `getPoisonChargeCount`, `getPoisonChargeForce`.
- Calls: `OperationMode.*`, `playSound`, criação/spawn de `PoisonSpitProjectileEntity`, `DataComponents.ATTRIBUTE_MODIFIERS`.
- Recurso: `entities/sandworm.json`.

## 6) Autoria, estado e persistência
- Owner: living entity passado aos projéteis.
- Estado temporário: OperationMode + modificador slow no ItemStack.

## 7) Interoperabilidade e design de perks
- Superfície observável: fórmulas de count/force, slow 0.5, som.
- Sem hook público verificado; mixin em `releaseUsingWithPoisonBarrage` seria ponto potencial.
- Risco: alterar contagem/força muda pressão de combate; projétil carrega autoridade de efeito.

## 8) Validação e pendências
- Evidência: `javap -classpath ... -private -c -s net.unusual.block_factorys_bosses.item.SandwormGauntletItem` no JAR SHA-1 exato.
- Limites: dispersão exata por projétil e dano/efeito de veneno NÃO VERIFICADOS; QA físico ausente.
