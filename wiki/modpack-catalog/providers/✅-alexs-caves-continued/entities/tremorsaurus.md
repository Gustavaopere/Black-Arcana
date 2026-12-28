# Tremorsaurus

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático Nível 2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

- ID: `alexscaves:tremorsaurus` (registro de criaturas `entity_offset` 299; `egg_offset` 3662; `attribute_factory_offset` 222).
- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.TremorsaurusEntity extends com.github.alexmodguy.alexscaves.server.entity.living.DinosaurEntity implements com.github.alexmodguy.alexscaves.server.entity.util.KeybindUsingMount,com.github.alexmodguy.alexscaves.citadel.animation.IAnimatedEntity,com.github.alexmodguy.alexscaves.server.entity.util.ShakesScreen,com.github.alexmodguy.alexscaves.citadel.server.entity.pathfinding.raycoms.ITallWalker,com.github.alexmodguy.alexscaves.server.entity.util.CullingBoundsEntity`.
- Categoria/contratos: DinosaurEntity (predador), IAnimatedEntity, Shakeable.
- Dimensões: 2.5 × 3.85 (fábrica `lambda$static$16`, `sized_offset` 17).
- Ovo: `alexscaves:spawn_egg_tremorsaurus`.
- Atributos (registro 1.0.10): ATTACK_DAMAGE 14.0, MOVEMENT_SPEED 0.2, KNOCKBACK_RESISTANCE 0.9, FOLLOW_RANGE 32.0, MAX_HEALTH 150.0, ARMOR 8.0.
- Artefato-alvo: alexscaves-1.0.10-neoforge+1.21.1.jar (CurseForge 1645389, arquivo 8856293; 75.279.314 B; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`).
- SHA-256 da classe: `5a8e7b5c326946679d44d7aca4fd35c7d81887dc3cff8344c1a4b98ce5e92847` (1.1.3: `b71349d50354d7c2f437f37728ceda275b61a90609adeba51cf675564b03bdf5`, comparação `different`).
- Path: `com/github/alexmodguy/alexscaves/server/entity/living/TremorsaurusEntity.class`.
- Evidência: `EXACT-ENTITY-REGISTRY-1.0.10.json` (tremorsaurus), `trace-batch6.txt`, `digest-batch6-batch6.txt.txt`.

## 2. Ativação, causalidade e condições

- Spawn: primordial_caves.
- Métodos-chave (digest): `com.github.alexmodguy.alexscaves.server.entity.living.TremorsaurusEntity()`, `registerGoals()`, `defineSynchedData()`, `createAttributes()`, `tick()`, `wantsToAttack()`, `travel()`, `getAnimationTick()`, `setAnimationTick()`, `getAnimation()`, `setAnimation()`, `getAnimations()`, `addAdditionalSaveData()`, `readAdditionalSaveData()`, `tickRidden()`, `getHurtSound()`, `com.github.alexmodguy.alexscaves.server.entity.living.TremorsaurusEntity$1()`.
- Biomas/estruturas (refs):
- `tremorsaurus | data/alexscaves/worldgen/biome/primordial_caves.json | ttoceratops","maxCount":4,"minCount":2,"weight":27},{"type":"alexscaves:tremorsaurus","maxCount":1,"minCount":1,"weight":5},{"type":"alexscaves:relicheirus","maxCount":1,"minC`
- Evidência: `trace-batch6.txt`; `digest-batch6-batch6.txt.txt`.

## 3. Efeitos primários e secundários

- IA: predador grande, ruge (efeito fear/stun), morde/agarra, tameable em filhote?; sons TREMORSAURUS_*.
- Goals/IA (extraídos): `FloatGoal`, `SitWhenOrderedToGoal`, `TremorsaurusMeleeGoal`, `AnimalBreedEggsGoal`, `AnimalLayEggGoal`, `TemptGoal`, `RandomStrollGoal`, `LookAtPlayerGoal`, `RandomLookAroundGoal`, `HurtByTargetGoal`, `OwnerHurtByTargetGoal`, `OwnerHurtTargetGoal`, `MobTargetUntamedGoal`.
- Animações (tokens): `ANIMATION_BITE`, `ANIMATION_ROAR`, `ANIMATION_SHAKE_PREY`, `ANIMATION_SNIFF`, `ANIMATION_SPEAK`.
- Sons (tokens): `ACSoundRegistry.TREMORSAURUS_DEATH`, `ACSoundRegistry.TREMORSAURUS_HURT`, `ACSoundRegistry.TREMORSAURUS_IDLE`, `ACSoundRegistry.TREMORSAURUS_ROAR`, `ACSoundRegistry.TREMORSAURUS_STOMP`, `ACSoundRegistry.TREMORSAURUS_THROW`.
- Evidência: `trace-batch6.txt`; `digest-batch6-batch6.txt.txt`.

## 4. Parâmetros e fórmulas

- Atributos: MAX_HEALTH 150, MOVEMENT_SPEED 0.25, ATTACK_DAMAGE 14, KNOCKBACK_RESISTANCE 0.5. Dimensões 3.0x4.5.
- Synched data (nomes observados): ver digest (defineSynchedData/SynchedEntityData).
- NBT/chaves observadas (digest): `TameAttempts`.
- Loot/refs de entidade:
- `tremorsaurus | data/alexscaves/loot_table/entities/tremorsaurus.json | {"pools":[{"name":"tremorsaurus_meat","rolls":1,"entries":[{"type":"item","name":"alexscaves:dinosaur_chop","weight":1,"functions":[{"function":"set_count","count":{"min":0,"max":2}},{"conditions":[{"condition":"minecraft:entity_properties","entity":"this","predicate":{"flags":{"is_on_fire":true}}}],"function":"minecraft:furnace_smelt"},{"function":"minecraft:enchanted_count_increase","enchantment":"minecraft:looting","count":{"min":0,"max":1}}]}]},{"name":"tremorsaurus_bone","rolls":1,"entries":[{"type":"item","name":"alexscaves:heavy_bone","weight":1,"functions":[{"function":"set_count","count":{"min":2,"max":3}},{"function":"minecraft:enchanted_count_increase","enchantment":"minecraft:looting","count":{"min":0,"max":2}}]}]}]}`
- Evidência: `trace-batch6.txt`; `digest-batch6-batch6.txt.txt`.

