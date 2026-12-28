# Gossamer Worm

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático Nível 2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

- ID: `alexscaves:gossamer_worm` (registro de criaturas `entity_offset` 707; `egg_offset` 3896; `attribute_factory_offset` 495).
- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.GossamerWormEntity extends net.minecraft.world.entity.animal.WaterAnimal implements net.minecraft.world.entity.animal.Bucketable,com.github.alexmodguy.alexscaves.server.entity.util.ACMultipartOwner`.
- Categoria/contratos: Animal (Bucketable).
- Dimensões: 1.15 × 0.5 (fábrica `lambda$static$40`, `sized_offset` 17).
- Ovo: `alexscaves:spawn_egg_gossamer_worm`.
- Atributos (registro 1.0.10): MOVEMENT_SPEED 0.1, MAX_HEALTH 10.0.
- Artefato-alvo: alexscaves-1.0.10-neoforge+1.21.1.jar (CurseForge 1645389, arquivo 8856293; 75.279.314 B; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`).
- SHA-256 da classe: `ce029682f6006de9cd9118826248091f1d4683bafecaa2ed0263c05f84e2f226` (1.1.3: `ce029682f6006de9cd9118826248091f1d4683bafecaa2ed0263c05f84e2f226`, comparação `equal`).
- Path: `com/github/alexmodguy/alexscaves/server/entity/living/GossamerWormEntity.class`.
- Evidência: `EXACT-ENTITY-REGISTRY-1.0.10.json` (gossamer_worm), `trace-batch3.txt`, `digest-batch3-batch3.txt.txt`.

## 2. Ativação, causalidade e condições

- Spawn: `checkGossamerWormSpawnRules` em água (fluido WATER em pos/abaixo), abaixo de `seaLevel-20`, luz 0–7.
- Métodos-chave (digest): `defineSynchedData()`, `registerGoals()`, `createAttributes()`, `tick()`, `tickMultipart()`, `getTrailTransformation()`, `travel()`, `hurt()`, `checkGossamerWormSpawnRules()`, `finalizeSpawn()`, `getMaxSpawnClusterSize()`, `addAdditionalSaveData()`, `readAdditionalSaveData()`, `mobInteract()`, `getHurtSound()`, `com.github.alexmodguy.alexscaves.server.entity.living.GossamerWormEntity$AvoidHurtGoal()`, `canUse()`.
- Biomas/estruturas (refs):
- `gossamer_worm | data/alexscaves/worldgen/biome/abyssal_chasm.json | ves:sea_pig","maxCount":4,"minCount":3,"weight":50},{"type":"alexscaves:gossamer_worm","maxCount":1,"minCount":1,"weight":20}]},"temperature":0.5}`
- Evidência: `trace-batch3.txt`; `digest-batch3-batch3.txt.txt`.

## 3. Efeitos primários e secundários

- Comportamento: criatura aquática passiva/bucketable; captura por balde (`GOSSAMER_WORM_BUCKET`), `saveDefaultDataToBucketTag`/load, `requiresCustomPersistence` quando from bucket. Sem combate.
- Goals/IA (extraídos): `GossamerWormEntity$AvoidHurtGoal`, `AnimalRandomlySwimGoal`.
- Animações (tokens): NÃO VERIFICADO.
- Sons (tokens): `ACSoundRegistry.GOSSAMER_WORM_DEATH`, `ACSoundRegistry.GOSSAMER_WORM_HURT`, `ACSoundRegistry.GOSSAMER_WORM_IDLE`.
- Evidência: `trace-batch3.txt`; `digest-batch3-batch3.txt.txt`.

## 4. Parâmetros e fórmulas

- NBT/synched: FROM_BUCKET + dados de balde padrão. Atributos MAX_HEALTH 2.0.
- Synched data (nomes observados): ver digest (defineSynchedData/SynchedEntityData).
- NBT/chaves observadas (digest): `FishBucketTag`, `FromBucket`.
- Loot/refs de entidade:
- `gossamer_worm | data/alexscaves/loot_table/entities/gossamer_worm.json | {"pools":[{"name":"gossamer_worm","rolls":1,"entries":[{"type":"item","name":"alexscaves:bioluminesscence","weight":1,"functions":[{"function":"set_count","count":{"min":0,"max":3}},{"function":"minecraft:enchanted_count_increase","enchantment":"minecraft:looting","count":{"min":0,"max":2}}]}]}]}`
- Evidência: `trace-batch3.txt`; `digest-batch3-batch3.txt.txt`.

## 5. Grafo técnico

- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.GossamerWormEntity extends net.minecraft.world.entity.animal.WaterAnimal implements net.minecraft.world.entity.animal.Bucketable,com.github.alexmodguy.alexscaves.server.entity.util.ACMultipartOwner`.
- Paridade 1.1.3 (digest):
- `IDENTICAL ce029682f6006de9cd9118826248091f1d4683bafecaa2ed0263c05f84e2f226 com/github/alexmodguy/alexscaves/server/entity/living/GossamerWormEntity.class`
- `IDENTICAL 62c920fcde010a279fd0ff333045e8ccdb3b0dde37916ada977a24411c326340 com/github/alexmodguy/alexscaves/server/entity/living/GossamerWormEntity$AvoidHurtGoal.class`
- Tags/entity_type refs:
- `gossamer_worm | data/alexscaves/tags/entity_type/glowing_entities.json | {"__comment":"all non-player mobs that glow, used by hullbreaker.","values":["minecraft:glow_squid","minecraft:blaze","minecraft:blaze","minecraft:enderman","minecraft:allay","minecraft:magma_cube","minecraft:phantom","minecraft:warden","alexscaves:teletor","alexscaves:magnetron","alexscaves:boundroid","alexscaves:notor","alexscaves:nucleeper","alexscaves:radgill","alexscaves:raycat","alexscaves:gossamer_worm","alexscaves:tremorzilla"]}`
- `gossamer_worm | data/alexscaves/tags/entity_type/seafloor_denizens.json | {"__comment":"all mobs that do not sink in muck.","values":["minecraft:drowned","alexscaves:lanternfish","alexscaves:sea_pig","alexscaves:hullbreaker","alexscaves:gossamer_worm","alexscaves:tripodfish","alexscaves:deep_one","alexscaves:deep_one_knight","alexscaves:deep_one_mage"]}`

## 6. Autoria, estado e persistência

- Autoria: alexmodguy (Alex's Caves Continued), modid `alexscaves`.
- Estado: completo (Nível 2). Persistência/NBT conforme chaves observadas; comportamento runtime conforme digest/trace.

## 7. Interoperabilidade / perks

- Tags: aquatic/seafloor_denizens/can_breathe_under_water; loot gossamer_worm.
- Avanços/refs:
- (nenhum avanço específico no digest)
- Contrato estático observável; `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.

## 8. Validação e pendências

- Certificação estática Nível 2 concluída sobre artefato 1.0.10 (SHA-256 do artefato e da classe registrados).
- Fail-closed: `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION` preservado.
- Pendências: nenhuma material para Nível 2; QA física/hook mutador fora do escopo.
