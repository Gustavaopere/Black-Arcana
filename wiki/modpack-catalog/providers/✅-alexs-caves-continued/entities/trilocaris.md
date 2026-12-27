# Trilocaris

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático Nível 2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

- ID: `alexscaves:trilocaris` (registro de criaturas `entity_offset` 282; `egg_offset` 3644; `attribute_factory_offset` 201).
- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.TrilocarisEntity extends net.minecraft.world.entity.animal.WaterAnimal implements net.minecraft.world.entity.animal.Bucketable`.
- Categoria/contratos: Animal aquático (arthropod primitivo), IAnimatedEntity.
- Dimensões: 0.9 × 0.4 (fábrica `lambda$static$15`, `sized_offset` 17).
- Ovo: `alexscaves:spawn_egg_trilocaris`.
- Atributos (registro 1.0.10): MOVEMENT_SPEED 0.15, ATTACK_DAMAGE 1.0, MAX_HEALTH 10.0.
- Artefato-alvo: alexscaves-1.0.10-neoforge+1.21.1.jar (CurseForge 1645389, arquivo 8856293; 75.279.314 B; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`).
- SHA-256 da classe: `903f6f7442d4857217606a19aa8a429038987c20f60a1ef40957212a178cc6e9` (1.1.3: `903f6f7442d4857217606a19aa8a429038987c20f60a1ef40957212a178cc6e9`, comparação `equal`).
- Path: `com/github/alexmodguy/alexscaves/server/entity/living/TrilocarisEntity.class`.
- Evidência: `EXACT-ENTITY-REGISTRY-1.0.10.json` (trilocaris), `trace-batch6.txt`, `digest-batch6-batch6.txt.txt`.

## 2. Ativação, causalidade e condições

- Spawn: primordial_caves water.
- Métodos-chave (digest): `registerGoals()`, `checkTrilocarisSpawnRules()`, `getMaxSpawnClusterSize()`, `handleAirSupply()`, `createAttributes()`, `defineSynchedData()`, `addAdditionalSaveData()`, `readAdditionalSaveData()`, `tick()`, `travel()`, `mobInteract()`, `doHurtTarget()`, `getHurtSound()`, `canUse()`, `canContinueToUse()`.
- Biomas/estruturas (refs):
- `trilocaris | data/alexscaves/worldgen/biome/primordial_caves.json | [],"underground_water_creature":[],"water_ambient":[{"type":"alexscaves:trilocaris","maxCount":2,"minCount":1,"weight":15}],"water_creature":[],"alexscaves:cave_creature":[{`
- Evidência: `trace-batch6.txt`; `digest-batch6-batch6.txt.txt`.

## 3. Efeitos primários e secundários

- IA: nado passivo, bucketable, foge; sons TRILOCARIS_*.
- Goals/IA (extraídos): `TrilocarisEntity$MeleeGoal`, `TrilocarisEntity$WanderGoal`, `RandomLookAroundGoal`, `LookAtPlayerGoal`, `HurtByTargetGoal`.
- Animações (tokens): NÃO VERIFICADO.
- Sons (tokens): `ACSoundRegistry.TRILOCARIS_DEATH`, `ACSoundRegistry.TRILOCARIS_HURT`, `ACSoundRegistry.TRILOCARIS_STEP`.
- Evidência: `trace-batch6.txt`; `digest-batch6-batch6.txt.txt`.

## 4. Parâmetros e fórmulas

- Atributos: MAX_HEALTH 10, MOVEMENT_SPEED 0.25. Dimensões 1.5x0.6.
- Synched data (nomes observados): ver digest (defineSynchedData/SynchedEntityData).
- NBT/chaves observadas (digest): `FromBucket`.
- Loot/refs de entidade:
- `trilocaris | data/alexscaves/loot_table/entities/trilocaris.json | {"pools":[{"name":"trilocaris","rolls":1,"entries":[{"type":"item","name":"alexscaves:trilocaris_tail","weight":1,"functions":[{"function":"set_count","count":{"min":0,"max":1}},{"conditions":[{"condition":"minecraft:entity_properties","entity":"this","predicate":{"flags":{"is_on_fire":true}}}],"function":"minecraft:furnace_smelt"}]}]}]}`
- Evidência: `trace-batch6.txt`; `digest-batch6-batch6.txt.txt`.

## 5. Grafo técnico

- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.TrilocarisEntity extends net.minecraft.world.entity.animal.WaterAnimal implements net.minecraft.world.entity.animal.Bucketable`.
- Paridade 1.1.3 (digest):
- `IDENTICAL 903f6f7442d4857217606a19aa8a429038987c20f60a1ef40957212a178cc6e9 com/github/alexmodguy/alexscaves/server/entity/living/TrilocarisEntity.class`
- `IDENTICAL a6fa6ebf46cc515fbf8f73a972fcd4b1c7a4c585947b6b8dd498793bd04fe9e6 com/github/alexmodguy/alexscaves/server/entity/living/TrilocarisEntity$MeleeGoal.class`
- `IDENTICAL 858aa17082134dd7ef768ed9c380aa5bb9a92149a85896f8ddd574273a1bfff9 com/github/alexmodguy/alexscaves/server/entity/living/TrilocarisEntity$WanderGoal.class`
- Tags/entity_type refs:
- `trilocaris | data/minecraft/tags/entity_type/arthropod.json | {"__comment":"Replaces an upstream LivingEntity#getMobType override. 1.20.5 deleted MobType and moved every behaviour it drove onto entity type tags; on 1.20.4 and below this file is inert, because nothing reads the tag and the Java override is still compiled in.","replace":false,"values":["alexscaves:gammaroach","alexscaves:gloomoth","alexscaves:trilocaris"]}`
- `trilocaris | data/minecraft/tags/entity_type/sensitive_to_bane_of_arthropods.json | {"__comment":"Replaces an upstream LivingEntity#getMobType override. 1.20.5 deleted MobType and moved every behaviour it drove onto entity type tags; on 1.20.4 and below this file is inert, because nothing reads the tag and the Java override is still compiled in.","replace":false,"values":["alexscaves:gammaroach","alexscaves:gloomoth","alexscaves:trilocaris"]}`

## 6. Autoria, estado e persistência

- Autoria: alexmodguy (Alex's Caves Continued), modid `alexscaves`.
- Estado: completo (Nível 2). Persistência/NBT conforme chaves observadas; comportamento runtime conforme digest/trace.

## 7. Interoperabilidade / perks

- Loot `trilocaris`; tags aquatic/arthropod.
- Avanços/refs:
- (nenhum avanço específico no digest)
- Contrato estático observável; `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.

## 8. Validação e pendências

- Certificação estática Nível 2 concluída sobre artefato 1.0.10 (SHA-256 do artefato e da classe registrados).
- Fail-closed: `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION` preservado.
- Pendências: nenhuma material para Nível 2; QA física/hook mutador fora do escopo.
