# Gloomoth

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático Nível 2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

- ID: `alexscaves:gloomoth` (registro de criaturas `entity_offset` 945; `egg_offset` 4004; `attribute_factory_offset` 621).
- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.GloomothEntity extends net.minecraft.world.entity.PathfinderMob implements com.github.alexmodguy.alexscaves.server.entity.util.UnderzealotSacrifice,com.github.alexmodguy.alexscaves.server.entity.util.CullingBoundsEntity`.
- Categoria/contratos: MONSTER (IAnimatedEntity, IFlutterer, IDefendsBlocks, TargetsDroppedItems).
- Dimensões: 0.99 × 0.99 (fábrica `lambda$static$54`, `sized_offset` 17).
- Ovo: `alexscaves:spawn_egg_gloomoth`.
- Atributos (registro 1.0.10): MOVEMENT_SPEED 0.2, MAX_HEALTH 4.0.
- Artefato-alvo: alexscaves-1.0.10-neoforge+1.21.1.jar (CurseForge 1645389, arquivo 8856293; 75.279.314 B; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`).
- SHA-256 da classe: `d8dd4c8df00690fa671ab3373c2fc17b1f28cd753a284b09172e300515559a54` (1.1.3: `d8dd4c8df00690fa671ab3373c2fc17b1f28cd753a284b09172e300515559a54`, comparação `equal`).
- Path: `com/github/alexmodguy/alexscaves/server/entity/living/GloomothEntity.class`.
- Evidência: `EXACT-ENTITY-REGISTRY-1.0.10.json` (gloomoth), `trace-batch3.txt`, `digest-batch3-batch3.txt.txt`.

## 2. Ativação, causalidade e condições

- Spawn: `checkGloomothSpawnRules` (Monster rules + luz 0–7 ou Y <= -11). Mantém `isFromAlembic` (spawn alembic/guano pile).
- Métodos-chave (digest): `defineSynchedData()`, `registerGoals()`, `createAttributes()`, `tick()`, `tickRotation()`, `causeFallDamage()`, `checkFallDamage()`, `canMonsterSpawnInLight()`, `checkGloomothSpawnRules()`, `finalizeSpawn()`, `getHurtSound()`.
- Biomas/estruturas (refs):
- `gloomoth | data/alexscaves/worldgen/biome/forlorn_hollows.json | ":0.25,"energy_budget":0.1}},"spawners":{"ambient":[{"type":"alexscaves:gloomoth","maxCount":4,"minCount":4,"weight":20},{"type":"minecraft:bat","maxCount":8,"minCount":8,`
- Evidência: `trace-batch3.txt`; `digest-batch3-batch3.txt.txt`.

## 3. Efeitos primários e secundários

- IA: voo (`IFlutterer`, navigator de voo), defende blocos (`defendBlock` toca `GLOOMOTH_HURT` e `screechAt`), come itens da tag `GLOOMOTH_EATS` (`MobTargetItemGoal`, `onGetItem`, cooldown/lastItemUUID), animações FLAP/EAT; interage com luz/guano conforme refs.
- Goals/IA (extraídos): `FloatGoal`, `GloomothFleeMothBallsGoal`, `GloomothFindLightGoal`, `GloomothFlightGoal`.
- Animações (tokens): NÃO VERIFICADO.
- Sons (tokens): `ACSoundRegistry.GLOOMOTH_DEATH`, `ACSoundRegistry.GLOOMOTH_FLAP`, `ACSoundRegistry.GLOOMOTH_HURT`, `ACSoundRegistry.WATCHER_SPAWN`.
- Evidência: `trace-batch3.txt`; `digest-batch3-batch3.txt.txt`.

## 4. Parâmetros e fórmulas

- NBT: `FromAlembic`. Synched/estado de voo/comida conforme digest. Sons GLOOMOTH_*.
- Synched data (nomes observados): ver digest (defineSynchedData/SynchedEntityData).
- NBT/chaves observadas (digest): NÃO VERIFICADO.
- Loot/refs de entidade:
- `gloomoth | data/alexscaves/loot_table/entities/gloomoth.json | {"pools":[{"name":"gloomoth","rolls":1,"entries":[{"type":"item","name":"alexscaves:moth_dust","weight":1,"functions":[{"function":"set_count","count":{"min":0,"max":2}},{"function":"minecraft:enchanted_count_increase","enchantment":"minecraft:looting","count":{"min":0,"max":2}}]}]}]}`
- Evidência: `trace-batch3.txt`; `digest-batch3-batch3.txt.txt`.

