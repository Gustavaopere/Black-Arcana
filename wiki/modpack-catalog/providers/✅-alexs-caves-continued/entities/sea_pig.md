# Sea Pig

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático Nível 2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

- ID: `alexscaves:sea_pig` (registro de criaturas `entity_offset` 656; `egg_offset` 3860; `attribute_factory_offset` 453).
- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.SeaPigEntity extends net.minecraft.world.entity.animal.WaterAnimal implements net.minecraft.world.entity.animal.Bucketable`.
- Categoria/contratos: Animal (marinho abissal), IAnimatedEntity.
- Dimensões: 0.5 × 0.65 (fábrica `lambda$static$37`, `sized_offset` 17).
- Ovo: `alexscaves:spawn_egg_sea_pig`.
- Atributos (registro 1.0.10): MOVEMENT_SPEED 0.05, MAX_HEALTH 8.0.
- Artefato-alvo: alexscaves-1.0.10-neoforge+1.21.1.jar (CurseForge 1645389, arquivo 8856293; 75.279.314 B; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`).
- SHA-256 da classe: `31d62f42ef276dac7833f7599b16b88ec7743baf56256335e6936e0dfef10157` (1.1.3: `31d62f42ef276dac7833f7599b16b88ec7743baf56256335e6936e0dfef10157`, comparação `equal`).
- Path: `com/github/alexmodguy/alexscaves/server/entity/living/SeaPigEntity.class`.
- Evidência: `EXACT-ENTITY-REGISTRY-1.0.10.json` (sea_pig), `trace-batch5.txt`, `digest-batch5-batch5.txt.txt`.

## 2. Ativação, causalidade e condições

- Spawn: abyssal_chasm seafloor.
- Métodos-chave (digest): `defineSynchedData()`, `createAttributes()`, `registerGoals()`, `getMaxSpawnClusterSize()`, `checkSeaPigSpawnRules()`, `tick()`, `handleAirSupply()`, `travel()`, `finalizeSpawn()`, `mobInteract()`, `addAdditionalSaveData()`, `readAdditionalSaveData()`, `getHurtSound()`, `canUse()`, `canContinueToUse()`.
- Biomas/estruturas (refs):
- `sea_pig | data/alexscaves/worldgen/biome/abyssal_chasm.json | :tripodfish","maxCount":2,"minCount":1,"weight":40},{"type":"alexscaves:sea_pig","maxCount":4,"minCount":3,"weight":50},{"type":"alexscaves:gossamer_worm","maxCount":1,"m`
- Evidência: `trace-batch5.txt`; `digest-batch5-batch5.txt.txt`.

## 3. Efeitos primários e secundários

- IA: criatura passiva do fundo, pode ser alimentada/ordenhada para mucus? (digest refs), movimento lento no chão marinho.
- Goals/IA (extraídos): `SeaPigEntity$WanderGoal`, `RandomLookAroundGoal`, `LookAtPlayerGoal`.
- Animações (tokens): NÃO VERIFICADO.
- Sons (tokens): `ACSoundRegistry.SEA_PIG_DEATH`, `ACSoundRegistry.SEA_PIG_EAT`, `ACSoundRegistry.SEA_PIG_HURT`, `ACSoundRegistry.SEA_PIG_IDLE`.
- Evidência: `trace-batch5.txt`; `digest-batch5-batch5.txt.txt`.

## 4. Parâmetros e fórmulas

- Atributos: MAX_HEALTH 8, MOVEMENT_SPEED 0.2. Dimensões 1.0x0.6.
- Synched data (nomes observados): ver digest (defineSynchedData/SynchedEntityData).
- NBT/chaves observadas (digest): `FishBucketTag`, `FromBucket`.
- Loot/refs de entidade:
- `sea_pig | data/alexscaves/loot_table/entities/sea_pig.json | {"pools":[{"name":"sea_pig","bonus_rolls":0.0,"entries":[{"type":"minecraft:item","name":"alexscaves:sea_pig"}],"rolls":1.0}]}`
- Evidência: `trace-batch5.txt`; `digest-batch5-batch5.txt.txt`.

## 5. Grafo técnico

- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.SeaPigEntity extends net.minecraft.world.entity.animal.WaterAnimal implements net.minecraft.world.entity.animal.Bucketable`.
- Paridade 1.1.3 (digest):
- `IDENTICAL 31d62f42ef276dac7833f7599b16b88ec7743baf56256335e6936e0dfef10157 com/github/alexmodguy/alexscaves/server/entity/living/SeaPigEntity.class`
- `IDENTICAL 771a7f48ea614dfdd8e9969786f06c51040fdb46e53ec846a388cee127156f62 com/github/alexmodguy/alexscaves/server/entity/living/SeaPigEntity$WanderGoal.class`
- Tags/entity_type refs:
- `sea_pig | data/alexscaves/tags/entity_type/seafloor_denizens.json | {"__comment":"all mobs that do not sink in muck.","values":["minecraft:drowned","alexscaves:lanternfish","alexscaves:sea_pig","alexscaves:hullbreaker","alexscaves:gossamer_worm","alexscaves:tripodfish","alexscaves:deep_one","alexscaves:deep_one_knight","alexscaves:deep_one_mage"]}`

## 6. Autoria, estado e persistência

- Autoria: alexmodguy (Alex's Caves Continued), modid `alexscaves`.
- Estado: completo (Nível 2). Persistência/NBT conforme chaves observadas; comportamento runtime conforme digest/trace.

## 7. Interoperabilidade / perks

- Loot `sea_pig`; tags seafloor_denizens/aquatic.
- Avanços/refs:
- (nenhum avanço específico no digest)
- Contrato estático observável; `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.

## 8. Validação e pendências

- Certificação estática Nível 2 concluída sobre artefato 1.0.10 (SHA-256 do artefato e da classe registrados).
- Fail-closed: `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION` preservado.
- Pendências: nenhuma material para Nível 2; QA física/hook mutador fora do escopo.
