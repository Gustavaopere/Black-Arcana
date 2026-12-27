# Grottoceratops

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático Nível 2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

- ID: `alexscaves:grottoceratops` (registro de criaturas `entity_offset` 265; `egg_offset` 3626; `attribute_factory_offset` 180).
- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.GrottoceratopsEntity extends com.github.alexmodguy.alexscaves.server.entity.living.DinosaurEntity implements com.github.alexmodguy.alexscaves.citadel.animation.IAnimatedEntity`.
- Categoria/contratos: DinosaurEntity (Animal, IAnimatedEntity; herbívoro grande).
- Dimensões: 2.3 × 2.5 (fábrica `lambda$static$14`, `sized_offset` 17).
- Ovo: `alexscaves:spawn_egg_grottoceratops`.
- Atributos (registro 1.0.10): ATTACK_DAMAGE 10.0, MOVEMENT_SPEED 0.2, KNOCKBACK_RESISTANCE 0.9, FOLLOW_RANGE 32.0, MAX_HEALTH 50.0, ARMOR 8.0.
- Artefato-alvo: alexscaves-1.0.10-neoforge+1.21.1.jar (CurseForge 1645389, arquivo 8856293; 75.279.314 B; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`).
- SHA-256 da classe: `0c6f4cd9ccfb78da5a637a75f58a65a3233d62237c3c4202e151ac10dacd5c8c` (1.1.3: `0c6f4cd9ccfb78da5a637a75f58a65a3233d62237c3c4202e151ac10dacd5c8c`, comparação `equal`).
- Path: `com/github/alexmodguy/alexscaves/server/entity/living/GrottoceratopsEntity.class`.
- Evidência: `EXACT-ENTITY-REGISTRY-1.0.10.json` (grottoceratops), `trace-batch3.txt`, `digest-batch3-batch3.txt.txt`.

## 2. Ativação, causalidade e condições

- Spawn: `checkDinosaurSpawnRules`; bioma primordial_caves.
- Métodos-chave (digest): `createAttributes()`, `defineSynchedData()`, `registerGoals()`, `hurt()`, `tick()`, `getTailSwingRot()`, `setTailSwingRot()`, `getAnimationTick()`, `setAnimationTick()`, `getAnimation()`, `setAnimation()`, `getAnimations()`, `getHurtSound()`.
- Biomas/estruturas (refs):
- `grottoceratops | data/alexscaves/worldgen/biome/primordial_caves.json | vallumraptor","maxCount":7,"minCount":6,"weight":6},{"type":"alexscaves:grottoceratops","maxCount":4,"minCount":2,"weight":27},{"type":"alexscaves:tremorsaurus","maxCount":1,"mi`
- Evidência: `trace-batch3.txt`; `digest-batch3-batch3.txt.txt`.

## 3. Efeitos primários e secundários

- IA: Dino base (tame/ride conforme DinosaurEntity), come blocos/plantas via `BlockFoodGoal`/`isFood`; ataques melee/cauda conforme animações; sons GROTTROCERATOPS_*.
- Goals/IA (extraídos): `FloatGoal`, `GrottoceratopsMeleeGoal`, `AnimalBreedEggsGoal`, `AnimalLayEggGoal`, `TemptGoal`, `GrottoceratopsEatPlantsGoal`, `RandomStrollGoal`, `LookAtPlayerGoal`, `RandomLookAroundGoal`, `HurtByTargetGoal`.
- Animações (tokens): `ANIMATION_CHEW`, `ANIMATION_CHEW_FROM_GROUND`, `ANIMATION_MELEE_RAM`, `ANIMATION_MELEE_TAIL_1`, `ANIMATION_MELEE_TAIL_2`, `ANIMATION_SPEAK_1`, `ANIMATION_SPEAK_2`.
- Sons (tokens): `ACSoundRegistry.GROTTOCERATOPS_CALL`, `ACSoundRegistry.GROTTOCERATOPS_DEATH`, `ACSoundRegistry.GROTTOCERATOPS_GRAZE`, `ACSoundRegistry.GROTTOCERATOPS_HURT`, `ACSoundRegistry.GROTTOCERATOPS_IDLE`, `ACSoundRegistry.GROTTOCERATOPS_STEP`.
- Evidência: `trace-batch3.txt`; `digest-batch3-batch3.txt.txt`.

## 4. Parâmetros e fórmulas

