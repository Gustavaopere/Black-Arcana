# Corrodent

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático N2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

`alexscaves:corrodent`; `CorrodentEntity extends Monster`, com cauda `CorrodentTailEntity extends ACMultipartEntity` (0.9 × 0.9); MONSTER, 0.9 × 0.9; ver [registro de criaturas](../EXACT-ENTITY-REGISTRY-1.0.10.md). Artefato: `alexscaves-1.0.10-neoforge+1.21.1.jar` (CurseForge 1645389, arquivo 8856293; 75.279.314 bytes; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`). Classes: Corrodent `f337f8f0433783e4606d60d0b690adcd5e6069c6f691924eb09dcf8ef106c58d`, cauda `665878b3c4912cf45a0bddf749c8df40e2ebe6bdde7863ffc1c0de65a91b5056`, `CorrodentAttackGoal` `bb22fcc6535c8bb9c34bb953e7b044109ae3a2b992aa8b1cb1c3cfaf41900476`; idênticas na 1.1.3.

## 2. Ativação, causalidade e condições

- Surgimento: `checkCorrodentSpawnRules`; `forlorn_hollows`, peso 90, grupo 3–4, custo 0.4 e orçamento 0.1.
- Goals: flutuar (0); fugir da luz (1); atacar (2); cavar ao acaso (2); passear (7, intervalo 20); olhar (8–9). Alvos: retaliação (1); jogador (2; sem exigir visão).
- Fuga da luz: luz de bloco acima de 7 fora da escavação inicia 50 ticks de fuga; recua para pontos com luz abaixo de 7, cava se ficar preso por mais de 20 ticks e, ao parar no chão, volta a cavar.
- Ataque (sem fuga ativa), alcance = soma das larguras. Ocioso por mais de 40 ticks, no chão e fora do alcance: enterra-se se o caminho for inalcançável ou d > 20, senão com chance 1/20; esquiva por 60 + `rand(40)` ticks.
- Escavação livre: sem alvo, veículo ou passageiro, chance 1/20 no chão, destino a ±16, volta à superfície após 300 ticks.
- Bloco cavável: fora da tag `corrodent_blocks_digging` (`#alexscaves:unmovable` e `#c:glass_blocks`), sem fluido e que oclui.

## 3. Efeitos primários e secundários

**Mordida.** Começa com d < alcance + 1. No tick 8, com linha de visão e d < larguras + 1: `hurt(mobAttack, ATTACK_DAMAGE × 1.5)`, knockback 0.65 **independente do resultado**; o veículo do alvo recebe a velocidade dele e metade do dano. Se a checagem passar, marca para se enterrar. No mesmo tick 8, com ou sem acerto, há 50% de chance de esquivar por 60 + `rand(40)` ticks.

**Escavação.** Atravessa blocos cavando: sem gravidade dentro da parede; fora dela por 40 ticks, sobe 1 bloco com vy 0.35 e para. Não há chamada de destruição de blocos nos métodos traçados. `getCorrosionAmount` só é chamado pelo renderizador (efeito visual no cliente).

## 4. Parâmetros e fórmulas

Atributos: vida 16, armadura 2, ataque 3 (mordida 4.5), velocidade 0.25. Imune a `IN_WALL`; dano de queda reduzido em 5. Loot: `corrodent_teeth` 0–1 e `coarse_dirt` 0–2, cada um com +0–1 por Looting.

## 5. Grafo técnico

Produtores: surgimento e ovo. Consumidores: dano `mobAttack`, knockback, veículo do alvo, navegação própria de escavação e `MultipartEntityMessage`. Tags `forsaken_ignores`, `moth_dust_enrages`; advancement `defeat_corrodent`.

Cauda: acerto é recusado no servidor; com atacante num nível cliente, segue por mensagem ao corpo (sem multiplicador e sem a checagem de aliado que as partes de saurópode fazem). A cauda não é salva nem criada como entidade própria. No servidor o corpo recebe `damageSources().generic()` com o valor vindo do cliente: fonte e atacante originais se perdem.

## 6. Autoria, estado e persistência

A mordida é atribuída ao Corrodent. A classe não declara NBT próprio; fuga, enterramento e esquiva não são salvos por ela.

## 7. Interoperabilidade e pontos para perks

- `ATTACK_DAMAGE` escala a mordida com fator 1.5.
- **Dano na cauda chega como `damageSources().generic()`**: perks que dependam do autor, da arma ou de encantamentos não o verão. O servidor não compara o remetente com o id informado nem revalida o valor.
- Reduzir a luz exigida ou bloquear a escavação altera o comportamento central; o ponto observável é `canDigBlock` e a tag de bloco.
- Nenhuma API ou hook mutador foi verificado.

## 8. Validação e pendências

[evidência do lote](../EXACT-ENTITY-BEHAVIOR-1.0.10-LOTE-2.md): [CI run 51840314569](https://github.com/Gustavaopere/Black-Arcana/actions/runs/51840314569/job/160269320447) (criatura e goals), [CI run 52003331692](https://github.com/Gustavaopere/Black-Arcana/actions/runs/52003331692/job/160788469978) (cauda e tag) e [CI run 52004308900](https://github.com/Gustavaopere/Black-Arcana/actions/runs/52004308900/job/160791627500) (`ACMultipartEntity` e mensagem). Revisão estática manual. Não testado em jogo: travamentos em parede, interação com claims e rota de projéteis na cauda.
