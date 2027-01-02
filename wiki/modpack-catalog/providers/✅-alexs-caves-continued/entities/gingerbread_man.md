# Gingerbread Man

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático N2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

`alexscaves:gingerbread_man`; `GingerbreadManEntity extends Monster implements IAnimatedEntity, IDancesToJukebox, PossessedByLicowitch, TargetsDroppedItems`; categoria MONSTER, 0.5 × 0.9; ver [registro de criaturas](../EXACT-ENTITY-REGISTRY-1.0.10.md). Artefato: `alexscaves-1.0.10-neoforge+1.21.1.jar` (CurseForge 1645389, arquivo 8856293; 75.279.314 bytes; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`). Classes: `GingerbreadManEntity` `ad5a7135dd3dee7444cb2854e4acf974a8b8699e30adbabedbd916f294b40944`; `GingerbreadManEntity$SitGoal` `bda922987de9fb1613dee37d33525eb8b86c70edbcee2dec9a53fe18c18536ad`; `GingerbreadManAttackGoal` `d0663aa1dc067ad472335f33e1e63de2d4b9c82d16f0f7f6aa987307a513b609`; `GingerbreadManFleeGoal` `47f7efd83100d1ae2f51bd3adeed9dacf827c7e00ef0b227fdf71288720976a2`; `GingerbreadManOpenDoorGoal` `91ff66e3101ac4e3ffcb8374484b3be82fd57d4248c9baec6c80de095d19ccdf`; `GingerbreadManStealGoal` `b6ae64af30ce2ff6432a8ae610b5f8b1244c1456e1ad1397b1221e30fd7a738b`; `GingerbreadManStoreStolenItemsGoal` `fbc1e875f7e25d06136ea6d09d46ffc3fa1bdd02f64e2be896c00ae5cadb2e41`; `GingerbreadManTargetEverythingGoal` `fff888571e8f9274ce689e5ea87cb24c200de05f0d1a252b84a31326d3a955ad`; `MobTargetItemGoal` `25ac931df9169cc43288c9ca3c835b600253dc50b8f2807cc3c1e0982235b7f5`; `MobTargetItemGoal$1` `4c89cc4b7f07d020551cdd581b8e551640e18a8ac3869089234ace22835d1c2f`; `MobTargetItemGoal$Sorter` `30675a76f84cf4c36ef3ddadb91ee035c2424d989e134b9606493abe2da8f2aa`; `MobWanderThroughStructureGoal` `faf86528e9be46064b5f8c1903b7074e3d284462ac50ceb0a600b813125c094b`; `TargetsDroppedItems` `b0af1ba8fcee4d67fa999946495bf47ac0ed6c2d83954180ee0fe3e3406aa5a4`. Diferem na 1.1.3: `GingerbreadManEntity`, `GingerbreadManEntity$SitGoal`; a ficha descreve só a 1.0.10.

## 2. Ativação, causalidade e condições

- Surgimento: checagem de monstro sob qualquer luz; a estrutura `gingerbread_town` (bioma `candy_cavity`) sobrescreve monstros com grupo de 4. Variante `nextInt(9)`.
- Goals: flutuar (0); porta (1); sentar (2); fugir (3); atacar (4); roubar (5); guardar (6); andar pela vila (7; tag `gingerbread_men_wander_through`); passeio (8); seguir quem segura poção (9); olhar (10, 11).
- Alvos: item no chão (1); qualquer `LivingEntity` fora do próprio time, só se nascido de forno (2); retaliação (3); Husk (4).
- Item no chão: só com a mão secundária vazia e o braço dominante presente. Nascido de forno aceita qualquer item; os demais, só a tag `gingerbread_man_steals` (12 doces).

## 3. Efeitos primários e secundários

**Roubo** (não nascido de forno): escolhe ao acaso uma entidade a até 20 blocos cujo inventário tenha item roubável (exclui jogador criativo e outros biscoitos), chega perto com visada, no tick 8 do golpe tira 1 item e foge.

**Depósito:** leva o item a um `gingerbarrel` (último usado ou POI a até 32). Se estiver a menos de 1.5 **ou sem linha de visão** até o barril, executa o depósito; pela leitura estática isso permite depositar à distância com a visada bloqueada. Com 9 ou mais tipos roubáveis no barril, consome 1 de cada e acrescenta uma peça de armadura de biscoito (25% cada); o resto do item roubado pode se perder nesse caso.

**Ataque:** golpe no tick 8; acertando, foge.

**Perda de membros:** dano aceito ≥ 1 pode arrancar perna ou braço. Braço dominante larga a mão principal; o outro, a secundária. Com loot permitido e fora do caso de forno, 50% de largar `gingerbread_crumbs`.

**Nascido de forno:** depois de 2000 ticks morre e larga o que segura; sem loot nem XP.

## 4. Parâmetros e fórmulas

- Vida 10; ataque 2; velocidade 0.45; alcance 48. Itens nas mãos têm queda garantida; abre e atravessa portas.
- Ataque: alcance `larguras + 1`; fuga após acerto `120 + nextInt(60)` ticks (forno: 0). Fuga: `getPosAway(20, 7)`, 1.5 se a ≤ 5 blocos, senão 1.0.
- Roubo: chance 1/60 por avaliação; recarga `120 + nextInt(120)`.
- Depósito: recarga `20 + nextInt(30)` (10 ao reusar o barril); barril abre nos ticks 6–11 e recebe em ≥ 12.
- Busca de item: caixa ±10; recarga de caminho `30 + nextInt(40)`; coleta a distância² < 3. A chance do goal é calculada na construção, antes de se saber se é de forno: pela leitura estática vale 50 para todos.
- Perda de membro: com as duas pernas (ou vida ≤ 0) e moeda, perde uma perna; senão 50% de perder um braço (pode sortear um já perdido).
- Ocioso: `nextInt(150) == 0`: senta `100 + nextInt(80)` ticks ou anima (acenar 35, cair 50, pular 20). Golpe 15. Dança a até 15 de um jukebox.
- Loot: `gingerbread_crumbs` 0–1 (+0–1 Looting).

## 5. Grafo técnico

Produtores: estrutura, biomas e forno de confeitaria (chamador não traçado). Consumidores: inventários de terceiros, `GingerbreadDoorBlock`, POI e `gingerbarrel`, `HopperBlockEntity.addItem`. Tag `candy_mobs`.

## 6. Autoria, estado e persistência

- Time por cor e a marca de forno só são atribuídos por `ConfectionOvenBlockEntity` e pela leitura de NBT.
- Possuído por Licowitch: sem fogo amigo e sem loot.
- NBT: `Variant`, `CarryingItem`, `OvenSpawned`, `GingerbreadTeamColor`, `OvenDespawnCooldown` e os quatro `Lost...`. Não salva os contadores de sentar e fugir, o barril nem o possuidor.
- Ao recarregar, as marcas de membro perdido mudam de falso para verdadeiro e podem repetir partículas, migalhas e queda de item (estático, não testado). Imune a fome.

## 7. Interoperabilidade e pontos para perks

- Ponto conceitual de proteção contra roubo: o filtro de entidades do goal de roubo e a tag `gingerbread_man_steals`.
- A retirada altera o inventário diretamente; nenhum evento cancelável foi verificado.
- Nenhuma API ou hook mutador foi verificado.

## 8. Validação e pendências

[evidência do lote](../EXACT-ENTITY-BEHAVIOR-1.0.10-LOTE-5.md): [CI run 52004308900](https://github.com/Gustavaopere/Black-Arcana/actions/runs/52004308900/job/160791627500); tags em [CI run 52292043353](https://github.com/Gustavaopere/Black-Arcana/actions/runs/52292043353/job/161717717260). Revisão estática manual. Pendente: `ConfectionOvenBlockEntity.makeGingerbreadMen` (criação e time) não foi traçado. Não testado: roubo em jogo, depósito sem visada, recarga após perda de membro.
