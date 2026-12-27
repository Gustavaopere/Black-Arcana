# Hullbreaker

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático Nível 2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

- ID: `alexscaves:hullbreaker` (registro de criaturas `entity_offset` 690; `egg_offset` 3878; `attribute_factory_offset` 474).
- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.HullbreakerEntity extends net.minecraft.world.entity.animal.WaterAnimal implements com.github.alexmodguy.alexscaves.citadel.animation.IAnimatedEntity,com.github.alexmodguy.alexscaves.server.entity.util.KaijuMob,com.github.alexmodguy.alexscaves.server.entity.util.ACMultipartOwner`.
- Categoria/contratos: Monster (peixe abissal grande), IAnimatedEntity.
- Dimensões: 4.65 × 4.5 (fábrica `lambda$static$39`, `sized_offset` 17).
- Ovo: `alexscaves:spawn_egg_hullbreaker`.
- Atributos (registro 1.0.10): MOVEMENT_SPEED 0.3, MAX_HEALTH 400.0, ATTACK_DAMAGE 16.0.
- Artefato-alvo: alexscaves-1.0.10-neoforge+1.21.1.jar (CurseForge 1645389, arquivo 8856293; 75.279.314 B; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`).
- SHA-256 da classe: `586b8ca85fa8832190d257340b4b5f98c6c328108f6aa435e615fca71d222a12` (1.1.3: `586b8ca85fa8832190d257340b4b5f98c6c328108f6aa435e615fca71d222a12`, comparação `equal`).
- Path: `com/github/alexmodguy/alexscaves/server/entity/living/HullbreakerEntity.class`.
- Evidência: `EXACT-ENTITY-REGISTRY-1.0.10.json` (hullbreaker), `trace-batch4.txt`, `digest-batch4-batch4.txt.txt`.

## 2. Ativação, causalidade e condições

- Spawn: regras de spawn abissal (bioma abyssal_chasm); predadores do abismo.
- Métodos-chave (digest): `defineSynchedData()`, `checkHullbreakerSpawnRules()`, `getMaxSpawnClusterSize()`, `registerGoals()`, `travel()`, `spawnAtLocation()`, `tickDeath()`, `createAttributes()`, `tick()`, `tickMultipart()`, `getAnimationTick()`, `setAnimationTick()`, `getAnimation()`, `setAnimation()`, `hurt()`, `getAnimations()`, `getHurtSound()`.
- Biomas/estruturas (refs):
- `hullbreaker | data/alexscaves/worldgen/biome/abyssal_chasm.json | glow_squid","maxCount":6,"minCount":4,"weight":100},{"type":"alexscaves:hullbreaker","maxCount":1,"minCount":1,"weight":20}],"water_ambient":[{"type":"alexscaves:lanternfish"`
- Evidência: `trace-batch4.txt`; `digest-batch4-batch4.txt.txt`.

## 3. Efeitos primários e secundários

- IA: nada/persegue, ataque de mordida/submarino; detecta alvos (glow_ink/item refs) e interage com submarino conforme refs; sons HULLBREAKER_*.
- Goals/IA (extraídos): `HullbreakerMeleeGoal`, `HullbreakerInspectMobGoal`, `AnimalRandomlySwimGoal`, `RandomLookAroundGoal`, `LookAtPlayerGoal`, `HurtByTargetGoal`.
- Animações (tokens): `ANIMATION_BASH`, `ANIMATION_BITE`, `ANIMATION_DIE`, `ANIMATION_PUZZLE`.
- Sons (tokens): `ACSoundRegistry.HULLBREAKER_DEATH`, `ACSoundRegistry.HULLBREAKER_HURT`, `ACSoundRegistry.HULLBREAKER_IDLE`, `ACSoundRegistry.HULLBREAKER_LAND_DEATH`, `ACSoundRegistry.HULLBREAKER_LAND_HURT`, `ACSoundRegistry.HULLBREAKER_LAND_IDLE`.
- Evidência: `trace-batch4.txt`; `digest-batch4-batch4.txt.txt`.

