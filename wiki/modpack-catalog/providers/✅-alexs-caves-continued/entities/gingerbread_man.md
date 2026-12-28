# Gingerbread Man

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático Nível 2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

- ID: `alexscaves:gingerbread_man` (registro de criaturas `entity_offset` 1336; `egg_offset` 4254; `attribute_factory_offset` 915).
- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.GingerbreadManEntity extends net.minecraft.world.entity.monster.Monster implements com.github.alexmodguy.alexscaves.citadel.animation.IAnimatedEntity,com.github.alexmodguy.alexscaves.citadel.server.entity.IDancesToJukebox,com.github.alexmodguy.alexscaves.server.entity.util.PossessedByLicowitch,com.github.alexmodguy.alexscaves.server.entity.util.TargetsDroppedItems`.
- Categoria/contratos: MONSTER (IAnimatedEntity, IDancesToJukebox, PossessedByLicowitch, TargetsDroppedItems).
- Dimensões: 0.5 × 0.9 (fábrica `lambda$static$77`, `sized_offset` 17).
- Ovo: `alexscaves:spawn_egg_gingerbread_man`.
- Atributos (registro 1.0.10): MOVEMENT_SPEED 0.45, MAX_HEALTH 10.0, ATTACK_DAMAGE 2.0, FOLLOW_RANGE 48.0.
- Artefato-alvo: alexscaves-1.0.10-neoforge+1.21.1.jar (CurseForge 1645389, arquivo 8856293; 75.279.314 B; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`).
- SHA-256 da classe: `ad5a7135dd3dee7444cb2854e4acf974a8b8699e30adbabedbd916f294b40944` (1.1.3: `177c859f15d37a8e489cf578c68da2f5077ee92b9af08b0677ef208ed8ff5f0e`, comparação `different`).
- Path: `com/github/alexmodguy/alexscaves/server/entity/living/GingerbreadManEntity.class`.
- Evidência: `EXACT-ENTITY-REGISTRY-1.0.10.json` (gingerbread_man), `trace-batch3.txt`, `digest-batch3-batch3.txt.txt`.

## 2. Ativação, causalidade e condições

- Spawn: `checkGingerbreadManSpawnRules` = `checkAnyLightMonsterSpawnRules`; `finalizeSpawn` escolhe variante 0–8 aleatória. Oven-spawn (`isOvenSpawned`, `despawnFromOvenCooldown`) despawna sem loot/xp e derruba mãos.
- Métodos-chave (digest): `com.github.alexmodguy.alexscaves.server.entity.living.GingerbreadManEntity()`, `registerGoals()`, `defineSynchedData()`, `createAttributes()`, `checkGingerbreadManSpawnRules()`, `tick()`, `getGingerbreadTeamColor()`, `setGingerbreadTeamColor()`, `isOvenSpawned()`, `setOvenSpawned()`, `setDespawnFromOvenCooldown()`, `getAnimationTick()`, `setAnimationTick()`, `getAnimation()`, `setAnimation()`, `getAnimations()`, `finalizeSpawn()`, `addAdditionalSaveData()`, `readAdditionalSaveData()`, `canAttack()`.
- Biomas/estruturas (refs):
- `gingerbread_man | data/alexscaves/worldgen/structure/gingerbread_town.json | {"type":"alexscaves:gingerbread_town","biomes":"alexscaves:candy_cavity","step":"underground_structures","start_height":{"absolute":0},"use_expansion_hack":false,"spawn_overrides":{"monster":{"bounding_box":"piece","spawns":[{"type":"alexscaves:gingerbread_man","maxCount":4,"minCount":4,"weight":100}]}}}`
- Evidência: `trace-batch3.txt`; `digest-batch3-batch3.txt.txt`.

## 3. Efeitos primários e secundários

- IA: senta (`sitFor`/`isSitting`), dança perto de jukebox (`setRecordPlayingNearby`), foge de UUID (`fleeFromFor`), rouba itens (`canTargetItem`/tag `GINGERBREAD_MAN_STEALS` via `MobTargetItemGoal`), armazena em barril (`BARREL_POS`/`GingerbreadManStoreStolenItemsGoal`), abre portas, vagueia por estruturas `GINGERBREAD_MEN_WANDER_THROUGH`, tenta poção. Possessão por Licowitch (`POSSESSOR_LICOWITCH_ID`, friendly-fire guard). Perde membros (braços/pernas) ao ser ferido; animações idle/jump/fall-over/wave/swing.
- Goals/IA (extraídos): `FloatGoal`, `GingerbreadManOpenDoorGoal`, `GingerbreadManEntity$SitGoal`, `GingerbreadManFleeGoal`, `GingerbreadManAttackGoal`, `GingerbreadManStealGoal`, `GingerbreadManStoreStolenItemsGoal`, `MobWanderThroughStructureGoal`, `RandomStrollGoal`, `TemptGoal`, `LookAtPlayerGoal`, `RandomLookAroundGoal`, `MobTargetItemGoal`, `GingerbreadManTargetEverythingGoal`, `HurtByTargetGoal`, `NearestAttackableTargetGoal`.
- Animações (tokens): `ANIMATION_IDLE_FALL_OVER`, `ANIMATION_IDLE_JUMP`, `ANIMATION_IDLE_WAVE_LEFT`, `ANIMATION_IDLE_WAVE_RIGHT`, `ANIMATION_SWING_LEFT`, `ANIMATION_SWING_RIGHT`.
- Sons (tokens): `ACSoundRegistry.GINGERBREAD_MAN_DEATH`, `ACSoundRegistry.GINGERBREAD_MAN_HURT`, `ACSoundRegistry.GINGERBREAD_MAN_IDLE`.
- Evidência: `trace-batch3.txt`; `digest-batch3-batch3.txt.txt`.

