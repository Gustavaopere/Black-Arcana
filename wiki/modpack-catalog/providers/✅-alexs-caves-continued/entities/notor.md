# Notor

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático Nível 2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

- ID: `alexscaves:notor` (registro de criaturas `entity_offset` 180; `egg_offset` 3572; `attribute_factory_offset` 117).
- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.NotorEntity extends net.minecraft.world.entity.PathfinderMob`.
- Categoria/contratos: Monster voador (scanner), IAnimatedEntity, IFlutterer.
- Dimensões: 0.5 × 0.65 (fábrica `lambda$static$9`, `sized_offset` 17).
- Ovo: `alexscaves:spawn_egg_notor`.
- Atributos (registro 1.0.10): MOVEMENT_SPEED 0.15, MAX_HEALTH 6.0.
- Artefato-alvo: alexscaves-1.0.10-neoforge+1.21.1.jar (CurseForge 1645389, arquivo 8856293; 75.279.314 B; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`).
- SHA-256 da classe: `ebe2a16320a0edeaba6bc4d63b5aaef1b24827b0512d7d7f30006d31859c01e5` (1.1.3: `ebe2a16320a0edeaba6bc4d63b5aaef1b24827b0512d7d7f30006d31859c01e5`, comparação `equal`).
- Path: `com/github/alexmodguy/alexscaves/server/entity/living/NotorEntity.class`.
- Evidência: `EXACT-ENTITY-REGISTRY-1.0.10.json` (notor), `trace-batch4.txt`, `digest-batch4-batch4.txt.txt`.

## 2. Ativação, causalidade e condições

- Spawn: magnetic_caves.
- Métodos-chave (digest): `registerGoals()`, `createAttributes()`, `defineSynchedData()`, `checkNotorSpawnRules()`, `tick()`, `checkFallDamage()`, `addAdditionalSaveData()`, `readAdditionalSaveData()`, `getHurtSound()`.
- Biomas/estruturas (refs):
- `notor | data/alexscaves/worldgen/biome/magnetic_caves.json | e":1.0,"energy_budget":0.1}},"spawners":{"ambient":[{"type":"alexscaves:notor","maxCount":4,"minCount":1,"weight":20},{"type":"minecraft:bat","maxCount":8,"minCount":8,`
- Evidência: `trace-batch4.txt`; `digest-batch4-batch4.txt.txt`.

## 3. Efeitos primários e secundários

- IA: scaneia entidades próximas (NotorEntity behavior), reporta/mostra holograma; foge se atacado; sons NOTOR_*.
- Goals/IA (extraídos): `FloatGoal`, `NotorHologramGoal`, `NotorScanGoal`, `NotorFlightGoal`.
- Animações (tokens): NÃO VERIFICADO.
- Sons (tokens): `ACSoundRegistry.HOLOGRAM_STOP`, `ACSoundRegistry.NOTOR_DEATH`, `ACSoundRegistry.NOTOR_FLYING`, `ACSoundRegistry.NOTOR_HURT`, `ACSoundRegistry.NOTOR_IDLE`.
- Evidência: `trace-batch4.txt`; `digest-batch4-batch4.txt.txt`.

## 4. Parâmetros e fórmulas

- Atributos: MAX_HEALTH 6, MOVEMENT_SPEED 0.3. Dimensões 0.875x1.3.
- Synched data (nomes observados): ver digest (defineSynchedData/SynchedEntityData).
- NBT/chaves observadas (digest): `HologramUUID`, `ShowingHologram`, `StopScanningTime`.
- Loot/refs de entidade:
- `notor | data/alexscaves/loot_table/entities/notor.json | {"pools":[{"name":"notor","rolls":1,"entries":[{"type":"item","name":"alexscaves:notor_gizmo","weight":1,"functions":[{"function":"set_count","count":{"min":0,"max":1}},{"function":"minecraft:enchanted_count_increase","enchantment":"minecraft:looting","count":{"min":0,"max":1}}]}]}]}`
- Evidência: `trace-batch4.txt`; `digest-batch4-batch4.txt.txt`.

