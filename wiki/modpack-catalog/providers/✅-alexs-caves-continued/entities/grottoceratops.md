# Grottoceratops

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático N2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

`alexscaves:grottoceratops`; `GrottoceratopsEntity extends DinosaurEntity` (que estende `TamableAnimal`) `implements IAnimatedEntity`; categoria CAVE_CREATURE, 2.3 × 2.5, rastreio 8; ver [registro de criaturas](../EXACT-ENTITY-REGISTRY-1.0.10.md). Artefato: `alexscaves-1.0.10-neoforge+1.21.1.jar` (CurseForge 1645389, arquivo 8856293; 75.279.314 bytes; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`). Classes: `GrottoceratopsEntity` `0c6f4cd9ccfb78da5a637a75f58a65a3233d62237c3c4202e151ac10dacd5c8c`; `DinosaurEntity` `26eaee0b19fdb8990a07f22f51082a8be0374a1419b3097ca66bd119ef69eb54`; `GrottoceratopsMeleeGoal` `42a885d6b4e9fc3cfbb59c4152a7a496b890e0b723c974e15c12088f61fb0ed1`; `GrottoceratopsEatPlantsGoal` `84b2eaa753d4af80bac4e40c0111770d6438ab1319eab2b43a8f8a28f6e38eeb`; `AnimalBreedEggsGoal` `daa6e190d82914a08ea0f9d69c5c1af4cc914803c3b31d8d6dc02354031c1033`; `AnimalLayEggGoal` `5a785404cdedd5d28940835d4691404fdddc578e1936be0e04fd9d4f3ecfe9d8`; `DinosaurEggBlock` `ea161150b61ae26ce398b3e968f3f845bc41921ec4c313af85ead2148075ab3f`. Diferem na 1.1.3: `DinosaurEggBlock`; a ficha descreve só a 1.0.10.

## 2. Ativação, causalidade e condições

- Surgimento: `primordial_caves`, peso 27, grupo 2–4; exige bloco da tag `dinosaurs_spawnable_on` embaixo e nenhum fluido.
- Goals: flutuar (0), corpo a corpo (1), procriar com ovo (2), botar (3; até 100, busca 16), tentação por `tree_star` (4, 1.1), comer plantas (5; 16, vertical 6), passear (6), olhar jogador a 8 (7) e ao redor (7).
- Alvo: retaliação, ignorando outros Grottoceratops e alertando a manada. Adultos reassumem o último agressor vivo quando a recarga de 600 zera.
- Não é domesticável por alimento nem aceita comando ou montaria.

## 3. Efeitos primários e secundários

**Ataque.** A menos de `largura + largura do alvo + 3`, sorteia `RAM` (50%) ou uma de duas caudadas. Dano nos ticks 11–12: `RAM` × 1.0, cauda × 1.5, sempre `mobAttack`, com visão e distância `< larguras + 1`; recuo `0.8 + 0.5 × fator`.

**Cura.** 2 de vida a cada 100 ticks quando ferido. O código prevê +5 ao fim de mastigar (`animationTick > duração − 1`), mas o atualizador de animações zera o tick assim que ele atinge a duração: pela leitura estática esse ramo não é alcançado.

**Plantas.** Come blocos da tag `grottoceratops_food_blocks` ou a metade inferior de `curly_fern` (que vira `fiddlehead`), destruindo o bloco sem loot; nenhuma checagem de regra de grief foi vista nesse goal.

**Ovo.** Com `tree_star` e outro adulto, um dos dois recebe o ovo, ambos esperam 6000 ticks e saem 1–7 de XP (`doMobLoot`). Bota `grottoceratops_egg`; sobre `dirt_like` o chão vira `fern_thatch`.

## 4. Parâmetros e fórmulas

- Vida 50; armadura 8; ataque 10 (15 na cauda); velocidade 0.2; resistência a recuo 0.9; seguimento 32; degrau 1.1.
- Dano recebido × 0.75 quando a entidade direta é Vallumraptor.
- Animações: fala 15/20, mastigar do chão 60, mastigar 40, `RAM` 20, caudas 20.
- Comer plantas: espera `200 + nextInt(200)` (intervalo reduzido); quebra após o tick 15 da animação.
- Ovo: estágios 0–2; avanço aleatório 1/20 (1/10 sobre `fern_thatch`) em habitat válido; se exigir jogador, um a até 15; nascem 2 filhotes com idade −24000. Pisar (1/100) ou cair (1/3) pode quebrar e alerta a espécie num raio inflado de 25.
- Loot: `dinosaur_chop` 1–2 (assado se em chamas, +0–2) e `tough_hide` 0–2 (+0–1).

## 5. Grafo técnico

Produtores: surgimento, ovos. Consumidores: `tree_star`, plantas, `amber_curiosity` e `tectonic_shard` (qualquer jogador alterna a aparência e gasta o item). Advancements `breed_grottoceratops`, `defeat_big_dinosaur`, `discover_dinosaur`; tag `dinosaurs`.

## 6. Autoria, estado e persistência

Dano é do próprio animal. NBT herdado: `Command`, `Egg`, `AltSkin` (o antigo `Retro` vira 1). Não há dono em jogo normal porque alimento e nascimento não o domesticam.

## 7. Interoperabilidade e pontos para perks

- A cura por mastigação não deve ser contada como recurso ativo sem teste.
- Comer plantas altera o mundo; perks de proteção de área precisam considerar isso.
- Nenhuma API ou hook mutador foi verificado.

## 8. Validação e pendências

[evidência do lote](../EXACT-ENTITY-BEHAVIOR-1.0.10-LOTE-4.md): [CI run 52004308900](https://github.com/Gustavaopere/Black-Arcana/actions/runs/52004308900/job/160791627500) e [CI run 52831623352](https://github.com/Gustavaopere/Black-Arcana/actions/runs/52831623352/job/163542520484) (bloco de ovo e atualizador de animações). Revisão estática manual. `PrehistoricMixtureItem` difere na 1.1.3 e não foi auditado aqui além de não domesticar este animal. Não testado em jogo.
