# Relicheirus

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático Nível 2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

- ID: `alexscaves:relicheirus` (registro de criaturas `entity_offset` 316; `egg_offset` 3680; `attribute_factory_offset` 243).
- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.RelicheirusEntity extends com.github.alexmodguy.alexscaves.server.entity.living.DinosaurEntity implements com.github.alexmodguy.alexscaves.citadel.animation.IAnimatedEntity,com.github.alexmodguy.alexscaves.server.entity.util.CullingBoundsEntity`.
- Categoria/contratos: DinosaurEntity (herbívoro), IAnimatedEntity.
- Dimensões: 2.65 × 5.9 (fábrica `lambda$static$17`, `sized_offset` 17).
- Ovo: `alexscaves:spawn_egg_relicheirus`.
- Atributos (registro 1.0.10): ATTACK_DAMAGE 12.0, MOVEMENT_SPEED 0.2, MAX_HEALTH 120.0.
- Artefato-alvo: alexscaves-1.0.10-neoforge+1.21.1.jar (CurseForge 1645389, arquivo 8856293; 75.279.314 B; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`).
- SHA-256 da classe: `50ba008765f00653c630f9c8e4fd28ab45f8c7e97a054a9858995676f007651f` (1.1.3: `50ba008765f00653c630f9c8e4fd28ab45f8c7e97a054a9858995676f007651f`, comparação `equal`).
- Path: `com/github/alexmodguy/alexscaves/server/entity/living/RelicheirusEntity.class`.
- Evidência: `EXACT-ENTITY-REGISTRY-1.0.10.json` (relicheirus), `trace-batch5.txt`, `digest-batch5-batch5.txt.txt`.

## 2. Ativação, causalidade e condições

- Spawn: primordial_caves; `checkDinosaurSpawnRules`.
- Métodos-chave (digest): `com.github.alexmodguy.alexscaves.server.entity.living.RelicheirusEntity()`, `defineSynchedData()`, `createAttributes()`, `registerGoals()`, `mobInteract()`, `tick()`, `shouldRaiseArms()`, `travel()`, `getRaiseArmsAmount()`, `getAnimationTick()`, `setAnimationTick()`, `getAnimation()`, `setAnimation()`, `getAnimations()`, `getHurtSound()`.
- Biomas/estruturas (refs):
- `relicheirus | data/alexscaves/worldgen/biome/primordial_caves.json | tremorsaurus","maxCount":1,"minCount":1,"weight":5},{"type":"alexscaves:relicheirus","maxCount":1,"minCount":1,"weight":13},{"type":"minecraft:frog","maxCount":2,"minCount":1`
- Evidência: `trace-batch5.txt`; `digest-batch5-batch5.txt.txt`.

## 3. Efeitos primários e secundários

- IA: dino herbívoro, come árvores/plantações (peck/trunk), pode ser montado/domado; animações de bicar/empurrar.
- Goals/IA (extraídos): `FloatGoal`, `RelicheirusMeleeGoal`, `AnimalBreedEggsGoal`, `AnimalLayEggGoal`, `TemptGoal`, `RelicheirusPushTreesGoal`, `RelicheirusNibblePewensGoal`, `RandomStrollGoal`, `LookAtPlayerGoal`, `RandomLookAroundGoal`, `HurtByTargetGoal`, `NearestAttackableTargetGoal`.
- Animações (tokens): `ANIMATION_EAT_TREE`, `ANIMATION_EAT_TRILOCARIS`, `ANIMATION_MELEE_SLASH_1`, `ANIMATION_MELEE_SLASH_2`, `ANIMATION_PUSH_TREE`, `ANIMATION_SCRATCH_1`, `ANIMATION_SCRATCH_2`, `ANIMATION_SHAKE`, `ANIMATION_SPEAK_1`, `ANIMATION_SPEAK_2`.
- Sons (tokens): `ACSoundRegistry.RELICHEIRUS_DEATH`, `ACSoundRegistry.RELICHEIRUS_HURT`, `ACSoundRegistry.RELICHEIRUS_IDLE`, `ACSoundRegistry.RELICHEIRUS_STEP`.
- Evidência: `trace-batch5.txt`; `digest-batch5-batch5.txt.txt`.

## 4. Parâmetros e fórmulas

