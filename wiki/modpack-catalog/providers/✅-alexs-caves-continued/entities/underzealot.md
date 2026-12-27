# Underzealot

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático Nível 2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

- ID: `alexscaves:underzealot` (registro de criaturas `entity_offset` 962; `egg_offset` 4022; `attribute_factory_offset` 642).
- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.UnderzealotEntity extends net.minecraft.world.entity.monster.Monster implements com.github.alexmodguy.alexscaves.server.entity.util.PackAnimal,com.github.alexmodguy.alexscaves.citadel.animation.IAnimatedEntity`.
- Categoria/contratos: Monster (cultista), IAnimatedEntity.
- Dimensões: 0.8 × 1.2 (fábrica `lambda$static$55`, `sized_offset` 17).
- Ovo: `alexscaves:spawn_egg_underzealot`.
- Atributos (registro 1.0.10): MOVEMENT_SPEED 0.25, MAX_HEALTH 20.0, ATTACK_DAMAGE 4.0, FOLLOW_RANGE 20.0.
- Artefato-alvo: alexscaves-1.0.10-neoforge+1.21.1.jar (CurseForge 1645389, arquivo 8856293; 75.279.314 B; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`).
- SHA-256 da classe: `4091a661ae10627617dd8d1c7a6f2fb598ce145234c520eef79c791c471145d5` (1.1.3: `4091a661ae10627617dd8d1c7a6f2fb598ce145234c520eef79c791c471145d5`, comparação `equal`).
- Path: `com/github/alexmodguy/alexscaves/server/entity/living/UnderzealotEntity.class`.
- Evidência: `EXACT-ENTITY-REGISTRY-1.0.10.json` (underzealot), `trace-batch6.txt`, `digest-batch6-batch6.txt.txt`.

## 2. Ativação, causalidade e condições

- Spawn: forlorn_hollows (estrutura/bioma).
- Métodos-chave (digest): `createAttributes()`, `registerGoals()`, `defineSynchedData()`, `travel()`, `tick()`, `getAnimationTick()`, `setAnimationTick()`, `getAnimation()`, `setAnimation()`, `getAnimations()`, `checkUnderzealotSpawnRules()`, `finalizeSpawn()`, `spawnReinforcements()`, `addAdditionalSaveData()`, `readAdditionalSaveData()`, `hurt()`, `isAttackable()`, `getHurtSound()`, `canUse()`.
- Biomas/estruturas (refs):
- `underzealot | data/alexscaves/worldgen/biome/forlorn_hollows.json | t:freeze_top_layer"]],"precipitation":"rain","spawn_costs":{"alexscaves:underzealot":{"charge":0.4,"energy_budget":0.1},"alexscaves:corrodent":{"charge":0.4,"energy_budget":0 ... }],"axolotls":[],"creature":[],"misc":[],"monster":[{"type":"alexscaves:underzealot","maxCount":1,"minCount":1,"weight":100},{"type":"alexscaves:corrodent","maxCount":4,"minC`
- Evidência: `trace-batch6.txt`; `digest-batch6-batch6.txt.txt`.

## 3. Efeitos primários e secundários

- IA: melee/culto, sacrifica (knockback/ritual refs), coopera com watcher/forsaken; sons UNDERZEALOT_*.
- Goals/IA (extraídos): `FloatGoal`, `AnimalJoinPackGoal`, `UnderzealotOpenDoorGoal`, `UnderzealotSacrificeGoal`, `UnderzealotMeleeGoal`, `UnderzealotCaptureSacrificeGoal`, `UnderzealotProcessionGoal`, `UnderzealotBreakLightGoal`, `RandomStrollGoal`, `LookAtPlayerGoal`, `RandomLookAroundGoal`, `UnderzealotHurtByTargetGoal`.
- Animações (tokens): `ANIMATION_ATTACK_0`, `ANIMATION_ATTACK_1`, `ANIMATION_BREAKTORCH`.
- Sons (tokens): `ACSoundRegistry.UNDERZEALOT_DEATH`, `ACSoundRegistry.UNDERZEALOT_DIG`, `ACSoundRegistry.UNDERZEALOT_HURT`, `ACSoundRegistry.UNDERZEALOT_IDLE`, `ACSoundRegistry.UNDERZEALOT_TRANSFORMATION`.
- Evidência: `trace-batch6.txt`; `digest-batch6-batch6.txt.txt`.

## 4. Parâmetros e fórmulas

