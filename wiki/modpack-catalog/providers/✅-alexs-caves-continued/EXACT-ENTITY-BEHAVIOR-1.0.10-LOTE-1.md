# Evidência de comportamento de entidades, lote 1 (1.0.10)

Recorte: Boundroid com o guincho, Brainiac e Caniac, mais o tambor lançado pelo Brainiac.

## Artefato e execução

- `alexscaves-1.0.10-neoforge+1.21.1.jar` (CurseForge 1645389, arquivo 8856293; 75.279.314 bytes; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`).
- [CI run 51716349584, job 159872232575](https://github.com/Gustavaopere/Black-Arcana/actions/runs/51716349584/job/159872232575), HEAD `ae444794d5900baee5ee51b2aa48b596784b0b1c`, `trace.txt` SHA-256 `37db29e3e9d6ccd6e73dbfb7bee25ab6b8e424145788337898038444ab6e0ff8`.
- Extrator: `docs/qa/alexscaves_1010_entity_probe.py` (`javap` sobre o JAR conferido por SHA-256). O artefato do CI expira em 14 dias; o extrator refaz o traço.

## Referência cruzada de gravidade

- [CI run 51840314569, job 160269320447](https://github.com/Gustavaopere/Black-Arcana/actions/runs/51840314569/job/160269320447), HEAD `79565c03f38`, `trace.txt` SHA-256 `94c646ed26ad40c5e171fc48a32708c1378a182b7554020b89d5d932b401c031`.
- `stopGravity`: só o construtor de `BoundroidEntity` e `BoundroidWinchEntity.tick` o referenciam, ambos em escrita.
- `REMOVED_GRAVITY_MODIFIER`: só a inicialização estática de `BoundroidEntity`.

## Membros traçados

Todos os membros abaixo têm o mesmo SHA-256 no manifesto publisher 1.1.3. Igualdade de um membro não prova paridade das dependências.

| Membro | SHA-256 |
|---|---|
| `server/entity/ACEntityRegistry.class` | `7d7c91ddbb534d7c0e86a590ef7d7c3154ec2a628153c31e9fc7318a4b29e072` |
| `server/entity/living/BoundroidEntity.class` | `433cf377b85b6632e6bd9fc0ffb5c8b8938ada5b10c1b9188b016e7355d701d7` |
| `server/entity/living/BoundroidWinchEntity.class` | `14e9731ddaff272bad1a468f4df15ab5a479a0f28d7d6df7d84add708ca26604` |
| `server/entity/living/BrainiacEntity.class` | `a73001e1f68080f34452d0bf345651085670607163b864a763c79a81c7d6559e` |
| `server/entity/living/CaniacEntity.class` | `5d1e985655e68231f0da6762f5f93e16d20952f59cdbc4141b35dcd0f26bf43e` |
| `server/entity/item/ThrownWasteDrumEntity.class` | `7fa2e134bebdeb8ca03025da6268086bde9b02d20c81fa8ed2cdbb9c69d5c739` |
| `server/entity/ai/MobTarget3DGoal.class` | `8a11ca3c6cf4baa6d8ab336557a09167a9272b0a11091f1c3e413ba8056ac14e` |
| `server/entity/living/BoundroidWinchEntity$1.class` | `d352a5bfde0885f95f9a71fce852206e73899acfd886cb09ad7c0aa0d5fad644` |
| `server/entity/living/BoundroidWinchEntity$CeilingMoveControl.class` | `b49f669b051381ef88d2227693916ac190d18f005cd501bb04bf7039538ca946` |
| `server/entity/living/BoundroidWinchEntity$FindShelterGoal.class` | `4f98f804114c634bd9b0676334d86f2b3adfa1429a3ca1ffee8f4ddba3b0c465` |
| `server/entity/living/BoundroidWinchEntity$MeleeGoal.class` | `c033eaae0538233d41a825b1588c1120cbc430977a85c3ad1dbb4407fa1bbb0d` |
| `server/entity/living/BoundroidWinchEntity$WanderUpsideDownGoal.class` | `e7a298c7d4eeaa2b0e1c81a2461cdf57044d86707c9c9341a88205fc3c3e884b` |
| `server/entity/living/BrainiacEntity$MeleeGoal.class` | `fdd050cbca97e128cf71d499d3fcd49add465040b5e7185f03efd21cb8f234f1` |
| `server/entity/living/BrainiacEntity$PickupBarrelGoal.class` | `ab3abdad768e4033dd9722dfdca1f98716645f5e3909d3dd63621be665c8569b` |
| `server/entity/ai/GroundPathNavigatorNoSpin.class` | `db774c9649f6a77326dfc59ee3b52f3834b17cb524504867e826812aa0fd5246` |
| `server/entity/ai/CaniacMeleeGoal.class` | `4abe54b3e21d7f5b44dcd60a65cb89db739d725c31fa185141b16770c18690f6` |
| `data/alexscaves/advancement/alexscaves/defeat_boundroid.json` | `f941be08de0302c47015df5a433c1f4a3849e9001a35c6c44815121511b39e0e` |
| `data/alexscaves/loot_table/entities/boundroid.json` | `eedb8e8e50d27cb5df2a3d896be59ce6f96de9b0554c19cca9526fc7dee835d4` |
| `data/alexscaves/tags/entity_type/glowing_entities.json` | `e7871cb77a0b9113ad571e44bf1baa0dee221b017fc3d3d2161990d691035819` |
| `data/alexscaves/tags/entity_type/notor_ignores.json` | `58c0b3dc90aadbdbc539e76d7d4d62e763ec97b58ec41177e013dd461801ca49` |
| `data/alexscaves/worldgen/biome/magnetic_caves.json` | `452f7f87a3cd576e0212301b15856c79a4cb2e77b5012141270473c25e31314d` |
| `data/minecraft/tags/entity_type/fall_damage_immune.json` | `bd98175dd579814c774eb23f1fd208073a3443453837c2850050f50c92e35aa5` |
| `data/alexscaves/advancement/alexscaves/defeat_brainiac.json` | `57b24b892648e70254ae5c0a2a7a304ff92cb40496072f01c6b07b82225652c4` |
| `data/alexscaves/loot_table/entities/brainiac.json` | `e980256852693e1544da74236adf3eed02a99335d92ebddb18f46e7eec7409f9` |
| `data/alexscaves/tags/entity_type/resists_acid.json` | `f75a16a98bde7d1a866a145def22e4f147caa7710607eeb2cf1e25ac0a2a5a17` |
| `data/alexscaves/tags/entity_type/resists_radiation.json` | `1bb63c275f31f6744c071cda8ced3e1225401c5aa1dff2ea7fa3c7949e46a6c4` |
| `data/alexscaves/worldgen/biome/toxic_caves.json` | `396e1d282725781721312aee1ed75ba80647b9bc340fe3671b4f28b0a031fd99` |
| `data/minecraft/tags/entity_type/ignores_poison_and_regen.json` | `e6cef4aad1708796a8258a9f457313592ae76a072fc4552711095ec414e33052` |
| `data/minecraft/tags/entity_type/inverted_healing_and_harm.json` | `e6cef4aad1708796a8258a9f457313592ae76a072fc4552711095ec414e33052` |
| `data/minecraft/tags/entity_type/sensitive_to_smite.json` | `e6cef4aad1708796a8258a9f457313592ae76a072fc4552711095ec414e33052` |
| `data/minecraft/tags/entity_type/undead.json` | `e6cef4aad1708796a8258a9f457313592ae76a072fc4552711095ec414e33052` |
| `data/alexscaves/advancement/alexscaves/defeat_caniac.json` | `92f2e9326e5ffa52a9c560fe65d15cd7dda6f9127df36fd491a72f36d3927032` |
| `data/alexscaves/loot_table/entities/caniac.json` | `3346859b400d975777bd14f4ee0a53ed0ead5654148bba72d9afa405aadf8fe4` |
| `data/alexscaves/tags/entity_type/candy_mobs.json` | `74f9df14aa4dbe81183bc64dc7716a49b36e9b91bab7391c152632af99a6439f` |
| `data/alexscaves/worldgen/biome/candy_cavity.json` | `bfec5318955206c4dcc2dd7cf6790b3bda58974e8260d2a725ba14adc88ba38c` |
