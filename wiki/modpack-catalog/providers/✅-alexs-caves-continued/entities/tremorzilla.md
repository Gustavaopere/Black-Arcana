# Tremorzilla

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático Nível 2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

- ID: `alexscaves:tremorzilla` (registro de criaturas `entity_offset` 622; `egg_offset` 3824; `attribute_factory_offset` 411).
- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.TremorzillaEntity extends com.github.alexmodguy.alexscaves.server.entity.living.DinosaurEntity implements com.github.alexmodguy.alexscaves.server.entity.util.KeybindUsingMount,com.github.alexmodguy.alexscaves.citadel.animation.IAnimatedEntity,com.github.alexmodguy.alexscaves.server.entity.util.ShakesScreen,com.github.alexmodguy.alexscaves.server.entity.util.KaijuMob,com.github.alexmodguy.alexscaves.server.entity.util.ActivatesSirens,com.github.alexmodguy.alexscaves.citadel.server.entity.pathfinding.raycoms.ITallWalker,com.github.alexmodguy.alexscaves.server.entity.util.CullingBoundsEntity,com.github.alexmodguy.alexscaves.server.entity.util.ACMultipartOwner`.
- Categoria/contratos: DinosaurEntity/kaiju (IAnimatedEntity).
- Dimensões: 4.5 × 11.0 (fábrica `lambda$static$35`, `sized_offset` 17).
- Ovo: `alexscaves:spawn_egg_tremorzilla`.
- Atributos (registro 1.0.10): MOVEMENT_SPEED 0.3, MAX_HEALTH 500.0, ARMOR 10.0, FOLLOW_RANGE 128.0, ATTACK_DAMAGE 30.0, KNOCKBACK_RESISTANCE 1.0.
- Artefato-alvo: alexscaves-1.0.10-neoforge+1.21.1.jar (CurseForge 1645389, arquivo 8856293; 75.279.314 B; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`).
- SHA-256 da classe: `e1ac60a8005f9414dde1d25a92a2110df65cef145c3225e9c2557c96672fe8dc` (1.1.3: `dffc866f3ea12ad1a2f281833519d533e7d390361daef7f78115270cd5e88466`, comparação `different`).
- Path: `com/github/alexmodguy/alexscaves/server/entity/living/TremorzillaEntity.class`.
- Evidência: `EXACT-ENTITY-REGISTRY-1.0.10.json` (tremorzilla), `trace-batch6.txt`, `digest-batch6-batch6.txt.txt`.

## 2. Ativação, causalidade e condições

- Spawn: ovo/incubação (tremorzilla_egg refs) / não spawn natural comum.
- Métodos-chave (digest): `defineSynchedData()`, `createAttributes()`, `registerGoals()`, `tick()`, `healEveryTick()`, `tickBeamTargeting()`, `travel()`, `aiStep()`, `tickMultipart()`, `getTargetTailXRot()`, `getTargetTailYRot()`, `readAdditionalSaveData()`, `addAdditionalSaveData()`, `tickBreath()`, `hurtEntitiesAround()`, `canEntityBeHurtByBeam()`, `wrapTailDegrees()`, `maxSitTicks()`, `mobInteract()`, `tickRidden()`.
- Biomas/estruturas (refs):
- NÃO VERIFICADO
- Evidência: `trace-batch6.txt`; `digest-batch6-batch6.txt.txt`.

## 3. Efeitos primários e secundários

