# Tripodfish

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático Nível 2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

- ID: `alexscaves:tripodfish` (registro de criaturas `entity_offset` 724; `egg_offset` 3914; `attribute_factory_offset` 516).
- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.TripodfishEntity extends net.minecraft.world.entity.animal.WaterAnimal implements net.minecraft.world.entity.animal.Bucketable`.
- Categoria/contratos: AbstractFish (abissal).
- Dimensões: 0.95 × 0.5 (fábrica `lambda$static$41`, `sized_offset` 17).
- Ovo: `alexscaves:spawn_egg_tripodfish`.
- Atributos (registro 1.0.10): MOVEMENT_SPEED 0.3, MAX_HEALTH 8.0.
- Artefato-alvo: alexscaves-1.0.10-neoforge+1.21.1.jar (CurseForge 1645389, arquivo 8856293; 75.279.314 B; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`).
- SHA-256 da classe: `8a96551035599269212436303921a08143b4ba83de2efdc823cf3538e05cd745` (1.1.3: `8a96551035599269212436303921a08143b4ba83de2efdc823cf3538e05cd745`, comparação `equal`).
- Path: `com/github/alexmodguy/alexscaves/server/entity/living/TripodfishEntity.class`.
- Evidência: `EXACT-ENTITY-REGISTRY-1.0.10.json` (tripodfish), `trace-batch6.txt`, `digest-batch6-batch6.txt.txt`.

## 2. Ativação, causalidade e condições

- Spawn: abyssal_chasm seafloor.
- Métodos-chave (digest): `defineSynchedData()`, `registerGoals()`, `travel()`, `createAttributes()`, `getMaxSpawnClusterSize()`, `tick()`, `checkTripodfishSpawnRules()`, `hurt()`, `finalizeSpawn()`, `addAdditionalSaveData()`, `readAdditionalSaveData()`, `mobInteract()`, `getHurtSound()`, `canUse()`, `com.github.alexmodguy.alexscaves.server.entity.living.TripodfishEntity$AvoidHurtGoal()`, `canContinueToUse()`.
- Biomas/estruturas (refs):
- `tripodfish | data/alexscaves/worldgen/biome/abyssal_chasm.json | unt":1,"weight":1}],"alexscaves:deep_sea_creature":[{"type":"alexscaves:tripodfish","maxCount":2,"minCount":1,"weight":40},{"type":"alexscaves:sea_pig","maxCount":4,"minCoun`
- Evidência: `trace-batch6.txt`; `digest-batch6-batch6.txt.txt`.

## 3. Efeitos primários e secundários

- IA: peixe que pousa no fundo (tripod), foge quando ameaçado; sons TRIPODFISH_*.
- Goals/IA (extraídos): `TripodfishEntity$AvoidHurtGoal`, `TripodfishEntity$WanderGoal`.
- Animações (tokens): NÃO VERIFICADO.
- Sons (tokens): `ACSoundRegistry.TRIPODFISH_FLOP`, `ACSoundRegistry.TRIPODFISH_HURT`.
- Evidência: `trace-batch6.txt`; `digest-batch6-batch6.txt.txt`.

## 4. Parâmetros e fórmulas

- Atributos: MAX_HEALTH 8, MOVEMENT_SPEED 0.2. Dimensões 0.6x1.2.
- Synched data (nomes observados): ver digest (defineSynchedData/SynchedEntityData).
- NBT/chaves observadas (digest): `FishBucketTag`, `FromBucket`.
- Loot/refs de entidade:
- `tripodfish | data/alexscaves/loot_table/entities/tripodfish.json | {"pools":[{"name":"tripodfish","bonus_rolls":0.0,"entries":[{"type":"minecraft:item","functions":[{"conditions":[{"condition":"minecraft:entity_properties","entity":"this","predicate":{"flags":{"is_on_fire":true}}}],"function":"minecraft:furnace_smelt"}],"name":"alexscaves:tripodfish"}],"rolls":1.0}]}`
- Evidência: `trace-batch6.txt`; `digest-batch6-batch6.txt.txt`.

## 5. Grafo técnico

- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.TripodfishEntity extends net.minecraft.world.entity.animal.WaterAnimal implements net.minecraft.world.entity.animal.Bucketable`.
- Paridade 1.1.3 (digest):
- `IDENTICAL 8a96551035599269212436303921a08143b4ba83de2efdc823cf3538e05cd745 com/github/alexmodguy/alexscaves/server/entity/living/TripodfishEntity.class`
- `IDENTICAL dbab9ffc12e955fa41828be2240e6bd27311d6a2af716a443e15b57f1d99bcf8 com/github/alexmodguy/alexscaves/server/entity/living/TripodfishEntity$1.class`
- `IDENTICAL a89dd0dc63e35631ec71b9a0f3ebae4a163c367298d66d6e99b541d912b9f0d4 com/github/alexmodguy/alexscaves/server/entity/living/TripodfishEntity$2.class`
- `IDENTICAL 5af35c190489fc10a3e123638c7971ab97a7d8ca8dc23c961803ed5f91139205 com/github/alexmodguy/alexscaves/server/entity/living/TripodfishEntity$AvoidHurtGoal.class`
- `IDENTICAL b735099ead7e8ab96e062096b87d7b1755f71a6d53e34f465cbe8dbc1a6c8a8f com/github/alexmodguy/alexscaves/server/entity/living/TripodfishEntity$MoveControl.class`
- `IDENTICAL 9d5d70f4765ecf2a671aec457f8c124e9f25fb59f0a353caa1382dc7bd86197f com/github/alexmodguy/alexscaves/server/entity/living/TripodfishEntity$WanderGoal.class`
- Tags/entity_type refs:
- `tripodfish | data/alexscaves/tags/entity_type/seafloor_denizens.json | {"__comment":"all mobs that do not sink in muck.","values":["minecraft:drowned","alexscaves:lanternfish","alexscaves:sea_pig","alexscaves:hullbreaker","alexscaves:gossamer_worm","alexscaves:tripodfish","alexscaves:deep_one","alexscaves:deep_one_knight","alexscaves:deep_one_mage"]}`

## 6. Autoria, estado e persistência

- Autoria: alexmodguy (Alex's Caves Continued), modid `alexscaves`.
- Estado: completo (Nível 2). Persistência/NBT conforme chaves observadas; comportamento runtime conforme digest/trace.

## 7. Interoperabilidade / perks

- Loot `tripodfish`; tags seafloor_denizens/aquatic.
- Avanços/refs:
- (nenhum avanço específico no digest)
- Contrato estático observável; `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.

## 8. Validação e pendências

- Certificação estática Nível 2 concluída sobre artefato 1.0.10 (SHA-256 do artefato e da classe registrados).
- Fail-closed: `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION` preservado.
- Pendências: nenhuma material para Nível 2; QA física/hook mutador fora do escopo.
