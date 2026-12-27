# Magnetron

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático Nível 2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

- ID: `alexscaves:magnetron` (registro de criaturas `entity_offset` 112; `egg_offset` 3518; `attribute_factory_offset` 33).
- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.MagnetronEntity extends net.minecraft.world.entity.monster.Monster implements com.github.alexmodguy.alexscaves.server.entity.util.CullingBoundsEntity,com.github.alexmodguy.alexscaves.server.entity.util.ACMultipartOwner`.
- Categoria/contratos: Monster (montagem magnética), IAnimatedEntity.
- Dimensões: 0.8 × 2.0 (fábrica `lambda$static$5`, `sized_offset` 15).
- Ovo: `alexscaves:spawn_egg_magnetron`.
- Atributos (registro 1.0.10): ATTACK_DAMAGE 2.0, ARMOR 6.0, MOVEMENT_SPEED 0.2, FOLLOW_RANGE 32.0, MAX_HEALTH 30.0.
- Artefato-alvo: alexscaves-1.0.10-neoforge+1.21.1.jar (CurseForge 1645389, arquivo 8856293; 75.279.314 B; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`).
- SHA-256 da classe: `e3b1d0b40086ff6cd5014c162ecce9ae94176674c26c232ce2c07029b9d1a677` (1.1.3: `e3b1d0b40086ff6cd5014c162ecce9ae94176674c26c232ce2c07029b9d1a677`, comparação `equal`).
- Path: `com/github/alexmodguy/alexscaves/server/entity/living/MagnetronEntity.class`.
- Evidência: `EXACT-ENTITY-REGISTRY-1.0.10.json` (magnetron), `trace-batch4.txt`, `digest-batch4-batch4.txt.txt`.

## 2. Ativação, causalidade e condições

- Spawn: magnetic_caves/galena_gauntlet refs.
- Métodos-chave (digest): `defineSynchedData()`, `createAttributes()`, `registerGoals()`, `causeFallDamage()`, `checkFallDamage()`, `tick()`, `readAdditionalSaveData()`, `addAdditionalSaveData()`, `hurt()`, `tickMultipart()`, `getAttackPose()`, `setAttackPose()`, `getPrevAttackPose()`, `getAttackPoseProgress()`, `spawnGroundEffects()`, `getHurtSound()`, `com.github.alexmodguy.alexscaves.server.entity.living.MagnetronEntity$AttackPose()`, `canUse()`.
- Biomas/estruturas (refs):
- `magnetron | data/alexscaves/worldgen/biome/magnetic_caves.json | t:freeze_top_layer"]],"precipitation":"rain","spawn_costs":{"alexscaves:magnetron":{"charge":1.0,"energy_budget":0.1}},"spawners":{"ambient":[{"type":"alexscaves:notor","ma ... }],"axolotls":[],"creature":[],"misc":[],"monster":[{"type":"alexscaves:magnetron","maxCount":1,"minCount":1,"weight":80},{"type":"alexscaves:teletor","maxCount":1,"minCoun`
- Evidência: `trace-batch4.txt`; `digest-batch4-batch4.txt.txt`.

## 3. Efeitos primários e secundários

- IA: monta/desmonta partes, puxa/ataca com magnetismo; forma corpo de múltiplas peças; alvos por metal/magnetismo.
- Goals/IA (extraídos): `FloatGoal`, `MagnetronEntity$MeleeGoal`, `RandomStrollGoal`, `LookAtPlayerGoal`, `RandomLookAroundGoal`, `HurtByTargetGoal`, `NearestAttackableTargetGoal`.
- Animações (tokens): NÃO VERIFICADO.
- Sons (tokens): `ACSoundRegistry.MAGNETRON_ASSEMBLE`, `ACSoundRegistry.MAGNETRON_ATTACK`, `ACSoundRegistry.MAGNETRON_DEATH`, `ACSoundRegistry.MAGNETRON_HURT`, `ACSoundRegistry.MAGNETRON_IDLE`, `ACSoundRegistry.MAGNETRON_ROLL`, `ACSoundRegistry.MAGNETRON_STEP`.
- Evidência: `trace-batch4.txt`; `digest-batch4-batch4.txt.txt`.

## 4. Parâmetros e fórmulas