- IA: kaiju tameable/mountable, ataques poderosos (beam/fireball/scratch/bite), destrói blocos, pode nadar; sons TREMORZILLA_*.
- Goals/IA (extraídos): `SitWhenOrderedToGoal`, `TremorzillaAttackGoal`, `TremorzillaFollowOwnerGoal`, `AnimalBreedEggsGoal`, `AnimalLayEggGoal`, `TemptGoal`, `TremorzillaWanderGoal`, `LookAtLargeMobsGoal`, `RandomLookAroundGoal`, `HurtByTargetGoal`, `OwnerHurtByTargetGoal`, `OwnerHurtTargetGoal`.
- Animações (tokens): `ANIMATION_BITE`, `ANIMATION_CHEW`, `ANIMATION_LEFT_SCRATCH`, `ANIMATION_LEFT_STOMP`, `ANIMATION_LEFT_TAIL`, `ANIMATION_PREPARE_BREATH`, `ANIMATION_RIGHT_SCRATCH`, `ANIMATION_RIGHT_STOMP`, `ANIMATION_RIGHT_TAIL`, `ANIMATION_ROAR_1`, `ANIMATION_ROAR_2`, `ANIMATION_SPEAK`.
- Sons (tokens): `ACSoundRegistry.TREMORZILLA_BEAM_END`, `ACSoundRegistry.TREMORZILLA_BEAM_START`, `ACSoundRegistry.TREMORZILLA_BITE`, `ACSoundRegistry.TREMORZILLA_CHARGE_COMPLETE`, `ACSoundRegistry.TREMORZILLA_CHARGE_NORMAL`, `ACSoundRegistry.TREMORZILLA_DEATH`, `ACSoundRegistry.TREMORZILLA_EAT`, `ACSoundRegistry.TREMORZILLA_HURT`, `ACSoundRegistry.TREMORZILLA_IDLE`, `ACSoundRegistry.TREMORZILLA_ROAR`, `ACSoundRegistry.TREMORZILLA_SCRATCH_ATTACK`, `ACSoundRegistry.TREMORZILLA_STOMP`, `ACSoundRegistry.TREMORZILLA_STOMP_ATTACK`, `ACSoundRegistry.TREMORZILLA_TAIL_ATTACK`.
- Evidência: `trace-batch6.txt`; `digest-batch6-batch6.txt.txt`.

## 4. Parâmetros e fórmulas

- Atributos: MAX_HEALTH 500, MOVEMENT_SPEED 0.25, ATTACK_DAMAGE 30, KNOCKBACK_RESISTANCE 1.0, ARMOR 10, FOLLOW_RANGE 128. Dimensões 4.0x5.0.
- Synched data (nomes observados): ver digest (defineSynchedData/SynchedEntityData).
- NBT/chaves observadas (digest): `Charge`, `ServerBeamTrigger`, `SpikesDownAmount`, `TameAttempts`.
- Loot/refs de entidade:
- `tremorzilla | data/alexscaves/loot_table/entities/tremorzilla.json | {"pools":[{"name":"tremorzilla_uranium","rolls":1,"entries":[{"type":"item","name":"alexscaves:uranium","weight":1,"functions":[{"function":"set_count","count":{"min":20,"max":40}},{"function":"minecraft:enchanted_count_increase","enchantment":"minecraft:looting","count":{"min":0,"max":3}}]}]},{"name":"tremorzilla_uranium_shard","rolls":1,"entries":[{"type":"item","name":"alexscaves:uranium_shard","weight":1,"functions":[{"function":"set_count","count":{"min":10,"max":20}},{"function":"minecraft:enchanted_count_increase","enchantment":"minecraft:looting","count":{"min":0,"max":3}}]}]}]}`
- Evidência: `trace-batch6.txt`; `digest-batch6-batch6.txt.txt`.

## 5. Grafo técnico

- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.TremorzillaEntity extends com.github.alexmodguy.alexscaves.server.entity.living.DinosaurEntity implements com.github.alexmodguy.alexscaves.server.entity.util.KeybindUsingMount,com.github.alexmodguy.alexscaves.citadel.animation.IAnimatedEntity,com.github.alexmodguy.alexscaves.server.entity.util.ShakesScreen,com.github.alexmodguy.alexscaves.server.entity.util.KaijuMob,com.github.alexmodguy.alexscaves.server.entity.util.ActivatesSirens,com.github.alexmodguy.alexscaves.citadel.server.entity.pathfinding.raycoms.ITallWalker,com.github.alexmodguy.alexscaves.server.entity.util.CullingBoundsEntity,com.github.alexmodguy.alexscaves.server.entity.util.ACMultipartOwner`.
- Paridade 1.1.3 (digest):
- `DIFFERS e1ac60a8005f9414dde1d25a92a2110df65cef145c3225e9c2557c96672fe8dc com/github/alexmodguy/alexscaves/server/entity/living/TremorzillaEntity.class`
- Tags/entity_type refs:
- `tremorzilla | data/alexscaves/tags/entity_type/dinosaurs.json | {"__comment":"all mobs that do not break dinosaur eggs by walking on them.","values":["alexscaves:subterranodon","alexscaves:vallumraptor","alexscaves:grottoceratops","alexscaves:tremorsaurus","alexscaves:relicheirus","alexscaves:luxtructosaurus","alexscaves:atlatitan","alexscaves:tremorzilla"]}`
- `tremorzilla | data/alexscaves/tags/entity_type/glowing_entities.json | {"__comment":"all non-player mobs that glow, used by hullbreaker.","values":["minecraft:glow_squid","minecraft:blaze","minecraft:blaze","minecraft:enderman","minecraft:allay","minecraft:magma_cube","minecraft:phantom","minecraft:warden","alexscaves:teletor","alexscaves:magnetron","alexscaves:boundroid","alexscaves:notor","alexscaves:nucleeper","alexscaves:radgill","alexscaves:raycat","alexscaves:gossamer_worm","alexscaves:tremorzilla"]}`
- `tremorzilla | data/alexscaves/tags/entity_type/resists_acid.json | {"__comment":"all mobs that are immune to the effects of acid.","values":["minecraft:creeper","alexscaves:nucleeper","alexscaves:radgill","alexscaves:brainiac","alexscaves:raycat","alexscaves:tremorzilla"]}`
- `tremorzilla | data/alexscaves/tags/entity_type/resists_radiation.json | {"__comment":"all mobs that are immune to the effects of the irradiated effect.","values":["alexscaves:nucleeper","alexscaves:radgill","alexscaves:brainiac","alexscaves:gammaroach","alexscaves:raycat","alexscaves:tremorzilla"]}`
- `tremorzilla | data/alexscaves/tags/entity_type/resists_totem_of_possession.json | {"__comment":"all mobs that cannot be controlled with a totem of possession.","values":["#c:bosses","minecraft:warden","minecraft:armor_stand","alexscaves:hullbreaker","alexscaves:forsaken","alexscaves:atlatitan","alexscaves:tremorzilla"]}`
- `tremorzilla | data/alexscaves/tags/entity_type/resists_tremorsaurus_roar.json | {"__comment":"all mobs that are not shaken by a tremorsaurus roar.","values":["alexscaves:tremorsaurus","alexscaves:luxtructosaurus","alexscaves:tremorzilla"]}`
- `tremorzilla | data/alexscaves/tags/entity_type/subterranodon_flees.json | {"__comment":"all mobs that scare subterranodons.","values":["alexscaves:tremorsaurus","alexscaves:tremorzilla"]}`
- `tremorzilla | data/minecraft/tags/entity_type/can_breathe_under_water.json | {"__comment":"Mobs that do not drown. Until 1.20.1 these overrode LivingEntity#canBreatheUnderwater in code; 1.20.2 made that method final and reads this tag instead.","replace":false,"values":["alexscaves:deep_one","alexscaves:deep_one_knight","alexscaves:deep_one_mage","alexscaves:mine_guardian","alexscaves:tremorzilla"]}`
- `tremorzilla | data/minecraft/tags/entity_type/fall_damage_immune.json | {"__comment":"all mobs that dont take fall damage.","values":["alexscaves:teletor","alexscaves:boundroid","alexscaves:boundroid_winch","alexscaves:ferrouslime","alexscaves:notor","alexscaves:subterranodon","alexscaves:notor","alexscaves:raycat","alexscaves:gloomoth","alexscaves:vesper","alexscaves:luxtructosaurus","alexscaves:tremorzilla","alexscaves:gum_worm","alexscaves:gum_worm_segment"]}`

## 6. Autoria, estado e persistência

- Autoria: alexmodguy (Alex's Caves Continued), modid `alexscaves`.
- Estado: completo (Nível 2). Persistência/NBT conforme chaves observadas; comportamento runtime conforme digest/trace.

## 7. Interoperabilidade / perks

- Loot/refs tremorzilla_egg/tectonic_shard; tags resists_totem_of_possession.
- Avanços/refs:
- `tremorzilla | data/alexscaves/advancement/alexscaves/tame_tremorzilla.json | {"display":{"icon":{"id":"alexscaves:waste_drum"},"title":{"translate":"advancements.alexscaves.tame_tremorzilla.title"},"description":{"translate":"advancements.alexscaves.tame_tremorzilla.desc"},"frame":"goal"},"parent":"alexscaves:alexscaves/hatch_tremorzilla_egg","criteria":{"killed":{"trigger":"minecraft:tame_animal","conditions":{"entity":{"type":"alexscaves:tremorzilla"}}}}}`
- Contrato estático observável; `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.

## 8. Validação e pendências

- Certificação estática Nível 2 concluída sobre artefato 1.0.10 (SHA-256 do artefato e da classe registrados).
- Fail-closed: `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION` preservado.
- Pendências: nenhuma material para Nível 2; QA física/hook mutador fora do escopo.
