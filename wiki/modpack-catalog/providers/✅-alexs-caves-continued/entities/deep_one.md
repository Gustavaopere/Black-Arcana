# Deep One

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático N2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

`alexscaves:deep_one`; `DeepOneEntity extends DeepOneBaseEntity`; MONSTER, 0.9 × 2.2 (nadando 0.99 × 0.99); ver [registro de criaturas](../EXACT-ENTITY-REGISTRY-1.0.10.md). Artefato: `alexscaves-1.0.10-neoforge+1.21.1.jar` (CurseForge 1645389, arquivo 8856293; 75.279.314 bytes; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`). Classe `745cdea0175d313fae6082a6c1fed67d0afd2e6e9e2964cbf637c0afb066ca2f`, idêntica na 1.1.3. Base `DeepOneBaseEntity` `185df23946292e403300849222018480a3cc1397ee6d6d60e0b28abc40e97470`, **diferente da 1.1.3** (também diferem o goal de retaliação, o navegador e a tag `can_breathe_under_water`): a ficha descreve só a 1.0.10.

## 2. Ativação, causalidade e condições

- Surgimento: na água; chance 1/110, abaixo de `nível do mar − 80`, fora de pacífico, escuro e com água abaixo (exige gerador ou água na posição). `abyssal_chasm`, grupo 1, peso 8.
- Goals: `DeepOneAttackGoal` (0), `DeepOneBarterGoal` (1), `ReactToPlayer` (2), `Disappear` (3), passear na água (4; chance 1/12), olhar jogador a 16 e ao redor (5). Alvos: `HurtByHostileTargetGoal` (1; nunca jogador HELPFUL, ignora outros Deep Ones e alerta os demais) e o jogador não criativo AGGRESSIVE mais próximo dentro da distância de seguimento (2). Aliados: todo Deep One e jogadores HELPFUL. Ao atacar alvo a menos de 16, avisa a montaria submarina dele (`SubmarineEntity.alertSubmarineMountOf`).
- Reputação por jogador (`ACWorldData`, chave `DeepOneReputations`, limitada a −100..100, padrão 0): ≤ −10 AGGRESSIVE; −9 a 10 STALKING; 11 a 30 NEUTRAL; ≥ 31 HELPFUL. Para quem invocou o Deep One pela concha, a reação é HELPFUL.
- Reputação: dano de jogador aceito (servidor; exceto `deep_one_ignores`, que é só `thorns`) −5, ou −15 se matar; arremesso de bomba de tinta −1; entrega no altar +5; o encantamento Taxing Bellow da concha debita −2 ([invocação](../actions/magic-conch-summon-deep-ones.md)). A mudança de faixa dispara os advancements NEUTRAL/HELPFUL e uma mensagem.
- Faixas de distância mínima–máxima por reação: STALKING 0–80, AGGRESSIVE 0–40, NEUTRAL 10–25, HELPFUL 8–30. STALKING ignora o jogador acima de `y do Deep One + 15`; STALKING e NEUTRAL ignoram jogador fora da água quando o Deep One está dentro.

## 3. Efeitos primários e secundários

**Corpo a corpo.** Com distância < largura própria + largura do alvo + 1, sorteia `SCRATCH` (22 ticks; golpes nos ticks 6–8 e 13–15) ou `BITE` (8 ticks; ticks 4–7), fator 1.0. Acima de `larguras + 4`, aproxima a 1.3. `checkAndDealMeleeDamage(alvo, fator, 0.25)`: exige linha de visão e distância < soma das larguras + 5; `mobAttack` de `ATTACK_DAMAGE × fator`; knockback `0.25 × fator`, pedido mesmo se o dano for recusado; se o alvo está montado, o veículo recebe a velocidade dele e o **dano integral**. As janelas são amostradas pelo goal; a aceitação de golpes repetidos depende da invulnerabilidade.

**Reação ao jogador** (`DeepOneReactToPlayerGoal`; a cada 20 ticks ou 1/15, sem alvo vivo e sem estar encurralando): considera jogadores numa caixa inflada em 80 com linha de visão e escolhe o primeiro, o mais próximo ou o de maior reputação; a reação é relida a cada `20 + nextInt(40)` ticks.
- AGGRESSIVE: vira alvo (nunca criativo). NEUTRAL: segue (chance 0.1). HELPFUL: copia o alvo do último mob que o jogador feriu ou que o feriu e segue (0.4).
- STALKING: observa e foge quando olhado (ou 1/100; velocidade 2.0), senão se aproxima (1.0) até 12; um contador sobe quando é olhado e, acima de 10 (se o jogador foi o último atacante) ou 60, ele encurrala. Dá o advancement de perseguição.

**Sumiço.** Encurralando um jogador vivo, não espectador, a menos de 10: se o jogador tiver `blindness` (de qualquer origem), após uma contagem (20; 0 depois de um arremesso) o Deep One é removido com `KILLED`, sem passar pela morte. Sem cegueira, arremessa uma bomba de tinta: com a mão vazia, coloca a bomba nela; no tick > 10 de `THROW`, `InkBombEntity` com velocidade `0.5 + 0.2 × distância`, imprecisão 12 ([produtores](../EXACT-INK-BOMB-DEEP-ONE-INGRESS-1.0.10.md), [impacto](../EXACT-INK-BOMB-IMPACT-21.1.250.md)).

**Troca.** Sem alvo vivo nem animação, com recarga zerada (`150 + nextInt(100)`; 10 se o último altar ainda existe): procura altar (POI) a até 64 com item da tag `deep_one_barters` (**`alexscaves:pearl` ou `minecraft:heart_of_the_sea`**), bloco não ativo e ≥ 100 ticks desde a última interação. A até 3 blocos na horizontal, trava o altar por 50 ticks e pede o item; após mais de 6 ticks o altar o entrega, o Deep One o segura, anima a troca, dá +5 de reputação a quem colocou e consome o item. Nos últimos 10 ticks da animação sorteia a tabela (contexto PIGLIN_BARTER) e usa **só a primeira pilha**: entra no altar se o espaço 0 estiver livre, senão cai no chão.

## 4. Parâmetros e fórmulas

- Atributos: vida 30, ataque 3, velocidade 0.25.
- Animações: `THROW` 20, `BITE` 8, `SCRATCH` 22, `TRADE` 55.
- Troca (`gameplay/deep_one_barter`, 1 sorteio; peso total 646): prismarine_shard 80 (6–15), cod 80 (1–2), salmon 80 (1–2), kelp 70 (1–3), clay_ball 60, ink_bomb 35 (2–5), gazing_pearl 26, mussel 25 (1–2), sponge, ping_pong_sponge, três anêmonas (dusk, twilight, midnight), abyssmarine (5–15) e pufferfish (1–2) 20 cada, ink_sac, glow_ink_sac e sea_glass_shards (4–8) 10 cada, fishing_rod encantada 7, glass_bottle 6, rusty_barrel 4, water_bucket 3.

## 5. Grafo técnico

Produtores: surgimento, spawn egg e invocação pela concha. Consumidores: dano `mobAttack`, bomba de tinta, altar abissal, reputação em `ACWorldData`. Tags: `aquatic`, `can_breathe_under_water`, `sensitive_to_impaling`, `seafloor_denizens`. Imune a sufocamento em parede. XP 8. Loot de morte vazio (`{}`).

## 6. Autoria, estado e persistência

O autor dos golpes é o Deep One (`mobAttack`), inclusive quando invocado; a bomba é criada com ele como dono. NBT: `AltarX/Y/Z`, `ConchSummoned`, `ConchUUID`, `ConchTime`. Grava `SwappedItem` mas lê `SwappedWeapon`, então o item guardado numa troca de mão não é recuperado por essa leitura. Trava de troca e encurralamento não são salvos. Invocado pela concha: 20 ticks de materialização sem IA e descarte quando `ConchTime` acaba.

## 7. Interoperabilidade e pontos para perks

- `ATTACK_DAMAGE` governa o corpo a corpo.
- Dano por jogador, mesmo indireto (a fonte é lida por `getEntity`), altera a reputação.
- A reputação é do mundo e por UUID de jogador: perks que a alterem precisam preservar o limite −100..100 e os gatilhos de advancement.
- Nenhuma API ou hook mutador foi verificado.

## 8. Validação e pendências

[evidência do lote](../EXACT-ENTITY-BEHAVIOR-1.0.10-LOTE-3.md): [CI run 52003331692](https://github.com/Gustavaopere/Black-Arcana/actions/runs/52003331692/job/160788469978) (entidades e goals), [CI run 52172495639](https://github.com/Gustavaopere/Black-Arcana/actions/runs/52172495639/job/161330657814) (reputação e altar) e [CI run 52292043353](https://github.com/Gustavaopere/Black-Arcana/actions/runs/52292043353/job/161717717260) (tags e tabelas de troca). Revisão estática manual. Não testado: ritmo real dos golpes, troca com vários Deep Ones no mesmo altar, perseguição em multiplayer.
