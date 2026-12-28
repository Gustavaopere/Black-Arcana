# Sweetish Fish

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático Nível 2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

- ID: `alexscaves:sweetish_fish` (registro de criaturas `entity_offset` 1115; `egg_offset` 4110; `attribute_factory_offset` 747).
- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.SweetishFishEntity extends net.minecraft.world.entity.animal.WaterAnimal implements net.minecraft.world.entity.animal.Bucketable,com.github.alexmodguy.alexscaves.server.entity.util.HasGummyColors`.
- Categoria/contratos: AbstractSchoolingFish (peixe doce).
- Dimensões: 0.7 × 0.45 (fábrica `lambda$static$64`, `sized_offset` 17).
- Ovo: `alexscaves:spawn_egg_sweetish_fish`.
- Atributos (registro 1.0.10): MOVEMENT_SPEED 0.25, MAX_HEALTH 4.0.
- Artefato-alvo: alexscaves-1.0.10-neoforge+1.21.1.jar (CurseForge 1645389, arquivo 8856293; 75.279.314 B; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`).
- SHA-256 da classe: `1006ffa52e35b98a8a310eac81443231d6b424fae2181f56def3b06a46e31574` (1.1.3: `1006ffa52e35b98a8a310eac81443231d6b424fae2181f56def3b06a46e31574`, comparação `equal`).
- Path: `com/github/alexmodguy/alexscaves/server/entity/living/SweetishFishEntity.class`.
- Evidência: `EXACT-ENTITY-REGISTRY-1.0.10.json` (sweetish_fish), `trace-batch5.txt`, `digest-batch5-batch5.txt.txt`.

## 2. Ativação, causalidade e condições

- Spawn: candy_cavity fluids (soda).
- Métodos-chave (digest): `registerGoals()`, `defineSynchedData()`, `createAttributes()`, `getMaxSpawnClusterSize()`, `checkSweetishFishSpawnRules()`, `addAdditionalSaveData()`, `readAdditionalSaveData()`, `handleAirSupply()`, `mobInteract()`, `tick()`, `travel()`, `finalizeSpawn()`, `getHurtSound()`, `canUse()`, `canContinueToUse()`.
- Biomas/estruturas (refs):
- `sweetish_fish | data/alexscaves/worldgen/biome/candy_cavity.json | }],"underground_water_creature":[],"water_ambient":[{"type":"alexscaves:sweetish_fish","maxCount":3,"minCount":1,"weight":10}],"water_creature":[],"alexscaves:cave_creature":[{`
- Evidência: `trace-batch5.txt`; `digest-batch5-batch5.txt.txt`.

## 3. Efeitos primários e secundários

- IA: peixe de cardume em fluidos doces; bucketable (gelatin?).
- Goals/IA (extraídos): `SweetishFishEntity$WanderGoal`, `RandomLookAroundGoal`, `LookAtPlayerGoal`, `HurtByTargetGoal`.
- Animações (tokens): NÃO VERIFICADO.
- Sons (tokens): `ACSoundRegistry.SWEETISH_FISH_FLOP`, `ACSoundRegistry.SWEETISH_FISH_HURT`.
- Evidência: `trace-batch5.txt`; `digest-batch5-batch5.txt.txt`.

## 4. Parâmetros e fórmulas

- Atributos: MAX_HEALTH 3, MOVEMENT_SPEED 0.25. Dimensões 0.6x0.4.
- Synched data (nomes observados): ver digest (defineSynchedData/SynchedEntityData).
- NBT/chaves observadas (digest): `FishBucketTag`, `FromBucket`, `GummyColor`.
- Loot/refs de entidade:
- `sweetish_fish | data/alexscaves/loot_table/entities/sweetish_fish.json | {"pools":[{"name":"sweetish_fish","bonus_rolls":0.0,"entries":[{"type":"minecraft:item","functions":[{"function":"alexscaves:gummy_colors"},{"conditions":[{"condition":"minecraft:entity_properties","entity":"this","predicate":{"flags":{"is_on_fire":true}}}],"function":"minecraft:furnace_smelt"}],"name":"alexscaves:sweetish_fish_red"}],"rolls":1.0}]}`
- Evidência: `trace-batch5.txt`; `digest-batch5-batch5.txt.txt`.

## 5. Grafo técnico

- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.SweetishFishEntity extends net.minecraft.world.entity.animal.WaterAnimal implements net.minecraft.world.entity.animal.Bucketable,com.github.alexmodguy.alexscaves.server.entity.util.HasGummyColors`.
- Paridade 1.1.3 (digest):
- `IDENTICAL 1006ffa52e35b98a8a310eac81443231d6b424fae2181f56def3b06a46e31574 com/github/alexmodguy/alexscaves/server/entity/living/SweetishFishEntity.class`
- `IDENTICAL af786b367d2fe4d36ff2696928990cb46aad166eb316c6eb1c84c87659c8eb52 com/github/alexmodguy/alexscaves/server/entity/living/SweetishFishEntity$1.class`
- `IDENTICAL 39c987058a060fdc5b4e54f9736e024d6da49812ec95ddbf73098cdc5effdec9 com/github/alexmodguy/alexscaves/server/entity/living/SweetishFishEntity$2.class`
- `IDENTICAL a2b076607473a6b1e8d54748308d9f93977fe3b3228ae4f77a79729d81e31741 com/github/alexmodguy/alexscaves/server/entity/living/SweetishFishEntity$WanderGoal.class`
- Tags/entity_type refs:
- `sweetish_fish | data/alexscaves/tags/entity_type/candy_mobs.json | {"__comment":"all mobs that do not break sugar glass by walking on it.","values":["alexscaves:sweetish_fish","alexscaves:caniac","alexscaves:gumbeeper","alexscaves:candicorn","alexscaves:gum_worm","alexscaves:gum_worm_segment","alexscaves:caramel_cube","alexscaves:melted_caramel","alexscaves:gummy_bear","alexscaves:licowitch","alexscaves:spinning_peppermint","alexscaves:sugar_staff_hex","alexscaves:gingerbread_man"]}`

## 6. Autoria, estado e persistência

- Autoria: alexmodguy (Alex's Caves Continued), modid `alexscaves`.
- Estado: completo (Nível 2). Persistência/NBT conforme chaves observadas; comportamento runtime conforme digest/trace.

## 7. Interoperabilidade / perks

- Loot `sweetish_fish`; tags aquatic/candy.
- Avanços/refs:
- (nenhum avanço específico no digest)
- Contrato estático observável; `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.

## 8. Validação e pendências

- Certificação estática Nível 2 concluída sobre artefato 1.0.10 (SHA-256 do artefato e da classe registrados).
- Fail-closed: `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION` preservado.
- Pendências: nenhuma material para Nível 2; QA física/hook mutador fora do escopo.
