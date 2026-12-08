# Evidência — worldgen, invocação e recompensa de frames 8.9.0

## Escopo

Recorte 238→242 (+4): dois Features registrados de dungeons com algoritmos distintos, boss_spawner server ticking independente e ItemFrameGemsProcessor como efeito de loot na colocação de estruturas. Não repetir nove rogue spawners, invaders, sigil ou Boss Summoner; deep e surface são placements dos mesmos Features, quatro towers são consumidores da mesma transformação. As fichas certificam algoritmo e efeito sem assumir configuração instalada, paridade binária ou QA. Identidade física anterior em [EVIDENCE-8.9.0-PHYSICAL-DRIFT.md](EVIDENCE-8.9.0-PHYSICAL-DRIFT.md), modlist publicada ainda 8.8.0.

## Gates stock

Quatro biome modifiers blacklist (fase ADD, UNDERGROUND_STRUCTURES): warm_ocean, lukewarm_ocean, cold_ocean, frozen_ocean, deep_frozen_ocean, deep_lukewarm_ocean, deep_cold_ocean, ocean, deep_ocean, deep_dark excluídos. Cada JSON contém forge:conditions apotheosis:module adventure (legado); interpretação no host não confirmada. AdventureConfig Generation Dimension Whitelist default overworld; canGenerateIn usa resource key. Configs/placements especificados nas fichas. Acesso a NBT de estruturas não decodificado: hashes de template obtidos por tree, não alegação de inspeção do conteúdo. Escopo N2 delimitado à lógica própria do provider e aos parâmetros/efeitos explícitos, não ao layout decorativo ou quantidade de frames no template.

## Classes consultadas

| Classe | Blob SHA-1 |
|---|---|
| [gen/BossDungeonFeature.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/gen/BossDungeonFeature.java) | `5c90f8e5b6857cc9c45bf5003b9e23d03255e68a` |
| [gen/BossDungeonFeature2.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/gen/BossDungeonFeature2.java) | `64ebce986a13d7b4c19f158a4525e8b170ba9858` |
| [gen/ItemFrameGemsProcessor.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/gen/ItemFrameGemsProcessor.java) | `f2f80f7c815808d17c92e13527b9199b6a6d225b` |
| [mobs/BossSpawnerBlock.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/mobs/BossSpawnerBlock.java) | `34f392746686873ad70e31bc3e8f0a6262a73b98` |
| [gen/SuccessChanceFeatureConfig.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/gen/SuccessChanceFeatureConfig.java) | `6a5afa3f80e27c39acacc1470030dfdf8281dfcc` |
| [gen/BlacklistModifier.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/gen/BlacklistModifier.java) | `f9bf6778cc873573049ba07d9a3681c820169507` |
| [AdventureConfig.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/AdventureConfig.java) | `374372e46c77188ce86dfb0f00201d32f8d89083` |
| [tiers/GenContext.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/tiers/GenContext.java) | `a0c86979a54a3ecc34ce4d36b02b2049f618e103` |
| [mobs/types/Invader.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/mobs/types/Invader.java) | `0ec3e90b6d59db937c62139c388231cecf41ea66` |
| [Apoth.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/java/dev/shadowsoffire/apotheosis/Apoth.java) | `8d769dc50cccffe83e668564c94b743c0dbbdd35` |

## JSON lidos diretamente

| Recurso | Blob SHA-1 |
|---|---|
| [worldgen/configured_feature/boss_dungeon.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/resources/data/apotheosis/worldgen/configured_feature/boss_dungeon.json) | `5c58b7d79f845a402e8ac3e7528e8cf68c782c5f` |
| [worldgen/configured_feature/boss_dungeon_2.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/resources/data/apotheosis/worldgen/configured_feature/boss_dungeon_2.json) | `470c0966778f4425d0e476fcdb219882386bf7ba` |
| [worldgen/placed_feature/boss_dungeon.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/resources/data/apotheosis/worldgen/placed_feature/boss_dungeon.json) | `c098beb4b5fbb7865bd615ed2888734c1e631792` |
| [worldgen/placed_feature/boss_dungeon_deep.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/resources/data/apotheosis/worldgen/placed_feature/boss_dungeon_deep.json) | `9454eacfc920cd438ee0b9bcade2871af6e94c81` |
| [worldgen/placed_feature/boss_dungeon_2.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/resources/data/apotheosis/worldgen/placed_feature/boss_dungeon_2.json) | `1012048c6e9a608ef55e84cb02cda4d5505328ad` |
| [worldgen/placed_feature/boss_dungeon_2_deep.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/resources/data/apotheosis/worldgen/placed_feature/boss_dungeon_2_deep.json) | `15f998a07385bd9596d48358d948cbb96f1a6fae` |
| [neoforge/biome_modifier/boss_dungeon.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/resources/data/apotheosis/neoforge/biome_modifier/boss_dungeon.json) | `dce0eb07cb6570c63d60438056a6acea3c8d6423` |
| [neoforge/biome_modifier/boss_dungeon_deep.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/resources/data/apotheosis/neoforge/biome_modifier/boss_dungeon_deep.json) | `34290ea95dee06fa4a9d860bfbc3e671b0d6037d` |
| [neoforge/biome_modifier/boss_dungeon_2.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/resources/data/apotheosis/neoforge/biome_modifier/boss_dungeon_2.json) | `01685e2edc0ef40410115b142ece698ae8df76c7` |
| [neoforge/biome_modifier/boss_dungeon_2_deep.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/resources/data/apotheosis/neoforge/biome_modifier/boss_dungeon_2_deep.json) | `6b794fe75513d525f5ed7b95913812fcd583a735` |
| [worldgen/processor_list/item_frame_gems.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/resources/data/apotheosis/worldgen/processor_list/item_frame_gems.json) | `4a736a8845e4a66c0525b890b82b3eb01ebecd87` |
| [worldgen/template_pool/tower_main.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/resources/data/apotheosis/worldgen/template_pool/tower_main.json) | `193566303d1b256f6d4c302ed41f4c1e0d9686a1` |
| [worldgen/template_pool/tower_leaf.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/resources/data/apotheosis/worldgen/template_pool/tower_leaf.json) | `9e33e4a8e2eee6468821fd8b082c06be5b569bfb` |
| [worldgen/template_pool/tower_sand.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/resources/data/apotheosis/worldgen/template_pool/tower_sand.json) | `eef0ea771cb8fe4b8d9f57cf24887ee2378e6db2` |
| [worldgen/template_pool/tower_spruce.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/resources/data/apotheosis/worldgen/template_pool/tower_spruce.json) | `b5f79d9409cf7f53dfa437c8f20c21070f39c939` |
| [worldgen/structure_set/towers.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/resources/data/apotheosis/worldgen/structure_set/towers.json) | `5ddc9408b0fe32ce99891cf37b2265b17120cb7d` |

