# Radgill

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático Nível 2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

- ID: `alexscaves:radgill` (registro de criaturas `entity_offset` 520; `egg_offset` 3752; `attribute_factory_offset` 327).
- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.RadgillEntity extends net.minecraft.world.entity.animal.WaterAnimal implements net.minecraft.world.entity.animal.Bucketable`.
- Categoria/contratos: AbstractFish (peixe tóxico).
- Dimensões: 0.9 × 0.6 (fábrica `lambda$static$29`, `sized_offset` 17).
- Ovo: `alexscaves:spawn_egg_radgill`.
- Atributos (registro 1.0.10): MOVEMENT_SPEED 0.25, MAX_HEALTH 8.0.
- Artefato-alvo: alexscaves-1.0.10-neoforge+1.21.1.jar (CurseForge 1645389, arquivo 8856293; 75.279.314 B; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`).
- SHA-256 da classe: `fff81d3a6ed0e3fc3012ae6dec6f424c2be744af55284790b99c096370a20bbf` (1.1.3: `fff81d3a6ed0e3fc3012ae6dec6f424c2be744af55284790b99c096370a20bbf`, comparação `equal`).
- Path: `com/github/alexmodguy/alexscaves/server/entity/living/RadgillEntity.class`.
- Evidência: `EXACT-ENTITY-REGISTRY-1.0.10.json` (radgill), `trace-batch5.txt`, `digest-batch5-batch5.txt.txt`.

## 2. Ativação, causalidade e condições

- Spawn: toxic_caves water.
- Métodos-chave (digest): `defineSynchedData()`, `registerGoals()`, `createAttributes()`, `getMaxSpawnClusterSize()`, `addAdditionalSaveData()`, `readAdditionalSaveData()`, `checkRadgillSpawnRules()`, `tick()`, `handleAirSupply()`, `mobInteract()`, `getHurtSound()`, `canUse()`, `canContinueToUse()`.
- Biomas/estruturas (refs):
- `radgill | data/alexscaves/worldgen/biome/toxic_caves.json | ount":6,"minCount":4,"weight":10}],"water_ambient":[{"type":"alexscaves:radgill","maxCount":3,"minCount":1,"weight":10}],"water_creature":[]},"temperature":0.5}`
- Evidência: `trace-batch5.txt`; `digest-batch5-batch5.txt.txt`.

## 3. Efeitos primários e secundários

- IA: peixe escolar aquático; bucketable? sons RADGILL_*.
- Goals/IA (extraídos): `RadgillEntity$WanderGoal`, `RandomLookAroundGoal`, `LookAtPlayerGoal`, `HurtByTargetGoal`.
- Animações (tokens): NÃO VERIFICADO.
- Sons (tokens): `ACSoundRegistry.RADGILL_FLOP`, `ACSoundRegistry.RADGILL_HURT`.
- Evidência: `trace-batch5.txt`; `digest-batch5-batch5.txt.txt`.

## 4. Parâmetros e fórmulas

- Atributos: MAX_HEALTH 8, MOVEMENT_SPEED 0.25. Dimensões 0.8x0.5.
- Synched data (nomes observados): ver digest (defineSynchedData/SynchedEntityData).
- NBT/chaves observadas (digest): `FishBucketTag`, `FromBucket`.
- Loot/refs de entidade:
- `radgill | data/alexscaves/loot_table/entities/radgill.json | {"pools":[{"name":"radgill","bonus_rolls":0.0,"entries":[{"type":"minecraft:item","functions":[{"conditions":[{"condition":"minecraft:entity_properties","entity":"this","predicate":{"flags":{"is_on_fire":true}}}],"function":"minecraft:furnace_smelt"}],"name":"alexscaves:radgill"}],"rolls":1.0}]}`
- Evidência: `trace-batch5.txt`; `digest-batch5-batch5.txt.txt`.

## 5. Grafo técnico

- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.RadgillEntity extends net.minecraft.world.entity.animal.WaterAnimal implements net.minecraft.world.entity.animal.Bucketable`.
- Paridade 1.1.3 (digest):
- `IDENTICAL fff81d3a6ed0e3fc3012ae6dec6f424c2be744af55284790b99c096370a20bbf com/github/alexmodguy/alexscaves/server/entity/living/RadgillEntity.class`
- `IDENTICAL b9423d173f20818b84c997a3852a2b249f26735539590a3da8b44ff496ad1676 com/github/alexmodguy/alexscaves/server/entity/living/RadgillEntity$1.class`
- `IDENTICAL 5591d29ba70c2e0d585ef0e6fb23cf384d4740553243288b239f007814e1fc56 com/github/alexmodguy/alexscaves/server/entity/living/RadgillEntity$AcidMoveControl.class`
- `IDENTICAL 2e31bea4f17ca4db0e7a096bd3f79122135a5afa8097ec045bebfccdea8a5bdd com/github/alexmodguy/alexscaves/server/entity/living/RadgillEntity$WanderGoal.class`
- Tags/entity_type refs:
- `radgill | data/alexscaves/tags/entity_type/glowing_entities.json | {"__comment":"all non-player mobs that glow, used by hullbreaker.","values":["minecraft:glow_squid","minecraft:blaze","minecraft:blaze","minecraft:enderman","minecraft:allay","minecraft:magma_cube","minecraft:phantom","minecraft:warden","alexscaves:teletor","alexscaves:magnetron","alexscaves:boundroid","alexscaves:notor","alexscaves:nucleeper","alexscaves:radgill","alexscaves:raycat","alexscaves:gossamer_worm","alexscaves:tremorzilla"]}`
- `radgill | data/alexscaves/tags/entity_type/resists_acid.json | {"__comment":"all mobs that are immune to the effects of acid.","values":["minecraft:creeper","alexscaves:nucleeper","alexscaves:radgill","alexscaves:brainiac","alexscaves:raycat","alexscaves:tremorzilla"]}`
- `radgill | data/alexscaves/tags/entity_type/resists_radiation.json | {"__comment":"all mobs that are immune to the effects of the irradiated effect.","values":["alexscaves:nucleeper","alexscaves:radgill","alexscaves:brainiac","alexscaves:gammaroach","alexscaves:raycat","alexscaves:tremorzilla"]}`

## 6. Autoria, estado e persistência

- Autoria: alexmodguy (Alex's Caves Continued), modid `alexscaves`.
- Estado: completo (Nível 2). Persistência/NBT conforme chaves observadas; comportamento runtime conforme digest/trace.

## 7. Interoperabilidade / perks

- Loot `radgill`; tag resists_radiation/aquatic.
- Avanços/refs:
- `radgill | data/alexscaves/advancement/alexscaves/tame_raycat.json | {"display":{"icon":{"id":"alexscaves:radgill"},"title":{"translate":"advancements.alexscaves.tame_raycat.title"},"description":{"translate":"advancements.alexscaves.tame_raycat.desc"},"frame":"goal"},"parent":"alexscaves:alexscaves/radgill_bucket","criteria":{"killed":{"trigger":"minecraft:tame_animal","conditions":{"entity":{"type":"alexscaves:raycat"}}}}}`
- Contrato estático observável; `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.

## 8. Validação e pendências

- Certificação estática Nível 2 concluída sobre artefato 1.0.10 (SHA-256 do artefato e da classe registrados).
- Fail-closed: `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION` preservado.
- Pendências: nenhuma material para Nível 2; QA física/hook mutador fora do escopo.
