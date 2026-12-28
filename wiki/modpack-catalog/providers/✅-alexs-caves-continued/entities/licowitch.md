# Licowitch

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático Nível 2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

- ID: `alexscaves:licowitch` (registro de criaturas `entity_offset` 1285; `egg_offset` 4236; `attribute_factory_offset` 894).
- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.LicowitchEntity extends net.minecraft.world.entity.monster.Monster implements com.github.alexmodguy.alexscaves.citadel.animation.IAnimatedEntity`.
- Categoria/contratos: Monster (bruxa candy), IAnimatedEntity.
- Dimensões: 0.8 × 1.9 (fábrica `lambda$static$74`, `sized_offset` 17).
- Ovo: `alexscaves:spawn_egg_licowitch`.
- Atributos (registro 1.0.10): MOVEMENT_SPEED 0.25, MAX_HEALTH 40.0, ATTACK_DAMAGE 3.0, FOLLOW_RANGE 48.0.
- Artefato-alvo: alexscaves-1.0.10-neoforge+1.21.1.jar (CurseForge 1645389, arquivo 8856293; 75.279.314 B; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`).
- SHA-256 da classe: `1494f33375c1a97ecd9681b2990f77a7723a3c238ea3ad240b69bf1da7516123` (1.1.3: `1494f33375c1a97ecd9681b2990f77a7723a3c238ea3ad240b69bf1da7516123`, comparação `equal`).
- Path: `com/github/alexmodguy/alexscaves/server/entity/living/LicowitchEntity.class`.
- Evidência: `EXACT-ENTITY-REGISTRY-1.0.10.json` (licowitch), `trace-batch4.txt`, `digest-batch4-batch4.txt.txt`.

## 2. Ativação, causalidade e condições

- Spawn: estrutura/licowitch tower/candy_cavity (refs structure/adv).
- Métodos-chave (digest): `createAttributes()`, `checkLicowitchSpawnRules()`, `isWithinTowerSpawnBounds()`, `registerGoals()`, `defineSynchedData()`, `tick()`, `tickPossessedEntity()`, `addAdditionalSaveData()`, `readAdditionalSaveData()`, `getAnimationTick()`, `setAnimationTick()`, `getAnimation()`, `setAnimation()`, `getAnimations()`, `travel()`, `getHurtSound()`, `canUse()`, `canContinueToUse()`.
- Biomas/estruturas (refs):
- `licowitch | data/alexscaves/worldgen/structure/licowitch_tower.json | {"type":"alexscaves:licowitch_tower","biomes":"alexscaves:candy_cavity","step":"underground_structures","start_height":{"absolute":0},"use_expansion_hack":false,"spawn_overrides":{"monster":{"bounding_box":"piece","spawns":[{"type":"alexscaves:licowitch","maxCount":1,"minCount":1,"weight":70},{"type":"minecraft:witch","maxCount":1,"minCount":1,"weight":30}]}}}`
- Evidência: `trace-batch4.txt`; `digest-batch4-batch4.txt.txt`.

## 3. Efeitos primários e secundários

- IA: lança feitiços/ataques à distância, invoca/possui gingerbread men (refs POSSESSOR), usa poções; animações LICOWITCH_*.
- Goals/IA (extraídos): `FloatGoal`, `LicowitchAttackGoal`, `LicowitchUseCrucibleGoal`, `LicowitchEntity$RandomlyTeleportGoal`, `RandomStrollGoal`, `LookAtPlayerGoal`, `RandomLookAroundGoal`, `HurtByTargetGoal`, `NearestAttackableTargetGoal`.
- Animações (tokens): `ANIMATION_EAT`, `ANIMATION_SPELL_0`, `ANIMATION_SPELL_1`, `ANIMATION_SWING_LEFT`, `ANIMATION_SWING_RIGHT`.
- Sons (tokens): `ACSoundRegistry.LICOWITCH_CELEBRATE`, `ACSoundRegistry.LICOWITCH_DEATH`, `ACSoundRegistry.LICOWITCH_HURT`, `ACSoundRegistry.LICOWITCH_IDLE`.
- Evidência: `trace-batch4.txt`; `digest-batch4-batch4.txt.txt`.

## 4. Parâmetros e fórmulas