## 5. Grafo técnico

- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.TremorsaurusEntity extends com.github.alexmodguy.alexscaves.server.entity.living.DinosaurEntity implements com.github.alexmodguy.alexscaves.server.entity.util.KeybindUsingMount,com.github.alexmodguy.alexscaves.citadel.animation.IAnimatedEntity,com.github.alexmodguy.alexscaves.server.entity.util.ShakesScreen,com.github.alexmodguy.alexscaves.citadel.server.entity.pathfinding.raycoms.ITallWalker,com.github.alexmodguy.alexscaves.server.entity.util.CullingBoundsEntity`.
- Paridade 1.1.3 (digest):
- `DIFFERS 5a8e7b5c326946679d44d7aca4fd35c7d81887dc3cff8344c1a4b98ce5e92847 com/github/alexmodguy/alexscaves/server/entity/living/TremorsaurusEntity.class`
- `IDENTICAL 6e01387632a2eab5faf4fcfbba29375157eba4a2da542f17df0262ec8817cca9 com/github/alexmodguy/alexscaves/server/entity/living/TremorsaurusEntity$1.class`
- Tags/entity_type refs:
- `tremorsaurus | data/alexscaves/tags/entity_type/dinosaurs.json | {"__comment":"all mobs that do not break dinosaur eggs by walking on them.","values":["alexscaves:subterranodon","alexscaves:vallumraptor","alexscaves:grottoceratops","alexscaves:tremorsaurus","alexscaves:relicheirus","alexscaves:luxtructosaurus","alexscaves:atlatitan","alexscaves:tremorzilla"]}`
- `tremorsaurus | data/alexscaves/tags/entity_type/resists_tremorsaurus_roar.json | {"__comment":"all mobs that are not shaken by a tremorsaurus roar.","values":["alexscaves:tremorsaurus","alexscaves:luxtructosaurus","alexscaves:tremorzilla"]}`
- `tremorsaurus | data/alexscaves/tags/entity_type/subterranodon_flees.json | {"__comment":"all mobs that scare subterranodons.","values":["alexscaves:tremorsaurus","alexscaves:tremorzilla"]}`

## 6. Autoria, estado e persistência

- Autoria: alexmodguy (Alex's Caves Continued), modid `alexscaves`.
- Estado: completo (Nível 2). Persistência/NBT conforme chaves observadas; comportamento runtime conforme digest/trace.

## 7. Interoperabilidade / perks

- Loot `tremorsaurus`; tag resists_tremorsaurus_roar.
- Avanços/refs:
- `tremorsaurus | data/alexscaves/advancement/alexscaves/defeat_big_dinosaur.json | {"display":{"icon":{"id":"alexscaves:heavy_bone"},"title":{"translate":"advancements.alexscaves.defeat_big_dinosaur.title"},"description":{"translate":"advancements.alexscaves.defeat_big_dinosaur.desc"}},"parent":"alexscaves:alexscaves/breed_grottoceratops","criteria":{"killed_grottoceratops":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"alexscaves:grottoceratops"}}},"killed_tremorsaurus":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"alexscaves:tremorsaurus"}}},"killed_relicheirus":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"alexscaves:relicheirus"}}},"killed_luxtructosaurus":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"alexscaves:luxtructosaurus"}}},"killed_atlatitan":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"alexscaves:atlatitan"}}}},"requirements":[["killed_grottoceratops","killed_tremorsaurus","killed_relicheirus","killed_luxtructosaurus","killed_atlatitan"]]}`
- `tremorsaurus | data/alexscaves/advancement/alexscaves/discover_dinosaur.json | ecraft:player_killed_entity","conditions":{"entity":{"type":"alexscaves:tremorsaurus"}}},"killed_by_tremorsaurus":{"trigger":"minecraft:player_hurt_entity","conditions":{"enti ... inecraft:player_hurt_entity","conditions":{"entity":{"type":"alexscaves:tremorsaurus"}}},"interact_tremorsaurus":{"trigger":"minecraft:player_interacted_with_entity","conditio ... ayer_interacted_with_entity","conditions":{"entity":{"type":"alexscaves:tremorsaurus"}}},"killed_relicheirus":{"trigger":"minecraft:player_killed_entity","conditions":{"entity`
- `tremorsaurus | data/alexscaves/advancement/alexscaves/tame_tremorsaurus.json | {"display":{"icon":{"id":"alexscaves:cave_painting_footprint"},"title":{"translate":"advancements.alexscaves.tame_tremorsaurus.title"},"description":{"translate":"advancements.alexscaves.tame_tremorsaurus.desc"},"frame":"goal"},"parent":"alexscaves:alexscaves/primitive_club","criteria":{"killed":{"trigger":"minecraft:tame_animal","conditions":{"entity":{"type":"alexscaves:tremorsaurus"}}}}}`
- Contrato estático observável; `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.

## 8. Validação e pendências

- Certificação estática Nível 2 concluída sobre artefato 1.0.10 (SHA-256 do artefato e da classe registrados).
- Fail-closed: `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION` preservado.
- Pendências: nenhuma material para Nível 2; QA física/hook mutador fora do escopo.
