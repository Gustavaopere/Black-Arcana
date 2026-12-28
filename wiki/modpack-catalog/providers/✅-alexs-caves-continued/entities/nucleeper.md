# Nucleeper

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático Nível 2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

- ID: `alexscaves:nucleeper` (registro de criaturas `entity_offset` 503; `egg_offset` 3734; `attribute_factory_offset` 306).
- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.NucleeperEntity extends net.minecraft.world.entity.monster.Monster implements com.github.alexmodguy.alexscaves.server.entity.util.ActivatesSirens,net.minecraft.world.entity.PowerableMob`.
- Categoria/contratos: Monster (creeper nuclear), IAnimatedEntity.
- Dimensões: 0.98 × 3.95 (fábrica `lambda$static$28`, `sized_offset` 17).
- Ovo: `alexscaves:spawn_egg_nucleeper`.
- Atributos (registro 1.0.10): MOVEMENT_SPEED 0.2, MAX_HEALTH 40.0, ARMOR 4.0.
- Artefato-alvo: alexscaves-1.0.10-neoforge+1.21.1.jar (CurseForge 1645389, arquivo 8856293; 75.279.314 B; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`).
- SHA-256 da classe: `5c25275ba23c5760ca4c63ddaeff3a0b8ca48a3c4cc7dfa5de999887c7d4beb2` (1.1.3: `5c25275ba23c5760ca4c63ddaeff3a0b8ca48a3c4cc7dfa5de999887c7d4beb2`, comparação `equal`).
- Path: `com/github/alexmodguy/alexscaves/server/entity/living/NucleeperEntity.class`.
- Evidência: `EXACT-ENTITY-REGISTRY-1.0.10.json` (nucleeper), `trace-batch4.txt`, `digest-batch4-batch4.txt.txt`.

## 2. Ativação, causalidade e condições

- Spawn: toxic_caves.
- Métodos-chave (digest): `registerGoals()`, `createAttributes()`, `defineSynchedData()`, `addAdditionalSaveData()`, `readAdditionalSaveData()`, `mobInteract()`, `tick()`, `getHurtSound()`, `canUse()`.
- Biomas/estruturas (refs):
- `nucleeper | data/alexscaves/worldgen/biome/toxic_caves.json | s:brainiac","maxCount":2,"minCount":1,"weight":160},{"type":"alexscaves:nucleeper","maxCount":1,"minCount":1,"weight":45},{"type":"minecraft:spider","maxCount":4,"minCount"`
- Evidência: `trace-batch4.txt`; `digest-batch4-batch4.txt.txt`.

## 3. Efeitos primários e secundários

- IA: aproxima e explode com efeito irradiado/área; pode ser carregado/defused conforme estado; sons NUCLEEPER_*.
- Goals/IA (extraídos): `FloatGoal`, `NucleeperEntity$MeleeGoal`, `RandomStrollGoal`, `LookAtPlayerGoal`, `RandomLookAroundGoal`, `HurtByTargetGoal`, `NearestAttackableTargetGoal`.
- Animações (tokens): NÃO VERIFICADO.
- Sons (tokens): `ACSoundRegistry.NUCLEEPER_DEATH`, `ACSoundRegistry.NUCLEEPER_HURT`, `ACSoundRegistry.NUCLEEPER_IDLE`, `ACSoundRegistry.NUCLEEPER_STEP`.
- Evidência: `trace-batch4.txt`; `digest-batch4-batch4.txt.txt`.

## 4. Parâmetros e fórmulas

- Atributos: MAX_HEALTH 40, MOVEMENT_SPEED 0.3. Dimensões 0.9x2.75.
- Synched data (nomes observados): ver digest (defineSynchedData/SynchedEntityData).
- NBT/chaves observadas (digest): `Charged`, `CloseTime`.
- Loot/refs de entidade:
- `nucleeper | data/alexscaves/loot_table/entities/nucleeper.json | {"pools":[{"name":"nucleeper_core","rolls":1,"entries":[{"type":"item","name":"alexscaves:fissile_core","weight":1,"functions":[{"function":"set_count","count":{"min":0,"max":1}},{"function":"minecraft:enchanted_count_increase","enchantment":"minecraft:looting","count":{"min":0,"max":1}}]}]},{"name":"nucleeper_gunpowder","rolls":1,"entries":[{"type":"item","name":"minecraft:gunpowder","weight":1,"functions":[{"function":"set_count","count":{"min":0,"max":2}},{"function":"minecraft:enchanted_count_increase","enchantment":"minecraft:looting","count":{"min":0,"max":1}}]}]}]}`
- Evidência: `trace-batch4.txt`; `digest-batch4-batch4.txt.txt`.

