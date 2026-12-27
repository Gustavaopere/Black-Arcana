# Gummy Bear

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático Nível 2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

- ID: `alexscaves:gummy_bear` (registro de criaturas `entity_offset` 1268; `egg_offset` 4218; `attribute_factory_offset` 873).
- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.GummyBearEntity extends net.minecraft.world.entity.animal.Animal implements com.github.alexmodguy.alexscaves.citadel.server.entity.IDancesToJukebox,com.github.alexmodguy.alexscaves.citadel.animation.IAnimatedEntity,com.github.alexmodguy.alexscaves.server.entity.util.PossessedByLicowitch,com.github.alexmodguy.alexscaves.server.entity.util.HasGummyColors`.
- Categoria/contratos: Animal (urso gomoso, tameable), IAnimatedEntity.
- Dimensões: 1.45 × 1.2 (fábrica `lambda$static$73`, `sized_offset` 17).
- Ovo: `alexscaves:spawn_egg_gummy_bear`.
- Atributos (registro 1.0.10): MOVEMENT_SPEED 0.25, MAX_HEALTH 36.0, ATTACK_DAMAGE 4.0.
- Artefato-alvo: alexscaves-1.0.10-neoforge+1.21.1.jar (CurseForge 1645389, arquivo 8856293; 75.279.314 B; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`).
- SHA-256 da classe: `46c685cfbe9273430ce95d8eda27a75b086978dd3e3a216b83e3d485ba1c2191` (1.1.3: `46c685cfbe9273430ce95d8eda27a75b086978dd3e3a216b83e3d485ba1c2191`, comparação `equal`).
- Path: `com/github/alexmodguy/alexscaves/server/entity/living/GummyBearEntity.class`.
- Evidência: `EXACT-ENTITY-REGISTRY-1.0.10.json` (gummy_bear), `trace-batch3.txt`, `digest-batch3-batch3.txt.txt`.

## 2. Ativação, causalidade e condições

- Spawn: `checkGummyBearSpawnRules`; bioma candy_cavity.
- Métodos-chave (digest): `defineSynchedData()`, `createAttributes()`, `checkGummyBearSpawnRules()`, `registerGoals()`, `addAdditionalSaveData()`, `readAdditionalSaveData()`, `canAttack()`, `finalizeSpawn()`, `getAnimationTick()`, `setAnimationTick()`, `getAnimation()`, `setAnimation()`, `getAnimations()`, `checkNovember13th()`, `tick()`, `travel()`, `mobInteract()`, `getHurtSound()`, `lambda$registerGoals$0()`, `canUse()`.
- Biomas/estruturas (refs):
- `gummy_bear | data/alexscaves/worldgen/biome/candy_cavity.json | :candicorn","maxCount":6,"minCount":4,"weight":100},{"type":"alexscaves:gummy_bear","maxCount":3,"minCount":1,"weight":100}]},"temperature":0.7}`
- Evidência: `trace-batch3.txt`; `digest-batch3-batch3.txt.txt`.

## 3. Efeitos primários e secundários

- IA: domável/interage com jelly beans (itens doces), dorme/acorda, ataca quando hostil; animações de ataque/comer/dormir.
- Goals/IA (extraídos): `FloatGoal`, `GummyBearEntity$SitGoal`, `GummyBearMeleeGoal`, `GummyBearBackScratchGoal`, `BreedGoal`, `FollowParentGoal`, `WaterAvoidingRandomStrollGoal`, `TemptGoal`, `HurtByTargetGoal`, `NearestAttackableTargetGoal`, `GummyBearEntity$ProtectBabiesGoal`.
- Animações (tokens): `ANIMATION_BACKSCRATCH`, `ANIMATION_EAT`, `ANIMATION_FISH`, `ANIMATION_MAUL`, `ANIMATION_SWIPE`.
- Sons (tokens): `ACSoundRegistry.GUMMY_BEAR_DEATH`, `ACSoundRegistry.GUMMY_BEAR_EAT`, `ACSoundRegistry.GUMMY_BEAR_HURT`, `ACSoundRegistry.GUMMY_BEAR_IDLE`, `ACSoundRegistry.GUMMY_BEAR_SNORE`, `ACSoundRegistry.GUMMY_BEAR_STEP`.
- Evidência: `trace-batch3.txt`; `digest-batch3-batch3.txt.txt`.

## 4. Parâmetros e fórmulas

