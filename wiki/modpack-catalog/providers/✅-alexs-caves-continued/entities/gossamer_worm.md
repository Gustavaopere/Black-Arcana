# Gossamer Worm

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático N2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

`alexscaves:gossamer_worm`; `GossamerWormEntity extends WaterAnimal implements Bucketable, ACMultipartOwner`; categoria DEEP_SEA_CREATURE, 1.15 × 0.5; ver [registro de criaturas](../EXACT-ENTITY-REGISTRY-1.0.10.md). Artefato: `alexscaves-1.0.10-neoforge+1.21.1.jar` (CurseForge 1645389, arquivo 8856293; 75.279.314 bytes; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`). Classes: `GossamerWormEntity` `ce029682f6006de9cd9118826248091f1d4683bafecaa2ed0263c05f84e2f226`; `GossamerWormEntity$AvoidHurtGoal` `62c920fcde010a279fd0ff333045e8ccdb3b0dde37916ada977a24411c326340`; `GossamerWormPartEntity` `91d690cca2ca715ac55e2b80a2a18bb5b79aa90e748415eb7d91121736136efd`; `ACMultipartEntity` `e1eaace7d12b2ca4ae293eccb933ff3389c1c60179b331a7c428229353b62c78`; `MultipartEntityMessage` `80b85cf0eb8822a2815bc4a02bc7e5cb0751bd2920e8dfc17fe96bc5c37343aa`; `AnimalRandomlySwimGoal` `94f9409334e179b9c29b60ac0413790c9a1d6be484833018164b3364161e9698`; `VerticalSwimmingMoveControl` `ecb1753147d2160b44fc3e447a64076a1c579df2f2c8be83772b525f93c83f34`. Todas idênticas na 1.1.3.

## 2. Ativação, causalidade e condições

- Surgimento: bloco com fluido água, `y < nível do mar − 25` e `nextInt(3) == 0`; `abyssal_chasm`, peso 20, grupo 1; no máximo 1 por agrupamento.
- No surgimento natural desce até o fundo da coluna de fluido e se posiciona entre cerca de 1/3 e 2/3 da distância entre o fundo e o ponto sorteado.
- Goals: fugir ao ser ferido (0); nado aleatório (1). Não há goals de alvo nem ataque.

## 3. Efeitos primários e secundários

**Fuga.** Um dano aceito arma `fleeFor = 40 + nextInt(40)` e memoriza a própria posição. Enquanto durar, procura um ponto que se afaste dali e nada até ele; troca de ponto ao chegar perto.

**Nado.** Na água, sem alvo vivo, com chance 1/3 por avaliação. O centro do sorteio fica, no máximo, 20 blocos abaixo do primeiro ponto sem água achado subindo de 5 em 5, e nunca acima da própria altura; até 15 tentativas com visada livre.

**Fora d'água**, no chão, dá saltos aleatórios (±0.2 horizontal, 0.25 para cima).

**Balde.** Pode ser pego com balde de água (`gossamer_worm_bucket`), também clicando na cauda.

**Cauda.** Cinco partes, removidas junto com o corpo.

## 4. Parâmetros e fórmulas

- Vida 10; velocidade 0.1. `VerticalSwimmingMoveControl(0.8, 4)`; navegação aquática.
- Partes: larguras 1.1, 1.1, 1.0, 0.8, 0.6; altura 0.5.
- Fuga: `getPosAway(16, 7)`, novo ponto se não houver ou se a distância² < 6; velocidade 1.6.
- Nado: deslocamento de −6 a +5 por eixo; velocidade 1.0; atrito 0.9 por tick na água.
- Loot: `bioluminesscence` 0–3 (+0–2 Looting).

## 5. Grafo técnico

Produtores: surgimento e balde. Consumidores: partes → `MultipartEntityMessage` → corpo. Tags `glowing_entities` e `seafloor_denizens`.

## 6. Autoria, estado e persistência

- **Dano na cauda perde a autoria.** A parte devolve `false`; só quando o causador é uma entidade em nível de cliente ela envia mensagem, e o servidor, se o atacante estiver a até 16 blocos do corpo, aplica dano `generic` sem atacante.
- Golpes processados só no servidor (mobs, magias de servidor) não passam pelas partes. O tratamento de projéteis no cliente não foi verificado.
- NBT: `FromBucket` e dados de balde. `fleeFor` e posição ferida não são salvos. Não some se veio de balde ou tem nome.

## 7. Interoperabilidade e pontos para perks

- Perks de dano ou abate que dependam do atacante não veem o jogador quando o acerto é na cauda.
- O balde é interação de `Bucketable`; nenhum evento próprio foi verificado.
- Nenhuma API ou hook mutador foi verificado.

## 8. Validação e pendências

[evidência do lote](../EXACT-ENTITY-BEHAVIOR-1.0.10-LOTE-5.md): [CI run 52004308900](https://github.com/Gustavaopere/Black-Arcana/actions/runs/52004308900/job/160791627500). Revisão estática manual. Não testado: projéteis contra a cauda, multiplayer e balde em jogo.
