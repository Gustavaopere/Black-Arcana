# Atlatitan

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático N2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

`alexscaves:atlatitan`; `AtlatitanEntity extends SauropodBaseEntity implements KeybindUsingMount`, animada; entidade viva (5.0 × 8.0). Ver [registro de criaturas](../EXACT-ENTITY-REGISTRY-1.0.10.md). Artefato: `alexscaves-1.0.10-neoforge+1.21.1.jar` (CurseForge 1645389, arquivo 8856293; 75.279.314 bytes; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`). Classe `0c5aa93e4db1dc3d8ecc2f8ee0575b1ef015395310665575fefe05298d1ace0d` (diferente do manifesto 1.1.3 `3f3bf248...`; contrato estritamente 1.0.10).

## 2. Ativação, causalidade e condições

- Spawn/registro: fábrica no `ACEntityRegistry` (sized 5.0×8.0). Ovo `alexscaves:spawn_egg_atlatitan`.
- Goals: `FloatGoal` (0), `AtlatitanMeleeGoal` (1), `AnimalBreedEggsGoal` (2, 1.0d), `AnimalLayEggGoal` (3, alcance 100, 1.0d), `TemptGoal` (4, 1.1d, `ACBlockRegistry.TREE_STAR`), `AtlatitanNibbleTreesGoal` (5, intervalo 30), `RandomStrollGoal` (6, 1.0d, 50), `LookAtPlayerGoal` (7, Player 30f), `RandomLookAroundGoal` (8), `LookAtPlayerGoal` (9, Mob 10f), `LookForwardsGoal` (10). Alvo: `HurtByTargetGoal` (1).
- `AtlatitanMeleeGoal`: roda com alvo vivo; move/ataca e dispara animações de chute/cauda com sons `ATLATITAN_KICK`/`ATLATITAN_TAIL` (volume 3.0f, pitch de voz).

## 3. Efeitos primários e secundários

- **Passo:** sem ser bebê e com `screenShakeAmount > 1f`, toca `ATLATITAN_STEP` (2f,1f).
- **Pisada (ANIMATION_STOMP, tick 30, servidor):** toca `ATLATITAN_STOMP` (3.0f,1f), sobe screen shake para 4.0f, chama `crushBlocksInRing(15, blockX, blockZ, 1f)`; se montado, dispara `ACAdvancementTriggerRegistry.ATLATITAN_STOMP` para passageiros.
- **Chutes (animações RIGHT/LEFT_KICK, tick 8):** `hurtEntitiesAround` em offset rotacionado (±2.0,0,2.5), raio 5.0f, dano `ATTACK_DAMAGE * 0.8`, knockback 1f.
- **Chicote de cauda (LEFT/RIGHT_WHIP, ticks 20–30):** `hurtEntitiesAround` na posição do `tailPart2`, raio 12.0f, dano `ATTACK_DAMAGE * 1f`.
- **Regeneração passiva:** a cada 100 ticks, se vida < máxima, cura 2f.
- **Controle por montaria:** `onKeyPacket` key 2, com meter >= 1f e sem animação conflitante, define `ANIMATION_STOMP` e zera meter. `tickRidden` repassa rotação do jogador; montado recebe repasse de alvo/rotação.
- **Interação:** `onFeedMixture` com `SERENE_SALAD` define `rideableFor=12000` e retorna true. `mobInteract` consome `SERENE_SALAD` (spawn remainder via `ACCompat`) ou inicia montaria quando elegível. `isFood` aceita `TREE_STAR`.
- **Reprodução/ovo:** `createEggBlockState`/`getBreedOffspring` (Sauropod).

## 4. Parâmetros e fórmulas

| Parâmetro | Valor (bytecode 1.0.10) |
|---|---|
| Atributos | MOVEMENT_SPEED 0.325, MAX_HEALTH 400.0, KNOCKBACK_RESISTANCE 1.0, ATTACK_DAMAGE 8.0 |
| Dimensões | 5.0 × 8.0 |
| Pisada | crush raio 15; screen shake 4.0f |
| Chutes | raio 5.0f; dano `ATTACK_DAMAGE*0.8`; knockback 1f |
| Cauda | raio 12.0f; dano `ATTACK_DAMAGE*1.0` |
| Regen | +2f a cada 100 ticks quando ferido |
| Serene Salad | `rideableFor=12000` |
| Meter | +0.0025/tick montado (cap 1.0); stomp consome |

## 5. Grafo técnico

Produtores: registro/spawn egg/worldgen; `SERENE_SALAD` habilita montaria. Consumidores: `hurtEntitiesAround` aplica dano/knockback; `crushBlocksInRing` afeta blocos conforme resistência/config (`atlatitanMaxExplosionResistance`). Advancement `ATLATITAN_STOMP`. Dados: `EATING_POS`, `LAST_EATEN_BLOCK`, `RIDEABLE_FOR`, `METER_AMOUNT`; NBT `RideableTime`.

## 6. Autoria, estado e persistência

Autor de dano é o Atlatitan. Persistência: `RideableTime`. Estado de animação/herança de SauropodBaseEntity.

## 7. Interoperabilidade e pontos para perks

`ATTACK_DAMAGE` escala chutes/cauda por multiplicadores fixos. MOVEMENT_SPEED afeta locomoção/montaria. Pisada é efeito de mundo condicionado a config; sem hook de perk.

## 8. Limites, incertezas e QA físico

Classe difere de 1.1.3 (hash diferente); contrato 1.0.10 apenas. `hurtEntitiesAround`/`crushBlocksInRing` são herdados de `SauropodBaseEntity` (não re-decompilados integralmente aqui). `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`.