- Atributos: MAX_HEALTH 40, MOVEMENT_SPEED 0.25, ATTACK_DAMAGE 3. Dimensões 0.9x2.2.
- Synched data (nomes observados): ver digest (defineSynchedData/SynchedEntityData).
- NBT/chaves observadas (digest): `CrucibleX`, `CrucibleY`, `CrucibleZ`, `Possessed`, `TeleportCooldown`, `licowitch_tower`.
- Loot/refs de entidade:
- `licowitch | data/alexscaves/loot_table/entities/licowitch.json | {"pools":[{"name":"licowitch_essence","rolls":1,"entries":[{"type":"item","name":"alexscaves:radiant_essence","weight":1,"functions":[{"function":"set_count","count":{"min":0,"max":1}}]}]},{"bonus_rolls":0.0,"name":"licowitch_staff","conditions":[{"condition":"minecraft:killed_by_player"},{"condition":"minecraft:random_chance_with_enchanted_bonus","unenchanted_chance":0.025,"enchanted_chance":{"type":"minecraft:linear","base":0.035,"per_level_above_first":0.01},"enchantment":"minecraft:looting"}],"entries":[{"type":"minecraft:item","name":"alexscaves:sugar_staff"}],"rolls":1.0},{"name":"licowitch_ice_cream","rolls":1,"entries":[{"type":"item","name":"alexscaves:vanilla_ice_cream_scoop","weight":1,"functions":[{"function":"set_count","count":{"min":0,"max":1}},{"function":"minecraft:enchanted_count_increase","enchantment":"minecraft:looting","count":{"min":0,"max":1}}]},{"type":"item","name":"alexscaves:chocolate_ice_cream_scoop","weight":1,"functions":[{"function":"set_count","count":{"min":0,"max":1}},{"function":"minecraft:enchanted_count_increase","enchantment":"minecraft:looting","count":{"min":0,"max":1}}]},{"type":"item","name":"alexscaves:sweetberry_ice_cream_scoop","weight":1,"functions":[{"function":"set_count","count":{"min":0,"max":1}},{"function":"minecraft:enchanted_count_increase","enchantment":"minecraft:looting","count":{"min":0,"max":1}}]}]}]}`
- Evidência: `trace-batch4.txt`; `digest-batch4-batch4.txt.txt`.

## 5. Grafo técnico

- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.LicowitchEntity extends net.minecraft.world.entity.monster.Monster implements com.github.alexmodguy.alexscaves.citadel.animation.IAnimatedEntity`.
- Paridade 1.1.3 (digest):
- `IDENTICAL 1494f33375c1a97ecd9681b2990f77a7723a3c238ea3ad240b69bf1da7516123 com/github/alexmodguy/alexscaves/server/entity/living/LicowitchEntity.class`
- `IDENTICAL 0a1407f27c34843fb2b44170919c979a46167c1ae18b5a0db3d1ed64787754c9 com/github/alexmodguy/alexscaves/server/entity/living/LicowitchEntity$MoveHelper.class`
- `IDENTICAL 86a1d9c5c69802a298f75a939ebc15f479b9275bce56c2d0343fb18ca7c3fba8 com/github/alexmodguy/alexscaves/server/entity/living/LicowitchEntity$RandomlyTeleportGoal.class`
- Tags/entity_type refs:
- `licowitch | data/alexscaves/tags/entity_type/candy_mobs.json | {"__comment":"all mobs that do not break sugar glass by walking on it.","values":["alexscaves:sweetish_fish","alexscaves:caniac","alexscaves:gumbeeper","alexscaves:candicorn","alexscaves:gum_worm","alexscaves:gum_worm_segment","alexscaves:caramel_cube","alexscaves:melted_caramel","alexscaves:gummy_bear","alexscaves:licowitch","alexscaves:spinning_peppermint","alexscaves:sugar_staff_hex","alexscaves:gingerbread_man"]}`

## 6. Autoria, estado e persistência

- Autoria: alexmodguy (Alex's Caves Continued), modid `alexscaves`.
- Estado: completo (Nível 2). Persistência/NBT conforme chaves observadas; comportamento runtime conforme digest/trace.

## 7. Interoperabilidade / perks

- Loot `licowitch`; refs conversion_crucible/licowitch_tower/gingerbread.
- Avanços/refs:
- (nenhum avanço específico no digest)
- Contrato estático observável; `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.

## 8. Validação e pendências

- Certificação estática Nível 2 concluída sobre artefato 1.0.10 (SHA-256 do artefato e da classe registrados).
- Fail-closed: `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION` preservado.
- Pendências: nenhuma material para Nível 2; QA física/hook mutador fora do escopo.
