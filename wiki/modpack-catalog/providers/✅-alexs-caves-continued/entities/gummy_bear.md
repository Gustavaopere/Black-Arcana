# Gummy Bear

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático N2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

`alexscaves:gummy_bear`; `GummyBearEntity extends Animal implements IDancesToJukebox, IAnimatedEntity, PossessedByLicowitch, HasGummyColors`; categoria CAVE_CREATURE, 1.45 × 1.2; ver [registro de criaturas](../EXACT-ENTITY-REGISTRY-1.0.10.md). Artefato: `alexscaves-1.0.10-neoforge+1.21.1.jar` (CurseForge 1645389, arquivo 8856293; 75.279.314 bytes; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`). Classes: `GummyBearEntity` `46c685cfbe9273430ce95d8eda27a75b086978dd3e3a216b83e3d485ba1c2191`; `GummyBearEntity$1` `934d8faf8c9136fa12a2615db459101093bdcf092595ed5f2625ac7b697b3626`; `GummyBearEntity$2` `8357c0eff5edea67a0859772cdacd9efe9175e06ab179184a51532c38d092877`; `GummyBearEntity$3` `877acfcc778cf03accff324fc531ad228b730f87e0e5467222a1f76d83ce3301`; `GummyBearEntity$4` `e80c3851274d2c5af3c328433e21b0c614b337b085d871f31cb295b2bf76ecb5`; `GummyBearEntity$ProtectBabiesGoal` `f7631123871e44319e38b8ba348d4e3fd9cdba127d504079f7b4a3c525ff6c50`; `GummyBearEntity$SitGoal` `c201806bd2dde7a991bd32bcf7f3adc3a3c2f1887b8ce0822978ab0362df1602`; `GummyBearMeleeGoal` `ba18332ebbe601d63be44646a02050471ff41eeab7a6d4ef1f167c302bf34afc`; `GummyBearBackScratchGoal` `33e55bb961544e533c5c5b4a86a8387968cf65f551d9b794ac1d9f143450b27e`. Todas idênticas na 1.1.3.

## 2. Ativação, causalidade e condições

- Surgimento: `candy_cavity`, peso 100, grupo 1–3; exige `block_of_frosted_chocolate` embaixo e nenhum fluido no local nem abaixo. Chance 0.25 de filhote no grupo; cor sorteada; a cria herda a cor de um genitor.
- Goals: flutuar (0), sentar (1), corpo a corpo (2), pânico (3, só filhotes), coçar as costas (4; alcance 20, vertical 6), procriar (5), seguir genitor (6), passear (7), tentação por `potion` (8, 1.1), olhar jogador (9) e ao redor (10), ambos desligados dormindo ou coçando.
- Alvos: retaliação (1, sem alertar); (2) `sweetish_fish` da mesma cor (intervalo 100); (3) jogador, só adultos e só com filhote de urso numa caixa inflada em (8, 4, 8), com metade do alcance de seguimento; (4) Husk.
- Alimento de procriação: `sweetish_fish` da própria cor.

## 3. Efeitos primários e secundários

**Pesca e refeição.** A 5 blocos ou mais do peixe, aproxima-se (1.3). Perto, `EAT` (≤ 1) ou `FISH` (o peixe é lançado e, a menos de 1.5 nos ticks 17–24, fica preso na boca). Peixe preso (até 10 blocos) recebe ar 40 e, a cada 15 ticks, `mobAttack` de 0 ou 1.

**Ataque.** A menos de `largura + largura do alvo + 1` com visão, sorteia `MAUL` (janelas 6–7 e 18–19) ou `SWIPE` (6–7 e 16–17), com o atributo de ataque. As janelas são amostradas pelo goal e podem ser perdidas.

**Alimentação com poção.** Aceita `minecraft:potion` com efeitos não instantâneos, se não estiver digerindo: consome, devolve garrafa (fora do criativo), grava a poção, dorme `24000 × (2 + nextInt(2))` ticks e guarda `3 + nextInt(2)` jujubas. Idade e sono não bloqueiam.

**Jujubas.** Acordado, adulto e digerindo, procura um `licoroot` e coça as costas. Durante `BACKSCRATCH`, a cada 15 ticks de animação solta uma jujuba da poção (ou `jelly_bean` simples). A digestão termina quando as jujubas acabam ou o tick de animação passa de 85.

## 4. Parâmetros e fórmulas

- Vida 36; ataque 4; velocidade 0.25.
- Animações: `FISH` 35, `EAT` 40, `BACKSCRATCH` 90, `MAUL` 25, `SWIPE` 25; `EAT` adiciona a duração a sentar, `BACKSCRATCH` e `MAUL` a ficar de pé.
- Coçar: nova busca após `20 + nextInt(20)`; o primeiro lado horizontal livre ou substituível do bloco decide o ponto (precisa de chão sólido); distância aceita² 4, alinhamento de 7°; o goal encerra após 10 chamadas alinhado.
- Jujubas soltas nos ticks 15, 30, 45 e, se forem 4, 60.
- Dança a até 15 blocos de uma jukebox; movimento zerado dançando, sentado ou dormindo.
- Loot: gelatina da cor 0–3 (+0–1) e `sweetish_fish` da cor 0–1 (+0–1). Possuído pela Licowitch não solta loot.

## 5. Grafo técnico

Produtores: surgimento e procriação. Consumidores: poções (viram jujubas do mesmo efeito), `sweetish_fish`, `licoroot`, jukebox. Licowitch pode possuí-lo e então ele não ataca os aliados dela. Advancement `feed_gummy_bear`; tag `candy_mobs`; imune a `hunger`.

## 6. Autoria, estado e persistência

- Dano é do próprio urso. A jujuba nasce no mundo como item, sem dono.
- NBT: `GummyColor`, `DigestingEffect`, `JellyBeansToMake`, `BearSleeping`, `BearSitting`, `SleepTime`, `SitTime`. `BearSitting` é lido para o estado de pé; o tick corrige a partir de `SitTime`.
- Sem `licoroot` alcançável continua digerindo e não aceita nova poção (leitura estática).

## 7. Interoperabilidade e pontos para perks

- Converte uma poção em 3–4 jujubas com o mesmo efeito: multiplicador de consumíveis a considerar em perks de poção.
- Só a presença de filhote torna o jogador alvo automático; fora isso ataca por retaliação.
- Nenhuma API ou hook mutador foi verificado.

## 8. Validação e pendências

[evidência do lote](../EXACT-ENTITY-BEHAVIOR-1.0.10-LOTE-4.md): [CI run 52004308900](https://github.com/Gustavaopere/Black-Arcana/actions/runs/52004308900/job/160791627500). Revisão estática manual. Não testado: ciclo completo de digestão, poções de outros mods, amostragem das janelas de dano e o efeito das jujubas (item não reauditado aqui).
