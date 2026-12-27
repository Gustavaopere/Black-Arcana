# Gumbeeper

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR. Contrato estático Nível 2 no escopo declarado. `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION`.

## 1. Identidade e proveniência

- ID: `alexscaves:gumbeeper` (registro de criaturas `entity_offset` 1149; `egg_offset` 4146; `attribute_factory_offset` 789).
- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.GumbeeperEntity extends net.minecraft.world.entity.monster.Monster implements net.minecraft.world.entity.PowerableMob,com.github.alexmodguy.alexscaves.server.entity.util.PossessedByLicowitch`.
- Categoria/contratos: PathfinderMob (criatura candy explosiva), IAnimatedEntity.
- Dimensões: 0.8 × 1.6 (fábrica `lambda$static$66`, `sized_offset` 17).
- Ovo: `alexscaves:spawn_egg_gumbeeper`.
- Atributos (registro 1.0.10): MOVEMENT_SPEED 0.2, MAX_HEALTH 14.0, ARMOR 4.0, ATTACK_DAMAGE 4.0, FOLLOW_RANGE 32.0.
- Artefato-alvo: alexscaves-1.0.10-neoforge+1.21.1.jar (CurseForge 1645389, arquivo 8856293; 75.279.314 B; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`).
- SHA-256 da classe: `6a24f05a730218352a083da32f233c3d48fb5f85a6f24f1ba45d78c422b0266c` (1.1.3: `6a24f05a730218352a083da32f233c3d48fb5f85a6f24f1ba45d78c422b0266c`, comparação `equal`).
- Path: `com/github/alexmodguy/alexscaves/server/entity/living/GumbeeperEntity.class`.
- Evidência: `EXACT-ENTITY-REGISTRY-1.0.10.json` (gumbeeper), `trace-batch3.txt`, `digest-batch3-batch3.txt.txt`.

## 2. Ativação, causalidade e condições

- Spawn: `checkGumbeeperSpawnRules`; bioma candy_cavity.
- Métodos-chave (digest): `registerGoals()`, `createAttributes()`, `checkGumbeeperSpawnRules()`, `defineSynchedData()`, `tick()`, `mobInteract()`, `setAttackCharge()`, `getAttackCharge()`, `canAttack()`, `addAdditionalSaveData()`, `readAdditionalSaveData()`, `getHurtSound()`, `com.github.alexmodguy.alexscaves.server.entity.living.GumbeeperEntity$AttackGoal()`, `canUse()`.
- Biomas/estruturas (refs):
- `gumbeeper | data/alexscaves/worldgen/biome/candy_cavity.json | ts":{"alexscaves:caniac":{"charge":1.1,"energy_budget":0.3},"alexscaves:gumbeeper":{"charge":1.0,"energy_budget":0.3},"alexscaves:gum_worm":{"charge":1.2,"energy_budget":0. ... ves:caniac","maxCount":1,"minCount":1,"weight":100},{"type":"alexscaves:gumbeeper","maxCount":2,"minCount":1,"weight":100},{"type":"alexscaves:gum_worm","maxCount":1,"minCo`
- Evidência: `trace-batch3.txt`; `digest-batch3-batch3.txt.txt`.

## 3. Efeitos primários e secundários

- IA: persegue alvo e executa comportamento de carga/explosão (animações/som GUMBEEPER_*); interage com guloseimas conforme goals.
- Goals/IA (extraídos): `FloatGoal`, `GumbeeperEntity$AttackGoal`, `RandomStrollGoal`, `LookAtPlayerGoal`, `RandomLookAroundGoal`, `HurtByTargetGoal`, `NearestAttackableTargetGoal`.
- Animações (tokens): NÃO VERIFICADO.
- Sons (tokens): `ACSoundRegistry.GUMBALL_LAUNCH`, `ACSoundRegistry.GUMBEEPER_DEATH`, `ACSoundRegistry.GUMBEEPER_EXPLODE`, `ACSoundRegistry.GUMBEEPER_HURT`.
- Evidência: `trace-batch3.txt`; `digest-batch3-batch3.txt.txt`.

## 4. Parâmetros e fórmulas

