# Helvar's Sword — Sword Wave

- Estado: `COUNTED_EXACT` / contrato estático nível 2 (SHA-exato).

## 1) Identidade e proveniência
- Provider: **Bosses'Rise** (`block_factorys_bosses`), versão `2.1.2`, MC 1.21.1 / NeoForge.
- JAR SHA-1 `249a5f2ba43fd341d4a2831691c154d92aa5a12d`; SHA-256 `9e230bd509e7aeb3af4c08125db0340734c0179d83483649a16e45c0ea085e8c`.
- Owner item: `block_factorys_bosses:knight_sword` (`KnightSwordItem extends AnimatedSwordItem`).
- Tipo: ação carregada de release com projéteis.
- Descrição funcional: carrega e solta para lançar 1..7 ondas de espada.

## 2) Ativação, causalidade e condições
- `use` herdado de `AnimatedSwordItem` (não sobrescrito).
- `onUseTick`: chama super; server-side, a cada 20 ticks quando `(1200-remainingUseTicks-5)` está em 0..60 e `%20==0`, toca `NOTE_BLOCK_CHIME` (vol 0.8, pitch 1.0).
- `releaseUsing`: chama super; server-side player calcula `held = 1200 - remainingUseTicks`; `count = 0` se held < 5 senão `min((held-5)/20*2 + 1, 7)`. Se count>0: cooldown 80, som `BREEZE_SHOOT` (vol 0.8, pitch 0.4), cria `count` `SwordWaveEntity`.
- Cada onda: owner=player, baseDamage=5.0, silent=true, knockback=0, posição `x, eyeY-0.1, z`, `shoot(look.x,look.y,look.z,2.0,0.0)`, addFreshEntity.

## 3) Efeitos primários e secundários
- Primário: projéteis `SwordWaveEntity`.
- Secundários: feedback sonoro de carga, som de disparo, cooldown 80 ticks.
- Melee normal excluído (raiz separada/não-ação sobrenatural).

## 4) Parâmetros e fórmulas exatos
- `getUseDuration()=1200`.
- Janela de feedback: `(held-5) % 20 == 0`, held-5 em 0..60.
- Count: `<5 => 0`; senão `min((held-5)/20*2 + 1, 7)` => 1,3,5,7.
- Cooldown: 80 ticks.
- Projétil: baseDamage 5.0, knockback 0, shoot power 2.0, inaccuracy 0.0, silent true.
- Atributos do item: ATTACK_DAMAGE 13 + tier (ADD_VALUE), ATTACK_SPEED -3.0999999046325684 (ADD_VALUE), ENTITY_INTERACTION_RANGE +0.5 (ADD_VALUE).

## 5) Grafo técnico e consumidores
- Classe: `KnightSwordItem`.
- Métodos: `releaseUsing`, `onUseTick`, construtor/atributos.
- Entidades/registries: `SwordWaveEntity`, `BossesRiseEntities.SWORD_WAVE`.
- Loot: `entities/underworld_knight.json`.

## 6) Autoria, estado e persistência
- Owner do projétil: player. Sem NBT custom persistente no item para esta ação.

## 7) Interoperabilidade e design de perks
- Superfície observável: fórmula de count, cooldown 80, baseDamage 5.0, shoot power 2.0.
- Sem hook público verificado. Risco: dano final também depende de `SwordWaveEntity`.

## 8) Validação e pendências
- Evidência: `javap -classpath ... -private -c -s net.unusual.block_factorys_bosses.item.KnightSwordItem` no JAR SHA-1 exato.
- Limites: colisão/dano final da `SwordWaveEntity` NÃO VERIFICADO; consumo de durabilidade neste path NÃO VERIFICADO.