- Atributos: MAX_HEALTH 36, MOVEMENT_SPEED 0.2, ATTACK_DAMAGE 4. Dimensões 1.0x1.6.
- Synched data (nomes observados): ver digest (defineSynchedData/SynchedEntityData).
- NBT/chaves observadas (digest): `BearSitting`, `BearSleeping`, `DigestingEffect`, `GummyColor`, `JellyBeansToMake`, `SitTime`, `SleepTime`.
- Loot/refs de entidade:
- `gummy_bear | data/alexscaves/loot_table/entities/gummy_bear.json | {"pools":[{"name":"gummy_bear_gelatin","rolls":1,"entries":[{"type":"item","name":"alexscaves:gelatin_red","weight":1,"functions":[{"function":"set_count","count":{"min":0,"max":3}},{"function":"alexscaves:gummy_colors"},{"function":"minecraft:enchanted_count_increase","enchantment":"minecraft:looting","count":{"min":0,"max":1}}]}]},{"name":"gummy_bear_fish","rolls":1,"entries":[{"type":"item","name":"alexscaves:sweetish_fish_red","weight":1,"functions":[{"function":"set_count","count":{"min":0,"max":1}},{"function":"alexscaves:gummy_colors"},{"function":"minecraft:enchanted_count_increase","enchantment":"minecraft:looting","count":{"min":0,"max":1}}]}]}]}`
- Evidência: `trace-batch3.txt`; `digest-batch3-batch3.txt.txt`.

## 5. Grafo técnico

- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.GummyBearEntity extends net.minecraft.world.entity.animal.Animal implements com.github.alexmodguy.alexscaves.citadel.server.entity.IDancesToJukebox,com.github.alexmodguy.alexscaves.citadel.animation.IAnimatedEntity,com.github.alexmodguy.alexscaves.server.entity.util.PossessedByLicowitch,com.github.alexmodguy.alexscaves.server.entity.util.HasGummyColors`.
- Paridade 1.1.3 (digest):
- `IDENTICAL 46c685cfbe9273430ce95d8eda27a75b086978dd3e3a216b83e3d485ba1c2191 com/github/alexmodguy/alexscaves/server/entity/living/GummyBearEntity.class`
- `IDENTICAL 934d8faf8c9136fa12a2615db459101093bdcf092595ed5f2625ac7b697b3626 com/github/alexmodguy/alexscaves/server/entity/living/GummyBearEntity$1.class`
- `IDENTICAL 8357c0eff5edea67a0859772cdacd9efe9175e06ab179184a51532c38d092877 com/github/alexmodguy/alexscaves/server/entity/living/GummyBearEntity$2.class`
- `IDENTICAL 877acfcc778cf03accff324fc531ad228b730f87e0e5467222a1f76d83ce3301 com/github/alexmodguy/alexscaves/server/entity/living/GummyBearEntity$3.class`
- `IDENTICAL e80c3851274d2c5af3c328433e21b0c614b337b085d871f31cb295b2bf76ecb5 com/github/alexmodguy/alexscaves/server/entity/living/GummyBearEntity$4.class`
- `IDENTICAL f7631123871e44319e38b8ba348d4e3fd9cdba127d504079f7b4a3c525ff6c50 com/github/alexmodguy/alexscaves/server/entity/living/GummyBearEntity$ProtectBabiesGoal.class`
- `IDENTICAL c201806bd2dde7a991bd32bcf7f3adc3a3c2f1887b8ce0822978ab0362df1602 com/github/alexmodguy/alexscaves/server/entity/living/GummyBearEntity$SitGoal.class`
- Tags/entity_type refs:
- `gummy_bear | data/alexscaves/tags/entity_type/candy_mobs.json | {"__comment":"all mobs that do not break sugar glass by walking on it.","values":["alexscaves:sweetish_fish","alexscaves:caniac","alexscaves:gumbeeper","alexscaves:candicorn","alexscaves:gum_worm","alexscaves:gum_worm_segment","alexscaves:caramel_cube","alexscaves:melted_caramel","alexscaves:gummy_bear","alexscaves:licowitch","alexscaves:spinning_peppermint","alexscaves:sugar_staff_hex","alexscaves:gingerbread_man"]}`

## 6. Autoria, estado e persistência

- Autoria: alexmodguy (Alex's Caves Continued), modid `alexscaves`.
- Estado: completo (Nível 2). Persistência/NBT conforme chaves observadas; comportamento runtime conforme digest/trace.

## 7. Interoperabilidade / perks

- Loot `gummy_bear`; tags/itens candy/jelly bean.
- Avanços/refs:
- `gummy_bear | data/alexscaves/advancement/alexscaves/feed_gummy_bear.json | {"display":{"icon":{"id":"alexscaves:icon_item","components":{"minecraft:custom_data":{"IconLocation":"alexscaves:textures/misc/advancement/icon/feed_gummy_bear.png"}}},"title":{"translate":"advancements.alexscaves.feed_gummy_bear.title"},"description":{"translate":"advancements.alexscaves.feed_gummy_bear.desc"}},"parent":"alexscaves:alexscaves/gelatin","criteria":{"interact":{"trigger":"minecraft:player_interacted_with_entity","conditions":{"item":{"items":["minecraft:potion"]},"entity":{"type":"alexscaves:gummy_bear"}}}}}`
- Contrato estático observável; `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.

## 8. Validação e pendências

- Certificação estática Nível 2 concluída sobre artefato 1.0.10 (SHA-256 do artefato e da classe registrados).
- Fail-closed: `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION` preservado.
- Pendências: nenhuma material para Nível 2; QA física/hook mutador fora do escopo.