- Atributos: MAX_HEALTH 20, MOVEMENT_SPEED 0.25, ATTACK_DAMAGE 4. Dimensões 0.9x1.95.
- Synched data (nomes observados): ver digest (defineSynchedData/SynchedEntityData).
- NBT/chaves observadas (digest): `Buried`, `SacrificeCooldown`.
- Loot/refs de entidade:
- `underzealot | data/alexscaves/loot_table/entities/underzealot.json | {"pools":[{"name":"underzealot_tatters","rolls":1,"entries":[{"type":"item","name":"alexscaves:dark_tatters","weight":1,"functions":[{"function":"set_count","count":{"min":0,"max":2}}]}]},{"bonus_rolls":0.0,"name":"underzealot_dagger","conditions":[{"condition":"minecraft:killed_by_player"},{"condition":"minecraft:random_chance_with_enchanted_bonus","unenchanted_chance":0.025,"enchanted_chance":{"type":"minecraft:linear","base":0.035,"per_level_above_first":0.01},"enchantment":"minecraft:looting"}],"entries":[{"type":"minecraft:item","name":"alexscaves:desolate_dagger"}],"rolls":1.0}]}`
- Evidência: `trace-batch6.txt`; `digest-batch6-batch6.txt.txt`.

## 5. Grafo técnico

- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.UnderzealotEntity extends net.minecraft.world.entity.monster.Monster implements com.github.alexmodguy.alexscaves.server.entity.util.PackAnimal,com.github.alexmodguy.alexscaves.citadel.animation.IAnimatedEntity`.
- Paridade 1.1.3 (digest):
- `IDENTICAL 4091a661ae10627617dd8d1c7a6f2fb598ce145234c520eef79c791c471145d5 com/github/alexmodguy/alexscaves/server/entity/living/UnderzealotEntity.class`
- `IDENTICAL e05a8d69fb93f94555c4d4b9ebe8be9753876ed97198a3cc793dc73d46593326 com/github/alexmodguy/alexscaves/server/entity/living/UnderzealotEntity$1.class`
- Tags/entity_type refs:
- `underzealot | data/alexscaves/tags/entity_type/forsaken_ignores.json | {"__comment":"all mobs that forsaken will not be aggressive towards.","values":["minecraft:bat","alexscaves:vesper","alexscaves:corrodent","alexscaves:underzealot","alexscaves:forsaken","alexscaves:watcher"]}`
- `underzealot | data/alexscaves/tags/entity_type/moth_dust_enrages.json | {"__comment":"all mobs that attack a mob hit with moth dust.","values":["alexscaves:vesper","alexscaves:corrodent","alexscaves:underzealot","alexscaves:forsaken","alexscaves:watcher"]}`

## 6. Autoria, estado e persistência

- Autoria: alexmodguy (Alex's Caves Continued), modid `alexscaves`.
- Estado: completo (Nível 2). Persistência/NBT conforme chaves observadas; comportamento runtime conforme digest/trace.

## 7. Interoperabilidade / perks

- Loot `underzealot`; tags underzealot_respects/moth_dust_enrages.
- Avanços/refs:
- `underzealot | data/alexscaves/advancement/alexscaves/discover_underzealot.json | {"display":{"icon":{"id":"alexscaves:icon_item","components":{"minecraft:custom_data":{"IconLocation":"alexscaves:textures/misc/advancement/icon/discover_underzealot.png"}}},"title":{"translate":"advancements.alexscaves.discover_underzealot.title"},"description":{"translate":"advancements.alexscaves.discover_underzealot.desc"}},"parent":"alexscaves:alexscaves/defeat_gloomoth","criteria":{"killed_underzealot":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"alexscaves:underzealot"}}},"killed_by_underzealot":{"trigger":"minecraft:player_hurt_entity","conditions":{"entity":{"type":"alexscaves:underzealot"}}},"interact_underzealot":{"trigger":"minecraft:player_interacted_with_entity","conditions":{"entity":{"type":"alexscaves:underzealot"}}}},"requirements":[["killed_underzealot","killed_by_underzealot","interact_underzealot"]]}`
- Contrato estático observável; `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.

## 8. Validação e pendências

- Certificação estática Nível 2 concluída sobre artefato 1.0.10 (SHA-256 do artefato e da classe registrados).
- Fail-closed: `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION` preservado.
- Pendências: nenhuma material para Nível 2; QA física/hook mutador fora do escopo.