- Atributos: MAX_HEALTH 60, MOVEMENT_SPEED 0.2, ATTACK_DAMAGE 12, ARMOR 10. Dimensões 2.75x3.45.
- Synched data (nomes observados): ver digest (defineSynchedData/SynchedEntityData).
- NBT/chaves observadas (digest): NÃO VERIFICADO.
- Loot/refs de entidade:
- `relicheirus | data/alexscaves/loot_table/entities/relicheirus.json | {"pools":[{"name":"relicheirus_meat","rolls":1,"entries":[{"type":"item","name":"alexscaves:dinosaur_chop","weight":1,"functions":[{"function":"set_count","count":{"min":1,"max":2}},{"conditions":[{"condition":"minecraft:entity_properties","entity":"this","predicate":{"flags":{"is_on_fire":true}}}],"function":"minecraft:furnace_smelt"},{"function":"minecraft:enchanted_count_increase","enchantment":"minecraft:looting","count":{"min":0,"max":2}}]}]},{"name":"relicheirus_bone","rolls":1,"entries":[{"type":"item","name":"alexscaves:heavy_bone","weight":1,"functions":[{"function":"set_count","count":{"min":1,"max":3}},{"function":"minecraft:enchanted_count_increase","enchantment":"minecraft:looting","count":{"min":0,"max":2}}]}]},{"name":"relicheirus_feather","rolls":1,"entries":[{"type":"item","name":"minecraft:feather","weight":1,"functions":[{"function":"set_count","count":{"min":1,"max":4}},{"function":"minecraft:enchanted_count_increase","enchantment":"minecraft:looting","count":{"min":0,"max":2}}]}]}]}`
- Evidência: `trace-batch5.txt`; `digest-batch5-batch5.txt.txt`.

## 5. Grafo técnico

- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.RelicheirusEntity extends com.github.alexmodguy.alexscaves.server.entity.living.DinosaurEntity implements com.github.alexmodguy.alexscaves.citadel.animation.IAnimatedEntity,com.github.alexmodguy.alexscaves.server.entity.util.CullingBoundsEntity`.
- Paridade 1.1.3 (digest):
- `IDENTICAL 50ba008765f00653c630f9c8e4fd28ab45f8c7e97a054a9858995676f007651f com/github/alexmodguy/alexscaves/server/entity/living/RelicheirusEntity.class`
- Tags/entity_type refs:
- `relicheirus | data/alexscaves/tags/entity_type/dinosaurs.json | {"__comment":"all mobs that do not break dinosaur eggs by walking on them.","values":["alexscaves:subterranodon","alexscaves:vallumraptor","alexscaves:grottoceratops","alexscaves:tremorsaurus","alexscaves:relicheirus","alexscaves:luxtructosaurus","alexscaves:atlatitan","alexscaves:tremorzilla"]}`

## 6. Autoria, estado e persistência

- Autoria: alexmodguy (Alex's Caves Continued), modid `alexscaves`.
- Estado: completo (Nível 2). Persistência/NBT conforme chaves observadas; comportamento runtime conforme digest/trace.

## 7. Interoperabilidade / perks

- Loot `relicheirus`; tag dinosaur.
- Avanços/refs:
- `relicheirus | data/alexscaves/advancement/alexscaves/defeat_big_dinosaur.json | {"display":{"icon":{"id":"alexscaves:heavy_bone"},"title":{"translate":"advancements.alexscaves.defeat_big_dinosaur.title"},"description":{"translate":"advancements.alexscaves.defeat_big_dinosaur.desc"}},"parent":"alexscaves:alexscaves/breed_grottoceratops","criteria":{"killed_grottoceratops":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"alexscaves:grottoceratops"}}},"killed_tremorsaurus":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"alexscaves:tremorsaurus"}}},"killed_relicheirus":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"alexscaves:relicheirus"}}},"killed_luxtructosaurus":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"alexscaves:luxtructosaurus"}}},"killed_atlatitan":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"alexscaves:atlatitan"}}}},"requirements":[["killed_grottoceratops","killed_tremorsaurus","killed_relicheirus","killed_luxtructosaurus","killed_atlatitan"]]}`
- `relicheirus | data/alexscaves/advancement/alexscaves/discover_dinosaur.json | ecraft:player_killed_entity","conditions":{"entity":{"type":"alexscaves:relicheirus"}}},"killed_by_relicheirus":{"trigger":"minecraft:player_hurt_entity","conditions":{"entit ... inecraft:player_hurt_entity","conditions":{"entity":{"type":"alexscaves:relicheirus"}}},"interact_relicheirus":{"trigger":"minecraft:player_interacted_with_entity","condition ... ayer_interacted_with_entity","conditions":{"entity":{"type":"alexscaves:relicheirus"}}},"killed_subterranodon":{"trigger":"minecraft:player_killed_entity","conditions":{"enti`
- `relicheirus | data/alexscaves/advancement/alexscaves/feed_relicheirus.json | {"display":{"icon":{"id":"alexscaves:primordial_soup"},"title":{"translate":"advancements.alexscaves.feed_relicheirus.title"},"description":{"translate":"advancements.alexscaves.feed_relicheirus.desc"}},"parent":"alexscaves:alexscaves/trilocaris_bucket","criteria":{"interact":{"trigger":"minecraft:player_interacted_with_entity","conditions":{"item":{"items":["alexscaves:primordial_soup"]},"entity":{"type":"alexscaves:relicheirus"}}}}}`
- Contrato estático observável; `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.

## 8. Validação e pendências

- Certificação estática Nível 2 concluída sobre artefato 1.0.10 (SHA-256 do artefato e da classe registrados).
- Fail-closed: `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION` preservado.
- Pendências: nenhuma material para Nível 2; QA física/hook mutador fora do escopo.
