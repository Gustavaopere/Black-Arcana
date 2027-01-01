# Gloomoth

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático N2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

`alexscaves:gloomoth`; `GloomothEntity extends PathfinderMob implements UnderzealotSacrifice, CullingBoundsEntity`; categoria AMBIENT, 0.99 × 0.99, alcance de rastreio 12, intervalo de atualização 1; ver [registro de criaturas](../EXACT-ENTITY-REGISTRY-1.0.10.md). Artefato: `alexscaves-1.0.10-neoforge+1.21.1.jar` (CurseForge 1645389, arquivo 8856293; 75.279.314 bytes; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`). Classes: `GloomothEntity` `d8dd4c8df00690fa671ab3373c2fc17b1f28cd753a284b09172e300515559a54`; `GloomothEntity$FlightMoveHelper` `dd6f9d2d904f9a3ac8de8776a8b8b3ce691663e5af83c97a92c4895868d82eb7`; `GloomothEntity$1` `ddb05dfea8147d355fdca28283da123b42a39b740f1eeef6b341e1c77f62aeb5`; `GloomothFleeMothBallsGoal` `68d6e6dcd73a10a123a649fafe8af9b8c1a0e20891dec61deed0126653d18af1`; `GloomothFindLightGoal` `b4d44581769cca1fc345f8c0ba87f909eb1d5ad45b437bf82dc92b94f7f658f7`; `GloomothFlightGoal` `202570c6ab890bce52cda902183517f5c7a082f83e0e6b2a0fc2ad2b8fd0ad6d`. Todas idênticas na 1.1.3.

## 2. Ativação, causalidade e condições

- Surgimento: `forlorn_hollows`, ambiente, peso 20, grupo 4. Mesma checagem de luz e regras de mob do Gammaroach, mais 5 blocos vazios da posição para cima. Surgimento natural já nasce voando e sobe até `3 + nextInt(5)` blocos vazios.
- Goals: flutuar (0); fugir de naftalina (1); procurar luz (2, alcance 32); voar (3). Sem alvos e sem ataque.
- Sem dano de queda; filhotes não voam.

## 3. Efeitos primários e secundários

**Orbitar luz.** Sem luz memorizada, procura um bloco da tag `gloomoth_light_sources` com emissão > 0 e o centro visível (raio de colisão a partir dos olhos sem acerto). Ao chegar (distância aceita `largura + 1`) memoriza `lightPos`. Depois voa em órbita dela.

**Naftalina.** A luz é recusada se um POI `moth_ball` a até 10 blocos **da luz** estiver a menos de `2 × BALLS` blocos **da mariposa**. Na fuga, o POI mais próximo num raio de 20 conta se a distância à mariposa for menor que `4 × BALLS`; ela foge até ficar a √32 ou mais.

**Sacrifício.** Os Underzealots podem capturá-la (distância ao chão < 4) e chamar o sacrifício com 300 ticks. A contagem corre no servidor mesmo sem passageiro; abaixo de 10 emite partículas; abaixo de 0, se o veículo for Underzealot ele conclui o ritual; a mariposa desmonta e é convertida (`convertTo`) em Watcher.

## 4. Parâmetros e fórmulas

- Vida 4; velocidade 0.2. Controle de voo: `speedModifier × MOVEMENT_SPEED × 3`, sem gravidade enquanto se move.
- Busca de luz: espera `50 + nextInt(50)` (ajustada pelo intervalo reduzido de goal); memória revista a cada `40 + nextInt(100)` ticks e apagada se ficar a distância² ≥ 256, sair da tag ou apagar.
- Fuga: avaliada quando `nextInt(20) == 0` ou a cada 10 ticks de jogo; até 15 tentativas de posição (32, 15); velocidade 1.0.
- Órbita: raio `1 + aleatório × 4`, altura `aleatório × 2`, velocidade 1.1. Sem luz: deslocamentos de −5 a +4, velocidade 1.0; em céu aberto, chão `+ 4 + nextInt(3)`.
- Loot: `moth_dust` 0–2, +0–2 por Looting; não há loot se o causador do dano for Forsaken ou Vesper.

## 5. Grafo técnico

Produtores: surgimento. Consumidores e consumidos: blocos da tag `gloomoth_light_sources`; POI de naftalina; goals `UnderzealotCaptureSacrificeGoal` e `UnderzealotSacrificeGoal`; conversão em Watcher. Advancement `defeat_gloomoth`; tags `arthropod`, `fall_damage_immune`, `sensitive_to_bane_of_arthropods`.

## 6. Autoria, estado e persistência

Não causa dano. `lightPos` e a contagem de sacrifício não são gravados (a classe não declara `addAdditionalSaveData`). A conversão cria outra entidade: marcas ou anexos ligados à mariposa não têm transferência garantida por este código.

## 7. Interoperabilidade e pontos para perks

- O sacrifício é uma fonte de Watcher; capturar ou matar a mariposa antes do fim interrompe a cadeia (inferência estática).
- Naftalina é o repelente previsto; o alcance depende do número de bolas no bloco.
- Nenhuma API ou hook mutador foi verificado.

## 8. Validação e pendências

[evidência do lote](../EXACT-ENTITY-BEHAVIOR-1.0.10-LOTE-4.md): [CI run 52004308900](https://github.com/Gustavaopere/Black-Arcana/actions/runs/52004308900/job/160791627500) e [CI run 52057940733](https://github.com/Gustavaopere/Black-Arcana/actions/runs/52057940733/job/160964019435) (goals do Underzealot). Revisão estática manual. Não testado: quais blocos da tag passam no raio de visão, comportamento após recarregar e o ritual completo em jogo.
