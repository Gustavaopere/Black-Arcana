# Deep One Knight

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático N2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

`alexscaves:deep_one_knight`; `DeepOneKnightEntity extends DeepOneBaseEntity`; MONSTER, 1.15 × 2.5 (nadando 1.2 × 1.3); ver [registro de criaturas](../EXACT-ENTITY-REGISTRY-1.0.10.md). Artefato: `alexscaves-1.0.10-neoforge+1.21.1.jar` (CurseForge 1645389, arquivo 8856293; 75.279.314 bytes; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`). Classe `e8a3648a5d342c9a098b58894c57a323eb74ae5d5c1c599b1850d1e114b5bab6`; `DeepOneKnightEntity$1` `03f2164067abe3bb1c829452d1fe9aab513c748386137111d9b9c80796fe3c9f`; ambas idênticas na 1.1.3. Base `DeepOneBaseEntity` `185df23946292e403300849222018480a3cc1397ee6d6d60e0b28abc40e97470`, **diferente da 1.1.3** (também diferem o goal de retaliação, o navegador e a tag `can_breathe_under_water`): a ficha descreve só a 1.0.10.

## 2. Ativação, causalidade e condições

- Surgimento: na água; chance 1/110, abaixo de `nível do mar − 80`, fora de pacífico, escuro e com água abaixo (exige gerador ou água na posição). `abyssal_chasm`, grupo 1, peso 4.
- Arma ao surgir: 30% `ortholance`, senão tridente. `melee` é sorteado na construção e de novo após cada tentativa de golpe.
- Goals: `DeepOneAttackGoal` (0), `DeepOneBarterGoal` (1), `ReactToPlayer` suspenso enquanto há tridente arremessado (2), `Disappear` (3), passear na água (4), olhar (5). Alvos: `HurtByHostileTargetGoal` (1; nunca jogador HELPFUL, ignora outros Deep Ones e alerta os demais) e o jogador não criativo AGGRESSIVE mais próximo dentro da distância de seguimento (2). Aliados: todo Deep One e jogadores HELPFUL. Ao atacar alvo a menos de 16, avisa a montaria submarina dele (`SubmarineEntity.alertSubmarineMountOf`).
- Reputação por jogador (`ACWorldData`, chave `DeepOneReputations`, limitada a −100..100, padrão 0): ≤ −10 AGGRESSIVE; −9 a 10 STALKING; 11 a 30 NEUTRAL; ≥ 31 HELPFUL. Para quem invocou o Deep One pela concha, a reação é HELPFUL.
- Reputação: dano de jogador aceito (servidor; exceto `deep_one_ignores`, que é só `thorns`) −5, ou −15 se matar; arremesso de bomba de tinta −1; entrega no altar +5; o encantamento Taxing Bellow da concha debita −2 ([invocação](../actions/magic-conch-summon-deep-ones.md)). A mudança de faixa dispara os advancements NEUTRAL/HELPFUL e uma mensagem.
- Faixas de distância mínima–máxima por reação: STALKING 0–80, AGGRESSIVE 0–40, NEUTRAL 10–25, HELPFUL 8–30. STALKING ignora o jogador acima de `y do Deep One + 15`; STALKING e NEUTRAL ignoram jogador fora da água quando o Deep One está dentro.

## 3. Efeitos primários e secundários

**Corpo a corpo** (quando `melee` ou com ortholance): distância < larguras + 1 → `SCRATCH` (golpes nos ticks 6–8 e 13–15) ou `BITE` (4–7), fator 1.0; senão aproxima a 1.2. `checkAndDealMeleeDamage(alvo, fator, 0.25)`: exige linha de visão e distância < soma das larguras + 5; `mobAttack` de `ATTACK_DAMAGE × fator`; knockback `0.25 × fator`, pedido mesmo se o dano for recusado; se o alvo está montado, o veículo recebe a velocidade dele e o **dano integral**.

**Tridente.** Sem ortholance, a mais de 15 ou enquanto `melee` for falso, `melee` fica falso e ele primeiro tenta recuperar o tridente lançado (move a 1.5; a menos de 2 recebe um tridente novo e o lançado é descartado). Com tridente na mão, linha de visão e menos de 35, `THROW`; no tick > 8, `ThrownTrident` vanilla (velocidade 1.6, imprecisão `14 − 4 × dificuldade`, elevação de 0.2 × distância horizontal), a mão esvazia e `melee` volta a verdadeiro. Pela leitura estática, se a entidade do tridente sumir e `melee` for falso, esse método não ataca nem se aproxima. Ele também recolhe o tridente quando não há alvo vivo.

**Reação ao jogador** (`DeepOneReactToPlayerGoal`; a cada 20 ticks ou 1/15, sem alvo vivo e sem estar encurralando): considera jogadores numa caixa inflada em 80 com linha de visão e escolhe o primeiro, o mais próximo ou o de maior reputação; a reação é relida a cada `20 + nextInt(40)` ticks.
- AGGRESSIVE: vira alvo (nunca criativo). NEUTRAL: segue (chance 0.1). HELPFUL: copia o alvo do último mob que o jogador feriu ou que o feriu e segue (0.4).
- STALKING: observa e foge quando olhado (ou 1/100; velocidade 2.0), senão se aproxima (1.0) até 12; um contador sobe quando é olhado e, acima de 10 (se o jogador foi o último atacante) ou 60, ele encurrala. Dá o advancement de perseguição.

**Sumiço.** Encurralando um jogador vivo, não espectador, a menos de 10: se o jogador tiver `blindness` (de qualquer origem), após uma contagem (20; 0 depois de um arremesso) o Deep One é removido com `KILLED`, sem passar pela morte. Sem cegueira, arremessa bomba de tinta, trocando a arma pela bomba durante a animação. **Leitura estática não testada:** o goal chama o método a cada vez até o tick > 10, e a segunda chamada guarda a própria bomba no lugar da arma, que se perderia ([produtores](../EXACT-INK-BOMB-DEEP-ONE-INGRESS-1.0.10.md)).

**Troca.** Sem alvo vivo nem animação, com recarga zerada (`150 + nextInt(100)`; 10 se o último altar ainda existe): procura altar (POI) a até 64 com item da tag `deep_one_barters` (**`alexscaves:pearl` ou `minecraft:heart_of_the_sea`**), bloco não ativo e ≥ 100 ticks desde a última interação. A até 3 blocos na horizontal, trava o altar por 50 ticks e pede o item; após mais de 6 ticks o altar o entrega, o Deep One o segura, anima a troca, dá +5 de reputação a quem colocou e consome o item. Nos últimos 10 ticks da animação sorteia a tabela (contexto PIGLIN_BARTER) e usa **só a primeira pilha**: entra no altar se o espaço 0 estiver livre, senão cai no chão.

## 4. Parâmetros e fórmulas

- Atributos: vida 60, ataque 5, velocidade 0.25.
- Animações: `THROW` 20, `BITE` 8, `SCRATCH` 22, `TRADE` 55.
- Troca (`gameplay/deep_one_knight_barter`, 1 sorteio; peso total 247): prismarine_crystals 80 (6–12), prismarine_shard 70 (6–12), bone 20 (1–3), sea_glass_shards 14 (4–8), ortholance, magic_conch e ink_bomb (2–5) 10 cada, turtle_scute 8, nautilus_shell 6, gold_nugget 6 (1–5), trident 5, hollow_bone 4 (1–3), botas (ferro, couro) com Depth Strider e capacetes (couro, ferro) com Respiration 1 cada.

## 5. Grafo técnico

Produtores: surgimento, spawn egg e invocação pela concha. Consumidores: dano `mobAttack`, `ThrownTrident`, bomba de tinta, altar abissal, reputação. Tags: `aquatic`, `can_breathe_under_water`, `sensitive_to_impaling`, `seafloor_denizens`. Imune a sufocamento em parede. XP 8. Loot de morte vazio (`{}`).

## 6. Autoria, estado e persistência

Autor dos golpes, do tridente e da bomba: o próprio knight. NBT extra: `LastTridentUUID`. NBT: `AltarX/Y/Z`, `ConchSummoned`, `ConchUUID`, `ConchTime`. Grava `SwappedItem` mas lê `SwappedWeapon`, então o item guardado numa troca de mão não é recuperado por essa leitura. Trava de troca e encurralamento não são salvos. Invocado pela concha: 20 ticks de materialização sem IA e descarte quando `ConchTime` acaba.

## 7. Interoperabilidade e pontos para perks

- `ATTACK_DAMAGE` governa o corpo a corpo; o tridente segue o dano vanilla do projétil.
- A arma na mão decide o comportamento à distância: trocar o item muda o ramo executado.
- A reputação é do mundo e por UUID de jogador: perks que a alterem precisam preservar o limite −100..100 e os gatilhos de advancement.
- Nenhuma API ou hook mutador foi verificado.

## 8. Validação e pendências

[evidência do lote](../EXACT-ENTITY-BEHAVIOR-1.0.10-LOTE-3.md): [CI run 52003331692](https://github.com/Gustavaopere/Black-Arcana/actions/runs/52003331692/job/160788469978) (entidades e goals), [CI run 52172495639](https://github.com/Gustavaopere/Black-Arcana/actions/runs/52172495639/job/161330657814) (reputação e altar) e [CI run 52292043353](https://github.com/Gustavaopere/Black-Arcana/actions/runs/52292043353/job/161717717260) (tags e tabelas de troca). Revisão estática manual. Não testado: perda da arma após a bomba, recuperação do tridente em água e chunks descarregados, multiplayer.
