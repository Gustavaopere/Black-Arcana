# Deep One Mage

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático Nível 2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

- ID: `alexscaves:deep_one_mage` (registro de criaturas `entity_offset` 792; `egg_offset` 3968; `attribute_factory_offset` 579).
- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.DeepOneMageEntity` extends `DeepOneBaseEntity` extends `PathfinderMob`, implements `IAnimatedEntity`.
- Categoria: MONSTER (`Monster.createMonsterAttributes`): MOVEMENT_SPEED 0.25, MAX_HEALTH 80.0, ATTACK_DAMAGE 4.0.
- Dimensões: 1.35 × 2.5 (fábrica `lambda$static$45`, `sized_offset` 17); ao nadar `SWIMMING_SIZE` 1.2 × 1.5.
- Ovo: `alexscaves:spawn_egg_deep_one_mage`.
- Artefato-alvo: `alexscaves-1.0.10-neoforge+1.21.1.jar` (75.279.314 B; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`).
- SHA-256 da classe: `377458076aa8723d0b7b14c78c32bf8061e75f60c7f3b58c5345ec75978c1966` (idêntico ao 1.1.3). Classes internas `$1`, `$2`, `$FlightMoveController` IDENTICAL.
- Evidência: `EXACT-ENTITY-REGISTRY-1.0.10.json` (deep_one_mage), `trace-batch2.txt`, `digest-batch2-batch2.txt.txt`.

## 2. Ativação, causalidade e condições

- Spawn natural: bioma `abyssal_chasm` (peso 2, min/max 1); regras herdadas de `DeepOneBaseEntity` (água/abaixo, `isDarkEnoughToSpawn`, `Y < getSeaLevel() − 80`, dificuldade != PEACEFUL).
- Invocação via concha mágica: herdada de `DeepOneBaseEntity` (`MAGIC_CONCH_SUMMON`/`setSummonedBy`/NBT `Conch*`).
- Controle de ambiente: `tick()` aplica `ACEffectRegistry.BUBBLED` (200 ticks) quando fora de água/bolha e remove quando dentro; `isMageInWater` rastreia estado.
- Evidência: `trace-batch2.txt`; digest-batch2.

## 3. Efeitos primários e secundários

- Magia de ataque (`useMagicAttack`): dispara evento 68; aleatoriamente (a) cria `WaveEntity`s em arco (-2..2) com lifespan = floor(dist)+10, yaw derivado do alvo, ou (b) dispara `WaterBoltEntity` (bubbling aleatório, `setArcingTowards`, shoot 0.6f/30f). Som `DEEP_ONE_MAGE_ATTACK` ao iniciar animação.
- Spin (`ANIMATION_SPIN`): escala movimento (0.6), puxa delta em direção ao alvo (0.1), a cada 6 ticks causa dano corpo-a-corpo (1f, 0.4f) em `LivingEntity`s não aliados e que não sejam `DeepOneBaseEntity` dentro de AABB inflada 2.0.
- Ataque de proximidade: se alvo dentro de 2+bbW e `spinCooldown <= 0` e animação NO_ANIMATION → SPIN e `spinCooldown=1000+random(60)`; se em alcance médio usa strafe para posição aleatória e dispara ANIMATION_ATTACK quando `rangedCooldown <= 0` (cooldown 30+random(20)).
- Desaparecimento: `startDisappearBehavior` olha alvo, para navegação, anima `ANIMATION_DISAPPEAR`; durante animação emite partículas (eventos 66/67) e no tick 50 remove com `DISCARDED` (retorna true).
- Barter: `getBarterLootTable()` = `alexscaves:gameplay/deep_one_mage_barter`; animação `ANIMATION_TRADE`.
- Evidência: `trace-batch2.txt`; digest-batch2.

## 4. Parâmetros e fórmulas

- Atributos: MOVEMENT_SPEED 0.25, MAX_HEALTH 80.0, ATTACK_DAMAGE 4.0.
- Animações: DISAPPEAR(55), ATTACK(25), SPIN(70), TRADE(75).
- Cooldowns: `spinCooldown`, `rangedCooldown` (decrementados por tick quando >0).
- Navegação: `switchNavigator(true)` usa `FlyingPathNavigation` (`$2`, sem portas/float, `canPassDoors`) + `FlightMoveController` quando fora d'água; `switchNavigator(false)` usa navegação base + `VerticalSwimmingMoveControl(0.8f,10.0f)`.
- `getWalkTargetValue`: 10.0f para blocos de ar, senão base.
- `isNoGravity()` = `isDeepOneSwimming() || super.isNoGravity()`; `causeFallDamage` false; `checkFallDamage` no-op; `maxUpStep` 1.3f.
- Sons: IDLE/HOSTILE/HURT/DEATH/ADMIRE via `ACSoundRegistry.DEEP_ONE_MAGE_*`.
- Tags: `resists_bubbled`, `seafloor_denizens`, `aquatic`, `can_breathe_under_water`, `sensitive_to_impaling`.
- Loot table de entidade: `data/alexscaves/loot_table/entities/deep_one_mage.json = {}`.
- Evidência: `trace-batch2.txt`; digest-batch2.

## 5. Grafo técnico

- Goals: 0 `DeepOneAttackGoal`, 1 `DeepOneBarterGoal`, 2 `DeepOneReactToPlayerGoal`, 3 `DeepOneDisappearGoal`, 4 `DeepOneWanderGoal(12,1.0d)`, 5 `RandomStrollGoal($1,1d,45)` (só fora d'água e sem TRADE), 6 `LookAtPlayerGoal(Player,16.0f)`, 6 `RandomLookAroundGoal`. Targets: 1 `HurtByHostileTargetGoal`, 2 `DeepOneTargetHostilePlayersGoal`.
- Produz/consome: `WaveEntity`, `WaterBoltEntity`, `ACParticleRegistry.DEEP_ONE_MAGIC`/`UNDERZEALOT_MAGIC` (via partículas), `ACEffectRegistry.BUBBLED`, `ACSoundRegistry`, `ACCompat`.
- Paridade 1.1.3: classe e 3 internas IDENTICAL.

## 6. Autoria, estado e persistência

- Autoria: alexmodguy (Alexs Caves Continued), modid `alexscaves`.
- Estado: completo (Nível 2). Sem NBT adicional próprio além do herdado de `DeepOneBaseEntity`.

## 7. Interoperabilidade / perks

- Pontos de integração: efeitos `BUBBLED`/mágicos (Wave/WaterBolt), barter table `gameplay/deep_one_mage_barter`, tags aquáticas/resistência bubbled, reputação Deep One herdada.
- Contrato estático observável; `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.

## 8. Validação e pendências

- Certificação estática Nível 2 concluída sobre artefato 1.0.10.
- Fail-closed: `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.
- Pendências: nenhuma material para Nível 2.