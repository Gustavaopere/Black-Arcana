# Teletor

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático Nível 2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

- ID: `alexscaves:teletor` (registro de criaturas `entity_offset` 78; `egg_offset` 3500; `attribute_factory_offset` 12).
- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.TeletorEntity extends net.minecraft.world.entity.monster.Monster`.
- Categoria/contratos: Monster (magnético flutuante), IAnimatedEntity.
- Dimensões: 0.99 × 1.99 (fábrica `lambda$static$3`, `sized_offset` 17).
- Ovo: `alexscaves:spawn_egg_teletor`.
- Atributos (registro 1.0.10): ATTACK_DAMAGE 2.0, FLYING_SPEED 1.0, MOVEMENT_SPEED 0.2, FOLLOW_RANGE 32.0, MAX_HEALTH 18.0.
- Artefato-alvo: alexscaves-1.0.10-neoforge+1.21.1.jar (CurseForge 1645389, arquivo 8856293; 75.279.314 B; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`).
- SHA-256 da classe: `fa8c02bb83b9f3e267d194bd83d0690e5668e3d414499bb357575ab2f88127f1` (1.1.3: `fa8c02bb83b9f3e267d194bd83d0690e5668e3d414499bb357575ab2f88127f1`, comparação `equal`).
- Path: `com/github/alexmodguy/alexscaves/server/entity/living/TeletorEntity.class`.
- Evidência: `EXACT-ENTITY-REGISTRY-1.0.10.json` (teletor), `trace-batch5.txt`, `digest-batch5-batch5.txt.txt`.

## 2. Ativação, causalidade e condições

- Spawn: magnetic_caves.
- Métodos-chave (digest): `defineSynchedData()`, `registerGoals()`, `readAdditionalSaveData()`, `addAdditionalSaveData()`, `createAttributes()`, `tick()`, `tickVisual()`, `hasTrail()`, `causeFallDamage()`, `checkFallDamage()`, `getTrailPosition()`, `finalizeSpawn()`, `getHurtSound()`, `canUse()`.
- Biomas/estruturas (refs):
- `teletor | data/alexscaves/worldgen/biome/magnetic_caves.json | s:magnetron","maxCount":1,"minCount":1,"weight":80},{"type":"alexscaves:teletor","maxCount":1,"minCount":1,"weight":225},{"type":"alexscaves:boundroid","maxCount":2,"minC`
- Evidência: `trace-batch5.txt`; `digest-batch5-batch5.txt.txt`.

## 3. Efeitos primários e secundários

- IA: levita, controla/lança armas de ferro próximas (magnetism), ataca players; sons TELETOR_*.
- Goals/IA (extraídos): `FloatGoal`, `TeletorEntity$MeleeGoal`, `RandomStrollGoal`, `LookAtPlayerGoal`, `RandomLookAroundGoal`, `HurtByTargetGoal`, `NearestAttackableTargetGoal`.
- Animações (tokens): NÃO VERIFICADO.
- Sons (tokens): `ACSoundRegistry.TELETOR_DEATH`, `ACSoundRegistry.TELETOR_FLOAT`, `ACSoundRegistry.TELETOR_HURT`, `ACSoundRegistry.TELETOR_IDLE`.
- Evidência: `trace-batch5.txt`; `digest-batch5-batch5.txt.txt`.

## 4. Parâmetros e fórmulas

- Atributos: MAX_HEALTH 18, MOVEMENT_SPEED 0.3, ATTACK_DAMAGE 2. Dimensões 0.9x2.1.
- Synched data (nomes observados): ver digest (defineSynchedData/SynchedEntityData).
- NBT/chaves observadas (digest): `WeaponUUID`.
- Loot/refs de entidade:
- `teletor | data/alexscaves/loot_table/entities/teletor.json | {"pools":[{"name":"teletor_neodymium_drops","rolls":1,"entries":[{"type":"item","name":"alexscaves:raw_azure_neodymium","weight":1,"functions":[{"function":"set_count","count":{"min":1,"max":2}},{"function":"minecraft:enchanted_count_increase","enchantment":"minecraft:looting","count":{"min":0,"max":1}}]},{"type":"item","name":"alexscaves:raw_scarlet_neodymium","weight":1,"functions":[{"function":"set_count","count":{"min":1,"max":2}},{"function":"minecraft:enchanted_count_increase","enchantment":"minecraft:looting","count":{"min":0,"max":1}}]}]},{"name":"teletor_core","rolls":1,"entries":[{"type":"item","name":"alexscaves:telecore","weight":1,"functions":[{"function":"set_count","count":{"min":0,"max":1}},{"function":"minecraft:enchanted_count_increase","enchantment":"minecraft:looting","count":{"min":0,"max":1}}]}]}]}`
- Evidência: `trace-batch5.txt`; `digest-batch5-batch5.txt.txt`.

