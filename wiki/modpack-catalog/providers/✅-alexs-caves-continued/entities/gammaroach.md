# Gammaroach

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático Nível 2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

- ID: `alexscaves:gammaroach` (registro de criaturas `entity_offset` 571; `egg_offset` 3788; `attribute_factory_offset` 369).
- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.GammaroachEntity` extends `PathfinderMob`, implements `IAnimatedEntity`.
- Atributos: MOVEMENT_SPEED 0.4, MAX_HEALTH 14.0, ATTACK_DAMAGE 2.0.
- Dimensões: 1.25 × 0.9 (fábrica `lambda$static$32`, `sized_offset` 17).
- Ovo: `alexscaves:spawn_egg_gammaroach`.
- Artefato-alvo: `alexscaves-1.0.10-neoforge+1.21.1.jar` (75.279.314 B; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`).
- SHA-256 da classe: `f00a1d2d52681643aa00f3dd20d7d4231b78498a9aed988e854c88f81e94cc1c` (idêntico ao 1.1.3). `$MeleeGoal` IDENTICAL.
- Evidência: `EXACT-ENTITY-REGISTRY-1.0.10.json` (gammaroach), `trace-batch2.txt`, `digest-batch2-batch2.txt.txt`.

## 2. Ativação, causalidade e condições

- Spawn: `checkGammaroachSpawnRules` → `canMonsterSpawnInLight` (luz válida + `checkMobSpawnRules`). `isValidLightLevel` considera céu/thunder e max local raw brightness.
- Bioma: `toxic_caves` (peso 55, min/max 8, ambiente).
- Alvo: `NearestAttackableTargetGoal(LivingEntity, IRRADIATED_TARGET)`. Predicado `lambda$static$0`: alvo tem `ACEffectRegistry.IRRADIATED` e não é `RaycatEntity`.
- `removeWhenFarAway` retorna `true` quando não requer persistência custom; `requiresCustomPersistence` se custom name ou `isFed()`.
- Evidência: `trace-batch2.txt`; digest-batch2.

## 3. Efeitos primários e secundários

- Spray tóxico (`triggerSpraying`): se sem cooldown e animação NO_ANIMATION, toca `GAMMAROACH_SPRAY`, seta `ANIMATION_SPRAY`, cooldown `10000 + random(24000)`. Na animação tick 10 cria `AreaEffectCloud` (partícula `GAMMAROACH`, cor 7853582, efeito IRRADIATED 2000 ticks, raio 2.3, duração 200, wait 10, radiusPerTick negativo).
- Ram: `ANIMATION_RAM` usada no melee quando perto; dano via `mobAttack` com ATTACK_DAMAGE.
- Reação a dano: se ferido por entidade viva sem IRRADIATED, dispara `triggerSpraying()`.
- Interação com jogador: usar `ACItemRegistry.SPELUNKIE` alimenta (`setFed(true)`, limpa alvo/agressor, consome item se não criativo, evento 49 partículas de item) e retorna SUCCESS.
- Pickup de mobs: `MeleeGoal` pode pegar mobs inimigos próximos (não Gammaroach, dist>5, não passageiros) e montá-los/transportá-los antes de atacar alvo.
- `travel`: zera movimento quando em ANIMATION_RAM ou ANIMATION_SPRAY.
- Evidência: `trace-batch2.txt`; digest-batch2.

## 4. Parâmetros e fórmulas

- Synched: `SPRAY_COOLDOWN` (int), `FED` (boolean).
- Animações: SPRAY(40), RAM(25).
- `maxUpStep() = 1.1f`.
- `getWalkTargetValue`: favorece áreas escuras (`0.5f - max(blockLight, skyLight)`).
- Imune a IRRADIATED (`canBeAffected` false para IRRADIATED).
- NBT: `SprayCooldown`.
- Sons: `GAMMAROACH_IDLE/HURT/DEATH/STEP/SPRAY/ATTACK`.
- Loot: `toxic_paste` (0–3, looting +0–1). Tags: `resists_radiation`, `arthropod`, `sensitive_to_bane_of_arthropods`.
- Advancement: `feed_gammaroach` (interagir com `spelunkie`).
- Evidência: `trace-batch2.txt`; digest-batch2.

## 5. Grafo técnico

- Goals: 0 `FloatGoal`, 1 `MeleeGoal` (custom), 2 `RandomStrollGoal(1d,45)`, 3 `LookAtPlayerGoal(Player,15.0f)`, 4 `RandomLookAroundGoal`. Target: 1 `HurtByTargetGoal`, 2 `NearestAttackableTargetGoal(LivingEntity, IRRADIATED_TARGET)`.
- Produz/consome: `AreaEffectCloud`, `ACEffectRegistry.IRRADIATED`, `ACParticleRegistry.GAMMAROACH`, `ACItemRegistry.SPELUNKIE`, `ACSoundRegistry`.
- Paridade 1.1.3: classe e `$MeleeGoal` IDENTICAL.

## 6. Autoria, estado e persistência

- Autoria: alexmodguy (Alexs Caves Continued), modid `alexscaves`.
- Estado: completo (Nível 2). Persistência: `SprayCooldown`; `FED` controla persistência/nome custom.

## 7. Interoperabilidade / perks

- Pontos de integração: efeito IRRADIATED (aplicação e imunidade), item `spelunkie` (domesticação/feed), loot `toxic_paste`, tags radiation/arthropod, targeting por IRRADIATED.
- Contrato estático observável; `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.

## 8. Validação e pendências

- Certificação estática Nível 2 concluída sobre artefato 1.0.10.
- Fail-closed: `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.
- Pendências: nenhuma material para Nível 2.