## 5. Grafo técnico

- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.NotorEntity extends net.minecraft.world.entity.PathfinderMob`.
- Paridade 1.1.3 (digest):
- `IDENTICAL ebe2a16320a0edeaba6bc4d63b5aaef1b24827b0512d7d7f30006d31859c01e5 com/github/alexmodguy/alexscaves/server/entity/living/NotorEntity.class`
- `IDENTICAL c0845622f03dae0a2dcb94a7462cb971b712b63bf1fc4bcaf15dce864567c244 com/github/alexmodguy/alexscaves/server/entity/living/NotorEntity$1.class`
- `IDENTICAL 60049ea22b01efb2ea553a6801e700d09375a0774034e6634a8427f99d990063 com/github/alexmodguy/alexscaves/server/entity/living/NotorEntity$FlightMoveHelper.class`
- Tags/entity_type refs:
- `notor | data/alexscaves/tags/entity_type/glowing_entities.json | {"__comment":"all non-player mobs that glow, used by hullbreaker.","values":["minecraft:glow_squid","minecraft:blaze","minecraft:blaze","minecraft:enderman","minecraft:allay","minecraft:magma_cube","minecraft:phantom","minecraft:warden","alexscaves:teletor","alexscaves:magnetron","alexscaves:boundroid","alexscaves:notor","alexscaves:nucleeper","alexscaves:radgill","alexscaves:raycat","alexscaves:gossamer_worm","alexscaves:tremorzilla"]}`
- `notor | data/alexscaves/tags/entity_type/notor_ignores.json | {"__comment":"all mobs that notors will not scan with their beams.","values":["alexscaves:teletor","alexscaves:magnetron","alexscaves:boundroid","alexscaves:ferrouslime","alexscaves:notor"]}`
- `notor | data/alexscaves/tags/entity_type/resists_magnets.json | {"__comment":"all non-player mobs that cannot be moved by magnets for any reason.","values":["alexscaves:teletor","alexscaves:notor"]}`
- `notor | data/minecraft/tags/entity_type/fall_damage_immune.json | {"__comment":"all mobs that dont take fall damage.","values":["alexscaves:teletor","alexscaves:boundroid","alexscaves:boundroid_winch","alexscaves:ferrouslime","alexscaves:notor","alexscaves:subterranodon","alexscaves:notor","alexscaves:raycat","alexscaves:gloomoth","alexscaves:vesper","alexscaves:luxtructosaurus","alexscaves:tremorzilla","alexscaves:gum_worm","alexscaves:gum_worm_segment"]}`

## 6. Autoria, estado e persistência

- Autoria: alexmodguy (Alex's Caves Continued), modid `alexscaves`.
- Estado: completo (Nível 2). Persistência/NBT conforme chaves observadas; comportamento runtime conforme digest/trace.

## 7. Interoperabilidade / perks

- Loot `notor`; tag notor_ignores alvo; refs holocorder.
- Avanços/refs:
- `notor | data/alexscaves/advancement/alexscaves/defeat_notor.json | {"display":{"icon":{"id":"alexscaves:notor_gizmo"},"title":{"translate":"advancements.alexscaves.defeat_notor.title"},"description":{"translate":"advancements.alexscaves.defeat_notor.desc"}},"parent":"alexscaves:alexscaves/discover_magnetic_caves","criteria":{"killed":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"alexscaves:notor"}}}}}`
- Contrato estático observável; `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.

## 8. Validação e pendências

- Certificação estática Nível 2 concluída sobre artefato 1.0.10 (SHA-256 do artefato e da classe registrados).
- Fail-closed: `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION` preservado.
- Pendências: nenhuma material para Nível 2; QA física/hook mutador fora do escopo.
