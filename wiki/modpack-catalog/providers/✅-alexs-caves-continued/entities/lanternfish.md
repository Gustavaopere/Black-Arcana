# Lanternfish

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático Nível 2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

- ID: `alexscaves:lanternfish` (registro de criaturas `entity_offset` 639; `egg_offset` 3842; `attribute_factory_offset` 432).
- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.LanternfishEntity extends net.minecraft.world.entity.animal.WaterAnimal implements net.minecraft.world.entity.animal.Bucketable`.
- Categoria/contratos: AbstractSchoolingFish/peixe (aquático pequeno).
- Dimensões: 0.5 × 0.4 (fábrica `lambda$static$36`, `sized_offset` 17).
- Ovo: `alexscaves:spawn_egg_lanternfish`.
- Atributos (registro 1.0.10): MOVEMENT_SPEED 0.15, MAX_HEALTH 2.0.
- Artefato-alvo: alexscaves-1.0.10-neoforge+1.21.1.jar (CurseForge 1645389, arquivo 8856293; 75.279.314 B; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`).
- SHA-256 da classe: `10e48544cd4a543a0b0a1195ea8490d035a841555d3af5efb24d03d1f19da33f` (1.1.3: `10e48544cd4a543a0b0a1195ea8490d035a841555d3af5efb24d03d1f19da33f`, comparação `equal`).
- Path: `com/github/alexmodguy/alexscaves/server/entity/living/LanternfishEntity.class`.
- Evidência: `EXACT-ENTITY-REGISTRY-1.0.10.json` (lanternfish), `trace-batch4.txt`, `digest-batch4-batch4.txt.txt`.

## 2. Ativação, causalidade e condições

- Spawn: abyssal_chasm/aquatic spawn; schooling fish.
- Métodos-chave (digest): `defineSynchedData()`, `registerGoals()`, `createAttributes()`, `travel()`, `addAdditionalSaveData()`, `readAdditionalSaveData()`, `tick()`, `handleAirSupply()`, `mobInteract()`, `getMaxSpawnClusterSize()`, `checkLanternfishSpawnRules()`, `finalizeSpawn()`, `getHurtSound()`, `nextStartTick()`, `canUse()`, `canContinueToUse()`, `lambda$canUse$1()`, `lambda$canUse$0()`.
- Biomas/estruturas (refs):
- `lanternfish | data/alexscaves/worldgen/biome/abyssal_chasm.json | ount":1,"minCount":1,"weight":20}],"water_ambient":[{"type":"alexscaves:lanternfish","maxCount":20,"minCount":15,"weight":100}],"water_creature":[{"type":"minecraft:squid","m`
- Evidência: `trace-batch4.txt`; `digest-batch4-batch4.txt.txt`.

## 3. Efeitos primários e secundários

- IA: nado em cardume, foge, bucketable? (ver digest); sons LANTERNFISH_*.
- Goals/IA (extraídos): `LanternfishEntity$SwimInSchoolGoal`, `LanternfishEntity$JoinSchoolGoal`, `RandomLookAroundGoal`, `LookAtPlayerGoal`.
- Animações (tokens): NÃO VERIFICADO.
- Sons (tokens): `ACSoundRegistry.LANTERNFISH_FLOP`, `ACSoundRegistry.LANTERNFISH_HURT`.
- Evidência: `trace-batch4.txt`; `digest-batch4-batch4.txt.txt`.

## 4. Parâmetros e fórmulas

- Atributos: MAX_HEALTH 2, MOVEMENT_SPEED 0.25. Dimensões 0.5x0.4.
- Synched data (nomes observados): ver digest (defineSynchedData/SynchedEntityData).
- NBT/chaves observadas (digest): `FishBucketTag`, `FromBucket`.
- Loot/refs de entidade:
- `lanternfish | data/alexscaves/loot_table/entities/lanternfish.json | {"pools":[{"name":"lanternfish","bonus_rolls":0.0,"entries":[{"type":"minecraft:item","functions":[{"conditions":[{"condition":"minecraft:entity_properties","entity":"this","predicate":{"flags":{"is_on_fire":true}}}],"function":"minecraft:furnace_smelt"}],"name":"alexscaves:lanternfish"}],"rolls":1.0}]}`
- Evidência: `trace-batch4.txt`; `digest-batch4-batch4.txt.txt`.

## 5. Grafo técnico

- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.LanternfishEntity extends net.minecraft.world.entity.animal.WaterAnimal implements net.minecraft.world.entity.animal.Bucketable`.
- Paridade 1.1.3 (digest):
- `IDENTICAL 10e48544cd4a543a0b0a1195ea8490d035a841555d3af5efb24d03d1f19da33f com/github/alexmodguy/alexscaves/server/entity/living/LanternfishEntity.class`
- `IDENTICAL 4f7e155dfef9fd77ad3ce454b53d976f564c0f9173305c7e800c4c328216e6b0 com/github/alexmodguy/alexscaves/server/entity/living/LanternfishEntity$GroupData.class`
- `IDENTICAL 0755fc198920d970056bce0d4142ff7d2c869689ed9273505c7a72dfb86e0a06 com/github/alexmodguy/alexscaves/server/entity/living/LanternfishEntity$JoinSchoolGoal.class`
- `IDENTICAL 987d562ac9c0b48acda1a16d98e6ff8d736cc547916e712068df140eaf0c3147 com/github/alexmodguy/alexscaves/server/entity/living/LanternfishEntity$LanternfishMoveControl.class`
- `IDENTICAL c6f27646c02f8eaf3bbb5d96808fa3a0be131ba8fb165b1022671fff55523cf8 com/github/alexmodguy/alexscaves/server/entity/living/LanternfishEntity$SwimInSchoolGoal.class`
- Tags/entity_type refs:
- `lanternfish | data/alexscaves/tags/entity_type/seafloor_denizens.json | {"__comment":"all mobs that do not sink in muck.","values":["minecraft:drowned","alexscaves:lanternfish","alexscaves:sea_pig","alexscaves:hullbreaker","alexscaves:gossamer_worm","alexscaves:tripodfish","alexscaves:deep_one","alexscaves:deep_one_knight","alexscaves:deep_one_mage"]}`

## 6. Autoria, estado e persistência

- Autoria: alexmodguy (Alex's Caves Continued), modid `alexscaves`.
- Estado: completo (Nível 2). Persistência/NBT conforme chaves observadas; comportamento runtime conforme digest/trace.

## 7. Interoperabilidade / perks

- Loot `lanternfish`; tag seafloor_denizens/aquatic.
- Avanços/refs:
- (nenhum avanço específico no digest)
- Contrato estático observável; `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.

## 8. Validação e pendências

- Certificação estática Nível 2 concluída sobre artefato 1.0.10 (SHA-256 do artefato e da classe registrados).
- Fail-closed: `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION` preservado.
- Pendências: nenhuma material para Nível 2; QA física/hook mutador fora do escopo.
