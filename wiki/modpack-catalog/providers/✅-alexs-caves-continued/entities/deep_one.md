# Deep One

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático Nível 2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

- ID: `alexscaves:deep_one` (registro de criaturas `entity_offset` 741; `egg_offset` 3932; `attribute_factory_offset` 537).
- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.DeepOneEntity` extends `DeepOneBaseEntity extends PathfinderMob`, implements `IAnimatedEntity`.
- Categoria: MONSTER (`Monster.createMonsterAttributes`): MOVEMENT_SPEED 0.25, MAX_HEALTH 30.0, ATTACK_DAMAGE 3.0.
- Dimensões: 0.9 × 2.2 (fábrica `lambda$static$42`, `sized_offset` 17); ao nadar `SWIMMING_SIZE` 0.99 × 0.99 (`getSwimmingSize`).
- Ovo: `alexscaves:spawn_egg_deep_one`.
- Artefato-alvo: `alexscaves-1.0.10-neoforge+1.21.1.jar` (CurseForge 1645389, arquivo 8856293; 75.279.314 B; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`).
- SHA-256 da classe `DeepOneEntity`: `745cdea0175d313fae6082a6c1fed67d0afd2e6e9e2964cbf637c0afb066ca2f` (idêntico ao 1.1.3; comparação `equal`).
- Paridade 1.1.3: `DeepOneEntity` IDENTICAL; `DeepOneBaseEntity`, `DeepOneBaseEntity$HurtByHostileTargetGoal` e `DeepOneBaseEntity$PathNavigator` DIFEREM (ver §5).
- Evidência: `EXACT-ENTITY-REGISTRY-1.0.10.json` (deep_one), `trace-batch1.txt`, digest-batch1 (1016–1342).

## 2. Ativação, causalidade e condições

- Spawn natural: em água (abaixo), dificuldade != PEACEFUL, `isDarkEnoughToSpawn`, `Y < getSeaLevel() − 80`; bioma `abyssal_chasm` (peso 8).
- Invocação via concha mágica: evento `61` (`ACSoundRegistry.MAGIC_CONCH_SUMMON`); `setSummonedBy(LivingEntity,int)`; NBT `ConchSummoned`/`ConchUUID`/`ConchTime`; `isEffectiveAi = !isSummoned || progress>=20`.
- Card de ação: `actions/magic-conch-summon-deep-ones.md` (COUNTED_EXACT).
- Evidência: `trace-batch1.txt`; digest-batch1.

## 3. Efeitos primários e secundários

- Ataque: distância +1 < bbW + otherBB + 4.0; aleatório SCRATCH ou BITE; desloca 1.3d quando SCRATCH e dist>4; dano em ticks (SCRATCH 12–16 / BITE 3–7) via `checkAndDealMeleeDamage` (1f).
- Desaparecimento: `DeepOneEntity` override (lookAt 20.0f; `INK_BOMB` na mão principal; THROW quando tick>10 → mão vazia) então `InkBombEntity.shoot` vel 0.5+0.2·dist (teto 12.0f), pitch 0.4+0.4·(rand/0.8), som `WITCH_THROW`; `addReputation(player,−1)`.
- Barter em tick: `ANIMATION_TRADE`; tag `DEEP_ONE_BARTERS` (mão principal); `AbyssalAltarBlockEntity` em `ALTAR_POS`; tabela `PIGLIN_BARTER` `alexscaves:gameplay/deep_one_barter`; raio 20.0d de jogador → `DEEP_ONE_TRADE`.
- Eventos 68 (altar interagir 0) / 69 (altar interagir 1 + limpar slot 0).
- Evidência: `trace-batch1.txt`; digest-batch1.

## 4. Parâmetros e fórmulas

