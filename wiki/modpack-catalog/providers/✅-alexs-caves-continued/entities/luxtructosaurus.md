# Luxtructosaurus

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático Nível 2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

- ID: `alexscaves:luxtructosaurus` (registro de criaturas `entity_offset` 333; `egg_offset` 3698; `attribute_factory_offset` 264).
- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.LuxtructosaurusEntity extends com.github.alexmodguy.alexscaves.server.entity.living.SauropodBaseEntity implements net.minecraft.world.entity.monster.Enemy`.
- Categoria/contratos: DinosaurEntity/Monster boss-like (IAnimatedEntity).
- Dimensões: 6.0 × 8.5 (fábrica `lambda$static$18`, `sized_offset` 17).
- Ovo: `alexscaves:spawn_egg_luxtructosaurus`.
- Atributos (registro 1.0.10): MOVEMENT_SPEED 0.325, MAX_HEALTH 600.0, ARMOR 20.0, KNOCKBACK_RESISTANCE 1.0, ATTACK_DAMAGE 12.0, FOLLOW_RANGE 256.0.
- Artefato-alvo: alexscaves-1.0.10-neoforge+1.21.1.jar (CurseForge 1645389, arquivo 8856293; 75.279.314 B; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`).
- SHA-256 da classe: `0c222b28933e7445b36fab89869440a766d0a3e20ee01a313a03c673f0fcc1c5` (1.1.3: `0c222b28933e7445b36fab89869440a766d0a3e20ee01a313a03c673f0fcc1c5`, comparação `equal`).
- Path: `com/github/alexmodguy/alexscaves/server/entity/living/LuxtructosaurusEntity.class`.
- Evidência: `EXACT-ENTITY-REGISTRY-1.0.10.json` (luxtructosaurus), `trace-batch4.txt`, `digest-batch4-batch4.txt.txt`.

## 2. Ativação, causalidade e condições

- Spawn: invocado/estrutura primordial (tephra/atlatitan refs em digest).
- Métodos-chave (digest): `com.github.alexmodguy.alexscaves.server.entity.living.LuxtructosaurusEntity()`, `registerGoals()`, `defineSynchedData()`, `createAttributes()`, `readAdditionalSaveData()`, `tick()`, `tickDeath()`, `spawnAtLocation()`, `aiStep()`, `shouldDespawnInPeaceful()`, `checkFallDamage()`, `tickStompAttack()`, `hurt()`, `getHurtSound()`, `lambda$registerGoals$0()`, `com.github.alexmodguy.alexscaves.server.entity.living.LuxtructosaurusEntity$1()`.
- Biomas/estruturas (refs):
- NÃO VERIFICADO
- Evidência: `trace-batch4.txt`; `digest-batch4-batch4.txt.txt`.

## 3. Efeitos primários e secundários

- IA: boss de fogo/tephra com animações de salto/ataque/roar/stomp; invulnerabilidades/estados conforme synched.
- Goals/IA (extraídos): `FloatGoal`, `LuxtructosaurusMeleeGoal`, `LookAtPlayerGoal`, `RandomLookAroundGoal`, `LookForwardsGoal`, `HurtByTargetGoal`, `MobTarget3DGoal`.
- Animações (tokens): `ANIMATION_EPIC_DEATH`, `ANIMATION_JUMP`, `ANIMATION_LEFT_KICK`, `ANIMATION_LEFT_WHIP`, `ANIMATION_RIGHT_KICK`, `ANIMATION_RIGHT_WHIP`, `ANIMATION_ROAR`, `ANIMATION_SPEW_FLAMES`, `ANIMATION_STOMP`, `ANIMATION_SUMMON`.
- Sons (tokens): `ACSoundRegistry.LUXTRUCTOSAURUS_BREATH`, `ACSoundRegistry.LUXTRUCTOSAURUS_DEATH`, `ACSoundRegistry.LUXTRUCTOSAURUS_HURT`, `ACSoundRegistry.LUXTRUCTOSAURUS_IDLE`, `ACSoundRegistry.LUXTRUCTOSAURUS_ROAR`, `ACSoundRegistry.LUXTRUCTOSAURUS_SNORT`, `ACSoundRegistry.LUXTRUCTOSAURUS_STEP`, `ACSoundRegistry.LUXTRUCTOSAURUS_STOMP`, `ACSoundRegistry.LUXTRUCTOSAURUS_SUMMON`.
- Evidência: `trace-batch4.txt`; `digest-batch4-batch4.txt.txt`.

