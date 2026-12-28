# Mine Guardian

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático Nível 2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

- ID: `alexscaves:mine_guardian` (registro de criaturas `entity_offset` 843; `egg_offset` 3986; `attribute_factory_offset` 600).
- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.MineGuardianEntity extends net.minecraft.world.entity.monster.Monster`.
- Categoria/contratos: Monster (guardian de mina), IAnimatedEntity.
- Dimensões: 1.3 × 1.3 (fábrica `lambda$static$48`, `sized_offset` 17).
- Ovo: `alexscaves:spawn_egg_mine_guardian`.
- Atributos (registro 1.0.10): MOVEMENT_SPEED 0.25, MAX_HEALTH 20.0, ATTACK_DAMAGE 1.0.
- Artefato-alvo: alexscaves-1.0.10-neoforge+1.21.1.jar (CurseForge 1645389, arquivo 8856293; 75.279.314 B; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`).
- SHA-256 da classe: `8e4c5c1cb56c2ef149af7fa88e07fa0a0e1e00bafb702503ec17e41b32b90e1e` (1.1.3: `8e4c5c1cb56c2ef149af7fa88e07fa0a0e1e00bafb702503ec17e41b32b90e1e`, comparação `equal`).
- Path: `com/github/alexmodguy/alexscaves/server/entity/living/MineGuardianEntity.class`.
- Evidência: `EXACT-ENTITY-REGISTRY-1.0.10.json` (mine_guardian), `trace-batch4.txt`, `digest-batch4-batch4.txt.txt`.

## 2. Ativação, causalidade e condições

- Spawn: abyssal/mine refs (mine_guardian).
- Métodos-chave (digest): `createAttributes()`, `defineSynchedData()`, `registerGoals()`, `travel()`, `getHurtSound()`, `getMaxChainLength()`, `setMaxChainLength()`, `checkSpawnObstruction()`, `tick()`, `checkMineGuardianSpawnRules()`, `readAdditionalSaveData()`, `addAdditionalSaveData()`, `finalizeSpawn()`, `getMaxSpawnClusterSize()`, `canUse()`.
- Biomas/estruturas (refs):
- `mine_guardian | data/alexscaves/worldgen/structure/abyssal_ruins.json | {"type":"alexscaves:abyssal_ruins","biomes":"alexscaves:abyssal_chasm","step":"underground_structures","start_height":{"absolute":0},"use_expansion_hack":false,"spawn_overrides":{"monster":{"bounding_box":"piece","spawns":[{"type":"alexscaves:mine_guardian","maxCount":2,"minCount":1,"weight":20}]}}}`
- Evidência: `trace-batch4.txt`; `digest-batch4-batch4.txt.txt`.

## 3. Efeitos primários e secundários

- IA: fixa em âncora/mina, dispara laser/ataque como guardian; nada.
- Goals/IA (extraídos): `MineGuardianEntity$MeleeGoal`, `RandomLookAroundGoal`, `HurtByTargetGoal`.
- Animações (tokens): NÃO VERIFICADO.
- Sons (tokens): `ACSoundRegistry.MINE_GUARDIAN_DEATH`, `ACSoundRegistry.MINE_GUARDIAN_FLOP`, `ACSoundRegistry.MINE_GUARDIAN_HURT`, `ACSoundRegistry.MINE_GUARDIAN_IDLE`, `ACSoundRegistry.MINE_GUARDIAN_LAND_DEATH`, `ACSoundRegistry.MINE_GUARDIAN_LAND_HURT`, `ACSoundRegistry.MINE_GUARDIAN_LAND_IDLE`, `ACSoundRegistry.MINE_GUARDIAN_SCAN`.
- Evidência: `trace-batch4.txt`; `digest-batch4-batch4.txt.txt`.

## 4. Parâmetros e fórmulas