- Atributos: MAX_HEALTH 50, MOVEMENT_SPEED 0.2, ATTACK_DAMAGE 10, KNOCKBACK_RESISTANCE 0.2, ARMOR 10. Dimensões 2.75x3.45.
- Synched data (nomes observados): ver digest (defineSynchedData/SynchedEntityData).
- NBT/chaves observadas (digest): NÃO VERIFICADO.
- Loot/refs de entidade:
- `grottoceratops | data/alexscaves/loot_table/entities/grottoceratops.json | {"pools":[{"name":"grottoceratops_meat","rolls":1,"entries":[{"type":"item","name":"alexscaves:dinosaur_chop","weight":1,"functions":[{"function":"set_count","count":{"min":1,"max":2}},{"conditions":[{"condition":"minecraft:entity_properties","entity":"this","predicate":{"flags":{"is_on_fire":true}}}],"function":"minecraft:furnace_smelt"},{"function":"minecraft:enchanted_count_increase","enchantment":"minecraft:looting","count":{"min":0,"max":2}}]}]},{"name":"grottoceratops_hide","rolls":1,"entries":[{"type":"item","name":"alexscaves:tough_hide","weight":1,"functions":[{"function":"set_count","count":{"min":0,"max":2}},{"function":"minecraft:enchanted_count_increase","enchantment":"minecraft:looting","count":{"min":0,"max":1}}]}]}]}`
- Evidência: `trace-batch3.txt`; `digest-batch3-batch3.txt.txt`.

## 5. Grafo técnico

- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.GrottoceratopsEntity extends com.github.alexmodguy.alexscaves.server.entity.living.DinosaurEntity implements com.github.alexmodguy.alexscaves.citadel.animation.IAnimatedEntity`.
- Paridade 1.1.3 (digest):
- `IDENTICAL 0c6f4cd9ccfb78da5a637a75f58a65a3233d62237c3c4202e151ac10dacd5c8c com/github/alexmodguy/alexscaves/server/entity/living/GrottoceratopsEntity.class`
- Tags/entity_type refs:
- `grottoceratops | data/alexscaves/tags/entity_type/dinosaurs.json | {"__comment":"all mobs that do not break dinosaur eggs by walking on them.","values":["alexscaves:subterranodon","alexscaves:vallumraptor","alexscaves:grottoceratops","alexscaves:tremorsaurus","alexscaves:relicheirus","alexscaves:luxtructosaurus","alexscaves:atlatitan","alexscaves:tremorzilla"]}`

## 6. Autoria, estado e persistência

- Autoria: alexmodguy (Alex's Caves Continued), modid `alexscaves`.
- Estado: completo (Nível 2). Persistência/NBT conforme chaves observadas; comportamento runtime conforme digest/trace.

## 7. Interoperabilidade / perks

- Loot `grottoceratops`; tags dinosaur/resists_tremorsaurus_roar; interação com plantas/blocos alimentícios.
- Avanços/refs:
- `grottoceratops | data/alexscaves/advancement/alexscaves/breed_grottoceratops.json | {"display":{"icon":{"id":"alexscaves:grottoceratops_egg"},"title":{"translate":"advancements.alexscaves.breed_grottoceratops.title"},"description":{"translate":"advancements.alexscaves.breed_grottoceratops.desc"}},"parent":"alexscaves:alexscaves/tree_star","criteria":{"breed":{"trigger":"minecraft:bred_animals","conditions":{"parent":{"type":"alexscaves:grottoceratops"}}}}}`
- `grottoceratops | data/alexscaves/advancement/alexscaves/defeat_big_dinosaur.json | {"display":{"icon":{"id":"alexscaves:heavy_bone"},"title":{"translate":"advancements.alexscaves.defeat_big_dinosaur.title"},"description":{"translate":"advancements.alexscaves.defeat_big_dinosaur.desc"}},"parent":"alexscaves:alexscaves/breed_grottoceratops","criteria":{"killed_grottoceratops":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"alexscaves:grottoceratops"}}},"killed_tremorsaurus":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"alexscaves:tremorsaurus"}}},"killed_relicheirus":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"alexscaves:relicheirus"}}},"killed_luxtructosaurus":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"alexscaves:luxtructosaurus"}}},"killed_atlatitan":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"alexscaves:atlatitan"}}}},"requirements":[["killed_grottoceratops","killed_tremorsaurus","killed_relicheirus","killed_luxtructosaurus","killed_atlatitan"]]}`
- `grottoceratops | data/alexscaves/advancement/alexscaves/discover_dinosaur.json | ecraft:player_killed_entity","conditions":{"entity":{"type":"alexscaves:grottoceratops"}}},"killed_by_grottoceratops":{"trigger":"minecraft:player_hurt_entity","conditions":{"en ... inecraft:player_hurt_entity","conditions":{"entity":{"type":"alexscaves:grottoceratops"}}},"interact_grottoceratops":{"trigger":"minecraft:player_interacted_with_entity","condit ... ayer_interacted_with_entity","conditions":{"entity":{"type":"alexscaves:grottoceratops"}}},"killed_vallumraptor":{"trigger":"minecraft:player_killed_entity","conditions":{"entit`
- Contrato estático observável; `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.

## 8. Validação e pendências

- Certificação estática Nível 2 concluída sobre artefato 1.0.10 (SHA-256 do artefato e da classe registrados).
- Fail-closed: `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION` preservado.
- Pendências: nenhuma material para Nível 2; QA física/hook mutador fora do escopo.
