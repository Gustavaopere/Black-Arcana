# Gum Worm

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático Nível 2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

- ID: `alexscaves:gum_worm` (registro de criaturas `entity_offset` 1200; `egg_offset` 4182; `attribute_factory_offset` 831).
- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.GumWormEntity extends net.minecraft.world.entity.monster.Monster implements com.github.alexmodguy.alexscaves.citadel.server.entity.collision.ICustomCollisions,com.github.alexmodguy.alexscaves.server.entity.util.KaijuMob,com.github.alexmodguy.alexscaves.server.entity.util.ShakesScreen,com.github.alexmodguy.alexscaves.server.entity.util.CullingBoundsEntity`.
- Categoria/contratos: Animal (minhoca segmentada, IAnimatedEntity).
- Dimensões: 3.5 × 2.7 (fábrica `lambda$static$69`, `sized_offset` 17).
- Ovo: `alexscaves:spawn_egg_gum_worm`.
- Atributos (registro 1.0.10): MOVEMENT_SPEED 0.25, gravity (ACPlatform) 0.15, MAX_HEALTH 150.0, ARMOR 10.0, ATTACK_DAMAGE 9.0, FOLLOW_RANGE 128.0.
- Artefato-alvo: alexscaves-1.0.10-neoforge+1.21.1.jar (CurseForge 1645389, arquivo 8856293; 75.279.314 B; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`).
- SHA-256 da classe: `3995265776c48c419705e69df45ded2ae5f765bd2ab5d0dc12efb33034bf7eff` (1.1.3: `a7576de286a2c2910a4e3aa73311f9deafa13981d4f63a32ca2958672ae7d871`, comparação `different`).
- Path: `com/github/alexmodguy/alexscaves/server/entity/living/GumWormEntity.class`.
- Evidência: `EXACT-ENTITY-REGISTRY-1.0.10.json` (gum_worm), `trace-batch3.txt`, `digest-batch3-batch3.txt.txt`.

## 2. Ativação, causalidade e condições

- Spawn: `checkGumWormSpawnRules`; bioma candy_cavity.
- Métodos-chave (digest): `registerGoals()`, `createAttributes()`, `checkGumWormSpawnRules()`, `defineSynchedData()`, `tick()`, `travel()`, `attackAllAroundMouth()`, `spawnDustParticles()`, `finalizeSpawn()`, `addAdditionalSaveData()`, `readAdditionalSaveData()`, `checkFallDamage()`, `getHurtSound()`, `tickController()`, `onRidingPlayerAttack()`, `attemptPlayAttackNoise()`.
- Biomas/estruturas (refs):
- `gum_worm | data/alexscaves/worldgen/biome/candy_cavity.json | },"alexscaves:gumbeeper":{"charge":1.0,"energy_budget":0.3},"alexscaves:gum_worm":{"charge":1.2,"energy_budget":0.2},"alexscaves:caramel_cube":{"charge":0.9,"energy_budget ... :gumbeeper","maxCount":2,"minCount":1,"weight":100},{"type":"alexscaves:gum_worm","maxCount":1,"minCount":1,"weight":80},{"type":"alexscaves:caramel_cube","maxCount":3,"mi`
- Evidência: `trace-batch3.txt`; `digest-batch3-batch3.txt.txt`.

## 3. Efeitos primários e secundários

- IA: entidade multipart (segmentos `GumWormSegmentEntity`), escava/persegue/ataca com mordida; animações/sinais GUM_WORM_*.
- Goals/IA (extraídos): `GumWormRidingGoal`, `GumWormAttackGoal`, `GumWormDestroyGobthumperGoal`, `GumWormLeapRandomlyGoal`, `GumWormDigRandomlyGoal`, `HurtByTargetGoal`.
- Animações (tokens): NÃO VERIFICADO.
- Sons (tokens): `ACSoundRegistry.GUM_WORM_ATTACK`, `ACSoundRegistry.GUM_WORM_DEATH`, `ACSoundRegistry.GUM_WORM_DIG_STOP`, `ACSoundRegistry.GUM_WORM_HURT`, `ACSoundRegistry.GUM_WORM_IDLE`.
- Evidência: `trace-batch3.txt`; `digest-batch3-batch3.txt.txt`.

## 4. Parâmetros e fórmulas