- Atributos: MAX_HEALTH 20, MOVEMENT_SPEED 0.25, ATTACK_DAMAGE 4. Dimensões 0.9x0.9.
- Synched data (nomes observados): ver digest (defineSynchedData/SynchedEntityData).
- NBT/chaves observadas (digest): `AnchorUUID`, `EyeClosed`, `MaxChainLength`, `ScanTime`.
- Loot/refs de entidade:
- `mine_guardian | data/alexscaves/loot_table/entities/mine_guardian.json | {"pools":[{"name":"mine_guardian","rolls":1,"entries":[{"type":"item","name":"alexscaves:depth_charge","weight":1,"functions":[{"function":"set_count","count":{"min":0,"max":2}},{"function":"minecraft:enchanted_count_increase","enchantment":"minecraft:looting","count":{"min":0,"max":1}}]}]}]}`
- Evidência: `trace-batch4.txt`; `digest-batch4-batch4.txt.txt`.

## 5. Grafo técnico

- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.MineGuardianEntity extends net.minecraft.world.entity.monster.Monster`.
- Paridade 1.1.3 (digest):
- `IDENTICAL 8e4c5c1cb56c2ef149af7fa88e07fa0a0e1e00bafb702503ec17e41b32b90e1e com/github/alexmodguy/alexscaves/server/entity/living/MineGuardianEntity.class`
- `IDENTICAL 6b58fb339b866add79f9ab8c14a2b925899b4f6e1684a420ef54d37fa3681920 com/github/alexmodguy/alexscaves/server/entity/living/MineGuardianEntity$MeleeGoal.class`
- Tags/entity_type refs:
- `mine_guardian | data/minecraft/tags/entity_type/aquatic.json | {"__comment":"Replaces an upstream LivingEntity#getMobType override. 1.20.5 deleted MobType and moved every behaviour it drove onto entity type tags; on 1.20.4 and below this file is inert, because nothing reads the tag and the Java override is still compiled in.","replace":false,"values":["alexscaves:deep_one","alexscaves:deep_one_knight","alexscaves:deep_one_mage","alexscaves:mine_guardian"]}`
- `mine_guardian | data/minecraft/tags/entity_type/can_breathe_under_water.json | {"__comment":"Mobs that do not drown. Until 1.20.1 these overrode LivingEntity#canBreatheUnderwater in code; 1.20.2 made that method final and reads this tag instead.","replace":false,"values":["alexscaves:deep_one","alexscaves:deep_one_knight","alexscaves:deep_one_mage","alexscaves:mine_guardian","alexscaves:tremorzilla"]}`
- `mine_guardian | data/minecraft/tags/entity_type/sensitive_to_impaling.json | {"__comment":"Replaces an upstream LivingEntity#getMobType override. 1.20.5 deleted MobType and moved every behaviour it drove onto entity type tags; on 1.20.4 and below this file is inert, because nothing reads the tag and the Java override is still compiled in.","replace":false,"values":["alexscaves:deep_one","alexscaves:deep_one_knight","alexscaves:deep_one_mage","alexscaves:mine_guardian"]}`

## 6. Autoria, estado e persistência

- Autoria: alexmodguy (Alex's Caves Continued), modid `alexscaves`.
- Estado: completo (Nível 2). Persistência/NBT conforme chaves observadas; comportamento runtime conforme digest/trace.

## 7. Interoperabilidade / perks

- Loot `mine_guardian`; tags aquatic/guardian-like.
- Avanços/refs:
- `mine_guardian | data/alexscaves/advancement/alexscaves/defeat_mine_guardian.json | {"display":{"icon":{"id":"alexscaves:depth_charge"},"title":{"translate":"advancements.alexscaves.defeat_mine_guardian.title"},"description":{"translate":"advancements.alexscaves.defeat_mine_guardian.desc"}},"parent":"alexscaves:alexscaves/discover_abyssal_ruins","criteria":{"killed":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"alexscaves:mine_guardian"}}}}}`
- Contrato estático observável; `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.

## 8. Validação e pendências

- Certificação estática Nível 2 concluída sobre artefato 1.0.10 (SHA-256 do artefato e da classe registrados).
- Fail-closed: `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION` preservado.
- Pendências: nenhuma material para Nível 2; QA física/hook mutador fora do escopo.
