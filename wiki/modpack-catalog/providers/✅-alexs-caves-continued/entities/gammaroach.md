# Gammaroach

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático N2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

`alexscaves:gammaroach`; `GammaroachEntity extends PathfinderMob implements IAnimatedEntity`; categoria AMBIENT, 1.25 × 0.9; ver [registro de criaturas](../EXACT-ENTITY-REGISTRY-1.0.10.md). Artefato: `alexscaves-1.0.10-neoforge+1.21.1.jar` (CurseForge 1645389, arquivo 8856293; 75.279.314 bytes; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`). Classes: `GammaroachEntity` `f00a1d2d52681643aa00f3dd20d7d4231b78498a9aed988e854c88f81e94cc1c`; `GammaroachEntity$MeleeGoal` `9037560d0714aa22034439034acea723ca26e9c72fc59786ff0ad661fd9783a8`. Todas idênticas na 1.1.3.

## 2. Ativação, causalidade e condições

- Surgimento: `toxic_caves`, lista ambiente, peso 55, grupo 8. Recusa se a luz do céu for maior que `nextInt(32)`; depois exige brilho local (com escurecimento 10 em tempestade) ≤ `nextInt(8)` e as regras de mob.
- Goals: flutuar (0); `MeleeGoal` (1); passeio (2; velocidade 1.0, intervalo 45); olhar para jogador a 15 blocos (3); olhar ao redor (4).
- Alvos: retaliação (1, sem alertar outros); (2) `LivingEntity` com o efeito `irradiated` que não seja Raycat (intervalo 20, sem exigir visão, exigindo caminho).
- Sobe degraus de 1.1; prefere lugares escuros (valor de caminhada `0.5 − máx(luz de bloco, céu)`); imune a `irradiated`.
- Some quando distante, a menos que tenha nome, esteja alimentado ou a regra herdada exija persistência.

## 3. Efeitos primários e secundários

**Borrifo.** Um dano aceito, vindo de `LivingEntity` sem `irradiated`, dispara o borrifo se a recarga for ≤ 0 e não houver animação. No tick 10 da animação, cria uma `AreaEffectCloud` em `y + 0.2` com `irradiated` (duração 2000, amplificador padrão). Ticks 10–30 emitem partículas no cliente.

**Arremesso de mob.** A cada `120 + nextInt(100)` chamadas do goal, com alvo vivo, escolhe o `Mob` hostil (`Enemy`) mais próximo que não seja Gammaroach, não seja passageiro e esteja a mais de 5 blocos, numa caixa inflada em (30, 12, 30). Não há filtro de chefe nem de tag. A menos de `1.5 + largura do mob`, o mob monta na barata (montaria forçada) e sofre 1 de dano `cactus`.

**Investida.** A menos de `1.5 + largura do alvo`, inicia `RAM`; nas chamadas do goal com tick de animação 9–14 pede `mobAttack` com o atributo de ataque e solta o mob carregado. Parar o goal também o solta e rearma o contador em 20.

## 4. Parâmetros e fórmulas

- Vida 14; ataque 2; velocidade 0.4.
- `SPRAY` dura 40 ticks, `RAM` 25; o movimento é zerado durante as duas.
- Recarga do borrifo: `10000 + nextInt(24000)` ticks.
- Nuvem: raio 2.3, duração 200, espera 10, `radiusPerTick = −raio / duração`, cor 7853582, partícula `gammaroach`.
- Alimentação: item `spelunkie`, quando a interação herdada não devolve SUCCESS e (no servidor o alvo é o jogador) ou ainda não está alimentada: consome (fora do criativo), marca `fed`, apaga o último agressor e o alvo, evento 49.
- Loot: `toxic_paste` 0–3, +0–1 por Looting.

## 5. Grafo técnico

Produtores: surgimento no bioma; dano recebido (borrifo). Consumidores: nuvem de `irradiated`, `mobAttack`, dano `cactus` na captura. Qualquer ser irradiado vira candidato a alvo, inclusive um jogador irradiado pela própria nuvem. Advancement `feed_gammaroach`; tags `resists_radiation`, `arthropod`, `sensitive_to_bane_of_arthropods`.

## 6. Autoria, estado e persistência

- O golpe `RAM` é `mobAttack` da barata. O dano da captura é `cactus`, sem atacante.
- A nuvem é criada sem `setOwner`: efeito e mortes decorrentes não têm dono por esse caminho.
- NBT grava só `SprayCooldown`. `fed` não é salvo: pela leitura estática, após recarregar a barata volta a poder sumir e a aceitar alimento (não testado).

## 7. Interoperabilidade e pontos para perks

- Atribuição por autor não alcança a nuvem nem a captura; um perk teria de ligá-las à barata por outro meio, não verificado.
- O mob arremessado é movido por montaria forçada, inclusive hostis de outros mods que implementem `Enemy`.
- Nenhuma API ou hook mutador foi verificado.

## 8. Validação e pendências

[evidência do lote](../EXACT-ENTITY-BEHAVIOR-1.0.10-LOTE-4.md): [CI run 52004308900](https://github.com/Gustavaopere/Black-Arcana/actions/runs/52004308900/job/160791627500). Revisão estática manual do bytecode e dos recursos. Não testado: borrifo em jogo, captura de chefes, imunidades de outros mods à montaria e estado após recarregar.
