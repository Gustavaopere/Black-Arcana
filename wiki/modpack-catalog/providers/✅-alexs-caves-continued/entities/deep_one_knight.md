# Deep One Knight

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático Nível 2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

- ID: `alexscaves:deep_one_knight` (registro de criaturas `entity_offset` 775; `egg_offset` 3950; `attribute_factory_offset` 558).
- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.DeepOneKnightEntity` extends `DeepOneBaseEntity` extends `PathfinderMob`, implements `IAnimatedEntity`.
- Categoria: MONSTER (`Monster.createMonsterAttributes`): MOVEMENT_SPEED 0.25, MAX_HEALTH 60.0, ATTACK_DAMAGE 5.0.
- Dimensões: 1.15 × 2.5 (fábrica `lambda$static$44`, `sized_offset` 17); ao nadar `SWIMMING_SIZE` 1.2 × 1.3 (constante estática).
- Ovo: `alexscaves:spawn_egg_deep_one_knight`.
- Artefato-alvo: `alexscaves-1.0.10-neoforge+1.21.1.jar` (CurseForge 1645389, arquivo 8856293; 75.279.314 B; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`).
- SHA-256 da classe: `e8a3648a5d342c9a098b58894c57a323eb74ae5d5c1c599b1850d1e114b5bab6` (idêntico ao 1.1.3; comparação `equal`). Classe interna `$1` também IDENTICAL (`03f2164067abe3bb1c829452d1fe9aab513c748386137111d9b9c80796fe3c9f`).
- Evidência: `EXACT-ENTITY-REGISTRY-1.0.10.json` (deep_one_knight), `trace-batch2.txt`, `digest-batch2-batch2.txt.txt` (deep_one_knight).

## 2. Ativação, causalidade e condições

- Spawn natural: bioma `abyssal_chasm` (`worldgen/biome/abyssal_chasm.json`, peso 4, min/max 1); regras herdadas de `DeepOneBaseEntity` (água/abaixo, `isDarkEnoughToSpawn`, `Y < getSeaLevel() − 80`, dificuldade != PEACEFUL).
- Invocação via concha mágica: herdada de `DeepOneBaseEntity` (`setSummonedBy`/NBT `ConchSummoned|ConchUUID|ConchTime`/`isEffectiveAi`); evento `ACSoundRegistry.MAGIC_CONCH_SUMMON`.
- Detalhe: `isNoon()` retorna true quando o nome (strip de cor) contém `noon` ou `stinkyfish` (easter egg; não altera contrato de combate).
- Evidência: `trace-batch2.txt`; digest-batch2.

## 3. Efeitos primários e secundários

- Ataque melee (distância +1 < bbW+otherBB+4.0): aleatório SCRATCH ou BITE, som `DEEP_ONE_KNIGHT_ATTACK`; SCRATCH aplica dano em ticks 5–9 / 12–16, BITE em 3–7 via `checkAndDealMeleeDamage(1f)`; `checkAndDealMeleeDamage` força `melee = random.nextBoolean()`.
- Ataque à distância: se alvo >15 e não-melee e tem tridente e linha de visão e <35, anima `ANIMATION_THROW` (tick 8) e chama `throwTrident` (`ThrownTrident` com `Items.TRIDENT`, shoot com dano escalado por dificuldade, som `DROWNED_SHOOT`), guarda `lastThrownTrident` UUID e esvazia mão; caso contrário navega a 1.2d.
- Recuperação de tridente: `pickUpTrident()` persegue/pega o `ThrownTrident` jogado (dist <2 → anima SCRATCH, equipa tridente, remove entidade) ou navega até ele (1.5d); `tick()` chama `pickUpTrident()` quando alvo ausente/morto e `lastThrownTrident` != null.
- Desaparecimento: `startDisappearBehavior` (olha 20f; equipa `INK_BOMB` se mão vazia; THROW tick>10 → restaura item e delega a `DeepOneBaseEntity.startDisappearBehavior`).
- Barter: `getBarterLootTable()` = `alexscaves:gameplay/deep_one_knight_barter` (static); animação `ANIMATION_TRADE`.
- Spawn final: `finalizeSpawn` equipa `ACItemRegistry.ORTHOLANCE` (70%) ou `Items.TRIDENT` (30%) na mão principal.
- Evidência: `trace-batch2.txt`; digest-batch2.

## 4. Parâmetros e fórmulas

- Atributos: MOVEMENT_SPEED 0.25, MAX_HEALTH 60.0, ATTACK_DAMAGE 5.0.
- NBT: `LastTridentUUID` (write se não null; read se `hasUUID`).
- Animações: THROW(20), BITE(8), SCRATCH(22), TRADE(55); getter retorna 4.
- Sons: ADMIRE/HOSTILE/IDLE/HURT/DEATH via `ACSoundRegistry.DEEP_ONE_KNIGHT_*`; ataque `DEEP_ONE_KNIGHT_ATTACK`; dispara tridente com `SoundEvents.DROWNED_SHOOT`.
- Navegação/natação: herdada de `DeepOneBaseEntity` (`switchNavigator` terra/água, `VerticalSwimmingMoveControl`, `PathNavigator` semi-aquático, `SWIMMING_SIZE` 1.2×1.3).
- Tags: `seafloor_denizens`, `aquatic`, `can_breathe_under_water`, `sensitive_to_impaling` (deep_one_knight presente).
- Loot table de entidade: `data/alexscaves/loot_table/entities/deep_one_knight.json = {}`.
- Evidência: `trace-batch2.txt`; digest-batch2.

## 5. Grafo técnico

- Goals: 0 `DeepOneAttackGoal`, 1 `DeepOneBarterGoal`, 2 `DeepOneReactToPlayerGoal` (anônimo `$1`: só `canUse/canContinueToUse` se `lastThrownTrident == null`), 3 `DeepOneDisappearGoal`, 4 `DeepOneWanderGoal(12,1.0d)`, 5 `LookAtPlayerGoal(Player,16.0f)`, 5 `RandomLookAroundGoal`. Targets: 1 `DeepOneBaseEntity$HurtByHostileTargetGoal`, 2 `DeepOneTargetHostilePlayersGoal`.
- Produz/consome: `ThrownTrident` (projétil vanilla), `InkBombEntity` (desaparecimento), `ACItemRegistry.ORTHOLANCE/INK_BOMB`, `ACSoundRegistry`, `ACCompat` (UUID NBT), tabela `alexscaves:gameplay/deep_one_knight_barter`.
- Paridade 1.1.3: `DeepOneKnightEntity` e `$1` IDENTICAL.

## 6. Autoria, estado e persistência

- Autoria: alexmodguy (Alexs Caves Continued), modid `alexscaves`.
- Estado: completo (Nível 2). Persistência: `LastTridentUUID` preserva referência do tridente lançado entre ticks/carregamentos.

## 7. Interoperabilidade / perks

- Pontos de integração: loot de barter (`gameplay/deep_one_knight_barter`), troca/brandish de `ORTHOLANCE`/tridente, projétil `ThrownTrident`, tags de tipo aquático/abyssal e reputação herdada de `DeepOneBaseEntity`.
- Contrato para perks: comportamento de combate/barter/invocação é contrato estático observável; nenhum hook mutador homologado (`mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`).

## 8. Validação e pendências

- Certificação estática Nível 2 concluída sobre artefato 1.0.10 (SHA-256 do artefato e da classe idênticos ao registro).
- Fail-closed: `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION` preservado.
- Pendências: nenhuma material para Nível 2.