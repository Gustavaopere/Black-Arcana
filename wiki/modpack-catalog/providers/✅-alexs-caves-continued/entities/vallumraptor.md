# Vallumraptor

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático Nível 2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

- ID: `alexscaves:vallumraptor` (registro de criaturas `entity_offset` 248; `egg_offset` 3608; `attribute_factory_offset` 159).
- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.VallumraptorEntity extends com.github.alexmodguy.alexscaves.server.entity.living.DinosaurEntity implements com.github.alexmodguy.alexscaves.citadel.animation.IAnimatedEntity,com.github.alexmodguy.alexscaves.citadel.server.entity.collision.ICustomCollisions,com.github.alexmodguy.alexscaves.server.entity.util.PackAnimal,com.github.alexmodguy.alexscaves.server.entity.util.ChestThief,com.github.alexmodguy.alexscaves.server.entity.util.TargetsDroppedItems`.
- Categoria/contratos: DinosaurEntity (pack raptor), IAnimatedEntity.
- Dimensões: 0.8 × 1.5 (fábrica `lambda$static$13`, `sized_offset` 17).
- Ovo: `alexscaves:spawn_egg_vallumraptor`.
- Atributos (registro 1.0.10): ATTACK_DAMAGE 3.0, MOVEMENT_SPEED 0.2, FOLLOW_RANGE 32.0, MAX_HEALTH 28.0.
- Artefato-alvo: alexscaves-1.0.10-neoforge+1.21.1.jar (CurseForge 1645389, arquivo 8856293; 75.279.314 B; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`).
- SHA-256 da classe: `49f534b08ea2dc93c02b681d58e7be89f5d1626869a750165d4f32a301ea2cf3` (1.1.3: `49f534b08ea2dc93c02b681d58e7be89f5d1626869a750165d4f32a301ea2cf3`, comparação `equal`).
- Path: `com/github/alexmodguy/alexscaves/server/entity/living/VallumraptorEntity.class`.
- Evidência: `EXACT-ENTITY-REGISTRY-1.0.10.json` (vallumraptor), `trace-batch6.txt`, `digest-batch6-batch6.txt.txt`.

## 2. Ativação, causalidade e condições

- Spawn: primordial_caves.
- Métodos-chave (digest): `registerGoals()`, `defineSynchedData()`, `createAttributes()`, `tick()`, `maxSitTicks()`, `puzzledTick()`, `getTailYaw()`, `getAnimationTick()`, `setAnimationTick()`, `getAnimation()`, `setAnimation()`, `getAnimations()`, `readAdditionalSaveData()`, `addAdditionalSaveData()`, `finalizeSpawn()`, `travel()`, `getHurtSound()`, `tickDistance()`, `canUse()`.
- Biomas/estruturas (refs):
- `vallumraptor | data/alexscaves/worldgen/biome/primordial_caves.json | ubterranodon","maxCount":5,"minCount":3,"weight":6},{"type":"alexscaves:vallumraptor","maxCount":7,"minCount":6,"weight":6},{"type":"alexscaves:grottoceratops","maxCount":4,"m`
- Evidência: `trace-batch6.txt`; `digest-batch6-batch6.txt.txt`.

## 3. Efeitos primários e secundários

- IA: caça em bando, furtivo/salta, tameable com dinosaur nuggets, abre baús/rouba? (elder/steal refs), sons VALLUMRAPTOR_*.
- Goals/IA (extraídos): `FloatGoal`, `SitWhenOrderedToGoal`, `AnimalBreedEggsGoal`, `AnimalLayEggGoal`, `AnimalJoinPackGoal`, `VallumraptorEntity$FleeGoal`, `TemptGoal`, `VallumraptorMeleeGoal`, `VallumraptorWanderGoal`, `VallumraptorOpenDoorGoal`, `AnimalLootChestsGoal`, `LookAtPlayerGoal`, `RandomLookAroundGoal`, `OwnerHurtByTargetGoal`, `OwnerHurtTargetGoal`, `HurtByTargetGoal`, `AnimalPackTargetGoal`, `MobTargetUntamedGoal`.
- Animações (tokens): `ANIMATION_CALL_1`, `ANIMATION_CALL_2`, `ANIMATION_GRAB`, `ANIMATION_MELEE_BITE`, `ANIMATION_MELEE_SLASH_1`, `ANIMATION_MELEE_SLASH_2`, `ANIMATION_SCRATCH_1`, `ANIMATION_SCRATCH_2`, `ANIMATION_SHAKE`, `ANIMATION_STARTLEAP`.
- Sons (tokens): `ACSoundRegistry.VALLUMRAPTOR_CALL`, `ACSoundRegistry.VALLUMRAPTOR_DEATH`, `ACSoundRegistry.VALLUMRAPTOR_HURT`, `ACSoundRegistry.VALLUMRAPTOR_IDLE`, `ACSoundRegistry.VALLUMRAPTOR_SLEEP`.
- Evidência: `trace-batch6.txt`; `digest-batch6-batch6.txt.txt`.