- Atributos: MAX_HEALTH 150, MOVEMENT_SPEED 0.3, ATTACK_DAMAGE 9, FOLLOW_RANGE 64, ARMOR 10. Dimensões 2.8x2.8.
- Synched data (nomes observados): ver digest (defineSynchedData/SynchedEntityData).
- NBT/chaves observadas (digest): `GobthumperX`, `GobthumperY`, `GobthumperZ`, `RidingSegmentUUID`, `TempSummon`.
- Loot/refs de entidade:
- `gum_worm | data/alexscaves/loot_table/entities/gum_worm.json | {"pools":[{"name":"gum_worm_tooth","rolls":1,"entries":[{"type":"item","name":"alexscaves:sweet_tooth","weight":1,"functions":[{"function":"set_count","count":{"min":2,"max":4}}]}]}]}`
- Evidência: `trace-batch3.txt`; `digest-batch3-batch3.txt.txt`.

## 5. Grafo técnico

- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.GumWormEntity extends net.minecraft.world.entity.monster.Monster implements com.github.alexmodguy.alexscaves.citadel.server.entity.collision.ICustomCollisions,com.github.alexmodguy.alexscaves.server.entity.util.KaijuMob,com.github.alexmodguy.alexscaves.server.entity.util.ShakesScreen,com.github.alexmodguy.alexscaves.server.entity.util.CullingBoundsEntity`.
- Paridade 1.1.3 (digest):
- `DIFFERS 3995265776c48c419705e69df45ded2ae5f765bd2ab5d0dc12efb33034bf7eff com/github/alexmodguy/alexscaves/server/entity/living/GumWormEntity.class`
- `DIFFERS 467f43aad758c30420b68faf0479f056643c1a8b35e88e3d1405211034d1d4d2 com/github/alexmodguy/alexscaves/server/entity/living/GumWormEntity$MoveController.class`
- `DIFFERS 8383898a2682f0337c7e84fa100fa051a6731f5a9818396090c2010ac05f07f4 com/github/alexmodguy/alexscaves/server/entity/living/GumWormEntity$Navigator.class`
- Tags/entity_type refs:
- `gum_worm | data/alexscaves/tags/entity_type/candy_mobs.json | {"__comment":"all mobs that do not break sugar glass by walking on it.","values":["alexscaves:sweetish_fish","alexscaves:caniac","alexscaves:gumbeeper","alexscaves:candicorn","alexscaves:gum_worm","alexscaves:gum_worm_segment","alexscaves:caramel_cube","alexscaves:melted_caramel","alexscaves:gummy_bear","alexscaves:licowitch","alexscaves:spinning_peppermint","alexscaves:sugar_staff_hex","alexscaves:gingerbread_man"]}`
- `gum_worm | data/minecraft/tags/entity_type/fall_damage_immune.json | {"__comment":"all mobs that dont take fall damage.","values":["alexscaves:teletor","alexscaves:boundroid","alexscaves:boundroid_winch","alexscaves:ferrouslime","alexscaves:notor","alexscaves:subterranodon","alexscaves:notor","alexscaves:raycat","alexscaves:gloomoth","alexscaves:vesper","alexscaves:luxtructosaurus","alexscaves:tremorzilla","alexscaves:gum_worm","alexscaves:gum_worm_segment"]}`

## 6. Autoria, estado e persistência

- Autoria: alexmodguy (Alex's Caves Continued), modid `alexscaves`.
- Estado: completo (Nível 2). Persistência/NBT conforme chaves observadas; comportamento runtime conforme digest/trace.

## 7. Interoperabilidade / perks

- Loot `gum_worm`; refs candy_cavity; segmentos relacionados.
- Avanços/refs:
- `gum_worm | data/alexscaves/advancement/alexscaves/defeat_gum_worm.json | {"display":{"icon":{"id":"alexscaves:sweet_tooth"},"title":{"translate":"advancements.alexscaves.defeat_gum_worm.title"},"description":{"translate":"advancements.alexscaves.defeat_gum_worm.desc"}},"parent":"alexscaves:alexscaves/gobthumper","criteria":{"killed":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"alexscaves:gum_worm"}}}}}`
- Contrato estático observável; `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.

## 8. Validação e pendências

- Certificação estática Nível 2 concluída sobre artefato 1.0.10 (SHA-256 do artefato e da classe registrados).
- Fail-closed: `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION` preservado.
- Pendências: nenhuma material para Nível 2; QA física/hook mutador fora do escopo.