- Atributos: MAX_HEALTH 30-100 conforme forma (ver digest), MOVEMENT_SPEED 0.3, ATTACK_DAMAGE 4, KNOCKBACK_RESISTANCE 0.9. Dimensões 2.9x2.6.
- Synched data (nomes observados): ver digest (defineSynchedData/SynchedEntityData).
- NBT/chaves observadas (digest): `BlockData`, `BlockPos`, `BlockPoses`, `Blockstates`, `Formed`, `LEFT_PUNCH`, `NONE`, `RIGHT_PUNCH`, `SLAM`.
- Loot/refs de entidade:
- `magnetron | data/alexscaves/loot_table/entities/magnetron.json | {}`
- Evidência: `trace-batch4.txt`; `digest-batch4-batch4.txt.txt`.

## 5. Grafo técnico

- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.MagnetronEntity extends net.minecraft.world.entity.monster.Monster implements com.github.alexmodguy.alexscaves.server.entity.util.CullingBoundsEntity,com.github.alexmodguy.alexscaves.server.entity.util.ACMultipartOwner`.
- Paridade 1.1.3 (digest):
- `IDENTICAL e3b1d0b40086ff6cd5014c162ecce9ae94176674c26c232ce2c07029b9d1a677 com/github/alexmodguy/alexscaves/server/entity/living/MagnetronEntity.class`
- `IDENTICAL a9523d9b317117ab637560cfe6f64c3ed34dbf32c0b70619c5a95b6747a64120 com/github/alexmodguy/alexscaves/server/entity/living/MagnetronEntity$1.class`
- `IDENTICAL 4be5b78054f7922342e0547bab1b31340b0275a5999522e9a28c6e2736a7fca7 com/github/alexmodguy/alexscaves/server/entity/living/MagnetronEntity$AttackPose.class`
- `IDENTICAL 370eb0cd58cd1fac4e66f2addeb2c0ddd8a6fd17f3f14e5198fb4392ad602ba6 com/github/alexmodguy/alexscaves/server/entity/living/MagnetronEntity$MeleeGoal.class`
- `IDENTICAL fa82a37609fc01a9f167cdaf70114cd774f815b39e346f40966dd2c615c65944 com/github/alexmodguy/alexscaves/server/entity/living/MagnetronEntity$MoveController.class`
- Tags/entity_type refs:
- `magnetron | data/alexscaves/tags/entity_type/glowing_entities.json | {"__comment":"all non-player mobs that glow, used by hullbreaker.","values":["minecraft:glow_squid","minecraft:blaze","minecraft:blaze","minecraft:enderman","minecraft:allay","minecraft:magma_cube","minecraft:phantom","minecraft:warden","alexscaves:teletor","alexscaves:magnetron","alexscaves:boundroid","alexscaves:notor","alexscaves:nucleeper","alexscaves:radgill","alexscaves:raycat","alexscaves:gossamer_worm","alexscaves:tremorzilla"]}`
- `magnetron | data/alexscaves/tags/entity_type/notor_ignores.json | {"__comment":"all mobs that notors will not scan with their beams.","values":["alexscaves:teletor","alexscaves:magnetron","alexscaves:boundroid","alexscaves:ferrouslime","alexscaves:notor"]}`

## 6. Autoria, estado e persistência

- Autoria: alexmodguy (Alex's Caves Continued), modid `alexscaves`.
- Estado: completo (Nível 2). Persistência/NBT conforme chaves observadas; comportamento runtime conforme digest/trace.

## 7. Interoperabilidade / perks

- Loot `magnetron`; tags magnetic; refs heart_of_iron/galena_gauntlet.
- Avanços/refs:
- `magnetron | data/alexscaves/advancement/alexscaves/defeat_magnetron.json | {"display":{"icon":{"id":"alexscaves:heart_of_iron"},"title":{"translate":"advancements.alexscaves.defeat_magnetron.title"},"description":{"translate":"advancements.alexscaves.defeat_magnetron.desc"},"frame":"goal"},"parent":"alexscaves:alexscaves/neodymium_ingot","criteria":{"killed":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"alexscaves:magnetron"}}}}}`
- Contrato estático observável; `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.

## 8. Validação e pendências

- Certificação estática Nível 2 concluída sobre artefato 1.0.10 (SHA-256 do artefato e da classe registrados).
- Fail-closed: `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION` preservado.
- Pendências: nenhuma material para Nível 2; QA física/hook mutador fora do escopo.
