# Candicorn

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático N2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

`alexscaves:candicorn`; `CandicornEntity extends TamableAnimal implements KeybindUsingMount, IAnimatedEntity, PossessedByLicowitch`; 1.7 × 2.25. Ver [registro de criaturas](../EXACT-ENTITY-REGISTRY-1.0.10.md). Artefato: `alexscaves-1.0.10-neoforge+1.21.1.jar` (CurseForge 1645389, arquivo 8856293; 75.279.314 bytes; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`). Classe `280379cf4f8faf7e6757bde5c931f2139032f0f96cf955e88f911efe07bf6bb6` (diferente de 1.1.3 `57c4223c...`; contrato 1.0.10).

## 2. Ativação, causalidade e condições

- Spawn/registro: fábrica no `ACEntityRegistry` (sized 1.7×2.25). Ovo `alexscaves:spawn_egg_candicorn`. `checkCandicornSpawnRules` presente.
- Goals/AI: inclui `CandicornMeleeGoal` e navegação ground (sem spin). `CandicornMeleeGoal` roda com alvo vivo e não-bebê; usa estados running/charging/stab.
- Montaria: implementa `KeybindUsingMount` (`onKeyPacket`, `getRiddenInput/Speed`, jump handling). Selável (`isSaddleable`, `equipSaddle/acEquipSaddle`, drop de sela).

## 3. Efeitos primários e secundários

- **MeleeGoal (servidor):** quando carregando, move com velocidade escalada, alinha `chargeYaw` e causa dano no impacto: `ACCompat.hurt(target, mobAttack, ATTACK_DAMAGE)` e aplica knockback `0.6` no alvo (componente calculado por delta). Fora de carga, pode iniciar carga/estocada conforme distância/linha de visão/cooldowns (`chargeCooldown`, `chargeTimeout`).
- **Corrida:** ao alternar `isRunning`, ajusta base de `MOVEMENT_SPEED` (0.5d correndo, 0.25d parado) via `setBaseValue` (sobrescreve base atual).
- **Queda:** `causeFallDamage` toca som de queda e chama `hurt`; também checa tag `FALL_DAMAGE_IMMUNE`.
- **Possessão por Licowitch:** mantém `possessedByLicowitchId`; `shouldDropLoot` é falso quando possuído; `canAttack`/partículas de possessão respeitam estado.
- **Interação:** sela/remoção de sela com som; dropa sela em `dropEquipment`.

## 4. Parâmetros e fórmulas

| Parâmetro | Valor (bytecode 1.0.10) |
|---|---|
| Atributos | MOVEMENT_SPEED 0.25, MAX_HEALTH 30.0, ATTACK_DAMAGE 6.0, FOLLOW_RANGE 64.0 |
| Dimensões | 1.7 × 2.25 |
| Velocidade corrida (base) | 0.5 (correndo) / 0.25 (parado) |
| Carga | dano = `ATTACK_DAMAGE`; knockback 0.6 no hit de estocada/carga |

## 5. Grafo técnico

Registro/spawn egg. Alvo via AI de combate. Dano via `DamageSources.mobAttack` + `ACCompat.hurt`. Montaria via KeybindUsingMount; sela por item vanilla `SADDLE`/`acEquipSaddle`.

## 6. Autoria, estado e persistência

NBT/save inclui saddle/command/variant/chargeYaw/possessor-related state (via accessors). Autor do dano é o Candicorn.

## 7. Interoperabilidade e pontos para perks

`ATTACK_DAMAGE` afeta dano de investida/estocada. `MOVEMENT_SPEED` é sobrescrito por toggle de corrida (cuidado com perks de atributo base). Possessão por Licowitch altera loot/ataque.

## 8. Limites, incertezas e QA físico

Classe difere de 1.1.3. Algumas janelas exatas de animação/cooldown estão no bytecode mas não foram exaustivamente reconstituídas em prosa; valores-chave acima foram lidos diretamente. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`.
