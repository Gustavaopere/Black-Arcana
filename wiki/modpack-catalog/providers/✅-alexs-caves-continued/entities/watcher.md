# Watcher

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático Nível 2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

- ID: `alexscaves:watcher` (registro de criaturas `entity_offset` 979; `egg_offset` 4040; `attribute_factory_offset` 663).
- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.WatcherEntity extends net.minecraft.world.entity.monster.Monster implements com.github.alexmodguy.alexscaves.citadel.animation.IAnimatedEntity,com.github.alexmodguy.alexscaves.server.entity.util.PossessesCamera`.
- Categoria/contratos: Monster (observador), IAnimatedEntity.
- Dimensões: 0.9 × 1.9 (fábrica `lambda$static$56`, `sized_offset` 17).
- Ovo: `alexscaves:spawn_egg_watcher`.
- Atributos (registro 1.0.10): MOVEMENT_SPEED 0.25, MAX_HEALTH 30.0, ATTACK_DAMAGE 4.0, FOLLOW_RANGE 256.0.
- Artefato-alvo: alexscaves-1.0.10-neoforge+1.21.1.jar (CurseForge 1645389, arquivo 8856293; 75.279.314 B; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`).
- SHA-256 da classe: `941979f0183be8199052bcd910f529dc1f34beb89a014c5a01b92b37839e3e8b` (1.1.3: `941979f0183be8199052bcd910f529dc1f34beb89a014c5a01b92b37839e3e8b`, comparação `equal`).
- Path: `com/github/alexmodguy/alexscaves/server/entity/living/WatcherEntity.class`.
- Evidência: `EXACT-ENTITY-REGISTRY-1.0.10.json` (watcher), `trace-batch6.txt`, `digest-batch6-batch6.txt.txt`.

## 2. Ativação, causalidade e condições

- Spawn: forlorn_hollows/subterranodon_egg interaction refs? (watcher).
- Métodos-chave (digest): `createAttributes()`, `registerGoals()`, `defineSynchedData()`, `tick()`, `causeFallDamage()`, `checkFallDamage()`, `getAnimationTick()`, `setAnimationTick()`, `getAnimation()`, `setAnimation()`, `getAnimations()`, `checkWatcherSpawnRules()`, `getHurtSound()`.
- Biomas/estruturas (refs):
- NÃO VERIFICADO
- Evidência: `trace-batch6.txt`; `digest-batch6-batch6.txt.txt`.

## 3. Efeitos primários e secundários

- IA: persegue/possui alvo com olhar, controla (possession effect refs), ranged attack; sons WATCHER_*.
- Goals/IA (extraídos): `FloatGoal`, `WatcherAttackGoal`, `RandomStrollGoal`, `LookAtPlayerGoal`, `RandomLookAroundGoal`, `MobTarget3DGoal`.
- Animações (tokens): `ANIMATION_ATTACK_0`, `ANIMATION_ATTACK_1`.
- Sons (tokens): `ACSoundRegistry.WATCHER_DEATH`, `ACSoundRegistry.WATCHER_HURT`, `ACSoundRegistry.WATCHER_IDLE`, `ACSoundRegistry.WATCHER_SCARE`.
- Evidência: `trace-batch6.txt`; `digest-batch6-batch6.txt.txt`.

## 4. Parâmetros e fórmulas

- Atributos: MAX_HEALTH 30, MOVEMENT_SPEED 0.25, ATTACK_DAMAGE 4. Dimensões 0.9x2.2.
- Synched data (nomes observados): ver digest (defineSynchedData/SynchedEntityData).
- NBT/chaves observadas (digest): `PlayerPersisted`.
- Loot/refs de entidade:
- `watcher | data/alexscaves/loot_table/entities/watcher.json | {"pools":[{"name":"watcher_gem","rolls":1,"entries":[{"type":"item","name":"alexscaves:occult_gem","weight":1,"functions":[{"function":"set_count","count":{"min":0,"max":1}},{"function":"minecraft:enchanted_count_increase","enchantment":"minecraft:looting","count":{"min":0,"max":1}}]}]},{"name":"watcher_tatters","rolls":1,"entries":[{"type":"item","name":"alexscaves:dark_tatters","weight":1,"functions":[{"function":"set_count","count":{"min":0,"max":2}},{"function":"minecraft:enchanted_count_increase","enchantment":"minecraft:looting","count":{"min":0,"max":1}}]}]}]}`
- Evidência: `trace-batch6.txt`; `digest-batch6-batch6.txt.txt`.

## 5. Grafo técnico

- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.WatcherEntity extends net.minecraft.world.entity.monster.Monster implements com.github.alexmodguy.alexscaves.citadel.animation.IAnimatedEntity,com.github.alexmodguy.alexscaves.server.entity.util.PossessesCamera`.
- Paridade 1.1.3 (digest):
- `IDENTICAL 941979f0183be8199052bcd910f529dc1f34beb89a014c5a01b92b37839e3e8b com/github/alexmodguy/alexscaves/server/entity/living/WatcherEntity.class`
- `IDENTICAL 17ee18433aece17be3677ee31ab1e91a2bcf31ed602c08b4f8ea05c5c03345a6 com/github/alexmodguy/alexscaves/server/entity/living/WatcherEntity$1.class`
- `IDENTICAL 3d30baccbc4a29d71ebb53d5d6ae79afd153251e3076440adffe214e64350cf3 com/github/alexmodguy/alexscaves/server/entity/living/WatcherEntity$MoveController.class`
- Tags/entity_type refs:
- `watcher | data/alexscaves/tags/entity_type/forsaken_ignores.json | {"__comment":"all mobs that forsaken will not be aggressive towards.","values":["minecraft:bat","alexscaves:vesper","alexscaves:corrodent","alexscaves:underzealot","alexscaves:forsaken","alexscaves:watcher"]}`
- `watcher | data/alexscaves/tags/entity_type/moth_dust_enrages.json | {"__comment":"all mobs that attack a mob hit with moth dust.","values":["alexscaves:vesper","alexscaves:corrodent","alexscaves:underzealot","alexscaves:forsaken","alexscaves:watcher"]}`

## 6. Autoria, estado e persistência

- Autoria: alexmodguy (Alex's Caves Continued), modid `alexscaves`.
- Estado: completo (Nível 2). Persistência/NBT conforme chaves observadas; comportamento runtime conforme digest/trace.

## 7. Interoperabilidade / perks

- Loot `watcher`; tag resists_totem_of_possession.
- Avanços/refs:
- `watcher | data/alexscaves/advancement/alexscaves/defeat_watcher.json | {"display":{"icon":{"id":"alexscaves:icon_item","components":{"minecraft:custom_data":{"IconLocation":"alexscaves:textures/misc/advancement/icon/defeat_watcher.png"}}},"title":{"translate":"advancements.alexscaves.defeat_watcher.title"},"description":{"translate":"advancements.alexscaves.defeat_watcher.desc"}},"parent":"alexscaves:alexscaves/underzealot_sacrifice","criteria":{"killed":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"alexscaves:watcher"}}}}}`
- Contrato estático observável; `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.

## 8. Validação e pendências

- Certificação estática Nível 2 concluída sobre artefato 1.0.10 (SHA-256 do artefato e da classe registrados).
- Fail-closed: `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION` preservado.
- Pendências: nenhuma material para Nível 2; QA física/hook mutador fora do escopo.