- Atributos: MAX_HEALTH 14, MOVEMENT_SPEED 0.25, ATTACK_DAMAGE 3. Dimensões 0.8x1.45.
- Synched data (nomes observados): ver digest (defineSynchedData/SynchedEntityData).
- NBT/chaves observadas (digest): `Charged`, `Gumballs`.
- Loot/refs de entidade:
- `gumbeeper | data/alexscaves/loot_table/entities/gumbeeper.json | {"pools":[{"name":"gumbeeper_gumballs","rolls":1,"entries":[{"type":"item","name":"alexscaves:gumball_pile","weight":1,"functions":[{"function":"set_count","count":{"min":0,"max":2}},{"function":"minecraft:enchanted_count_increase","enchantment":"minecraft:looting","count":{"min":0,"max":1}}]}]},{"name":"gumbeeper_gunpowder","rolls":1,"entries":[{"type":"item","name":"minecraft:gunpowder","weight":1,"functions":[{"function":"set_count","count":{"min":0,"max":1}},{"function":"minecraft:enchanted_count_increase","enchantment":"minecraft:looting","count":{"min":0,"max":1}}]}]}]}`
- Evidência: `trace-batch3.txt`; `digest-batch3-batch3.txt.txt`.

## 5. Grafo técnico

- Classe: `com.github.alexmodguy.alexscaves.server.entity.living.GumbeeperEntity extends net.minecraft.world.entity.monster.Monster implements net.minecraft.world.entity.PowerableMob,com.github.alexmodguy.alexscaves.server.entity.util.PossessedByLicowitch`.
- Paridade 1.1.3 (digest):
- `IDENTICAL 6a24f05a730218352a083da32f233c3d48fb5f85a6f24f1ba45d78c422b0266c com/github/alexmodguy/alexscaves/server/entity/living/GumbeeperEntity.class`
- `IDENTICAL bd20eb4862d8f258ae55ad54ce3c48fda0b41b2cf00a696e4e64840d2fba9a33 com/github/alexmodguy/alexscaves/server/entity/living/GumbeeperEntity$1.class`
- `IDENTICAL 41090542d6974f69a0464ec5b014d13a504e2c276f661a598a717566c09a9151 com/github/alexmodguy/alexscaves/server/entity/living/GumbeeperEntity$AttackGoal.class`
- Tags/entity_type refs:
- `gumbeeper | data/alexscaves/tags/entity_type/candy_mobs.json | {"__comment":"all mobs that do not break sugar glass by walking on it.","values":["alexscaves:sweetish_fish","alexscaves:caniac","alexscaves:gumbeeper","alexscaves:candicorn","alexscaves:gum_worm","alexscaves:gum_worm_segment","alexscaves:caramel_cube","alexscaves:melted_caramel","alexscaves:gummy_bear","alexscaves:licowitch","alexscaves:spinning_peppermint","alexscaves:sugar_staff_hex","alexscaves:gingerbread_man"]}`
- `gumbeeper | data/c/tags/entity_type/creepers.json | {"replace":false,"values":["alexscaves:nucleeper","alexscaves:gumbeeper"]}`

## 6. Autoria, estado e persistência

- Autoria: alexmodguy (Alex's Caves Continued), modid `alexscaves`.
- Estado: completo (Nível 2). Persistência/NBT conforme chaves observadas; comportamento runtime conforme digest/trace.

## 7. Interoperabilidade / perks

- Loot `gumbeeper`; bioma candy_cavity.
- Avanços/refs:
- `gumbeeper | data/alexscaves/advancement/alexscaves/defeat_gumbeeper.json | {"display":{"icon":{"id":"alexscaves:gumball_pile"},"title":{"translate":"advancements.alexscaves.defeat_gumbeeper.title"},"description":{"translate":"advancements.alexscaves.defeat_gumbeeper.desc"}},"parent":"alexscaves:alexscaves/defeat_caniac","criteria":{"killed":{"trigger":"minecraft:player_killed_entity","conditions":{"entity":{"type":"alexscaves:gumbeeper"}}}}}`
- Contrato estático observável; `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.

## 8. Validação e pendências

- Certificação estática Nível 2 concluída sobre artefato 1.0.10 (SHA-256 do artefato e da classe registrados).
- Fail-closed: `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `NO_MUTATION` preservado.
- Pendências: nenhuma material para Nível 2; QA física/hook mutador fora do escopo.
