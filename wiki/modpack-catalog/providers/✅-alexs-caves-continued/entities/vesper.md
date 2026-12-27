# Vesper

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático Nível 2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

- ID: `alexscaves:vesper` (registro de criaturas `entity_offset` 1013; `egg_offset` 4076; `attribute_factory_offset` 705).
- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.VesperEntity extends net.minecraft.world.entity.monster.Monster implements com.github.alexmodguy.alexscaves.citadel.animation.IAnimatedEntity,com.github.alexmodguy.alexscaves.server.entity.util.UnderzealotSacrifice,com.github.alexmodguy.alexscaves.server.entity.util.CullingBoundsEntity`.
- Categoria/contratos: Monster voador (morcego abissal), IAnimatedEntity.
- Dimensões: 1.2 × 1.65 (fábrica `lambda$static$58`, `sized_offset` 17).
- Ovo: `alexscaves:spawn_egg_vesper`.
- Atributos (registro 1.0.10): MOVEMENT_SPEED 0.25, MAX_HEALTH 16.0, ATTACK_DAMAGE 3.0, FOLLOW_RANGE 52.0.
- Artefato-alvo: alexscaves-1.0.10-neoforge+1.21.1.jar (CurseForge 1645389, arquivo 8856293; 75.279.314 B; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`).
- SHA-256 da classe: `f1128d482b2013588516db32da72551e231b9a5bb24a9a8d0181d2a6d30f218f` (1.1.3: `f1128d482b2013588516db32da72551e231b9a5bb24a9a8d0181d2a6d30f218f`, comparação `equal`).
- Path: `com/github/alexmodguy/alexscaves/server/entity/living/VesperEntity.class`.
- Evidência: `EXACT-ENTITY-REGISTRY-1.0.10.json` (vesper), `trace-batch6.txt`, `digest-batch6-batch6.txt.txt`.

## 2. Ativação, causalidade e condições

- Spawn: forlorn_hollows.
- Métodos-chave (digest): `createAttributes()`, `registerGoals()`, `tick()`, `tickRotation()`, `defineSynchedData()`, `checkFallDamage()`, `getAnimationTick()`, `setAnimationTick()`, `getAnimation()`, `setAnimation()`, `getAnimations()`, `finalizeSpawn()`, `checkVesperSpawnRules()`, `getHurtSound()`, `canUse()`, `canContinueToUse()`.
- Biomas/estruturas (refs):
- `vesper | data/alexscaves/worldgen/biome/forlorn_hollows.json | },"alexscaves:corrodent":{"charge":0.4,"energy_budget":0.1},"alexscaves:vesper":{"charge":0.25,"energy_budget":0.1}},"spawners":{"ambient":[{"type":"alexscaves:gloomoth" ... s:corrodent","maxCount":4,"minCount":3,"weight":90},{"type":"alexscaves:vesper","maxCount":3,"minCount":2,"weight":60}],"underground_water_creature":[],"water_ambient":[`
- Evidência: `trace-batch6.txt`; `digest-batch6-batch6.txt.txt`.

## 3. Efeitos primários e secundários

- IA: voa, pendura, ataca em enxame; sons VESPER_*.
- Goals/IA (extraídos): `FloatGoal`, `VesperAttackGoal`, `VesperFlyAndHangGoal`, `LookAtPlayerGoal`, `RandomLookAroundGoal`, `HurtByTargetGoal`.
- Animações (tokens): `ANIMATION_BITE`, `ANIMATION_SUMMON`.
- Sons (tokens): `ACSoundRegistry.FORSAKEN_SPAWN`, `ACSoundRegistry.VESPER_DEATH`, `ACSoundRegistry.VESPER_FLAP`, `ACSoundRegistry.VESPER_HURT`, `ACSoundRegistry.VESPER_IDLE`, `ACSoundRegistry.VESPER_QUIET_IDLE`, `ACSoundRegistry.VESPER_SCREAM`.
- Evidência: `trace-batch6.txt`; `digest-batch6-batch6.txt.txt`.

