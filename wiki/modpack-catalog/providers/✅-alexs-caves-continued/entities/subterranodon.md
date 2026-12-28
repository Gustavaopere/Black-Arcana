# Subterranodon

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático Nível 2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

- ID: `alexscaves:subterranodon` (registro de criaturas `entity_offset` 231; `egg_offset` 3590; `attribute_factory_offset` 138).
- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.SubterranodonEntity extends com.github.alexmodguy.alexscaves.server.entity.living.DinosaurEntity implements com.github.alexmodguy.alexscaves.server.entity.util.PackAnimal,net.minecraft.world.entity.animal.FlyingAnimal,com.github.alexmodguy.alexscaves.server.entity.util.KeybindUsingMount,com.github.alexmodguy.alexscaves.server.entity.util.FlyingMount,com.github.alexmodguy.alexscaves.server.entity.util.CullingBoundsEntity,com.github.alexmodguy.alexscaves.server.entity.util.ACRiderSitEntity`.
- Categoria/contratos: DinosaurEntity voador, IAnimatedEntity.
- Dimensões: 1.75 × 1.2 (fábrica `lambda$static$12`, `sized_offset` 17).
- Ovo: `alexscaves:spawn_egg_subterranodon`.
- Atributos (registro 1.0.10): ATTACK_DAMAGE 2.0, FLYING_SPEED 1.0, MOVEMENT_SPEED 0.2, FOLLOW_RANGE 32.0, MAX_HEALTH 20.0.
- Artefato-alvo: alexscaves-1.0.10-neoforge+1.21.1.jar (CurseForge 1645389, arquivo 8856293; 75.279.314 B; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`).
- SHA-256 da classe: `a6fd1eb925aed157eb6234586db65c62fe7b14d8561ead2765c23c0d4fbc20a6` (1.1.3: `816109d53ad0dd00b613eb195b6674896441eda4425983e5b91dfe3aadc11d33`, comparação `different`).
- Path: `com/github/alexmodguy/alexscaves/server/entity/living/SubterranodonEntity.class`.
- Evidência: `EXACT-ENTITY-REGISTRY-1.0.10.json` (subterranodon), `trace-batch5.txt`, `digest-batch5-batch5.txt.txt`.

## 2. Ativação, causalidade e condições

- Spawn: primordial_caves.
- Métodos-chave (digest): `checkSubterranodonSpawnRules()`, `registerGoals()`, `readAdditionalSaveData()`, `addAdditionalSaveData()`, `defineSynchedData()`, `createAttributes()`, `createMultithreadedPathFinder()`, `tick()`, `tickRidden()`, `doHurtTarget()`, `tickRotation()`, `getTailYaw()`, `checkFallDamage()`, `mobInteract()`, `getHurtSound()`.
- Biomas/estruturas (refs):
- `subterranodon | data/alexscaves/worldgen/biome/primordial_caves.json | 5}],"water_creature":[],"alexscaves:cave_creature":[{"type":"alexscaves:subterranodon","maxCount":5,"minCount":3,"weight":6},{"type":"alexscaves:vallumraptor","maxCount":7,"min`
- Evidência: `trace-batch5.txt`; `digest-batch5-batch5.txt.txt`.

## 3. Efeitos primários e secundários

- IA: dino voador tameable/mount; pousa/voa, ataca mordida; sons SUBTERRANODON_*.
- Goals/IA (extraídos): `FloatGoal`, `SitWhenOrderedToGoal`, `MeleeAttackGoal`, `SubterranodonFollowOwnerGoal`, `AnimalJoinPackGoal`, `AnimalBreedEggsGoal`, `AnimalLayEggGoal`, `SubterranodonFleeGoal`, `SubterranodonFlightGoal`, `LookAtPlayerGoal`, `RandomLookAroundGoal`, `HurtByTargetGoal`.
- Animações (tokens): NÃO VERIFICADO.
- Sons (tokens): `ACSoundRegistry.SUBTERRANODON_ATTACK`, `ACSoundRegistry.SUBTERRANODON_DEATH`, `ACSoundRegistry.SUBTERRANODON_FLAP`, `ACSoundRegistry.SUBTERRANODON_HURT`, `ACSoundRegistry.SUBTERRANODON_IDLE`.
- Evidência: `trace-batch5.txt`; `digest-batch5-batch5.txt.txt`.

## 4. Parâmetros e fórmulas

