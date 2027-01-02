# Forsaken

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático N2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

`alexscaves:forsaken`; `ForsakenEntity extends Monster`; MONSTER, 3.0 × 3.5, alcance de rastreio 12, `updateInterval` 1; ver [registro de criaturas](../EXACT-ENTITY-REGISTRY-1.0.10.md). Artefato: `alexscaves-1.0.10-neoforge+1.21.1.jar` (CurseForge 1645389, arquivo 8856293; 75.279.314 bytes; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`). Classe `72981b25b3af251b3ee66b6ef16b650997359ff94673ad500256b2d1cee0cde1`; `ForsakenAttackGoal` `48cfdd6c370f68550d0d7af768466f99f330e8fd4f825a520411a1bc5d70fb55`; `ForsakenRandomlyJumpGoal` `fef046cfb1b6de2bc67d81ce2f5c7dcf5120798be4acaf48f4728981922baa45`; idênticas na 1.1.3. O ataque sônico tem ficha própria já certificada: [Forsaken Sonic Boom](../damage-types/forsaken-sonic-boom.md).

## 2. Ativação, causalidade e condições

- Origem: um Vesper sendo sacrificado é convertido em Forsaken quando o contador de sacrifício fica negativo (`VesperEntity.tick`, servidor; classe `f1128d482b2013588516db32da72551e231b9a5bb24a9a8d0181d2a6d30f218f`), com som e animação `SUMMON`. A contagem só avança enquanto o Vesper é passageiro de alguma entidade; a conversão não exige que a montaria seja um Underzealot, que só condiciona as ações pós-sacrifício (`postSacrifice`, `triggerIdleDigging`). Nenhum JSON de dados do JAR o coloca em spawn de bioma ou estrutura. Há regra de colocação registrada (regras de monstro e `nextInt(20) == 0`) e spawn egg.
- Some longe do jogador quando a distância² passa de 16384.
- Goals: flutuar (0); `ForsakenAttackGoal` (1); salto ocioso (2; sem alvo, no chão, 1/140, ponto a até 25×10); passear (3; 1.0, intervalo 30); olhar (4).
- Alvos: retaliação (1; não revida dano de outro Forsaken e não chama ajuda); jogador visível (2); qualquer `Mob` fora de `forsaken_ignores` (3; intervalo 120, exige alcançar, não exige visão). `forsaken_ignores`: morcego, vesper, corrodent, underzealot, forsaken, watcher.

## 3. Efeitos primários e secundários

**Corpo a corpo.** Com distância < larguras + 1 e sem animação: agarrão (25% se o alvo tiver largura < 2), golpe de garra (até 50%), pancada no chão (25%) ou mordida (25%). Todos usam `mobAttack` de `ATTACK_DAMAGE × fator` com linha de visão e distância < larguras + extra:

| Ataque | Ticks | Fator / extra | Efeito adicional |
|---|---|---|---|
| Agarrão | ≥ 30 de 48 | 1.2 / 5 | arrasta o alvo (ticks 10–38) com velocidade 0.33 × vetor até a mão, se a menos de 10 |
| Garra E/D | 15–18 de 33 | 0.8 / 2 | knockback 3 se o golpe pegar, senão 0.5 (pedido mesmo sem acertar), a ±90° |
| Pancada | 10–15 de 30 | 0.8 / 3 | cada vítima a até 4 do ponto 3.5 à frente; soma 0.5 em y se estiver no chão |
| Mordida | 5–8 de 15 | 1.0 / 1 | knockback 0.5 se pegar |

Após um golpe testado em alcance: 1/2 de enfileirar salto e, sem sônico pendente, 1/5 de armá-lo.

**Perseguição e salto.** Corre (velocidade base 0.45; 0.25 andando) com o alvo a menos de 64 e além das larguras. Salta a mais de 30 (chance 0.05) ou quando o caminho não alcança.

**Sônico.** Direcionado: dano 4 (45 contra `warden`). Em área: `ceil(base × 0.65)` = 3, ou 30, decidido pelo **alvo principal**. Detalhes, janelas e filtros na ficha do ataque.

**Defesas.** Dano `sonic_boom` vanilla é anulado e arma o ataque sônico; dano de golem cai à metade. Abaixo de 50% de vida, em escuridão (luz ≤ 4, renovando 30 ticks), cura 1 a cada 30 ticks. Preso em parede, após 10 ticks (e de novo a cada 20) tenta quebrar blocos ao redor, se o griefing permitir (exceto a tag `alexscaves:unmovable`).

## 4. Parâmetros e fórmulas

- Atributos: vida 250, ataque 10, velocidade 0.25, seguimento 64, resistência a knockback 0.6. Degrau 1.1 correndo, 0.6 andando.
- Animações: `SUMMON` 50, `PREPARE_JUMP` 15, `BITE` 15, garras 33, pancada 30, sônico 35, rajada 45, agarrões 48.
- Salto: velocidade horizontal `vetor × 0.155 + 0.2 × atual`, vertical `0.2 + 0.3 × comprimento`.
- Loot: `pure_darkness` 7–12. Advancement `defeat_forsaken`. O construtor não altera o XP herdado de `Monster`.

## 5. Grafo técnico

Produtor: sacrifício de Vesper. Consumidores: `mobAttack`, dano `forsaken_sonic_boom`, knockback, arrasto, quebra de blocos. Tags: `forsaken_ignores`, `weak_to_forsaken_sonic_attack`, `moth_dust_enrages`, `resists_totem_of_possession`.

## 6. Autoria, estado e persistência

Autor de todos os danos: o Forsaken. A classe não declara `addAdditionalSaveData`/`readAdditionalSaveData`; contadores do goal, carga sônica e tempo de escuridão não são gravados por ela. O arrasto é calculado nos dois lados a partir do id sincronizado.

## 7. Interoperabilidade e pontos para perks

- `ATTACK_DAMAGE` governa o corpo a corpo; o sônico usa os literais 4 e 45.
- `MOVEMENT_SPEED` base é regravado ao alternar corrida: modificadores sobrevivem, `setBaseValue` de perk não.
- O knockback das garras é pedido mesmo quando o dano não entra.
- Nenhuma API ou hook mutador foi verificado.

## 8. Validação e pendências

[evidência do lote](../EXACT-ENTITY-BEHAVIOR-1.0.10-LOTE-3.md): [CI run 52003331692](https://github.com/Gustavaopere/Black-Arcana/actions/runs/52003331692/job/160788469978) (entidade e goals), [CI run 52057940733](https://github.com/Gustavaopere/Black-Arcana/actions/runs/52057940733/job/160964019435) (sacrifício) e a [prova do ataque sônico](../EXACT-FORSAKEN-CONTRACT-1.0.10.md). Revisão estática manual; contagens de ticks dos goals são chamadas do agendador vanilla. Não testado: número real de hits, arrasto de jogadores, quebra de blocos com proteções.