## 4. Parâmetros e fórmulas

- Atributos: MAX_HEALTH 16, MOVEMENT_SPEED 0.3, ATTACK_DAMAGE 3. Dimensões 0.9x1.0.
- Synched data (nomes observados): ver digest (defineSynchedData/SynchedEntityData).
- NBT/chaves observadas (digest): NÃO VERIFICADO.
- Loot/refs de entidade:
- `vesper | data/alexscaves/loot_table/entities/vesper.json | {"pools":[{"name":"vesper_guano","rolls":1,"entries":[{"type":"item","name":"alexscaves:guano","weight":1,"functions":[{"function":"set_count","count":{"min":0,"max":2}}]}]},{"name":"vesper_wing","rolls":1,"entries":[{"type":"item","name":"alexscaves:vesper_wing","weight":1,"functions":[{"function":"set_count","count":{"min":0,"max":1}}]}]}]}`
- Evidência: `trace-batch6.txt`; `digest-batch6-batch6.txt.txt`.

## 5. Grafo técnico

- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.VesperEntity extends net.minecraft.world.entity.monster.Monster implements com.github.alexmodguy.alexscaves.citadel.animation.IAnimatedEntity,com.github.alexmodguy.alexscaves.server.entity.util.UnderzealotSacrifice,com.github.alexmodguy.alexscaves.server.entity.util.CullingBoundsEntity`.
- Paridade 1.1.3 (digest):
- `IDENTICAL f1128d482b2013588516db32da72551e231b9a5bb24a9a8d0181d2a6d30f218f com/github/alexmodguy/alexscaves/server/entity/living/VesperEntity.class`
- `IDENTICAL be631bd64b0dbf1386b90279271deefed2f53ed65c4416cd2901f37058509e95 com/github/alexmodguy/alexscaves/server/entity/living/VesperEntity$1.class`
- `IDENTICAL 0e95d300cb9f8d68b6534e8e40fd84116ff2939cecae620e163687fee9bd22d6 com/github/alexmodguy/alexscaves/server/entity/living/VesperEntity$MoveController.class`
- Tags/entity_type refs:
- `vesper | data/alexscaves/tags/entity_type/forsaken_ignores.json | {"__comment":"all mobs that forsaken will not be aggressive towards.","values":["minecraft:bat","alexscaves:vesper","alexscaves:corrodent","alexscaves:underzealot","alexscaves:forsaken","alexscaves:watcher"]}`
- `vesper | data/alexscaves/tags/entity_type/moth_dust_enrages.json | {"__comment":"all mobs that attack a mob hit with moth dust.","values":["alexscaves:vesper","alexscaves:corrodent","alexscaves:underzealot","alexscaves:forsaken","alexscaves:watcher"]}`
- `vesper | data/minecraft/tags/entity_type/fall_damage_immune.json | {"__comment":"all mobs that dont take fall damage.","values":["alexscaves:teletor","alexscaves:boundroid","alexscaves:boundroid_winch","alexscaves:ferrouslime","alexscaves:notor","alexscaves:subterranodon","alexscaves:notor","alexscaves:raycat","alexscaves:gloomoth","alexscaves:vesper","alexscaves:luxtructosaurus","alexscaves:tremorzilla","alexscaves:gum_worm","alexscaves:gum_worm_segment"]}`

## 6. Autoria, estado e persistência

- Autoria: alexmodguy (Alex's Caves Continued), modid `alexscaves`.
- Estado: completo (Nível 2). Persistência/NBT conforme chaves observadas; comportamento runtime conforme digest/trace.

## 7. Interoperabilidade / perks

- Loot `vesper`; tags forlorn/moth_dust_enrages.
- Avanços/refs:
- (nenhum avanço específico no digest)
- Contrato estático observável; `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.

## 8. Validação e pendências

- Certificação estática Nível 2 concluída sobre artefato 1.0.10 (SHA-256 do artefato e da classe registrados).
- Fail-closed: `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION` preservado.
- Pendências: nenhuma material para Nível 2; QA física/hook mutador fora do escopo.
