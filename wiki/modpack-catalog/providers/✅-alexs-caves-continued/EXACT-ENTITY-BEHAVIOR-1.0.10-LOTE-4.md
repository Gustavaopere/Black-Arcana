# Evidência de comportamento de entidades, lote 4 (1.0.10)

Recorte: Gammaroach, Gloomoth, Gummy Bear e Grottoceratops. Substitui o documento de mesmo nome retirado em 2026-12-27, que citava traços ausentes do repositório e do CI.

## Artefato e execuções

- `alexscaves-1.0.10-neoforge+1.21.1.jar` (CurseForge 1645389, arquivo 8856293; 75.279.314 bytes; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`).
- Criaturas, goals e recursos: [CI run 52004308900, job 160791627500](https://github.com/Gustavaopere/Black-Arcana/actions/runs/52004308900/job/160791627500), HEAD `03fee491c3d76ddb6e7901d75d69b9bf806da898`, `trace.txt` SHA-256 `ea3fe78d5f1a1e6d8ff7bd3ba9ef57fbcdcab0a1d756f0f628d3c44fff6377ee`.
- Goals do Underzealot, tags de entidade e biomas: [CI run 52057940733, job 160964019435](https://github.com/Gustavaopere/Black-Arcana/actions/runs/52057940733/job/160964019435), HEAD `71c37aa80608df0ce93f4512ae7976fd7255379a`, `trace.txt` SHA-256 `4fafd39e1c99297dff35f3f13af68254c8c4472150038c38e963944e5be9a2ea`.
- Atualizador de animações, ovo de dinossauro e tags de bloco: [CI run 52831623352, job 163542520484](https://github.com/Gustavaopere/Black-Arcana/actions/runs/52831623352/job/163542520484), HEAD `608ca6b67317f800f6384006bdb45fafedc770bb`, `trace.txt` SHA-256 `b3a29e043d4db6d86cdb76db44e28c1b48e800ea6703e129a4306f560fac77c2`.
- Extrator: `docs/qa/alexscaves_1010_entity_probe.py` (`javap` sobre o JAR conferido por SHA-256). Os artefatos do CI expiram em 14 dias; o extrator refaz o traço.

## Membros traçados

Última coluna: comparação com o mesmo caminho no manifesto publisher 1.1.3. Igualdade de um membro não prova paridade das dependências.

| Membro | SHA-256 | 1.1.3 |
|---|---|---|
| `citadel/animation/AnimationHandler.class` | `a375ccbedfc602ad02fafc9028aa54bfd90d71b5c2fe185fa609c73d96c8fc2c` | idêntico |
| `server/block/DinosaurEggBlock.class` | `ea161150b61ae26ce398b3e968f3f845bc41921ec4c313af85ead2148075ab3f` | difere |
| `server/entity/ai/AnimalBreedEggsGoal.class` | `daa6e190d82914a08ea0f9d69c5c1af4cc914803c3b31d8d6dc02354031c1033` | idêntico |
| `server/entity/ai/AnimalLayEggGoal.class` | `5a785404cdedd5d28940835d4691404fdddc578e1936be0e04fd9d4f3ecfe9d8` | idêntico |
| `server/entity/ai/GloomothFindLightGoal.class` | `b4d44581769cca1fc345f8c0ba87f909eb1d5ad45b437bf82dc92b94f7f658f7` | idêntico |
| `server/entity/ai/GloomothFleeMothBallsGoal.class` | `68d6e6dcd73a10a123a649fafe8af9b8c1a0e20891dec61deed0126653d18af1` | idêntico |
| `server/entity/ai/GloomothFlightGoal.class` | `202570c6ab890bce52cda902183517f5c7a082f83e0e6b2a0fc2ad2b8fd0ad6d` | idêntico |
| `server/entity/ai/GrottoceratopsEatPlantsGoal.class` | `84b2eaa753d4af80bac4e40c0111770d6438ab1319eab2b43a8f8a28f6e38eeb` | idêntico |
| `server/entity/ai/GrottoceratopsMeleeGoal.class` | `42a885d6b4e9fc3cfbb59c4152a7a496b890e0b723c974e15c12088f61fb0ed1` | idêntico |
| `server/entity/ai/GummyBearBackScratchGoal.class` | `33e55bb961544e533c5c5b4a86a8387968cf65f551d9b794ac1d9f143450b27e` | idêntico |
| `server/entity/ai/GummyBearMeleeGoal.class` | `ba18332ebbe601d63be44646a02050471ff41eeab7a6d4ef1f167c302bf34afc` | idêntico |
| `server/entity/ai/UnderzealotCaptureSacrificeGoal.class` | `887cccc363858f53da4da3b06ed174d9a6304c4468e809a95bcb8a59151fab5d` | idêntico |
| `server/entity/ai/UnderzealotSacrificeGoal.class` | `c0d0c728bd4b2154a0cfcb9daf75f452bf58ed786f3dc0f101385cbf7e239281` | idêntico |
| `server/entity/living/DinosaurEntity.class` | `26eaee0b19fdb8990a07f22f51082a8be0374a1419b3097ca66bd119ef69eb54` | idêntico |
| `server/entity/living/GammaroachEntity$MeleeGoal.class` | `9037560d0714aa22034439034acea723ca26e9c72fc59786ff0ad661fd9783a8` | idêntico |
| `server/entity/living/GammaroachEntity.class` | `f00a1d2d52681643aa00f3dd20d7d4231b78498a9aed988e854c88f81e94cc1c` | idêntico |
| `server/entity/living/GloomothEntity$1.class` | `ddb05dfea8147d355fdca28283da123b42a39b740f1eeef6b341e1c77f62aeb5` | idêntico |
| `server/entity/living/GloomothEntity$FlightMoveHelper.class` | `dd6f9d2d904f9a3ac8de8776a8b8b3ce691663e5af83c97a92c4895868d82eb7` | idêntico |
| `server/entity/living/GloomothEntity.class` | `d8dd4c8df00690fa671ab3373c2fc17b1f28cd753a284b09172e300515559a54` | idêntico |
| `server/entity/living/GrottoceratopsEntity.class` | `0c6f4cd9ccfb78da5a637a75f58a65a3233d62237c3c4202e151ac10dacd5c8c` | idêntico |
| `server/entity/living/GummyBearEntity$1.class` | `934d8faf8c9136fa12a2615db459101093bdcf092595ed5f2625ac7b697b3626` | idêntico |
| `server/entity/living/GummyBearEntity$2.class` | `8357c0eff5edea67a0859772cdacd9efe9175e06ab179184a51532c38d092877` | idêntico |
| `server/entity/living/GummyBearEntity$3.class` | `877acfcc778cf03accff324fc531ad228b730f87e0e5467222a1f76d83ce3301` | idêntico |
| `server/entity/living/GummyBearEntity$4.class` | `e80c3851274d2c5af3c328433e21b0c614b337b085d871f31cb295b2bf76ecb5` | idêntico |
| `server/entity/living/GummyBearEntity$ProtectBabiesGoal.class` | `f7631123871e44319e38b8ba348d4e3fd9cdba127d504079f7b4a3c525ff6c50` | idêntico |
| `server/entity/living/GummyBearEntity$SitGoal.class` | `c201806bd2dde7a991bd32bcf7f3adc3a3c2f1887b8ce0822978ab0362df1602` | idêntico |
| `server/entity/living/GummyBearEntity.class` | `46c685cfbe9273430ce95d8eda27a75b086978dd3e3a216b83e3d485ba1c2191` | idêntico |
| `data/alexscaves/advancement/alexscaves/breed_grottoceratops.json` | `5c688920b4d213f73983cac36c1eaddf37087021e728f86b8f479507e24b1105` | idêntico |
| `data/alexscaves/advancement/alexscaves/defeat_big_dinosaur.json` | `85d721aa0920744b26777d74b371445f7e1bb0f3b658e0bed6a950c563652d32` | idêntico |
| `data/alexscaves/advancement/alexscaves/defeat_gloomoth.json` | `108bfbdd1f3456d332f6b567456582e41dca85ebe2c02f3bbe4a833231846337` | idêntico |
| `data/alexscaves/advancement/alexscaves/discover_dinosaur.json` | `e312964d3bb6caed615d5aeace318ad4b5a47866b37ee128e63d50f1c63c3e96` | idêntico |
| `data/alexscaves/advancement/alexscaves/feed_gammaroach.json` | `010644892c8853a842bd94febac8533e9ba396d12e9d90c63824fc49105039cc` | idêntico |
| `data/alexscaves/advancement/alexscaves/feed_gummy_bear.json` | `d1f93fa8a44e82dd138a3b3b5765f6e3b2946e877b99414ec82c3c5dc31a67f4` | idêntico |
| `data/alexscaves/loot_table/entities/gammaroach.json` | `4008c47223bebb6031388ef3793a3a8880465581ad40a044aeb3366ae3f037be` | idêntico |
| `data/alexscaves/loot_table/entities/gloomoth.json` | `d0324b4a3286b1ca0de9f209e23e770325a6f57fcde191a4a950b2e2a60352cc` | idêntico |
| `data/alexscaves/loot_table/entities/grottoceratops.json` | `c1a82743af31cdb8a9d6a91817bfff26dcd82c642029f0088ae8cb778b4f93c3` | idêntico |
| `data/alexscaves/loot_table/entities/gummy_bear.json` | `794a4ff55bbb853c919794e4d2f4b68ca65166e902d14ffb9e864bd79369eb24` | idêntico |
| `data/alexscaves/tags/block/dinosaurs_spawnable_on.json` | `b33f78d9255827d3a04b3019057603a9047d5603e109e2f66caeecdaf570dee4` | idêntico |
| `data/alexscaves/tags/block/dirt_like.json` | `265b73ad896963a35db12b2d65d41655e2fead09fd68c488632c061fdb6eef01` | idêntico |
| `data/alexscaves/tags/block/gloomoth_light_sources.json` | `9aeda81133fcd264d5968a8cf77ce272e2d0645d07d0a7752642cc8bf767a866` | idêntico |
| `data/alexscaves/tags/block/grottoceratops_food_blocks.json` | `ecbfa10aa2acb002e8294c87b8606c1aff948120d51a489ca2e25f9b55b6d382` | idêntico |
| `data/alexscaves/tags/entity_type/candy_mobs.json` | `74f9df14aa4dbe81183bc64dc7716a49b36e9b91bab7391c152632af99a6439f` | idêntico |
| `data/alexscaves/tags/entity_type/dinosaurs.json` | `73b72df9a9b05c7c963dee805ebb278627bc681cbe48e0559cb194e99a1ddc33` | idêntico |
| `data/alexscaves/tags/entity_type/resists_radiation.json` | `1bb63c275f31f6744c071cda8ced3e1225401c5aa1dff2ea7fa3c7949e46a6c4` | idêntico |
| `data/alexscaves/worldgen/biome/candy_cavity.json` | `bfec5318955206c4dcc2dd7cf6790b3bda58974e8260d2a725ba14adc88ba38c` | idêntico |
| `data/alexscaves/worldgen/biome/forlorn_hollows.json` | `9f5007c6eedec79dbf1be3f9248287350ece6474545a96b2cb4667a86ef071a5` | idêntico |
| `data/alexscaves/worldgen/biome/primordial_caves.json` | `8d6433996847b4728aaf736fa1e4fcc2f58680353716ec55e31651de0714fd36` | idêntico |
| `data/alexscaves/worldgen/biome/toxic_caves.json` | `396e1d282725781721312aee1ed75ba80647b9bc340fe3671b4f28b0a031fd99` | idêntico |
| `data/minecraft/tags/entity_type/arthropod.json` | `b7cb8ff83eea90934888c4ffc30f41c6096dbd08f1460c201bfb51228cff3e99` | idêntico |
| `data/minecraft/tags/entity_type/fall_damage_immune.json` | `bd98175dd579814c774eb23f1fd208073a3443453837c2850050f50c92e35aa5` | idêntico |
| `data/minecraft/tags/entity_type/sensitive_to_bane_of_arthropods.json` | `b7cb8ff83eea90934888c4ffc30f41c6096dbd08f1460c201bfb51228cff3e99` | idêntico |

## Limites

Revisão estática manual. Nada foi executado em jogo. `ACCompat.*`, comportamento herdado das classes do Minecraft, itens produzidos pelas criaturas e valores de configuração não foram reinspecionados aqui.