## 5. Grafo técnico

- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.NucleeperEntity extends net.minecraft.world.entity.monster.Monster implements com.github.alexmodguy.alexscaves.server.entity.util.ActivatesSirens,net.minecraft.world.entity.PowerableMob`.
- Paridade 1.1.3 (digest):
- `IDENTICAL 5c25275ba23c5760ca4c63ddaeff3a0b8ca48a3c4cc7dfa5de999887c7d4beb2 com/github/alexmodguy/alexscaves/server/entity/living/NucleeperEntity.class`
- `IDENTICAL 2aea2520821dceaa5948bfeb916833e279fb13ad304d9247ebcc3c147d5bebf6 com/github/alexmodguy/alexscaves/server/entity/living/NucleeperEntity$1.class`
- `IDENTICAL 5229062ab0442774c040bfa0b07aa73a1fe52671a27e285ef6e0e05b683ac5db com/github/alexmodguy/alexscaves/server/entity/living/NucleeperEntity$MeleeGoal.class`
- Tags/entity_type refs:
- `nucleeper | data/alexscaves/tags/entity_type/ferromagnetic_entities.json | {"__comment":"all non-player mobs made out of magnetic materials.","values":["minecraft:iron_golem","minecraft:chest_minecart","minecraft:command_block_minecart","minecraft:furnace_minecart","minecraft:hopper_minecart","minecraft:minecart","minecraft:spawner_minecart","minecraft:tnt_minecart","alexscaves:nucleeper"]}`
- `nucleeper | data/alexscaves/tags/entity_type/glowing_entities.json | {"__comment":"all non-player mobs that glow, used by hullbreaker.","values":["minecraft:glow_squid","minecraft:blaze","minecraft:blaze","minecraft:enderman","minecraft:allay","minecraft:magma_cube","minecraft:phantom","minecraft:warden","alexscaves:teletor","alexscaves:magnetron","alexscaves:boundroid","alexscaves:notor","alexscaves:nucleeper","alexscaves:radgill","alexscaves:raycat","alexscaves:gossamer_worm","alexscaves:tremorzilla"]}`
- `nucleeper | data/alexscaves/tags/entity_type/resists_acid.json | {"__comment":"all mobs that are immune to the effects of acid.","values":["minecraft:creeper","alexscaves:nucleeper","alexscaves:radgill","alexscaves:brainiac","alexscaves:raycat","alexscaves:tremorzilla"]}`
- `nucleeper | data/alexscaves/tags/entity_type/resists_radiation.json | {"__comment":"all mobs that are immune to the effects of the irradiated effect.","values":["alexscaves:nucleeper","alexscaves:radgill","alexscaves:brainiac","alexscaves:gammaroach","alexscaves:raycat","alexscaves:tremorzilla"]}`
- `nucleeper | data/c/tags/entity_type/creepers.json | {"replace":false,"values":["alexscaves:nucleeper","alexscaves:gumbeeper"]}`

## 6. Autoria, estado e persistência

- Autoria: alexmodguy (Alex's Caves Continued), modid `alexscaves`.
- Estado: completo (Nível 2). Persistência/NBT conforme chaves observadas; comportamento runtime conforme digest/trace.

## 7. Interoperabilidade / perks

- Loot `nucleeper`; tag resists_radiation; refs irradiated.
- Avanços/refs:
- `nucleeper | data/alexscaves/advancement/alexscaves/defeat_nucleeper.json | {"display":{"icon":{"id":"alexscaves:icon_item","components":{"minecraft:custom_data":{"IconLocation":"alexscaves:textures/misc/advancement/icon/defeat_nucleeper.png"}}},"title":{"translate":"advancements.alexscaves.defeat_nucleeper.title"},"description":{"translate":"advancements.alexscaves.defeat_nucleeper.desc"}},"parent":"alexscaves:alexscaves/uranium","criteria":{"killed":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"alexscaves:nucleeper"}}}}}`
- Contrato estático observável; `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.

## 8. Validação e pendências

- Certificação estática Nível 2 concluída sobre artefato 1.0.10 (SHA-256 do artefato e da classe registrados).
- Fail-closed: `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION` preservado.
- Pendências: nenhuma material para Nível 2; QA física/hook mutador fora do escopo.