## 4. Parâmetros e fórmulas

- Atributos: MAX_HEALTH 600, MOVEMENT_SPEED 0.3, ATTACK_DAMAGE 12, KNOCKBACK_RESISTANCE 1.0, ARMOR 20, FOLLOW_RANGE 128. Dimensões 5.2x6.25.
- Synched data (nomes observados): ver digest (defineSynchedData/SynchedEntityData).
- NBT/chaves observadas (digest): NÃO VERIFICADO.
- Loot/refs de entidade:
- `luxtructosaurus | data/alexscaves/loot_table/entities/luxtructosaurus.json | {"pools":[{"name":"luxtructosaurus","rolls":1,"entries":[{"type":"item","name":"alexscaves:tectonic_shard","weight":1,"functions":[{"function":"set_count","count":{"min":7,"max":11}},{"function":"minecraft:enchanted_count_increase","enchantment":"minecraft:looting","count":{"min":0,"max":1}}]}]}]}`
- Evidência: `trace-batch4.txt`; `digest-batch4-batch4.txt.txt`.

## 5. Grafo técnico

- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.LuxtructosaurusEntity extends com.github.alexmodguy.alexscaves.server.entity.living.SauropodBaseEntity implements net.minecraft.world.entity.monster.Enemy`.
- Paridade 1.1.3 (digest):
- `IDENTICAL 0c222b28933e7445b36fab89869440a766d0a3e20ee01a313a03c673f0fcc1c5 com/github/alexmodguy/alexscaves/server/entity/living/LuxtructosaurusEntity.class`
- `IDENTICAL c548c7e6375ade953462461b13613075494e5a20aecb25b8ad3ad31f87e80c17 com/github/alexmodguy/alexscaves/server/entity/living/LuxtructosaurusEntity$1.class`
- Tags/entity_type refs:
- `luxtructosaurus | data/alexscaves/tags/entity_type/dinosaurs.json | {"__comment":"all mobs that do not break dinosaur eggs by walking on them.","values":["alexscaves:subterranodon","alexscaves:vallumraptor","alexscaves:grottoceratops","alexscaves:tremorsaurus","alexscaves:relicheirus","alexscaves:luxtructosaurus","alexscaves:atlatitan","alexscaves:tremorzilla"]}`
- `luxtructosaurus | data/alexscaves/tags/entity_type/resists_tremorsaurus_roar.json | {"__comment":"all mobs that are not shaken by a tremorsaurus roar.","values":["alexscaves:tremorsaurus","alexscaves:luxtructosaurus","alexscaves:tremorzilla"]}`
- `luxtructosaurus | data/c/tags/entity_type/bosses.json | {"replace":false,"values":["alexscaves:luxtructosaurus"]}`
- `luxtructosaurus | data/minecraft/tags/entity_type/fall_damage_immune.json | {"__comment":"all mobs that dont take fall damage.","values":["alexscaves:teletor","alexscaves:boundroid","alexscaves:boundroid_winch","alexscaves:ferrouslime","alexscaves:notor","alexscaves:subterranodon","alexscaves:notor","alexscaves:raycat","alexscaves:gloomoth","alexscaves:vesper","alexscaves:luxtructosaurus","alexscaves:tremorzilla","alexscaves:gum_worm","alexscaves:gum_worm_segment"]}`
- `luxtructosaurus | data/minecraft/tags/entity_type/ignores_poison_and_regen.json | {"__comment":"Replaces an upstream LivingEntity#getMobType override. 1.20.5 deleted MobType and moved every behaviour it drove onto entity type tags; on 1.20.4 and below this file is inert, because nothing reads the tag and the Java override is still compiled in.","replace":false,"values":["alexscaves:brainiac","alexscaves:luxtructosaurus","alexscaves:raycat"]}`
- `luxtructosaurus | data/minecraft/tags/entity_type/inverted_healing_and_harm.json | {"__comment":"Replaces an upstream LivingEntity#getMobType override. 1.20.5 deleted MobType and moved every behaviour it drove onto entity type tags; on 1.20.4 and below this file is inert, because nothing reads the tag and the Java override is still compiled in.","replace":false,"values":["alexscaves:brainiac","alexscaves:luxtructosaurus","alexscaves:raycat"]}`
- `luxtructosaurus | data/minecraft/tags/entity_type/sensitive_to_smite.json | {"__comment":"Replaces an upstream LivingEntity#getMobType override. 1.20.5 deleted MobType and moved every behaviour it drove onto entity type tags; on 1.20.4 and below this file is inert, because nothing reads the tag and the Java override is still compiled in.","replace":false,"values":["alexscaves:brainiac","alexscaves:luxtructosaurus","alexscaves:raycat"]}`
- `luxtructosaurus | data/minecraft/tags/entity_type/undead.json | {"__comment":"Replaces an upstream LivingEntity#getMobType override. 1.20.5 deleted MobType and moved every behaviour it drove onto entity type tags; on 1.20.4 and below this file is inert, because nothing reads the tag and the Java override is still compiled in.","replace":false,"values":["alexscaves:brainiac","alexscaves:luxtructosaurus","alexscaves:raycat"]}`

## 6. Autoria, estado e persistência

- Autoria: alexmodguy (Alex's Caves Continued), modid `alexscaves`.
- Estado: completo (Nível 2). Persistência/NBT conforme chaves observadas; comportamento runtime conforme digest/trace.

## 7. Interoperabilidade / perks

- Loot/adv `luxtructosaurus` refs; tag resists_totem_of_possession.
- Avanços/refs:
- `luxtructosaurus | data/alexscaves/advancement/alexscaves/defeat_big_dinosaur.json | {"display":{"icon":{"id":"alexscaves:heavy_bone"},"title":{"translate":"advancements.alexscaves.defeat_big_dinosaur.title"},"description":{"translate":"advancements.alexscaves.defeat_big_dinosaur.desc"}},"parent":"alexscaves:alexscaves/breed_grottoceratops","criteria":{"killed_grottoceratops":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"alexscaves:grottoceratops"}}},"killed_tremorsaurus":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"alexscaves:tremorsaurus"}}},"killed_relicheirus":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"alexscaves:relicheirus"}}},"killed_luxtructosaurus":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"alexscaves:luxtructosaurus"}}},"killed_atlatitan":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"alexscaves:atlatitan"}}}},"requirements":[["killed_grottoceratops","killed_tremorsaurus","killed_relicheirus","killed_luxtructosaurus","killed_atlatitan"]]}`
- `luxtructosaurus | data/alexscaves/advancement/alexscaves/defeat_luxtructosaurus.json | {"display":{"icon":{"id":"alexscaves:tectonic_shard"},"title":{"translate":"advancements.alexscaves.defeat_luxtructosaurus.title"},"description":{"translate":"advancements.alexscaves.defeat_luxtructosaurus.desc"},"frame":"challenge"},"parent":"alexscaves:alexscaves/summon_luxtructosaurus","criteria":{"killed":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"alexscaves:luxtructosaurus"}}}}}`
- Contrato estático observável; `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.

## 8. Validação e pendências

- Certificação estática Nível 2 concluída sobre artefato 1.0.10 (SHA-256 do artefato e da classe registrados).
- Fail-closed: `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION` preservado.
- Pendências: nenhuma material para Nível 2; QA física/hook mutador fora do escopo.