- Reputação: `ACWorldData.getDeepOneReputation`; dano −5 / morte −15 (salvo se fonte `ACTagRegistry.DEEP_ONE_IGNORES`); conquistas `DEEP_ONE_NEUTRAL`/`DEEP_ONE_HELPFUL` + mensagem translatable.
- xpReward 8; `shouldDropLoot` true; `data/alexscaves/loot_table/entities/deep_one.json = {}` (vazio).
- NBT write: `AltarX/Y/Z`, `SwappedItem`, `ConchSummoned`, `ConchUUID`, `ConchTime`; read: `AltarX/Y/Z`, `SwappedWeapon` (assimetria), `ConchSummoned`/`ConchUUID`/`ConchTime`.
- Synched data: `SWIMMING`, `ALTAR_POS`, `SUMMONED`, `SUMMON_TIME`, `SOUNDS_ANGRY`.
- Sinais: `DEEP_ONE_IDLE/HOSTILE/HURT/DEATH/ATTACK/ADMIRE`; base vanilla `HOSTILE_SWIM/SPLASH/HURT/DEATH` + `HOSTILE_SMALL_FALL/HOSTILE_BIG_FALL`.
- `isInvulnerableTo`: +`IN_WALL`; `isAlliedTo`: todos `DeepOneBaseEntity` são aliados.
- Navegação: `switchNavigator` terra (`MoveControl`+`GroundPathNavigation`) → água (`VerticalSwimmingMoveControl(0.8f,10.0f)` + `$PathNavigator` extends `SemiAquaticPathNavigator`); malus 0f para `PathType.WATER`/`WATER_BORDER`; `fishPitch` clamp −1.4 · −57.295776f, aproximação 5.0f.
- Tags: `seafloor_denizens`/`aquatic`/`can_breathe_under_water`/`sensitive_to_impaling`.
- Evidência: `trace-batch1.txt`; digest-batch1.

## 5. Grafo técnico

- Produz/consome: `AbyssalAltarBlockEntity` (barter), `InkBombEntity` (desaparecimento), `ACSoundRegistry` (sinais + `MAGIC_CONCH_SUMMON`), `ACWorldData` (reputação).
- Goals: 0 `DeepOneAttackGoal`, 1 `DeepOneBarterGoal`, 2 `DeepOneReactToPlayerGoal`, 3 `DeepOneDisappearGoal`, 4 `DeepOneWanderGoal(12,1.0d)`, 5 `LookAtPlayerGoal(16.0f)`; alvos: 1 `DeepOneBaseEntity$HurtByHostileTargetGoal` (raio de alerta +10.0, ignora jogadores HELPFUL), 2 `DeepOneTargetHostilePlayersGoal`.
- Classes internas DIFEREM do 1.1.3: `DeepOneBaseEntity` (SHA 1.1.3 `185df23946292e403300849222018480a3cc1397ee6d6d60e0b28abc40e97470`), `DeepOneBaseEntity$HurtByHostileTargetGoal` (SHA 1.1.3 `4351cfd128474307fb200d4cccd55833fee65fe7ede0355c6842dca8b1ffd141`), `DeepOneBaseEntity$PathNavigator` (DIFERE). `DeepOneEntity` permanece IDENTICAL.

## 6. Autoria, estado e persistência

- Autoria: alexmodguy (Alexs Caves Continued), modid `alexscaves`.
- Estado: completo (Nível 2). Persistência: NBT assimetria `SwappedItem` (write) vs `SwappedWeapon` (read) → reidratar o estado de barter com a arma trocada.

## 7. Interoperabilidade / perks

- Pontos de integração: tabela de barter `alexscaves:gameplay/deep_one_barter` (extensível por items de troca), reputação `ACWorldData` (estado global por jogador), evento de invocação `MAGIC_CONCH_SUMMON` (produção de Deep One por item), tags `DEEP_ONE_BARTERS`/`DEEP_ONE_IGNORES` (gates de comportamento).
- Contrato para perks: o barter e a reputação são contratos estáticos observáveis; nenhum hook mutador homologado ou QA física realizada (`mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`).

## 8. Validação e pendências

- Certificação estática Nível 2: concluída sobre o artefato 1.0.10 (SHA-256 do artefato e da classe idênticos).
- `MagicConchItem` NÃO VERIFICADO em `trace-batch1.txt` (count 0): a ficha não o cita; usa-se em vez o evento `ACSoundRegistry.MAGIC_CONCH_SUMMON` + `setSummonedBy` + NBT `ConchSummoned/ConchUUID/ConchTime`.
- Fail-closed: `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION` preservado.
- Pendências: nenhuma material para Nível 2; QA física futura e hook mutador são fora do escopo deste Nível.