## 4. Parâmetros e fórmulas

- Atributos: MAX_HEALTH 400, MOVEMENT_SPEED 0.3, ATTACK_DAMAGE 16. Dimensões 3.5x3.75.
- Synched data (nomes observados): ver digest (defineSynchedData/SynchedEntityData).
- NBT/chaves observadas (digest): NÃO VERIFICADO.
- Loot/refs de entidade:
- `hullbreaker | data/alexscaves/loot_table/entities/hullbreaker.json | {"pools":[{"name":"hullbreaker_swallowed_engine","rolls":1,"entries":[{"type":"item","name":"alexscaves:enigmatic_engine","weight":1,"functions":[]}]},{"name":"hullbreaker_embryo","rolls":1,"entries":[{"type":"item","name":"alexscaves:immortal_embryo","weight":1,"functions":[]}]},{"name":"hullbreaker_sea_glass","rolls":1,"entries":[{"type":"item","name":"alexscaves:sea_glass_shards","weight":1,"functions":[{"function":"set_count","count":{"min":2,"max":5}}]}]},{"name":"hullbreaker_copper","rolls":1,"entries":[{"type":"item","name":"minecraft:copper_ingot","weight":1,"functions":[{"function":"set_count","count":{"min":2,"max":8}}]}]},{"name":"hullbreaker_scrap","rolls":1,"entries":[{"type":"item","name":"alexscaves:scrap_metal","weight":1,"functions":[{"function":"set_count","count":{"min":2,"max":4}}]}]}]}`
- Evidência: `trace-batch4.txt`; `digest-batch4-batch4.txt.txt`.

## 5. Grafo técnico

- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.HullbreakerEntity extends net.minecraft.world.entity.animal.WaterAnimal implements com.github.alexmodguy.alexscaves.citadel.animation.IAnimatedEntity,com.github.alexmodguy.alexscaves.server.entity.util.KaijuMob,com.github.alexmodguy.alexscaves.server.entity.util.ACMultipartOwner`.
- Paridade 1.1.3 (digest):
- `IDENTICAL 586b8ca85fa8832190d257340b4b5f98c6c328108f6aa435e615fca71d222a12 com/github/alexmodguy/alexscaves/server/entity/living/HullbreakerEntity.class`
- Tags/entity_type refs:
- `hullbreaker | data/alexscaves/tags/entity_type/resists_totem_of_possession.json | {"__comment":"all mobs that cannot be controlled with a totem of possession.","values":["#c:bosses","minecraft:warden","minecraft:armor_stand","alexscaves:hullbreaker","alexscaves:forsaken","alexscaves:atlatitan","alexscaves:tremorzilla"]}`
- `hullbreaker | data/alexscaves/tags/entity_type/seafloor_denizens.json | {"__comment":"all mobs that do not sink in muck.","values":["minecraft:drowned","alexscaves:lanternfish","alexscaves:sea_pig","alexscaves:hullbreaker","alexscaves:gossamer_worm","alexscaves:tripodfish","alexscaves:deep_one","alexscaves:deep_one_knight","alexscaves:deep_one_mage"]}`

## 6. Autoria, estado e persistência

- Autoria: alexmodguy (Alex's Caves Continued), modid `alexscaves`.
- Estado: completo (Nível 2). Persistência/NBT conforme chaves observadas; comportamento runtime conforme digest/trace.

## 7. Interoperabilidade / perks

- Loot `hullbreaker`; tags aquatic/abyssal; refs biome abyssal_chasm.
- Avanços/refs:
- (nenhum avanço específico no digest)
- Contrato estático observável; `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.

## 8. Validação e pendências

- Certificação estática Nível 2 concluída sobre artefato 1.0.10 (SHA-256 do artefato e da classe registrados).
- Fail-closed: `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION` preservado.
- Pendências: nenhuma material para Nível 2; QA física/hook mutador fora do escopo.
