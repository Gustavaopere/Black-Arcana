# Caniac

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático N2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

`alexscaves:caniac`; `CaniacEntity extends Monster`, animado e possuível por Licowitch; MONSTER, 0.9 × 2.3, `trackingRange` 12; ver [registro de criaturas](../EXACT-ENTITY-REGISTRY-1.0.10.md). Artefato: `alexscaves-1.0.10-neoforge+1.21.1.jar` (CurseForge 1645389, arquivo 8856293; 75.279.314 bytes; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`). Classe `5d1e985655e68231f0da6762f5f93e16d20952f59cdbc4141b35dcd0f26bf43e`; `CaniacMeleeGoal` `4abe54b3e21d7f5b44dcd60a65cb89db739d725c31fa185141b16770c18690f6`.

## 2. Ativação, causalidade e condições

- Surgimento: regras de monstro e `rand(10)==0`; `candy_cavity`, peso 100, grupo 1, custo 1.1 e orçamento 0.3; `spawn_egg_caniac`.
- Goals: flutuar (0); evitar lobo a 10 blocos (1, velocidades 1.0 e 1.2); corpo a corpo (1); passeio e olhar (3–5). Alvos: retaliação (1) e jogador visível (2).
- `CaniacMeleeGoal` roda com alvo vivo. Fora da investida, o giro é `min(30, 5 × ticks de perseguição)`. Com distância maior que a soma das larguras, move (1.0) e corre; entre 4 e 12, sem animação e com `rand(15)==0`, inicia `LUNGE`. Dentro do alcance, para de correr e o giro continua.

## 3. Efeitos primários e secundários

**Investida (`LUNGE`, 35 ticks).** O giro zera e a navegação para.
- Ticks 11–13: soma à própria velocidade `direção × 1.3 + (0, 0.35, 0)`.
- Acima do tick 15, se a distância < 10: o alvo recebe `vel × 0.3 + (caniac - alvo) × 0.1`, puxão proporcional à distância.
- Ticks 20–22: com linha de visão e distância < 3.5, `hurt(mobAttack, 3.0F)` a cada tick.

**Giro dos braços (servidor, giro > 0).** Cada braço avança `giro` graus por tick; o segundo começa quando o primeiro passa de 180. Um braço ataca quando `wrapDegrees(rotação) % 180 > 75`, sem valor absoluto, ou seja, só no lado positivo. Caixa 2 × 2 × 2 centrada em `(±0.75, 1.0, 1.25) × escala`, girada com o corpo. Alvos: `LivingEntity` que não seja criativo ou espectador, o próprio, aliado ou do mesmo tipo, a menos de 3.15. Dano `ATTACK_DAMAGE`, knockback 0.1; com 10% de chance, dano × 1.5 e knockback 1.0. O knockback só é pedido se o dano é aceito.

## 4. Parâmetros e fórmulas

Atributos: vida 38, ataque 2, velocidade 0.25, seguimento 48. Correndo, o valor base de velocidade passa a 0.4 e o degrau a 1.1; ao parar, o base volta a 0.25 e o degrau a 0.6. Loot: `candy_cane` 0–2 e `sharpened_candy_cane` 0–1, cada um com +0–1 por Looting.

## 5. Grafo técnico

Produtores: surgimento, ovo e possessão pelo Licowitch. Consumidores: dano `mobAttack`, knockback e velocidade do alvo. Tag `candy_mobs` (não quebra vidro de açúcar); advancement `defeat_caniac`. Recusa o efeito `HUNGER`.

## 6. Autoria, estado e persistência

O autor dos golpes é o Caniac, também quando possuído. Sincronizados: `SPIN_SPEED`, `RUNNING`, `POSSESSOR_LICOWITCH_ID` (-1). A classe não declara NBT próprio, então não há persistência da possessão nela. Possuído: não derruba loot, `canAttack` recusa alvos protegidos pelo Licowitch, e a varredura do braço retorna ao encontrar um deles, abandonando os candidatos restantes.

## 7. Interoperabilidade e pontos para perks

- `ATTACK_DAMAGE` afeta só o giro; a investida usa 3.0 fixo.
- A goal usa `setBaseValue` em `MOVEMENT_SPEED`: perk que altere o valor base é sobrescrita na transição. Modificadores de atributo não são apagados por essa chamada.
- O puxão escreve a velocidade do alvo diretamente.
- Nenhuma API ou hook mutador foi verificado.

## 8. Validação e pendências

[evidência do lote](../EXACT-ENTITY-BEHAVIOR-1.0.10-LOTE-1.md): [CI run 51716349584, job 159872232575](https://github.com/Gustavaopere/Black-Arcana/actions/runs/51716349584/job/159872232575), HEAD `ae444794d5900baee5ee51b2aa48b596784b0b1c`, `trace.txt` SHA-256 `37db29e3e9d6ccd6e73dbfb7bee25ab6b8e424145788337898038444ab6e0ff8`. Revisão estática manual dos métodos traçados. Não testado em jogo: cadência efetiva sob invulnerabilidade, sensação do puxão, possessão e multiplayer. XP e comportamentos herdados do host não foram inspecionados.