## 4. Parâmetros e fórmulas

- NBT: Variant,CarryingItem,OvenSpawned,GingerbreadTeamColor,OvenDespawnCooldown,LostLeft/Right Leg/Arm. Imune a HUNGER. Synched inclui DANCING,SITTING,VARIANT,CARRYING_ITEM,FLEEING_FROM_UUID,POSSESSOR_LICOWITCH_ID,BARREL_POS,TEAM_COLOR,OVEN_SPAWNED,LOST_*.
- Synched data (nomes observados): ver digest (defineSynchedData/SynchedEntityData).
- NBT/chaves observadas (digest): `CarryingItem`, `GingerbreadTeamColor`, `LostLeftArm`, `LostLeftLeg`, `LostRightArm`, `LostRightLeg`, `OvenDespawnCooldown`, `OvenSpawned`, `Variant`.
- Loot/refs de entidade:
- `gingerbread_man | data/alexscaves/loot_table/entities/gingerbread_man.json | {"pools":[{"name":"gingerbread","rolls":1,"entries":[{"type":"item","name":"alexscaves:gingerbread_crumbs","weight":1,"functions":[{"function":"set_count","count":{"min":0,"max":1}},{"function":"minecraft:enchanted_count_increase","enchantment":"minecraft:looting","count":{"min":0,"max":1}}]}]}]}`
- Evidência: `trace-batch3.txt`; `digest-batch3-batch3.txt.txt`.

## 5. Grafo técnico

- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.GingerbreadManEntity extends net.minecraft.world.entity.monster.Monster implements com.github.alexmodguy.alexscaves.citadel.animation.IAnimatedEntity,com.github.alexmodguy.alexscaves.citadel.server.entity.IDancesToJukebox,com.github.alexmodguy.alexscaves.server.entity.util.PossessedByLicowitch,com.github.alexmodguy.alexscaves.server.entity.util.TargetsDroppedItems`.
- Paridade 1.1.3 (digest):
- `DIFFERS ad5a7135dd3dee7444cb2854e4acf974a8b8699e30adbabedbd916f294b40944 com/github/alexmodguy/alexscaves/server/entity/living/GingerbreadManEntity.class`
- `DIFFERS bda922987de9fb1613dee37d33525eb8b86c70edbcee2dec9a53fe18c18536ad com/github/alexmodguy/alexscaves/server/entity/living/GingerbreadManEntity$SitGoal.class`
- Tags/entity_type refs:
- `gingerbread_man | data/alexscaves/tags/entity_type/candy_mobs.json | {"__comment":"all mobs that do not break sugar glass by walking on it.","values":["alexscaves:sweetish_fish","alexscaves:caniac","alexscaves:gumbeeper","alexscaves:candicorn","alexscaves:gum_worm","alexscaves:gum_worm_segment","alexscaves:caramel_cube","alexscaves:melted_caramel","alexscaves:gummy_bear","alexscaves:licowitch","alexscaves:spinning_peppermint","alexscaves:sugar_staff_hex","alexscaves:gingerbread_man"]}`

## 6. Autoria, estado e persistência

- Autoria: alexmodguy (Alex's Caves Continued), modid `alexscaves`.
- Estado: completo (Nível 2). Persistência/NBT conforme chaves observadas; comportamento runtime conforme digest/trace.

## 7. Interoperabilidade / perks

- Tags/itens: `gingerbread_man_steals`, `gingerbread_men_wander_through`; interação jukebox/barrel/licowitch/oven. Loot condicional (sem loot se oven-spawned).
- Avanços/refs:
- (nenhum avanço específico no digest)
- Contrato estático observável; `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.

## 8. Validação e pendências

- Certificação estática Nível 2 concluída sobre artefato 1.0.10 (SHA-256 do artefato e da classe registrados).
- Fail-closed: `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION` preservado.
- Pendências: nenhuma material para Nível 2; QA física/hook mutador fora do escopo.
