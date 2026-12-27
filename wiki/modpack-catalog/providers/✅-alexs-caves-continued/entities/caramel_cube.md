# Caramel Cube

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático N2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

`alexscaves:caramel_cube`; `CaramelCubeEntity extends Monster`, possuível por Licowitch; MONSTER, dimensão registrada 0.8 × 0.8; ver [registro de criaturas](../EXACT-ENTITY-REGISTRY-1.0.10.md). Artefato: `alexscaves-1.0.10-neoforge+1.21.1.jar` (CurseForge 1645389, arquivo 8856293; 75.279.314 bytes; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`). Classe `8b2d804f4526ed380c0378077f22aad6ece1442aec6bb0ee7bb752090644e914`, idêntica na 1.1.3. O registro separado `alexscaves:melted_caramel` (`MeltedCaramelEntity`, MISC, 0.99 × 0.1, classe `2338b0a8f579fbe8d71974c8a157c322598d3f17f50e1f6af4e352b7d9186512`) é descrito aqui como produto.

## 2. Ativação, causalidade e condições

- Surgimento: no chão, regras de monstro; `candy_cavity`, peso 40, grupo 2–3, carga 0.9 e orçamento 0.15. `finalizeSpawn` sorteia o tamanho com `nextInt(3)` e cura.
- Goals: flutuar (1; em água ou lava, 80% de salto, velocidade 1.2); atacar (2); trocar de direção a cada 40 + `rand(60)` ticks (3); continuar pulando (4).
- Alvos: jogador (1; intervalo 10, precisa ver, |Δy| ≤ 4) e Husk (3; precisa ver).
- Ataque: exige alvo e `canAttack`; temporizador de cansaço `reducedTickDelay(300)`. O contato ocorre com distância menor que largura própria + 0.25 + largura do alvo, após ter saltado e estando no chão.
- Salto a cada 20 ticks (6 quando agressivo), com velocidade × 1.5 quando agressivo.

## 3. Efeitos primários e secundários

**Contato.** `hurt(mobAttack, ATTACK_DAMAGE)`, recarga 5.

**Ao ser ferido.** Se `Monster.hurt` aceitar o dano, solta `1 + tamanho` poças de `melted_caramel` no chão, a um raio `(tamanho + 1) × 0.5 × (0.65 + aleatório × 0.5)`, com duração `40 + 40 × tamanho` e velocidade igual à horizontal do cubo invertida.

**Ao morrer.** No servidor, com tamanho > 0: tamanho 2 gera exatamente 2 cubos de tamanho 1; tamanho 1 gera 2 ou 3 de tamanho 0. As cópias herdam persistência, nome, NoAI e invulnerabilidade.

**Poça.** Some ao expirar (padrão 40 ticks) ou sem face superior firme no bloco de baixo. Todo `LivingEntity` na caixa que não seja aliado nem caramel cube, **jogadores incluídos**, recebe `makeStuckInBlock` (0.25, 0.05, 0.25). A poça anda pela própria velocidade, multiplicada por 0.2 após cada tick.

## 4. Parâmetros e fórmulas

| Tamanho | Vida | Velocidade | Ataque |
|---|---:|---:|---:|
| 0 | 4 | 0.25 | 2 |
| 1 | 10 | 0.35 | 4 |
| 2 | 16 | 0.45 | 6 |

Fórmulas com o tamanho limitado a 0–2: vida `4 + 6t`, velocidade `0.25 + 0.1t`, ataque `2 + 2t`. Dimensões pequena 0.8, média 1.5 e grande 3.5 (a associação ao número do tamanho foi inferida dos nomes das constantes). Impulso de salto +0.1 (tamanho 1) ou +0.3 (tamanho 2). Dano de queda reduzido em 5. XP 2. Loot só no tamanho 0: `caramel` 0–2, +0–1 por Looting.

## 5. Grafo técnico

Produtores: surgimento, ovo, divisão e possessão. Consumidores: dano `mobAttack`, `makeStuckInBlock` pela poça e novos cubos na morte. Tag `candy_mobs`. Recusa o efeito `HUNGER`.

## 6. Autoria, estado e persistência

O contato é atribuído ao cubo. A poça não causa dano e não registra autor. NBT do cubo: `SlimeSize`; da poça: `DespawnsIn`. A possessão não é salva. Possuído: não derruba loot e respeita o filtro de protegidos do Licowitch.

## 7. Interoperabilidade e pontos para perks

- `setSlimeSize` reescreve os valores base de vida, velocidade e ataque: perk que mude esses valores base é sobrescrita ao redefinir o tamanho.
- Cada acerto aceito cria poças; dano de alta cadência multiplica entidades no mundo.
- As cópias da morte são entidades novas: efeitos, modificadores e dados anexados por perk não são copiados por esse método.
- Nenhuma API ou hook mutador foi verificado.

## 8. Validação e pendências

[evidência do lote](../EXACT-ENTITY-BEHAVIOR-1.0.10-LOTE-2.md): [CI run 51840314569](https://github.com/Gustavaopere/Black-Arcana/actions/runs/51840314569/job/160269320447) (cubo) e [CI run 52003331692](https://github.com/Gustavaopere/Black-Arcana/actions/runs/52003331692/job/160788469978) (poça). Revisão estática manual. Não testado em jogo: densidade de poças, divisão sob eventos de outros mods e possessão. A tabela de chaves que liga tamanho a dimensão não consta do traço.
