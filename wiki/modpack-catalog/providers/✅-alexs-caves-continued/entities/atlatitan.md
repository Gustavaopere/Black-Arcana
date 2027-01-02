# Atlatitan

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático N2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

`alexscaves:atlatitan`; `AtlatitanEntity extends SauropodBaseEntity extends DinosaurEntity extends TamableAnimal`, com sete partes `SauropodPartEntity`; CAVE_CREATURE, 5.0 × 8.0, `trackingRange` 11; ver [registro de criaturas](../EXACT-ENTITY-REGISTRY-1.0.10.md). Artefato: `alexscaves-1.0.10-neoforge+1.21.1.jar` (CurseForge 1645389, arquivo 8856293; 75.279.314 bytes; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`). Classes: Atlatitan `0c5aa93e4db1dc3d8ecc2f8ee0575b1ef015395310665575fefe05298d1ace0d`, SauropodBase `1886f552c8bfa48ef71f65a527ed5df0d3b0afe05f0337a57c0debf42df6112c` (ambas diferem da 1.1.3), SauropodPart `1d8d6eb11cc21a17c0b5aaf42530ceb641db3ae7a43c1d7c57689d22c44cb749`, `AtlatitanMeleeGoal` `fe48cd68617b0ad5db38a562922629d9a08a0e72d05f59994c8b2280630068ae`.

## 2. Ativação, causalidade e condições

- Surgimento: no chão, `DinosaurEntity.checkPrehistoricPostBossSpawnRules` (bloco da tag `DINOSAURS_SPAWNABLE_ON`, sem fluido, chefe primordial já derrotado uma vez no mundo); `primordial_caves`, peso 10, grupo 2–3.
- Goals: flutuar (0); `AtlatitanMeleeGoal` (1); reprodução (2); postura de ovo (3; busca 16); atração por `TREE_STAR` (4); mordiscar árvores (5; alcance 30, vertical 16, início +3 filhote ou +6 adulto, atraso `reducedTickDelay(200 + rand(200))`); passear (6); olhar (7–10).
- Alvo: só retaliação, ignorando outros Atlatitans. Não há seleção proativa de jogador.
- Corpo a corpo: alcance = soma das larguras; fora dele move a 1.0. Sem animação e a menos de alcance + 4: com `rand < 0.5` e distância menor que alcance + 1, coice esquerdo ou direito; senão, chicote de cauda esquerdo ou direito.
- Montaria: alimentar adulto com `serene_salad` ([ficha](../items/serene-salad.md)) grava `RideableTime` 12000, decrementado 1 por tick. Montar exige tempo > 0, adulto e vaga; não há verificação de dono.

## 3. Efeitos primários e secundários

**Coices** (tick 8): centro na posição mais o deslocamento girado (direito −2, esquerdo +2, 0, 2.5), raio 5, dano `ATTACK_DAMAGE × 0.8`, knockback 1.0.

**Chicotes** (ticks 21–29, a cada tick): centro em `tailPart2`, raio 12, dano `ATTACK_DAMAGE`, knockback 1.0.

Filtro comum: `LivingEntity` não criativo nem espectador, não ele mesmo, não aliado, não do mesmo tipo, com distância² ≤ raio². Causa `mobAttack` e só aplica knockback se o dano for aceito; não incendeia nem desativa escudo (as duas opções são passadas como falsas).

**Pisão** (`STOMP`, só pelo cavaleiro, tick 30): som, tremor e `crushBlocksInRing(15, x, z, 1.0)`. Essa rotina roda se a entidade puder alterar o mundo **ou** se o passageiro controlador for jogador. Varre raio horizontal 15 em sete camadas a partir de `blockY − altura máxima das pernas`, ignora inamovíveis, ar, substituíveis e blocos com resistência acima de `atlatitanMaxExplosionResistance`, agrupa os blocos em entidades `CrushedBlockEntity` (chance de drop 1.0), levando junto os dados de block entity, e grava ar. O método não dispara evento de quebra de bloco.

**Mordiscar:** no tick 20 destrói o bloco sem drop e restaura o estado anterior. **Ovo:** coloca `atlatitan_egg` e converte bloco da categoria terra em `fern_thatch`. Nenhuma das duas consulta a regra de grief no método traçado.

## 4. Parâmetros e fórmulas

- Vida 400, ataque 8, velocidade 0.325, resistência a knockback 1.0.
- Cura 2 a cada 100 ticks. Medidor +0.0025 por tick com cavaleiro; sem cavaleiro, zera. Degrau 3.2. Filhote em escala 0.15. XP 30.
- Partes: pescoço 3×3, 2×2 e 2×1.5; cabeça 2×2; cauda 3×2, 2.5×1.5 e 2×1.
- Dano recebido: projétil no corpo × 0.75; projétil numa parte × 0.33. Imune a `IN_WALL`.
- Reprodução por `TREE_STAR`: idade 6000, XP 1–7 se `doMobLoot`.
- Loot: `dinosaur_chop` 7–9 (+0–1 por Looting, cozido se em chamas), `heavy_bone` 5–9 (+0–2).

## 5. Grafo técnico

Produtores: surgimento, ovo e reprodução. Consumidores: dano `mobAttack`, knockback, blocos (pisão, mordida, ovo), `CrushedBlockEntity` e as mensagens `MountedEntityKeyMessage` e `MultipartEntityMessage`. Tags `dinosaurs` e `resists_totem_of_possession`; advancements `atlatitan_stomp` (passageiros no pisão) e `defeat_big_dinosaur`.

Acerto numa parte: a parte ignora o dano no servidor. Quando a entidade atacante está num nível cliente e não é aliada, o cliente envia `MultipartEntityMessage` e o servidor chama `parent.hurt` se os dois ids existem e estão a menos de 16 blocos. O handler usa `parent.damageSources().generic()` com o valor calculado no cliente: a fonte e o atacante originais não chegam ao corpo.

## 6. Autoria, estado e persistência

Golpes e pisão são do Atlatitan; o pisão comandado não atribui o dano ou a quebra ao jogador. NBT: `RideableTime`, `Command`, `Egg`, `AltSkin`. `canOwnerCommand`, `canOwnerMount` e domesticação por eclosão são falsos.

## 7. Interoperabilidade e pontos para perks

- **Dano por parte chega como `damageSources().generic()`**: sem atacante, sem marca de projétil e sem a redução × 0.75. Perks que dependam do autor, da arma ou de encantamentos não os verão nesse caminho.
- O servidor não compara o remetente com o id informado e não revalida o valor do dano; a distância é medida a partir da entidade indicada no pacote.
- O pisão altera blocos sem evento de quebra: proteção de área baseada nesse evento não o intercepta.
- Alimentar um Atlatitan que tem o jogador como alvo consome a salada sem torná-lo montável (`canFeedMob` falha e o `mobInteract` consome o item pelo outro ramo).
- Nenhuma API ou hook mutador foi verificado.

## 8. Validação e pendências

[evidência do lote](../EXACT-ENTITY-BEHAVIOR-1.0.10-LOTE-2.md): [CI run 51840314569](https://github.com/Gustavaopere/Black-Arcana/actions/runs/51840314569/job/160269320447) (criatura e goals), [CI run 52003331692](https://github.com/Gustavaopere/Black-Arcana/actions/runs/52003331692/job/160788469978) (partes, teclas, XREF) e [CI run 52004308900](https://github.com/Gustavaopere/Black-Arcana/actions/runs/52004308900/job/160791627500) (dano multiparte). Revisão estática manual. Não testado em jogo nem medido: valor padrão de `atlatitanMaxExplosionResistance`, proteção de claims, duplo processamento de interação em partes, rota de projéteis no cliente.
