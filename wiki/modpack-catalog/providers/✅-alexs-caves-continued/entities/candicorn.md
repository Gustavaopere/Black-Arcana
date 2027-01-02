# Candicorn

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático N2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

`alexscaves:candicorn`; `CandicornEntity extends TamableAnimal`, montável, selável e possuível por Licowitch (`KeybindUsingMount`, `PlayerRideableJumping`, `Saddleable`, `RidingMeterMount`, `PossessedByLicowitch`); CAVE_CREATURE, 1.7 × 2.25, `updateInterval` 1; ver [registro de criaturas](../EXACT-ENTITY-REGISTRY-1.0.10.md). Artefato: `alexscaves-1.0.10-neoforge+1.21.1.jar` (CurseForge 1645389, arquivo 8856293; 75.279.314 bytes; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`). Classe `280379cf4f8faf7e6757bde5c931f2139032f0f96cf955e88f911efe07bf6bb6`; `CandicornMeleeGoal` `09ed75480a4a2b08221ea0c5f0d3075cd7fb5885ff387e47f45ce33e18d9ae5e`. A classe difere da 1.1.3; a goal é idêntica.

## 2. Ativação, causalidade e condições

- Surgimento: bloco de chocolate glaceado abaixo, sem fluido na posição nem abaixo; `candy_cavity`, peso 100, grupo 4–6. Valor de caminhada 10 sobre o mesmo bloco.
- Goals: flutuar (0); sentar por ordem (1); seguir o dono (2; velocidade 1.0, início 8, parada 1.4, só com comando 2, suspenso com dono a menos de 30 blocos e alvo vivo; corre acima de 5); pânico só de filhote (3); `CandicornMeleeGoal` (4); reprodução (5); seguir os pais (6); passear (7); ser atraído por `CARAMEL_APPLE` (8, 1.1); olhar jogador e ao redor (9–10).
- Alvos: defender o dono (1), atacar o alvo do dono (2), retaliar defendendo filhotes (3; ignora candicorns e só alerta os demais quando o ferido é filhote).
- Goal corpo a corpo (adulto com alvo vivo), alcance = soma das larguras + 0.5. A investida começa com distância entre o alcance e 15, recarga zerada, sem investida ativa e com linha de visão. Ela termina (recarga 100) quando o candicorn está no alcance do alvo ou do ponto registrado, com o progresso de investida completo (5 ticks) e linha de visão; após mais de 100 ticks expira sem gravar recarga.
- Domar: `CARAMEL_APPLE` em animal não domado (consumido, chance 1/3). Selar: adulto domado, vivo e sem sela. Tesoura na mão do dono retira e solta a sela. Dono, item não alimentar: agachado alterna comando (1 sentar, 2 seguir, 0 vagar); em pé e com sela, monta.

## 3. Efeitos primários e secundários

**Estocada (`STAB`, 25 ticks).** Com o alvo dentro do alcance, sem animação, com linha de visão e sem investida: ticks 9–12 chamam `ACCompat.hurt` com `mobAttack` e `ATTACK_DAMAGE`; knockback 0.6 só se o dano for aceito. Fora do alcance, move a 1.0 correndo.

**Deslocamento da investida.** A cada tick, velocidade = velocidade × 0.9 + direção × 0.85.

**Dano da investida (em `tick()`, sem guarda de lado no bloco).** Ponto 1 bloco à frente segundo o `CHARGE_YAW`. Candidatos: `LivingEntity` na caixa do candicorn inflada em 3.5, com distância² ao ponto < 7; exclui ele mesmo, outros candicorns, quem está no mesmo veículo e, só se domado, aliados. Dano `mobAttack` = `7 + (7 − distância²)`, ou seja, entre 7 e 14, repetido a cada tick (a aceitação depende da invulnerabilidade do host). Knockback 2.0 para longe do ponto, pedido **mesmo que o dano seja recusado**. Jogadores e o próprio dono não domado não são poupados por esse filtro.

**Sem cavaleiro**, a guinada acompanha o `CHARGE_YAW` a 25° por tick. Dano de queda: `ceil((distância × 0.33 − 5) × multiplicador)`.

## 4. Parâmetros e fórmulas

- Atributos: vida 30, ataque 6, velocidade 0.25, seguimento 64. Correndo, o valor base de velocidade vai a 0.5; ao parar, volta a 0.25.
- Montaria: mais de 20 ticks avançando ativa a corrida; 20 ou menos cancela corrida, investida e temporizador. Medidor +0.005 por tick correndo sem investir; sem cavaleiro, zera.
- Habilidade do cavaleiro (tecla 2, mesmo veículo, medidor ≥ 1): 100 ticks de investida dirigida, medidor zerado. Durante esses ticks o `CHARGE_YAW` é reescrito a cada tick com a guinada da cabeça do cavaleiro. O cliente também envia a tecla sozinho se ela estiver pressionada com medidor cheio e correndo.
- Velocidade montada: +0.25 ao investir; antes disso, `−(20 − ticks) × 0.005` quando ticks < 20. Entrada: lateral 0.35, frontal 0.8 (metade para trás). Degrau 2.2 investindo com cavaleiro, senão 1.2.
- Salto (com sela, no chão): soma `(0, 0.2 + força × 0.01, avanço)` girado pela guinada do corpo.
- `finalizeSpawn`: variante `nextInt(5)`, chance de filhote 0.2. Cria por `CANDY_CANE`; o filhote copia a variante de um genitor.
- Loot: `sweet_puff` 0–1, +0–1 por Looting.

## 5. Grafo técnico

Produtores: surgimento, ovo, reprodução e possessão por Licowitch. Consumidores: dano `mobAttack`, knockback, velocidade do próprio animal e pacote `MountedEntityKeyMessage`. Dados: tag `candy_mobs`; advancement `tame_candicorn` (pai `caramel_apple`). Recusa o efeito `HUNGER`. A sela é solta em `dropEquipment`.

## 6. Autoria, estado e persistência

O autor dos dois danos é o candicorn (`mobAttack`), inclusive na investida comandada pelo jogador, sem atribuição ao cavaleiro. NBT: `Command`, `Saddled`, `Variant`; a possessão não é salva. Possuído: não derruba loot e `canAttack` recusa alvos protegidos pelo Licowitch. Ao tocar parede, o servidor cancela corrida e investida montadas.

## 7. Interoperabilidade e pontos para perks

- `ATTACK_DAMAGE` altera só a estocada; o dano da investida é literal.
- A corrida usa `setBaseValue` em `MOVEMENT_SPEED`: valor base alterado por perk é sobrescrito na transição; modificadores não são removidos por essa chamada.
- Cancelar o dano da investida não cancela o empurrão.
- O tratador de `MountedEntityKeyMessage` resolve montaria e cavaleiro pelos ids recebidos e exige mesmo veículo, sem comparar o remetente com o id do jogador.
- Nenhuma API ou hook mutador foi verificado.

## 8. Validação e pendências

[evidência do lote](../EXACT-ENTITY-BEHAVIOR-1.0.10-LOTE-2.md): [CI run 51840314569](https://github.com/Gustavaopere/Black-Arcana/actions/runs/51840314569/job/160269320447), HEAD `79565c03`; o tratador de teclas vem de [CI run 52003331692](https://github.com/Gustavaopere/Black-Arcana/actions/runs/52003331692/job/160788469978). Revisão estática manual dos métodos traçados. Não testado em jogo: cadência real do dano sob invulnerabilidade, colisões em multiplayer, possessão e comportamento herdado do host.