## Templates identificados na tree, não decodificados

| Recurso | Blob SHA-1 |
|---|---|
| [structure/boss_1.nbt](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/resources/data/apotheosis/structure/boss_1.nbt) | `dfcd26291bb41c533d22bbbd8599a9bbb6963c39` |
| [structure/tower_leaf.nbt](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/resources/data/apotheosis/structure/tower_leaf.nbt) | `27b8fec5726fb1a03e493d4cef3ed6e89375c9df` |
| [structure/tower_main.nbt](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/resources/data/apotheosis/structure/tower_main.nbt) | `6530a5cd296a45fb263ee1b1f8cfa806e5522055` |
| [structure/tower_sand.nbt](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/resources/data/apotheosis/structure/tower_sand.nbt) | `b19fab4f15a436ae8cb67faef35ad4f4821cdb7d` |
| [structure/tower_spruce.nbt](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/main/resources/data/apotheosis/structure/tower_spruce.nbt) | `8b68c20df8a9f8c8a778abdef279fabdd9fc00f8` |

Reproduzir com git show e git rev-parse na revisão `7dd7cec26830074f1745529eb8f1f533092733d0`; não confundir SHA-1 Git blob com hash de JAR. Próxima fronteira: trades de Wandering Trader (AutomaticAffixTrade/AffixTrade/TieredTrade, 36 recursos), loot/reward condicionais de gateways e critérios de universo. `NO_MUTATION`, fail-closed, `NOT_TESTED`.

## Complemento 8.8.0 — fronteira causal de worldgen e spawner

Comparação de árvores não truncadas [Apotheosis 8.8.0](https://github.com/Shadows-of-Fire/Apotheosis/tree/e825cd9dcb9a6fff5e163659812ff32390e343a6) e [8.9.0](https://github.com/Shadows-of-Fire/Apotheosis/tree/7dd7cec26830074f1745529eb8f1f533092733d0). Em src/main/resources/data/apotheosis/{worldgen,structure,neoforge/biome_modifier} e prefixos equivalentes gerados: 30/30 blobs iguais (6 biome modifiers, 5 NBTs de estrutura, 3 configured features, 6 placed features, 1 processor list, 4 structures, 1 structure set, 4 template pools). Identidade de NBT Git não significa decodificação de seu conteúdo. Dez Java blobs de gen/, BossSpawnerBlock, InvaderRegistry, Invader e AdventureConfig: nove iguais, somente Invader.java alterado. Todos os registros de boss_dungeon, boss_dungeon_2, boss_spawner (bloco e tickingBlockEntity SERVER), rogue_spawner e item_frame_gems constam de Apoth.java 8.8.0 (blob 7a26c869e82ba1376746dffa7c5a4822d19fd3f2).

Consequência material para a versão declarada: [Invader.java 8.8.0](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/mobs/types/Invader.java), blob 6f46c81c3a3fb517702fb5af2f69f34f5abd2f50, em initBoss(Mob,GenContext,LootRarity) seleciona slot garantido e, somente se stack não vazia e nível ServerLevelAccessor, consulta INVADER_SPAWN_RULES pela dimension type. A 8.8.0 chama rules.cursed().orElse(AdventureConfig.curseBossItems) sem testar rules nulo; assim ausência de data map nessa rota pode lançar NullPointerException antes de setDropChance(2F), modifyBossItem, BOSS_KEY/RARITY_KEY, cura final e appendBonusLoot. Efeitos, atributos, nome e equipamento anteriores podem já ter sido solicitados; não é uma transação com rollback. A 8.9.0 (0ec3e90b6d59db937c62139c388231cecf41ea66) introduz fallback Optional.empty para rules nulo. O bloco de Boss Spawner já foi substituído por AIR antes de createBoss: não inferir restituição em caso de falha. Não implica NPE em todo spawn, nem que exista dimension type sem map no modpack. Dungeons apenas colocam o bloco, não invocam a entidade no mesmo callback. Gear set Pinnacle e pool de gemas podem variar entre releases mesmo com Feature/processor iguais; ver ELITES-8.8.0.md, ELITES-8.9.0.md e GEMS-LUNAR-MAGESLAYER-8.9.0.md.

A evidência delimita os quatro contratos na versão declarada sem afirmar paridade binária, execução ou identidade da instalação. Não modifica certificado vigente 8.9.0. NO_MUTATION / fail-closed.
