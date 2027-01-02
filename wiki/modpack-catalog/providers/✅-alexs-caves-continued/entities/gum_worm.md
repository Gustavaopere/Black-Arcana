# Gum Worm

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático N2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

`alexscaves:gum_worm`; `GumWormEntity extends Monster implements ICustomCollisions, KaijuMob, ShakesScreen, CullingBoundsEntity`; categoria MONSTER, 3.5 × 2.7, rastreio 14, imune a fogo; ver [registro de criaturas](../EXACT-ENTITY-REGISTRY-1.0.10.md). Artefato: `alexscaves-1.0.10-neoforge+1.21.1.jar` (CurseForge 1645389, arquivo 8856293; 75.279.314 bytes; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`). Classes: `GumWormEntity` `3995265776c48c419705e69df45ded2ae5f765bd2ab5d0dc12efb33034bf7eff`; `GumWormEntity$MoveController` `467f43aad758c30420b68faf0479f056643c1a8b35e88e3d1405211034d1d4d2`; `GumWormEntity$Navigator` `8383898a2682f0337c7e84fa100fa051a6731f5a9818396090c2010ac05f07f4`; `GumWormSegmentEntity` `b112e1b579368872a45464510902b2a6a728e38cdd8d320aa59bb9aa0013e09c`; `GumWormRidingGoal` `07831a24079a3c0776aa0fa6f2b6b4838ad7a46675eeef757d6b6cb2c296e324`; `GumWormAttackGoal` `2b15cb9ef6c53b36c5327c870773d780dfedc9905c636497696dbb037e681383`; `GumWormDestroyGobthumperGoal` `84d57376ed87ba936eb24606a969fc28dcd84cfd706388273ac8b9b02ce9a67b`; `GumWormLeapRandomlyGoal` `2f97fb12de6c024240860cca8bdfa1ffb5c0c8ef7ca010a08d78abe2699a9574`; `GumWormDigRandomlyGoal` `766b6974237426f2b48d676faa133e9d88cfaac74222c2741edd2e52f9d60bb7`; `CandyCaneHookEntity` `e590bb67ea2b594861a30b05a5099fbd5eafe2920ff867883aaa6fd7cec478f8`. Diferem na 1.1.3: `GumWormEntity`, `GumWormEntity$MoveController`, `GumWormEntity$Navigator`, `GumWormSegmentEntity`, `CandyCaneHookEntity`; a ficha descreve só a 1.0.10.

## 2. Ativação, causalidade e condições

- Surgimento: `candy_cavity`, peso 80, grupo 1 (carga 1.2, orçamento 0.2); regras de monstro e `nextInt(6) == 0`. `finalizeSpawn` cria `15 + nextInt(5)` segmentos; no surgimento natural também reposiciona o verme.
- Goals: montaria (0); atacar (1); destruir Gobthumper (2); salto aleatório (3); cavar (4). Alvo: retaliação.
- `removeWhenFarAway` só devolve verdadeiro **abaixo** de 256 blocos (`d² < 65536`).
- Escava qualquer bloco fora da tag `gum_worm_blocks_digging` (`#alexscaves:unmovable`), inclusive ar; prefere a tag `gum_worm_favored_digging` (chocolate, glacê, bolo, biscoito, massa).

## 3. Efeitos primários e secundários

**Ataque.** O salto só começa com o alvo a **mais de 13** blocos, no chão ou dentro de parede; mais perto, só persegue. A recarga do salto é testada com `>= 0`, sempre verdadeiro: pela leitura estática ela não impede novo salto. Com a boca aberta (saltando ou a menos de `15 + largura`), fere por `mobAttack` os vivos na caixa da boca, com repulsão.

**Gobthumper.** Com a posição memorizada, salta até o bloco e o destrói sem drop.

**Montaria.** O `candy_cane_hook` puxa o jogador até o assento (segmento de índice 3) e o servidor o monta a menos de 4 blocos, se não estiver agachado nem recolhendo. O jogador guia pelo movimento lateral, salta e abre a boca. A mordida em montaria é atribuída **ao verme**, não ao cavaleiro. Sem ganchos presos, os passageiros são ejetados.

**Segmentos.** Dano num segmento é repassado à cabeça com a **fonte original** (a autoria se mantém, diferente das caudas `ACMultipart`). Dano de apinhamento 6 num segmento também chega à cabeça.

## 4. Parâmetros e fórmulas

- Vida 150; armadura 10; ataque 9; velocidade 0.25; gravidade 0.15; seguimento 128.
- Boca: caixa inflada em 1 (3 saltando); dano = atributo, repulsão 2. Recarga após acertar o alvo: 100 em salto, 20 na mordida; recarga do salto 300 (330 se iniciado dentro de parede).
- Salto de ataque: duração `15 + nextInt(8)` ticks, altura `0.2 + 0.2 × aleatório`, velocidade `0.1 × atual + 0.1 × vetor ao alvo + (1 − t/duração) × 8 × altura`.
- Salto aleatório: dentro de parede, sem alvo; duração `15 + nextInt(10)`, altura `0.4–0.65`, alcance `0.3–0.5`.
- Montado: velocidade 3.0; salto `10 + teto(0.2 × força)` ticks; boca forçada 40 ticks.
- Gancho: encantamentos `far_flung`, `sharp_cane`, `straight_hook` alteram alcance, dano e gravidade.
- Loot: `sweet_tooth` 2–4, sem bônus de Looting. Tremor de tela a até 64.

## 5. Grafo técnico

Produtores: surgimento; dano (retaliação); Gobthumper; gancho. Consumidores: segmentos, jogador montado, blocos. Advancement `defeat_gum_worm`; tags `fall_damage_immune` e `candy_mobs`.

## 6. Autoria, estado e persistência

- Não sofre dano de parede, cacto, afogamento, queda nem do próprio cavaleiro (cabeça e segmentos recusam a fonte do cavaleiro). Imune a fome; não é empurrável.
- Alvos excluídos da mordida: ele mesmo, aliados, o cavaleiro e o mesmo tipo de entidade.
- NBT: posição do Gobthumper, UUID do segmento de montaria, `TempSummon`; cada segmento grava os UUIDs da cadeia e o índice. Segmento sem frente ou cabeça é descartado no servidor após 3 ticks.

## 7. Interoperabilidade e pontos para perks

- Dano em qualquer segmento conta para a cabeça com o atacante preservado: perks por autor funcionam nesse caminho pela leitura estática.
- Abates da mordida montada não são creditados ao jogador.
- Nenhuma API ou hook mutador foi verificado.

## 8. Validação e pendências

[evidência do lote](../EXACT-ENTITY-BEHAVIOR-1.0.10-LOTE-5.md): [CI run 52004308900](https://github.com/Gustavaopere/Black-Arcana/actions/runs/52004308900/job/160791627500); segmentos, gancho e tags de bloco em [CI run 52831623352](https://github.com/Gustavaopere/Black-Arcana/actions/runs/52831623352/job/163542520484). Revisão estática manual. Não testado: salto em jogo, montaria em servidor dedicado, Gobthumper e proteção de blocos de outros mods.