## 4. Parâmetros e fórmulas

- Atributos: MAX_HEALTH 28, MOVEMENT_SPEED 0.3, ATTACK_DAMAGE 4. Dimensões 1.5x1.8.
- Synched data (nomes observados): ver digest (defineSynchedData/SynchedEntityData).
- NBT/chaves observadas (digest): `Elder`, `JustLootedChest`, `RelaxedTime`.
- Loot/refs de entidade:
- `vallumraptor | data/alexscaves/loot_table/entities/vallumraptor.json | {}`
- Evidência: `trace-batch6.txt`; `digest-batch6-batch6.txt.txt`.

## 5. Grafo técnico

- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.VallumraptorEntity extends com.github.alexmodguy.alexscaves.server.entity.living.DinosaurEntity implements com.github.alexmodguy.alexscaves.citadel.animation.IAnimatedEntity,com.github.alexmodguy.alexscaves.citadel.server.entity.collision.ICustomCollisions,com.github.alexmodguy.alexscaves.server.entity.util.PackAnimal,com.github.alexmodguy.alexscaves.server.entity.util.ChestThief,com.github.alexmodguy.alexscaves.server.entity.util.TargetsDroppedItems`.
- Paridade 1.1.3 (digest):
- `IDENTICAL 49f534b08ea2dc93c02b681d58e7be89f5d1626869a750165d4f32a301ea2cf3 com/github/alexmodguy/alexscaves/server/entity/living/VallumraptorEntity.class`
- `IDENTICAL e393feef6eb14ba8fda87612a3c477c9111d51eb6498e42cefc570b06b6bf633 com/github/alexmodguy/alexscaves/server/entity/living/VallumraptorEntity$1.class`
- `IDENTICAL c42352123277a9599056cdfe287aac1eb3a2ad261b74178e1c08d3c6b5752cef com/github/alexmodguy/alexscaves/server/entity/living/VallumraptorEntity$2.class`
- `IDENTICAL 080592222d2043e55ac705e90795d689f2f210d7087abacb666973c257012af9 com/github/alexmodguy/alexscaves/server/entity/living/VallumraptorEntity$FleeGoal.class`
- Tags/entity_type refs:
- `vallumraptor | data/alexscaves/tags/entity_type/dinosaurs.json | {"__comment":"all mobs that do not break dinosaur eggs by walking on them.","values":["alexscaves:subterranodon","alexscaves:vallumraptor","alexscaves:grottoceratops","alexscaves:tremorsaurus","alexscaves:relicheirus","alexscaves:luxtructosaurus","alexscaves:atlatitan","alexscaves:tremorzilla"]}`

## 6. Autoria, estado e persistência

- Autoria: alexmodguy (Alex's Caves Continued), modid `alexscaves`.
- Estado: completo (Nível 2). Persistência/NBT conforme chaves observadas; comportamento runtime conforme digest/trace.

## 7. Interoperabilidade / perks

- Loot `vallumraptor`; tag dinosaur/resists_tremorsaurus_roar.
- Avanços/refs:
- `vallumraptor | data/alexscaves/advancement/alexscaves/discover_dinosaur.json | ecraft:player_killed_entity","conditions":{"entity":{"type":"alexscaves:vallumraptor"}}},"killed_by_vallumraptor":{"trigger":"minecraft:player_hurt_entity","conditions":{"enti ... inecraft:player_hurt_entity","conditions":{"entity":{"type":"alexscaves:vallumraptor"}}},"interact_vallumraptor":{"trigger":"minecraft:player_interacted_with_entity","conditio ... ayer_interacted_with_entity","conditions":{"entity":{"type":"alexscaves:vallumraptor"}}},"killed_tremorsaurus":{"trigger":"minecraft:player_killed_entity","conditions":{"entit`
- `vallumraptor | data/alexscaves/advancement/alexscaves/tame_vallumraptor.json | {"display":{"icon":{"id":"minecraft:chest"},"title":{"translate":"advancements.alexscaves.tame_vallumraptor.title"},"description":{"translate":"advancements.alexscaves.tame_vallumraptor.desc"},"frame":"goal"},"parent":"alexscaves:alexscaves/dinosaur_nugget","criteria":{"killed":{"trigger":"minecraft:tame_animal","conditions":{"entity":{"type":"alexscaves:vallumraptor"}}}}}`
- Contrato estático observável; `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.

## 8. Validação e pendências

- Certificação estática Nível 2 concluída sobre artefato 1.0.10 (SHA-256 do artefato e da classe registrados).
- Fail-closed: `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION` preservado.
- Pendências: nenhuma material para Nível 2; QA física/hook mutador fora do escopo.
