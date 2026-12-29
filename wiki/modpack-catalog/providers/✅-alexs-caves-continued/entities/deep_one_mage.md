# Deep One Mage

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático N2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

`alexscaves:deep_one_mage`; `DeepOneMageEntity extends DeepOneBaseEntity`; MONSTER, 1.35 × 2.5 (nadando 1.2 × 1.5); ver [registro de criaturas](../EXACT-ENTITY-REGISTRY-1.0.10.md). Artefato: `alexscaves-1.0.10-neoforge+1.21.1.jar` (CurseForge 1645389, arquivo 8856293; 75.279.314 bytes; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`). Classe `377458076aa8723d0b7b14c78c32bf8061e75f60c7f3b58c5345ec75978c1966`; `$1` `5b26635bec4ab46c1c57003704fce5af820ac1b80b099c481bbfe819a1102622`; `$2` `a88f82e72dd02edefdf790d32d3ae3f99a87da20679c0cb4f7177588dc8830f9`; `FlightMoveController` `e1094e3a73ab91d43169856ca48d536ab0d2271b10a4e27a58315f7813968023`; idênticas na 1.1.3. Base `DeepOneBaseEntity` `185df23946292e403300849222018480a3cc1397ee6d6d60e0b28abc40e97470`, **diferente da 1.1.3** (também diferem o goal de retaliação, o navegador e a tag `can_breathe_under_water`): a ficha descreve só a 1.0.10.

## 2. Ativação, causalidade e condições

- Surgimento: na água; chance 1/110, abaixo de `nível do mar − 80`, fora de pacífico, escuro e com água abaixo (exige gerador ou água na posição). `abyssal_chasm`, grupo 1, peso 2.
- Goals: `DeepOneAttackGoal` (0), `DeepOneBarterGoal` (1), `ReactToPlayer` (2), `Disappear` (3), passear na água (4), passeio em terra (5; só fora da água e sem troca), olhar (6). Alvos: `HurtByHostileTargetGoal` (1; nunca jogador HELPFUL, ignora outros Deep Ones e alerta os demais) e o jogador não criativo AGGRESSIVE mais próximo dentro da distância de seguimento (2). Aliados: todo Deep One e jogadores HELPFUL. Ao atacar alvo a menos de 16, avisa a montaria submarina dele (`SubmarineEntity.alertSubmarineMountOf`).
- Fora da água: aplica `bubbled` de 200 ticks a si mesmo, voa (sem gravidade), não sofre queda; degrau 1.3. Ele está em `resists_bubbled` ([efeito](../effects/bubbled.md)).
- Reputação por jogador (`ACWorldData`, chave `DeepOneReputations`, limitada a −100..100, padrão 0): ≤ −10 AGGRESSIVE; −9 a 10 STALKING; 11 a 30 NEUTRAL; ≥ 31 HELPFUL. Para quem invocou o Deep One pela concha, a reação é HELPFUL.
- Reputação: dano de jogador aceito (servidor; exceto `deep_one_ignores`, que é só `thorns`) −5, ou −15 se matar; arremesso de bomba de tinta −1; entrega no altar +5; o encantamento Taxing Bellow da concha debita −2 ([invocação](../actions/magic-conch-summon-deep-ones.md)). A mudança de faixa dispara os advancements NEUTRAL/HELPFUL e uma mensagem.
- Faixas de distância mínima–máxima por reação: STALKING 0–80, AGGRESSIVE 0–40, NEUTRAL 10–25, HELPFUL 8–30. STALKING ignora o jogador acima de `y do Deep One + 15`; STALKING e NEUTRAL ignoram jogador fora da água quando o Deep One está dentro.

## 3. Efeitos primários e secundários

**Escolha.** A mais de `20 + larguras`, aproxima a 1.2. A menos de `2 + larguras` e com recarga zerada, `SPIN` (recarga `1000 + nextInt(60)`). Caso contrário, circula (ponto a −10..9 blocos em x/z e 0..1 em y ao redor do alvo, velocidade 1.5) e, com recarga zerada e linha de visão, `ATTACK` (recarga `30 + nextInt(20)`).

**`SPIN`** (70 ticks): velocidade × 0.6 mais 0.1 na direção do alvo; a cada 6 ticks, cada `LivingEntity` na caixa inflada em (2, 0, 2) que não seja aliado nem Deep One recebe golpe de fator 0.4 e knockback 1.0 (dano 1.6, empurrão 0.4). `checkAndDealMeleeDamage(alvo, fator, 0.25)`: exige linha de visão e distância < soma das larguras + 5; `mobAttack` de `ATTACK_DAMAGE × fator`; knockback `0.25 × fator`, pedido mesmo se o dano for recusado; se o alvo está montado, o veículo recebe a velocidade dele e o **dano integral**.

**`ATTACK`** (25 ticks), no tick 16, 50% cada:
- cinco `WaveEntity` com dono no mago, duração `floor(distância) + 10`, ângulos −20 a +20 em passos de 10, partindo do x/z do mago na altura do alvo. Sem `waveScale` alterado, o consumidor da onda ([Tsunami](../enchantments/tsunami.md)) calcula `S = 2 + 2A` (A de 0 a 1), dano `3 + 2A` e knockback `1.1 + A`, excluindo Deep Ones, o dono e aliados;
- um `WaterBoltEntity` em arco (velocidade 0.6, imprecisão 30, y somado de 0.67 × distância horizontal), 50% borbulhante ([raio de água](../actions/sea-staff-water-bolt.md): dano 3).

**Reação ao jogador** (`DeepOneReactToPlayerGoal`; a cada 20 ticks ou 1/15, sem alvo vivo e sem estar encurralando): considera jogadores numa caixa inflada em 80 com linha de visão e escolhe o primeiro, o mais próximo ou o de maior reputação; a reação é relida a cada `20 + nextInt(40)` ticks.
- AGGRESSIVE: vira alvo (nunca criativo). NEUTRAL: segue (chance 0.1). HELPFUL: copia o alvo do último mob que o jogador feriu ou que o feriu e segue (0.4).
- STALKING: observa e foge quando olhado (ou 1/100; velocidade 2.0), senão se aproxima (1.0) até 12; um contador sobe quando é olhado e, acima de 10 (se o jogador foi o último atacante) ou 60, ele encurrala. Dá o advancement de perseguição.

**Sumiço.** Encurralando um jogador vivo, não espectador, a menos de 10: se o jogador tiver `blindness` (de qualquer origem), após uma contagem (20; 0 depois de um arremesso) o Deep One é removido com `KILLED`, sem passar pela morte. Sem cegueira, não usa bomba: anima o sumiço e, após o tick 50, é removido (`DISCARDED`).

**Troca.** Sem alvo vivo nem animação, com recarga zerada (`150 + nextInt(100)`; 10 se o último altar ainda existe): procura altar (POI) a até 64 com item da tag `deep_one_barters` (**`alexscaves:pearl` ou `minecraft:heart_of_the_sea`**), bloco não ativo e ≥ 100 ticks desde a última interação. A até 3 blocos na horizontal, trava o altar por 50 ticks e pede o item; após mais de 6 ticks o altar o entrega, o Deep One o segura, anima a troca, dá +5 de reputação a quem colocou e consome o item. Nos últimos 10 ticks da animação sorteia a tabela (contexto PIGLIN_BARTER) e usa **só a primeira pilha**: entra no altar se o espaço 0 estiver livre, senão cai no chão.

## 4. Parâmetros e fórmulas

- Atributos: vida 80, ataque 4, velocidade 0.25.
- Animações: `ATTACK` 25, `SPIN` 70, `DISAPPEAR` 55, `TRADE` 75.
- Troca (`gameplay/deep_one_mage_barter`, 1 sorteio; peso total 299): prismarine 60 (10–13), prismarine_shard 50 (6–12), prismarine_crystals 30 (6–12), dark_prismarine 25 (5–10), glow_ink_bomb 24 (2–5), experience_bottle 20 (2–4), poção water_breathing 20, lapis 15 (2–7), poção night_vision 15, sea_staff 12, raw_gold 10 (1–2), diamond 6, nautilus_shell 3, livros com Depth Strider e Respiration 3 cada, sea_glass_shards 3 (4–8).

## 5. Grafo técnico

Produtores: surgimento, spawn egg e invocação pela concha. Consumidores: ondas, raio de água, dano `mobAttack`, altar abissal, reputação. Tags: `aquatic`, `can_breathe_under_water`, `sensitive_to_impaling`, `seafloor_denizens`. Imune a sufocamento em parede. XP 8. Loot de morte vazio (`{}`). Também em `resists_bubbled`.

## 6. Autoria, estado e persistência

Ondas e raio têm o mago como dono (`mobProjectile` na onda). NBT: `AltarX/Y/Z`, `ConchSummoned`, `ConchUUID`, `ConchTime`. Grava `SwappedItem` mas lê `SwappedWeapon`, então o item guardado numa troca de mão não é recuperado por essa leitura. Trava de troca e encurralamento não são salvos. Invocado pela concha: 20 ticks de materialização sem IA e descarte quando `ConchTime` acaba.

## 7. Interoperabilidade e pontos para perks

- `ATTACK_DAMAGE` afeta só o `SPIN`; ondas e raio têm dano próprio nos respectivos consumidores.
- Recargas de giro e de ataque são contadores internos do mago, não cooldowns de item.
- A reputação é do mundo e por UUID de jogador: perks que a alterem precisam preservar o limite −100..100 e os gatilhos de advancement.
- Nenhuma API ou hook mutador foi verificado.

## 8. Validação e pendências

[evidência do lote](../EXACT-ENTITY-BEHAVIOR-1.0.10-LOTE-3.md): [CI run 52003331692](https://github.com/Gustavaopere/Black-Arcana/actions/runs/52003331692/job/160788469978) (entidades e goals), [CI run 52172495639](https://github.com/Gustavaopere/Black-Arcana/actions/runs/52172495639/job/161330657814) (reputação e altar) e [CI run 52292043353](https://github.com/Gustavaopere/Black-Arcana/actions/runs/52292043353/job/161717717260) (tags e tabelas de troca). Revisão estática manual. Não testado: trajetórias e hits das ondas, voo em terra, frequência real de ataques.
