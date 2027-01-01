# Gumbeeper

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático N2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

`alexscaves:gumbeeper`; `GumbeeperEntity extends Monster implements PowerableMob, PossessedByLicowitch`; categoria MONSTER, 0.8 × 1.6; ver [registro de criaturas](../EXACT-ENTITY-REGISTRY-1.0.10.md). Artefato: `alexscaves-1.0.10-neoforge+1.21.1.jar` (CurseForge 1645389, arquivo 8856293; 75.279.314 bytes; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`). Classes: `GumbeeperEntity` `6a24f05a730218352a083da32f233c3d48fb5f85a6f24f1ba45d78c422b0266c`; `GumbeeperEntity$1` `bd20eb4862d8f258ae55ad54ce3c48fda0b41b2cf00a696e4e64840d2fba9a33`; `GumbeeperEntity$AttackGoal` `41090542d6974f69a0464ec5b014d13a504e2c276f661a598a717566c09a9151`; `GumballEntity` `343cc816bcb545241205a6dd1f94c34c37990273aa360bfc82c9fb9485f0f535`; `GroundPathNavigatorNoSpin` `db774c9649f6a77326dfc59ee3b52f3834b17cb524504867e826812aa0fd5246`. Diferem na 1.1.3: `GumballEntity`; a ficha descreve só a 1.0.10.

## 2. Ativação, causalidade e condições

- Surgimento: `candy_cavity`, peso 100, grupo 1–2 (custo de surgimento: carga 1.0, orçamento 0.3). Exige as regras de monstro e `nextInt(10) == 0`.
- Goals: flutuar (0); fugir de Cat (1; 10 blocos, velocidades 1.0/1.2); ataque à distância (2); passeio (3; 1.0, intervalo 45); olhar para jogador a 15 blocos (4); olhar ao redor (5).
- Alvos: retaliação (1, sem alertar outros); jogador e Husk (2, exigem visão, não exigem caminho). `canAttack` recusa aliados do Licowitch que o possui.
- **Sem munição** (6 gumballs iniciais): a menos de `largura do alvo + 1.5` começa a explodir; mais longe, persegue a 1.5.
- **Com munição:** a menos de 16 e com linha até o olho do alvo, para e circula; senão aproxima a 1.0. A carga só sobe com munição e linha de visão.
- Item da tag `creeper_igniters` usado nele liga a explosão (o item perde 1 de durabilidade).

## 3. Efeitos primários e secundários

**Tiro.** Carga sobe `min(1, carga + 0.1)` por chamada do goal (carregado: 0.3). O mostrador gira no máximo 10° por tick até `450 × carga` e volta 30° por tick quando a carga zera. Dispara com gumballs > 0, mostrador ≥ 450 e carga 1: partindo do repouso, ao menos 45 ticks. Carregado lança 3 (as laterais com mira deslocada ±3 blocos), normal lança 1. Depois subtrai 1 de munição (carregado: só com chance 0.33).

**Gumball.** Projétil que quica em blocos e entidades; some ao passar do máximo de quiques (5; carregado 10). Pode atingir a mesma entidade de novo após um quique, sujeito à invulnerabilidade.

**Explosão.** Não é explosão do Minecraft. Após 20 ticks acesos, solta 15 a 19 gumballs (carregado 30 a 34; o limite do laço é resorteado a cada volta) em direções aleatórias com viés para cima, e o Gumbeeper é descartado (`discard`). Não há dano em área nem a blocos; por esse caminho também não há morte, loot ou advancement. Se o alvo se afastar, o goal não desarma a explosão já ligada.

## 4. Parâmetros e fórmulas

- Vida 14; armadura 4; ataque 4; velocidade 0.2; alcance de seguimento 32.
- Tiro: origem `+(0, 0.3, 0.4)` girado pelo corpo; mira a 60% da altura do alvo, mais `0.2 × distância horizontal` em y; velocidade 1.2; imprecisão `14 − 4 × id da dificuldade`.
- Dano do gumball = atributo de ataque (carregado: +2). Gravidade do projétil 0.08.
- Circular: após 20 chamadas, 30% de inverter o lado e 30% de inverter avanço/recuo; recua se distância < 5, avança se > 12; `strafe(±1, ±0.5)`.
- Raio (`thunderHit`) deixa carregado; carregado cura 1 a cada 150 ticks. Imune a fome.
- Loot: `gumball_pile` 0–2 (+0–1 Looting), pólvora 0–1 (+0–1). Disco `music_disc_tasty_fragment` se o causador do dano for um Caniac.

## 5. Grafo técnico

Produtores: surgimento; item acendedor; raio. Consumidores: `GumballEntity` (tipo de dano próprio `gumball`), gato (fuga). O campo `catScareTime` é armado na fuga e nenhum método traçado da classe o lê. Advancement `defeat_gumbeeper` (`player_killed_entity`); tags `c:creepers` e `candy_mobs`.

## 6. Autoria, estado e persistência

- O tiro usa o Gumbeeper como dono e o dano leva esse dono. Não atinge o dono nem entidades aliadas a ele; Gumbeeper possuído não fere aliados do Licowitch.
- Os gumballs da explosão também recebem o Gumbeeper como dono, mas ele é descartado no mesmo momento. Inferência não testada: quando o jogo não resolver mais o dono, o dano fica sem atacante e os filtros de aliado deixam de valer.
- NBT: `Charged` e `Gumballs`. A explosão em andamento não é salva. O gumball só grava a cor.

## 7. Interoperabilidade e pontos para perks

- Ponto de atribuição: `causeGumballDamage(registryAccess, owner)`; cobre o tiro, não é garantido para a explosão.
- Efeitos de "explosão" de outros mods não são acionados por este caminho, pois não há `Explosion` nele.
- Nenhuma API ou hook mutador foi verificado.

## 8. Validação e pendências

[evidência do lote](../EXACT-ENTITY-BEHAVIOR-1.0.10-LOTE-5.md): [CI run 52004308900](https://github.com/Gustavaopere/Black-Arcana/actions/runs/52004308900/job/160791627500); atualizador e gumball também em [CI run 52831623352](https://github.com/Gustavaopere/Black-Arcana/actions/runs/52831623352/job/163542520484). Revisão estática manual. Não testado: cadência real de tiro depois do primeiro, dono dos gumballs após o descarte e interação com mods de explosão.