## 5. Grafo técnico

- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.GloomothEntity extends net.minecraft.world.entity.PathfinderMob implements com.github.alexmodguy.alexscaves.server.entity.util.UnderzealotSacrifice,com.github.alexmodguy.alexscaves.server.entity.util.CullingBoundsEntity`.
- Paridade 1.1.3 (digest):
- `IDENTICAL d8dd4c8df00690fa671ab3373c2fc17b1f28cd753a284b09172e300515559a54 com/github/alexmodguy/alexscaves/server/entity/living/GloomothEntity.class`
- `IDENTICAL ddb05dfea8147d355fdca28283da123b42a39b740f1eeef6b341e1c77f62aeb5 com/github/alexmodguy/alexscaves/server/entity/living/GloomothEntity$1.class`
- `IDENTICAL dd6f9d2d904f9a3ac8de8776a8b8b3ce691663e5af83c97a92c4895868d82eb7 com/github/alexmodguy/alexscaves/server/entity/living/GloomothEntity$FlightMoveHelper.class`
- Tags/entity_type refs:
- `gloomoth | data/minecraft/tags/entity_type/arthropod.json | {"__comment":"Replaces an upstream LivingEntity#getMobType override. 1.20.5 deleted MobType and moved every behaviour it drove onto entity type tags; on 1.20.4 and below this file is inert, because nothing reads the tag and the Java override is still compiled in.","replace":false,"values":["alexscaves:gammaroach","alexscaves:gloomoth","alexscaves:trilocaris"]}`
- `gloomoth | data/minecraft/tags/entity_type/fall_damage_immune.json | {"__comment":"all mobs that dont take fall damage.","values":["alexscaves:teletor","alexscaves:boundroid","alexscaves:boundroid_winch","alexscaves:ferrouslime","alexscaves:notor","alexscaves:subterranodon","alexscaves:notor","alexscaves:raycat","alexscaves:gloomoth","alexscaves:vesper","alexscaves:luxtructosaurus","alexscaves:tremorzilla","alexscaves:gum_worm","alexscaves:gum_worm_segment"]}`
- `gloomoth | data/minecraft/tags/entity_type/sensitive_to_bane_of_arthropods.json | {"__comment":"Replaces an upstream LivingEntity#getMobType override. 1.20.5 deleted MobType and moved every behaviour it drove onto entity type tags; on 1.20.4 and below this file is inert, because nothing reads the tag and the Java override is still compiled in.","replace":false,"values":["alexscaves:gammaroach","alexscaves:gloomoth","alexscaves:trilocaris"]}`

## 6. Autoria, estado e persistência

- Autoria: alexmodguy (Alex's Caves Continued), modid `alexscaves`.
- Estado: completo (Nível 2). Persistência/NBT conforme chaves observadas; comportamento runtime conforme digest/trace.

## 7. Interoperabilidade / perks

- Tags: `gloomoth_eats`, `moth_dust_enrages`; bioma forlorn_hollows; loot gloomoth.
- Avanços/refs:
- `gloomoth | data/alexscaves/advancement/alexscaves/defeat_gloomoth.json | {"display":{"icon":{"id":"alexscaves:icon_item","components":{"minecraft:custom_data":{"IconLocation":"alexscaves:textures/misc/advancement/icon/defeat_gloomoth.png"}}},"title":{"translate":"advancements.alexscaves.defeat_gloomoth.title"},"description":{"translate":"advancements.alexscaves.defeat_gloomoth.desc"}},"parent":"alexscaves:alexscaves/guano","criteria":{"killed":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"alexscaves:gloomoth"}}}}}`
- Contrato estático observável; `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.

## 8. Validação e pendências

- Certificação estática Nível 2 concluída sobre artefato 1.0.10 (SHA-256 do artefato e da classe registrados).
- Fail-closed: `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION` preservado.
- Pendências: nenhuma material para Nível 2; QA física/hook mutador fora do escopo.
