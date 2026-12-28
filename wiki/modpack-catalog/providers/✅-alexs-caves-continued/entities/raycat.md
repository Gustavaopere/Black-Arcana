# Raycat

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático Nível 2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

- ID: `alexscaves:raycat` (registro de criaturas `entity_offset` 588; `egg_offset` 3806; `attribute_factory_offset` 390).
- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.RaycatEntity extends net.minecraft.world.entity.TamableAnimal implements com.github.alexmodguy.alexscaves.citadel.server.entity.IComandableMob`.
- Categoria/contratos: Animal (gato de radiação), tameable-like.
- Dimensões: 0.85 × 0.6 (fábrica `lambda$static$33`, `sized_offset` 17).
- Ovo: `alexscaves:spawn_egg_raycat`.
- Atributos (registro 1.0.10): MOVEMENT_SPEED 0.3, MAX_HEALTH 24.0, ATTACK_DAMAGE 1.0.
- Artefato-alvo: alexscaves-1.0.10-neoforge+1.21.1.jar (CurseForge 1645389, arquivo 8856293; 75.279.314 B; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`).
- SHA-256 da classe: `d66d00f7f353a7b0df873d1453a5fd23d9331280a1059e3c932d129edaff004e` (1.1.3: `d66d00f7f353a7b0df873d1453a5fd23d9331280a1059e3c932d129edaff004e`, comparação `equal`).
- Path: `com/github/alexmodguy/alexscaves/server/entity/living/RaycatEntity.class`.
- Evidência: `EXACT-ENTITY-REGISTRY-1.0.10.json` (raycat), `trace-batch5.txt`, `digest-batch5-batch5.txt.txt`.

## 2. Ativação, causalidade e condições

- Spawn: toxic_caves.
- Métodos-chave (digest): `registerGoals()`, `checkRaycatSpawnRules()`, `getMaxSpawnClusterSize()`, `defineSynchedData()`, `createAttributes()`, `tick()`, `addAdditionalSaveData()`, `readAdditionalSaveData()`, `mobInteract()`, `usePlayerItem()`, `getHurtSound()`.
- Biomas/estruturas (refs):
- `raycat | data/alexscaves/worldgen/biome/toxic_caves.json | ght":10}],"axolotls":[],"alexscaves:cave_creature":[{"type":"alexscaves:raycat","maxCount":1,"minCount":1,"weight":10}],"creature":[],"misc":[],"monster":[{"type":"alexs`
- Evidência: `trace-batch5.txt`; `digest-batch5-batch5.txt.txt`.

## 3. Efeitos primários e secundários

- IA: absorve radiação/irradiated, domesticável com radgill, foge/ataque conforme estado; sons RAYCAT_*.
- Goals/IA (extraídos): `FloatGoal`, `SitWhenOrderedToGoal`, `RaycatSitOnBlockGoal`, `LeapAtTargetGoal`, `OcelotAttackGoal`, `BreedGoal`, `WaterAvoidingRandomStrollGoal`, `LookAtPlayerGoal`, `RandomLookAroundGoal`.
- Animações (tokens): NÃO VERIFICADO.
- Sons (tokens): `ACSoundRegistry.RAYCAT_ABSORB`, `ACSoundRegistry.RAYCAT_EAT`, `ACSoundRegistry.RAYCAT_HURT`, `ACSoundRegistry.RAYCAT_IDLE`, `ACSoundRegistry.RAYCAT_TAME_IDLE`.
- Evidência: `trace-batch5.txt`; `digest-batch5-batch5.txt.txt`.

## 4. Parâmetros e fórmulas

- Atributos: MAX_HEALTH 24, MOVEMENT_SPEED 0.3, ATTACK_DAMAGE 2. Dimensões 0.9x1.25.
- Synched data (nomes observados): ver digest (defineSynchedData/SynchedEntityData).
- NBT/chaves observadas (digest): `Command`, `LayTime`.
- Loot/refs de entidade:
- `raycat | data/alexscaves/loot_table/entities/raycat.json | {"pools":[{"name":"raycat","rolls":1,"entries":[{"type":"item","name":"minecraft:bone","weight":1,"functions":[{"function":"set_count","count":{"min":0,"max":1}}]}]}]}`
- Evidência: `trace-batch5.txt`; `digest-batch5-batch5.txt.txt`.

## 5. Grafo técnico

- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.RaycatEntity extends net.minecraft.world.entity.TamableAnimal implements com.github.alexmodguy.alexscaves.citadel.server.entity.IComandableMob`.
- Paridade 1.1.3 (digest):
- `IDENTICAL d66d00f7f353a7b0df873d1453a5fd23d9331280a1059e3c932d129edaff004e com/github/alexmodguy/alexscaves/server/entity/living/RaycatEntity.class`
- `IDENTICAL 6cc2c5a4303bf31a0be54029513ae5bb203aa330d5042503879b9b8020af17e9 com/github/alexmodguy/alexscaves/server/entity/living/RaycatEntity$1.class`
- Tags/entity_type refs:
- `raycat | data/alexscaves/tags/entity_type/glowing_entities.json | {"__comment":"all non-player mobs that glow, used by hullbreaker.","values":["minecraft:glow_squid","minecraft:blaze","minecraft:blaze","minecraft:enderman","minecraft:allay","minecraft:magma_cube","minecraft:phantom","minecraft:warden","alexscaves:teletor","alexscaves:magnetron","alexscaves:boundroid","alexscaves:notor","alexscaves:nucleeper","alexscaves:radgill","alexscaves:raycat","alexscaves:gossamer_worm","alexscaves:tremorzilla"]}`
- `raycat | data/alexscaves/tags/entity_type/resists_acid.json | {"__comment":"all mobs that are immune to the effects of acid.","values":["minecraft:creeper","alexscaves:nucleeper","alexscaves:radgill","alexscaves:brainiac","alexscaves:raycat","alexscaves:tremorzilla"]}`
- `raycat | data/alexscaves/tags/entity_type/resists_radiation.json | {"__comment":"all mobs that are immune to the effects of the irradiated effect.","values":["alexscaves:nucleeper","alexscaves:radgill","alexscaves:brainiac","alexscaves:gammaroach","alexscaves:raycat","alexscaves:tremorzilla"]}`
- `raycat | data/minecraft/tags/entity_type/fall_damage_immune.json | {"__comment":"all mobs that dont take fall damage.","values":["alexscaves:teletor","alexscaves:boundroid","alexscaves:boundroid_winch","alexscaves:ferrouslime","alexscaves:notor","alexscaves:subterranodon","alexscaves:notor","alexscaves:raycat","alexscaves:gloomoth","alexscaves:vesper","alexscaves:luxtructosaurus","alexscaves:tremorzilla","alexscaves:gum_worm","alexscaves:gum_worm_segment"]}`
- `raycat | data/minecraft/tags/entity_type/ignores_poison_and_regen.json | {"__comment":"Replaces an upstream LivingEntity#getMobType override. 1.20.5 deleted MobType and moved every behaviour it drove onto entity type tags; on 1.20.4 and below this file is inert, because nothing reads the tag and the Java override is still compiled in.","replace":false,"values":["alexscaves:brainiac","alexscaves:luxtructosaurus","alexscaves:raycat"]}`
- `raycat | data/minecraft/tags/entity_type/inverted_healing_and_harm.json | {"__comment":"Replaces an upstream LivingEntity#getMobType override. 1.20.5 deleted MobType and moved every behaviour it drove onto entity type tags; on 1.20.4 and below this file is inert, because nothing reads the tag and the Java override is still compiled in.","replace":false,"values":["alexscaves:brainiac","alexscaves:luxtructosaurus","alexscaves:raycat"]}`
- `raycat | data/minecraft/tags/entity_type/sensitive_to_smite.json | {"__comment":"Replaces an upstream LivingEntity#getMobType override. 1.20.5 deleted MobType and moved every behaviour it drove onto entity type tags; on 1.20.4 and below this file is inert, because nothing reads the tag and the Java override is still compiled in.","replace":false,"values":["alexscaves:brainiac","alexscaves:luxtructosaurus","alexscaves:raycat"]}`
- `raycat | data/minecraft/tags/entity_type/undead.json | {"__comment":"Replaces an upstream LivingEntity#getMobType override. 1.20.5 deleted MobType and moved every behaviour it drove onto entity type tags; on 1.20.4 and below this file is inert, because nothing reads the tag and the Java override is still compiled in.","replace":false,"values":["alexscaves:brainiac","alexscaves:luxtructosaurus","alexscaves:raycat"]}`

## 6. Autoria, estado e persistência

- Autoria: alexmodguy (Alex's Caves Continued), modid `alexscaves`.
- Estado: completo (Nível 2). Persistência/NBT conforme chaves observadas; comportamento runtime conforme digest/trace.

## 7. Interoperabilidade / perks

- Loot `raycat`; tag resists_radiation; interação radgill/nuclear.
- Avanços/refs:
- `raycat | data/alexscaves/advancement/alexscaves/tame_raycat.json | {"display":{"icon":{"id":"alexscaves:radgill"},"title":{"translate":"advancements.alexscaves.tame_raycat.title"},"description":{"translate":"advancements.alexscaves.tame_raycat.desc"},"frame":"goal"},"parent":"alexscaves:alexscaves/radgill_bucket","criteria":{"killed":{"trigger":"minecraft:tame_animal","conditions":{"entity":{"type":"alexscaves:raycat"}}}}}`
- Contrato estático observável; `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.

## 8. Validação e pendências

- Certificação estática Nível 2 concluída sobre artefato 1.0.10 (SHA-256 do artefato e da classe registrados).
- Fail-closed: `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION` preservado.
- Pendências: nenhuma material para Nível 2; QA física/hook mutador fora do escopo.