## 5. Grafo técnico

- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.TeletorEntity extends net.minecraft.world.entity.monster.Monster`.
- Paridade 1.1.3 (digest):
- `IDENTICAL fa8c02bb83b9f3e267d194bd83d0690e5668e3d414499bb357575ab2f88127f1 com/github/alexmodguy/alexscaves/server/entity/living/TeletorEntity.class`
- `IDENTICAL c850717d399b937275c01a1f735b9b5ff447cd3b7de17859844bd63d1b43777c com/github/alexmodguy/alexscaves/server/entity/living/TeletorEntity$1.class`
- `IDENTICAL 95057561421ae735899366c3df721bbfb506aa7b834ea2ffa58b824b1e6b7fd3 com/github/alexmodguy/alexscaves/server/entity/living/TeletorEntity$MeleeGoal.class`
- `IDENTICAL cf7efd34386b158252291aaebdfff2777d43a77aee93243563f42ac189e0d6a0 com/github/alexmodguy/alexscaves/server/entity/living/TeletorEntity$MoveController.class`
- Tags/entity_type refs:
- `teletor | data/alexscaves/tags/entity_type/glowing_entities.json | {"__comment":"all non-player mobs that glow, used by hullbreaker.","values":["minecraft:glow_squid","minecraft:blaze","minecraft:blaze","minecraft:enderman","minecraft:allay","minecraft:magma_cube","minecraft:phantom","minecraft:warden","alexscaves:teletor","alexscaves:magnetron","alexscaves:boundroid","alexscaves:notor","alexscaves:nucleeper","alexscaves:radgill","alexscaves:raycat","alexscaves:gossamer_worm","alexscaves:tremorzilla"]}`
- `teletor | data/alexscaves/tags/entity_type/notor_ignores.json | {"__comment":"all mobs that notors will not scan with their beams.","values":["alexscaves:teletor","alexscaves:magnetron","alexscaves:boundroid","alexscaves:ferrouslime","alexscaves:notor"]}`
- `teletor | data/alexscaves/tags/entity_type/resists_magnets.json | {"__comment":"all non-player mobs that cannot be moved by magnets for any reason.","values":["alexscaves:teletor","alexscaves:notor"]}`
- `teletor | data/minecraft/tags/entity_type/fall_damage_immune.json | {"__comment":"all mobs that dont take fall damage.","values":["alexscaves:teletor","alexscaves:boundroid","alexscaves:boundroid_winch","alexscaves:ferrouslime","alexscaves:notor","alexscaves:subterranodon","alexscaves:notor","alexscaves:raycat","alexscaves:gloomoth","alexscaves:vesper","alexscaves:luxtructosaurus","alexscaves:tremorzilla","alexscaves:gum_worm","alexscaves:gum_worm_segment"]}`

## 6. Autoria, estado e persistência

- Autoria: alexmodguy (Alex's Caves Continued), modid `alexscaves`.
- Estado: completo (Nível 2). Persistência/NBT conforme chaves observadas; comportamento runtime conforme digest/trace.

## 7. Interoperabilidade / perks

- Loot `teletor`; tags magnetic/notor_ignores.
- Avanços/refs:
- (nenhum avanço específico no digest)
- Contrato estático observável; `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.

## 8. Validação e pendências

- Certificação estática Nível 2 concluída sobre artefato 1.0.10 (SHA-256 do artefato e da classe registrados).
- Fail-closed: `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION` preservado.
- Pendências: nenhuma material para Nível 2; QA física/hook mutador fora do escopo.
