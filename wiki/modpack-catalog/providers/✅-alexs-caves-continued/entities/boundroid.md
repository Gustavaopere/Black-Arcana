# Boundroid

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático N2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

`alexscaves:boundroid` (`BoundroidEntity extends Monster`, MONSTER, 1.4 × 0.75) e o guincho `alexscaves:boundroid_winch` (`BoundroidWinchEntity extends Monster`, MONSTER, 0.8 × 1.4). O guincho não tem ovo próprio e é parte da mesma mecânica; ver [registro de criaturas](../EXACT-ENTITY-REGISTRY-1.0.10.md). Artefato: `alexscaves-1.0.10-neoforge+1.21.1.jar` (CurseForge 1645389, arquivo 8856293; 75.279.314 bytes; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`). Classes: cabeça `433cf377b85b6632e6bd9fc0ffb5c8b8938ada5b10c1b9188b016e7355d701d7`, guincho `14e9731ddaff272bad1a468f4df15ab5a479a0f28d7d6df7d84add708ca26604`.

## 2. Ativação, causalidade e condições

- Surgimento natural: `ON_GROUND`, `MOTION_BLOCKING_NO_LEAVES`, `Monster.checkMonsterSpawnRules`; `magnetic_caves`, peso 350, grupo 1–2. Também há `spawn_egg_boundroid`.
- A cada tick no servidor, se `getWinch()` é nulo, a cabeça cria um guincho e grava UUID e ID; caso contrário religa o existente. Guincho removido com a cabeça viva é recriado.
- Alvos da cabeça: `HurtByTargetGoal` (prioridade 1) e `MobTarget3DGoal(Player, mustSee=true)` (2), com a caixa de busca inflada igualmente nos três eixos.
- A cabeça não tem goal de deslocamento (flutuar e olhar apenas). Quem a move é o guincho.
- Impacto: alvo vivo, distância horizontal < 1.2 e `stopSlammingFor == 0` ligam `SLAMMING`.

## 3. Efeitos primários e secundários

**Impacto da cabeça.** Enquanto `SLAMMING`, a velocidade é `(vx, -1.0, vz)`. Ao tocar o chão: desliga o estado, toca `BOUNDROID_SLAM`, envia o evento de partículas 45 e consulta a AABB `(-1.5,-2,-1.5)` a `(1.5,1,1.5)` deslocada para a posição da cabeça. Toda `LivingEntity` que não seja aliada, Boundroid ou guincho recebe `hurt(mobAttack(cabeça), 5.0F)`. Não há knockback nem efeito adicional nesse trecho.

**Dano no guincho.** `hurt` devolve falso se o guincho é invulnerável à fonte. Se a cabeça existe e não é invulnerável, o dano vai para ela (`ACCompat.hurt`, mesma fonte e valor); quando aceito, grava `noLatchCooldown = 60 + rand(60)`. Caso contrário o próprio guincho recebe o dano. Golpe direto na cabeça não grava o cooldown.

**Sem cabeça**, o servidor remove o guincho com `KILLED`.

## 4. Parâmetros e fórmulas

| Parâmetro | Valor |
|---|---|
| Atributos da cabeça e do guincho | vida 20, armadura 20, ataque 5, velocidade 0.2, seguimento 32 |
| Dano do impacto | 5.0F literal; não lê `ATTACK_DAMAGE` |
| Após o impacto | `stayOnGroundFor=10`; `stopSlammingFor=30+rand(20)` (30–49) |
| Loot da cabeça | `heavyweight` 0–1 e `chain` 2–3, cada um com +0–1 por Looting |

O registro de atributos do guincho usa `BoundroidEntity.createAttributes` (offset 75). `BoundroidWinchEntity.createAttributes` existe, sem armadura, mas não é a fábrica registrada.

**Tração (servidor).** `d` = distância guincho–cabeça. Limiar: `1.25 + 0.25·sin(tickCount·0.1)` preso ao teto, ou 3.5 solto. Velocidade `v`: 0.3 se a cabeça tem alvo, 0.1 sem. Se `d > limiar` e a cabeça não está batendo nem parada no chão: `k = min(d - limiar, 1)`; `dir` é o vetor até o guincho, normalizado se maior que 1; a cabeça recebe `vel·(0.95, 0.7, 0.95) + dir·(k·v)`. Se além disso não há linha de visão e `d > 7`, a cabeça fica com `noPhysics` e atravessa blocos.

**Preso ao teto.** O contador de soltura sobe se a distância ao teto é > 2.9, o guincho não está vivo ou `noLatchCooldown > 0`; acima de 5 ticks ele solta (som `BOUNDROID_DAZED` se há cooldown). Preso, fica sem gravidade e recebe `(v + (0, 0.14, 0))·0.85`.

**Solto.** Volta a prender após mais de 5 ticks com cooldown zerado e (distância ao teto < 2.9, ou colisão vertical que não seja por baixo). No chão, com cooldown zerado, vivo, `rand(30)==0`, teto a mais de 2.9 e bloco sólido acima, sobe com `vy=1.5`.

## 5. Grafo técnico

Produtores: surgimento e ovo (cabeça); a cabeça (guincho). Consumidores: o guincho lê alvo, linha de visão e estado da cabeça e escreve velocidade, `draggedClimable`, `stopGravity`, `noPhysics` e `SCARED`; espelha `hurtTime` e `deathTime`. Goals do guincho: flutuar (0), `MeleeGoal` (1), abrigo (2), passeio no teto (3), passeio (4, velocidade 1.0, intervalo 45), retaliação.

A `MeleeGoal` do guincho não causa dano: usa o alvo da cabeça e só posiciona. Preso, navega ao teto sobre o alvo (1.0); solto, foge do alvo (`getPosAway` 15/7, 1.3) e marca a cabeça como assustada. Abrigo ativa com `canSeeSky || rand(20)==0` e tenta até 10 posições cobertas. O passeio preso devolve a primeira posição sorteada em ±16 no plano e 5 abaixo, ajustada ao teto.

Dados: tags `fall_damage_immune` (cabeça e guincho), `notor_ignores` e `glowing_entities` (cabeça); advancement `defeat_boundroid`.

## 6. Autoria, estado e persistência

A autoria do impacto é a cabeça. Sincronizados: `WINCH_UUID`, `WINCH_ID`, `SCARED`, `SLAMMING`; no guincho `HEAD_UUID`, `HEAD_ID`, `LATCHED`. A cabeça grava e lê `WinchUUID`. O guincho lê `HeadUUID`, mas grava `BodyUUID`: a chave salva por ele não é a que ele lê, e a religação vem da cabeça. Contadores de impacto e de teto não são salvos nessas classes.

**Gravidade.** `setNoGravity` atua só no guincho (verdadeiro preso, falso solto). O guincho também escreve `stopGravity` na cabeça, mas nenhuma classe do JAR lê esse campo (varredura dos `.class`; JARs aninhados ficaram fora). `REMOVED_GRAVITY_MODIFIER` (`boundroid.remove_gravity_reduction`, -0.08, `ADD_VALUE`) é declarado na inicialização estática e não tem outra referência. Por nenhum desses dois caminhos o JAR altera a gravidade da cabeça; leitura por mods externos não foi verificada. Referência cruzada: [CI run 51840314569, job 160269320447](https://github.com/Gustavaopere/Black-Arcana/actions/runs/51840314569/job/160269320447), HEAD `79565c03f38`, `trace.txt` SHA-256 `94c646ed26ad40c5e171fc48a32708c1378a182b7554020b89d5d932b401c031`.

## 7. Interoperabilidade e pontos para perks

- Perk que altere `ATTACK_DAMAGE` não muda o impacto; o dano é observável como `mobAttack` da cabeça.
- Acertar o guincho fere a cabeça e solta o conjunto do teto; acertar a cabeça só fere.
- Cabeça e guincho recusam o efeito `MAGNETIZING`; a cabeça é imune a `IN_WALL` e a queda.
- São candidatos conceituais. Nenhum evento próprio ou hook mutador foi verificado.

## 8. Validação e pendências

[evidência do lote](../EXACT-ENTITY-BEHAVIOR-1.0.10-LOTE-1.md): [CI run 51716349584, job 159872232575](https://github.com/Gustavaopere/Black-Arcana/actions/runs/51716349584/job/159872232575), HEAD `ae444794d5900baee5ee51b2aa48b596784b0b1c`, `trace.txt` SHA-256 `37db29e3e9d6ccd6e73dbfb7bee25ab6b8e424145788337898038444ab6e0ff8`. Revisão estática manual dos métodos traçados. Não testado em jogo: cadência efetiva, dano após armadura, multiplayer e recarga de chunk. XP e comportamentos herdados do host não foram inspecionados.