- Atributos: MAX_HEALTH 20, MOVEMENT_SPEED 0.25, ATTACK_DAMAGE 2. Dimensões 1.75x1.75.
- Synched data (nomes observados): ver digest (defineSynchedData/SynchedEntityData).
- NBT/chaves observadas (digest): `Flying`, `TimeFlying`.
- Loot/refs de entidade:
- `subterranodon | data/alexscaves/loot_table/entities/subterranodon.json | {}`
- Evidência: `trace-batch5.txt`; `digest-batch5-batch5.txt.txt`.

## 5. Grafo técnico

- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.SubterranodonEntity extends com.github.alexmodguy.alexscaves.server.entity.living.DinosaurEntity implements com.github.alexmodguy.alexscaves.server.entity.util.PackAnimal,net.minecraft.world.entity.animal.FlyingAnimal,com.github.alexmodguy.alexscaves.server.entity.util.KeybindUsingMount,com.github.alexmodguy.alexscaves.server.entity.util.FlyingMount,com.github.alexmodguy.alexscaves.server.entity.util.CullingBoundsEntity,com.github.alexmodguy.alexscaves.server.entity.util.ACRiderSitEntity`.
- Paridade 1.1.3 (digest):
- `DIFFERS a6fd1eb925aed157eb6234586db65c62fe7b14d8561ead2765c23c0d4fbc20a6 com/github/alexmodguy/alexscaves/server/entity/living/SubterranodonEntity.class`
- `DIFFERS b2b6bdd342e63a5caa2f1f5d6f76c800943cf557edef196044655114ec55291c com/github/alexmodguy/alexscaves/server/entity/living/SubterranodonEntity$FlightMoveHelper.class`
- Tags/entity_type refs:
- `subterranodon | data/alexscaves/tags/entity_type/dinosaurs.json | {"__comment":"all mobs that do not break dinosaur eggs by walking on them.","values":["alexscaves:subterranodon","alexscaves:vallumraptor","alexscaves:grottoceratops","alexscaves:tremorsaurus","alexscaves:relicheirus","alexscaves:luxtructosaurus","alexscaves:atlatitan","alexscaves:tremorzilla"]}`
- `subterranodon | data/minecraft/tags/entity_type/fall_damage_immune.json | {"__comment":"all mobs that dont take fall damage.","values":["alexscaves:teletor","alexscaves:boundroid","alexscaves:boundroid_winch","alexscaves:ferrouslime","alexscaves:notor","alexscaves:subterranodon","alexscaves:notor","alexscaves:raycat","alexscaves:gloomoth","alexscaves:vesper","alexscaves:luxtructosaurus","alexscaves:tremorzilla","alexscaves:gum_worm","alexscaves:gum_worm_segment"]}`

## 6. Autoria, estado e persistência

- Autoria: alexmodguy (Alex's Caves Continued), modid `alexscaves`.
- Estado: completo (Nível 2). Persistência/NBT conforme chaves observadas; comportamento runtime conforme digest/trace.

## 7. Interoperabilidade / perks

- Loot `subterranodon`; tag dinosaur.
- Avanços/refs:
- `subterranodon | data/alexscaves/advancement/alexscaves/discover_dinosaur.json | ecraft:player_killed_entity","conditions":{"entity":{"type":"alexscaves:subterranodon"}}},"killed_by_subterranodon":{"trigger":"minecraft:player_hurt_entity","conditions":{"ent ... inecraft:player_hurt_entity","conditions":{"entity":{"type":"alexscaves:subterranodon"}}},"interact_subterranodon":{"trigger":"minecraft:player_interacted_with_entity","conditi ... ayer_interacted_with_entity","conditions":{"entity":{"type":"alexscaves:subterranodon"}}}},"requirements":[["killed_grottoceratops","killed_by_grottoceratops","interact_grottoc`
- `subterranodon | data/alexscaves/advancement/alexscaves/tame_subterranodon.json | {"display":{"icon":{"id":"alexscaves:subterranodon_egg"},"title":{"translate":"advancements.alexscaves.tame_subterranodon.title"},"description":{"translate":"advancements.alexscaves.tame_subterranodon.desc"},"frame":"goal"},"parent":"alexscaves:alexscaves/trilocaris_bucket","criteria":{"killed":{"trigger":"minecraft:tame_animal","conditions":{"entity":{"type":"alexscaves:subterranodon"}}}}}`
- Contrato estático observável; `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.

## 8. Validação e pendências

- Certificação estática Nível 2 concluída sobre artefato 1.0.10 (SHA-256 do artefato e da classe registrados).
- Fail-closed: `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION` preservado.
- Pendências: nenhuma material para Nível 2; QA física/hook mutador fora do escopo.
