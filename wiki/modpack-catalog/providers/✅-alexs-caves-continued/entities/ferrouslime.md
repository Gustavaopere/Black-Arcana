# Ferrouslime

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático N2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

`alexscaves:ferrouslime`; `FerrouslimeEntity extends Monster`; MONSTER, dimensão registrada 0.85 × 0.85; ver [registro de criaturas](../EXACT-ENTITY-REGISTRY-1.0.10.md). Artefato: `alexscaves-1.0.10-neoforge+1.21.1.jar` (CurseForge 1645389, arquivo 8856293; 75.279.314 bytes; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`). Classe `edae8c5da6ba553f04039bfc49d421392dd99327e634b43c34b62d9307a2302f`; `FormGoal` `789189a15c1900beaa6d76236315e6281fe0d75c676e1d041d55e520a1761ab6`; `MeleeGoal` `1e91d32c9a7afcaed8eb8a7c148eca1cad614273a1eb40f36de17676cd2e3756`; `MoveController` `8dda3550eef25330a97d8d077d35d6c6c291fb863b27f8b78dfe5401d6cfe89f`. Todas idênticas na 1.1.3.

## 2. Ativação, causalidade e condições

- Surgimento: no chão, regras de monstro; `magnetic_caves`, peso 200, grupo 1–2. `finalizeSpawn` sorteia `1 + nextInt(2)` cabeças.
- Goals: flutuar (0); `MeleeGoal` (1); `FormGoal`, a fusão (2); passeio (2; velocidade 1.0, intervalo 20); olhar jogador a 8 blocos (3); olhar ao redor (3).
- Alvos: retaliação (1); `MobTarget3DGoal` para jogador com visão (2), cuja caixa de busca é inflada pela distância de seguimento em todos os eixos.
- Sem gravidade e sem dano de queda; navegação e controle de movimento voadores.

## 3. Efeitos primários e secundários

**Golpe imediato.** Com distância menor que `1 + tamanho`, linha de visão e recarga zerada, o goal chama `doHurtTarget` (que arma `ATTACK_TICK` = 10 e executa o ataque de `Monster`), com recarga 10.

**Golpe atrasado, em `tick()`.** Com `ATTACK_TICK` em 0, enquanto o progresso de ataque for ≥ 3 (cai de 5, 1 por tick) e a distância for menor que o tamanho (sem o `+1`), pede `mobAttack` de `4 + 2 × cabeças`, **sem teto**, em até 3 chamadas; a aceitação depende da invulnerabilidade do alvo.

**Fusão.** Pode fundir quem está vivo e com recarga de fusão ≤ 0. Procura o candidato mais próximo numa caixa inflada em 30 (nova varredura a cada 20 chamadas com alvo, 100 sem). Funde quando a distância é ≤ `0.5 + (largura₁ + largura₂)/2`: soma as cabeças **sem teto**, o outro é descartado (`DISCARDED`) e a recarga vira 600.

**Divisão.** No servidor, com alvo vivo, movimento < 0.1 por mais de 40 ticks e recarga ≤ 0: divide em `h/2` e o restante (exige 2 cabeças ou mais, recarga 1200) e descarta o original. Ao ser removido morto com 2 cabeças ou mais, gera dois filhos com recarga 1200. Os filhos copiam nome, NoAI e invulnerabilidade.

## 4. Parâmetros e fórmulas

- Base: vida 10, ataque 2, velocidade 0.35, XP 2.
- Ao mudar o número de cabeças, o progresso de fusão zera; 5 ticks depois a vida máxima base vira `clamp(10h, 10, 100)`, o ataque base `clamp(2h, 2, 10)` e o ser é curado em `ceil(máxima − atual)`.
- Tamanho: `min((ln(h − 1 + fusão) + 1) × 1.2, 3.2)`, com fusão = 1 em repouso. 1 cabeça: 1.2; 2: ≈ 2.03; 3: ≈ 2.52; 4: ≈ 2.86; 5: ≈ 3.13; 6 ou mais: 3.2. Dimensões = base × tamanho; altura dos olhos 0.625 × altura.
- Loot só quando as cabeças são ≤ 1: `ferrouslime_ball` 0–1, +0–1 por Looting.

## 5. Grafo técnico

Produtores: surgimento, fusão, divisão. Consumidores: dano `mobAttack`, poção de Magnetizing (`ferrouslime_ball`, ver [efeito](../effects/magnetizing.md)). Recusa o efeito `magnetizing`. Tags: `notor_ignores`, `fall_damage_immune`.

## 6. Autoria, estado e persistência

O autor do dano é o próprio slime. A classe não declara `addAdditionalSaveData` nem `readAdditionalSaveData`: o número de cabeças não é gravado por ela (o comportamento após recarregar o mundo não foi testado).

## 7. Interoperabilidade e pontos para perks

- O golpe atrasado usa `4 + 2 × cabeças` literal e ignora `ATTACK_DAMAGE`; o golpe imediato usa o atributo, limitado a 10 pelo `clamp` do valor base.
- Vida e ataque base são regravados a cada mudança de cabeças; um perk que altere o valor base é sobrescrito, modificadores não são removidos por essa chamada.
- Fusão e divisão descartam entidades: marcas, anexos ou contadores ligados a um slime não passam aos filhos por este código.
- Nenhuma API ou hook mutador foi verificado.

## 8. Validação e pendências

[evidência do lote](../EXACT-ENTITY-BEHAVIOR-1.0.10-LOTE-3.md): [CI run 52003331692](https://github.com/Gustavaopere/Black-Arcana/actions/runs/52003331692/job/160788469978). Revisão estática manual. Não testado: cadência real dos dois golpes, fusão de muitos slimes, persistência do tamanho após recarregar e desempenho com cabeças sem teto.
