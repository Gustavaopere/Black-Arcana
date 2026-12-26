# Brainiac

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático N2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

`alexscaves:brainiac`; `BrainiacEntity extends Monster`, animado; MONSTER, 1.3 × 2.5; ver [registro de criaturas](../EXACT-ENTITY-REGISTRY-1.0.10.md). Artefato: `alexscaves-1.0.10-neoforge+1.21.1.jar` (CurseForge 1645389, arquivo 8856293; 75.279.314 bytes; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`). Classe `a73001e1f68080f34452d0bf345651085670607163b864a763c79a81c7d6559e`; `MeleeGoal` `fdd050cbca97e128cf71d499d3fcd49add465040b5e7185f03efd21cb8f234f1`; `PickupBarrelGoal` `ab3abdad768e4033dd9722dfdca1f98716645f5e3909d3dd63621be665c8569b`.

## 2. Ativação, causalidade e condições

- Surgimento: `Monster.checkMonsterSpawnRules`; `toxic_caves`, peso 160, grupo 1–2; `spawn_egg_brainiac`.
- Alvos: retaliação (1), jogador visível (2), aldeão visível (3).
- `MeleeGoal` roda com alvo vivo. Sem animação em curso, nesta ordem: beber se vida < 50%, tem tambor e `rand(20)==0`; mover ao alvo (1.2); com linha de visão, arremessar se vida < 75%, distância < 20, tem tambor e `rand(30)==0`; se distância < soma das larguras + 3.5, `SMASH` ou `BITE` (50/50) e encerra; senão, língua se a recarga é 0, `rand(16)==0` e distância < 25.
- A escolha de beber não é reconferida e pode ser sobrescrita no mesmo tick por arremesso, `SMASH` ou `BITE`.
- Sem linha de visão, a contagem da língua volta a zero.

## 3. Efeitos primários e secundários

| Ação | Janela | Efeito |
|---|---|---|
| `SMASH` | ticks 10–15 de 20 | `ATTACK_DAMAGE × 2` |
| `BITE` | ticks 10–15 de 25 | `ATTACK_DAMAGE × 1` |
| Língua | extensão ≥ 5 | 4.0 fixo |
| Arremesso | tick ≥ 15 de 30 | lança `thrown_waste_drum` |
| Beber | tick ≥ 60 de 75 | cura 10 e pede três efeitos |

`SMASH` e `BITE` exigem linha de visão e distância < soma das larguras + 2.0. Os três golpes pedem `IRRADIATED` por 400 ticks (amplificador 0) e knockback 0.3 com `mobAttack`; o retorno de `hurt` é ignorado, então efeito e knockback são pedidos mesmo com o dano recusado. A janela tenta a cada tick; a invulnerabilidade do host limita os acertos.

A língua não exige `lickTicks > 0` no momento do golpe, só alvo de língua e extensão ≥ 5.

Beber: `hasBarrel=false`, `heal(10)`, `DAMAGE_BOOST` 400, `DAMAGE_RESISTANCE` 400 e `REGENERATION` 400 amplificador 4. O tipo está em `ignores_poison_and_regen`; a recusa da regeneração pelo host é esperada, mas não foi verificada.

## 4. Parâmetros e fórmulas

Atributos: vida 40, armadura 8, ataque 5, velocidade 0.25, seguimento 32; degrau 1.1. Língua: `lickTicks=20`, recarga `15 + rand(15)`, alvo gravado só com linha de visão e distância < 20, extensão de 1 por tick até 10.

Arremesso: exige alvo vivo; consome o tambor antes de criar a entidade. Origem no olho mais `(0.65, -0.3, 0.9)` rotacionado; direção `(alvo - origem)·(0.35, 0, 0.35) + (0, 0.4, 0)`, normalizada e multiplicada por `0.2 × distância`.

Recolher tambor: só sem tambor; bloco `waste_drum` em alcance 20 e altura 6, velocidade 1.0, intervalo `reducedTickDelay(40 + rand(40))`; na mordida, ticks 10–15, `destroyBlock(pos, false)` e recupera o tambor. O corpo traçado não consulta `mobGriefing`. A goal de recolher disputa a flag `MOVE` com a de ataque, de prioridade maior.

Loot: `green_soylent` contagem -2 a 1, `rotten_flesh` 0–2 e `charred_remnant` 0–1, cada um com +0–1 por Looting. Com tambor e último dano atribuído a uma entidade, o equipamento também derruba o bloco `waste_drum`.

## 5. Grafo técnico

Produtores: surgimento e ovo. Consumidores: `IRRADIATED` ([ficha](../effects/irradiated.md)); tambor lançado, cujo movimento, dano ácido (2.0 por contato, exceto Brainiac) e fluido temporário estão em [Acid](../damage-types/acid.md), seções 4 e 5; bloco [Waste Drum](../items/waste-drum.md). Tags: `resists_acid`, `resists_radiation`, `undead`, `inverted_healing_and_harm`, `sensitive_to_smite`, `ignores_poison_and_regen`. Advancement `defeat_brainiac`.

## 6. Autoria, estado e persistência

Golpes e língua usam o Brainiac como autor. A fonte de dano ácido do tambor não carrega dono. Sincronizados: `HAS_BARREL` (padrão verdadeiro), `TONGUE_TARGET_ID`, `TONGUE_SHOOT_TICK`. NBT: só `HasBarrel` é próprio. O tambor não grava estado: `ON_GROUND_FOR` e a posição de limpeza não sobrevivem a recarga.

## 7. Interoperabilidade e pontos para perks

- `ATTACK_DAMAGE` escala `SMASH` e `BITE`; não escala língua (4.0) nem tambor (2.0).
- Contar "golpes" por chamada de `hurt` superestima, por causa das janelas de vários ticks.
- Desarmar o tambor (`hasBarrel=false`) impede arremesso e bebida; é observação, não hook verificado.
- Nenhuma API ou hook mutador foi verificado.

## 8. Validação e pendências

[evidência do lote](../EXACT-ENTITY-BEHAVIOR-1.0.10-LOTE-1.md): [CI run 51716349584, job 159872232575](https://github.com/Gustavaopere/Black-Arcana/actions/runs/51716349584/job/159872232575), HEAD `ae444794d5900baee5ee51b2aa48b596784b0b1c`, `trace.txt` SHA-256 `37db29e3e9d6ccd6e73dbfb7bee25ab6b8e424145788337898038444ab6e0ff8`. Revisão estática manual dos métodos traçados. Não testado em jogo: cadência efetiva, aceitação dos efeitos, grief e multiplayer. XP e comportamentos herdados do host não foram inspecionados.
