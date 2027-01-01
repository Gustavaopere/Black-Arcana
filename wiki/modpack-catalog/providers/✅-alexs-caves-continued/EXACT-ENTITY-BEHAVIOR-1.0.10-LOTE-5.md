# Evidência de comportamento de entidades, lote 5 (1.0.10)

Recorte: Gumbeeper, Gossamer Worm, Gingerbread Man e Gum Worm.

## Artefato e execuções

- `alexscaves-1.0.10-neoforge+1.21.1.jar` (CurseForge 1645389, arquivo 8856293; 75.279.314 bytes; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`).
- Criaturas, goals, mensagens e recursos: [CI run 52004308900, job 160791627500](https://github.com/Gustavaopere/Black-Arcana/actions/runs/52004308900/job/160791627500), HEAD `03fee491c3d76ddb6e7901d75d69b9bf806da898`, `trace.txt` SHA-256 `ea3fe78d5f1a1e6d8ff7bd3ba9ef57fbcdcab0a1d756f0f628d3c44fff6377ee`.
- Tags de entidade e biomas: [CI run 52057940733, job 160964019435](https://github.com/Gustavaopere/Black-Arcana/actions/runs/52057940733/job/160964019435), HEAD `71c37aa80608df0ce93f4512ae7976fd7255379a`, `trace.txt` SHA-256 `4fafd39e1c99297dff35f3f13af68254c8c4472150038c38e963944e5be9a2ea`.
- Tags de item e estrutura: [CI run 52292043353, job 161717717260](https://github.com/Gustavaopere/Black-Arcana/actions/runs/52292043353/job/161717717260), HEAD `fa713b3a78972000053be5d36da5e05b4644a054`, `trace.txt` SHA-256 `3c4e73167770318676bc0addcccfbe93e37d0591baa76c9521110aeb6fc95252`.
- Segmentos, cauda, gumball, atualizador de animações, gancho e tags de bloco: [CI run 52831623352, job 163542520484](https://github.com/Gustavaopere/Black-Arcana/actions/runs/52831623352/job/163542520484), HEAD `608ca6b67317f800f6384006bdb45fafedc770bb`, `trace.txt` SHA-256 `b3a29e043d4db6d86cdb76db44e28c1b48e800ea6703e129a4306f560fac77c2`.
- Extrator: `docs/qa/alexscaves_1010_entity_probe.py` (`javap` sobre o JAR conferido por SHA-256). Os artefatos do CI expiram em 14 dias; o extrator refaz o traço.

## Membros traçados

Última coluna: comparação com o mesmo caminho no manifesto publisher 1.1.3. Igualdade de um membro não prova paridade das dependências.

| Membro | SHA-256 | 1.1.3 |
|---|---|---|
| `citadel/animation/AnimationHandler.class` | `a375ccbedfc602ad02fafc9028aa54bfd90d71b5c2fe185fa609c73d96c8fc2c` | idêntico |
| `server/entity/ai/AnimalRandomlySwimGoal.class` | `94f9409334e179b9c29b60ac0413790c9a1d6be484833018164b3364161e9698` | idêntico |
| `server/entity/ai/GingerbreadManAttackGoal.class` | `d0663aa1dc067ad472335f33e1e63de2d4b9c82d16f0f7f6aa987307a513b609` | idêntico |
| `server/entity/ai/GingerbreadManFleeGoal.class` | `47f7efd83100d1ae2f51bd3adeed9dacf827c7e00ef0b227fdf71288720976a2` | idêntico |
| `server/entity/ai/GingerbreadManOpenDoorGoal.class` | `91ff66e3101ac4e3ffcb8374484b3be82fd57d4248c9baec6c80de095d19ccdf` | idêntico |
| `server/entity/ai/GingerbreadManStealGoal.class` | `b6ae64af30ce2ff6432a8ae610b5f8b1244c1456e1ad1397b1221e30fd7a738b` | idêntico |
| `server/entity/ai/GingerbreadManStoreStolenItemsGoal.class` | `fbc1e875f7e25d06136ea6d09d46ffc3fa1bdd02f64e2be896c00ae5cadb2e41` | idêntico |
| `server/entity/ai/GingerbreadManTargetEverythingGoal.class` | `fff888571e8f9274ce689e5ea87cb24c200de05f0d1a252b84a31326d3a955ad` | idêntico |
| `server/entity/ai/GroundPathNavigatorNoSpin.class` | `db774c9649f6a77326dfc59ee3b52f3834b17cb524504867e826812aa0fd5246` | idêntico |
| `server/entity/ai/GumWormAttackGoal.class` | `2b15cb9ef6c53b36c5327c870773d780dfedc9905c636497696dbb037e681383` | idêntico |
| `server/entity/ai/GumWormDestroyGobthumperGoal.class` | `84d57376ed87ba936eb24606a969fc28dcd84cfd706388273ac8b9b02ce9a67b` | idêntico |
| `server/entity/ai/GumWormDigRandomlyGoal.class` | `766b6974237426f2b48d676faa133e9d88cfaac74222c2741edd2e52f9d60bb7` | idêntico |
| `server/entity/ai/GumWormLeapRandomlyGoal.class` | `2f97fb12de6c024240860cca8bdfa1ffb5c0c8ef7ca010a08d78abe2699a9574` | idêntico |
| `server/entity/ai/GumWormRidingGoal.class` | `07831a24079a3c0776aa0fa6f2b6b4838ad7a46675eeef757d6b6cb2c296e324` | idêntico |
| `server/entity/ai/MobTargetItemGoal$1.class` | `4c89cc4b7f07d020551cdd581b8e551640e18a8ac3869089234ace22835d1c2f` | idêntico |
| `server/entity/ai/MobTargetItemGoal$Sorter.class` | `30675a76f84cf4c36ef3ddadb91ee035c2424d989e134b9606493abe2da8f2aa` | idêntico |
| `server/entity/ai/MobTargetItemGoal.class` | `25ac931df9169cc43288c9ca3c835b600253dc50b8f2807cc3c1e0982235b7f5` | idêntico |
| `server/entity/ai/MobWanderThroughStructureGoal.class` | `faf86528e9be46064b5f8c1903b7074e3d284462ac50ceb0a600b813125c094b` | idêntico |
| `server/entity/ai/VerticalSwimmingMoveControl.class` | `ecb1753147d2160b44fc3e447a64076a1c579df2f2c8be83772b525f93c83f34` | idêntico |
| `server/entity/item/CandyCaneHookEntity.class` | `e590bb67ea2b594861a30b05a5099fbd5eafe2920ff867883aaa6fd7cec478f8` | difere |
| `server/entity/item/GumballEntity.class` | `343cc816bcb545241205a6dd1f94c34c37990273aa360bfc82c9fb9485f0f535` | difere |
| `server/entity/living/GingerbreadManEntity$SitGoal.class` | `bda922987de9fb1613dee37d33525eb8b86c70edbcee2dec9a53fe18c18536ad` | difere |
| `server/entity/living/GingerbreadManEntity.class` | `ad5a7135dd3dee7444cb2854e4acf974a8b8699e30adbabedbd916f294b40944` | difere |
| `server/entity/living/GossamerWormEntity$AvoidHurtGoal.class` | `62c920fcde010a279fd0ff333045e8ccdb3b0dde37916ada977a24411c326340` | idêntico |
| `server/entity/living/GossamerWormEntity.class` | `ce029682f6006de9cd9118826248091f1d4683bafecaa2ed0263c05f84e2f226` | idêntico |
| `server/entity/living/GossamerWormPartEntity.class` | `91d690cca2ca715ac55e2b80a2a18bb5b79aa90e748415eb7d91121736136efd` | idêntico |
| `server/entity/living/GumWormEntity$MoveController.class` | `467f43aad758c30420b68faf0479f056643c1a8b35e88e3d1405211034d1d4d2` | difere |
| `server/entity/living/GumWormEntity$Navigator.class` | `8383898a2682f0337c7e84fa100fa051a6731f5a9818396090c2010ac05f07f4` | difere |
| `server/entity/living/GumWormEntity.class` | `3995265776c48c419705e69df45ded2ae5f765bd2ab5d0dc12efb33034bf7eff` | difere |
| `server/entity/living/GumWormSegmentEntity.class` | `b112e1b579368872a45464510902b2a6a728e38cdd8d320aa59bb9aa0013e09c` | difere |
| `server/entity/living/GumbeeperEntity$1.class` | `bd20eb4862d8f258ae55ad54ce3c48fda0b41b2cf00a696e4e64840d2fba9a33` | idêntico |
| `server/entity/living/GumbeeperEntity$AttackGoal.class` | `41090542d6974f69a0464ec5b014d13a504e2c276f661a598a717566c09a9151` | idêntico |
| `server/entity/living/GumbeeperEntity.class` | `6a24f05a730218352a083da32f233c3d48fb5f85a6f24f1ba45d78c422b0266c` | idêntico |
| `server/entity/util/ACMultipartEntity.class` | `e1eaace7d12b2ca4ae293eccb933ff3389c1c60179b331a7c428229353b62c78` | idêntico |
| `server/entity/util/TargetsDroppedItems.class` | `b0af1ba8fcee4d67fa999946495bf47ac0ed6c2d83954180ee0fe3e3406aa5a4` | idêntico |
| `server/message/MultipartEntityMessage.class` | `80b85cf0eb8822a2815bc4a02bc7e5cb0751bd2920e8dfc17fe96bc5c37343aa` | idêntico |
| `data/alexscaves/advancement/alexscaves/defeat_gum_worm.json` | `0bbe4b851154f9d0fba01f83c984997e1a8f16964e612943980acc69996d8367` | idêntico |
| `data/alexscaves/advancement/alexscaves/defeat_gumbeeper.json` | `0a6c1429a9678b78ecbe7ef679be50ebffec82ec5c038ae5090f758f47edaedf` | idêntico |
| `data/alexscaves/loot_table/entities/gingerbread_man.json` | `a8b888f741e9c807609bd0d087ca9097688eeb45c2e798a49a596c8bb6cac835` | idêntico |
| `data/alexscaves/loot_table/entities/gossamer_worm.json` | `8bd530315873ccffdb7364512db8c905bb6afcd8194dc036c64c587a8b61d510` | idêntico |
| `data/alexscaves/loot_table/entities/gum_worm.json` | `832a88a4e1c1a95b3ed12422766044216ea8a1f5fc5513dc02a03d6d1c2ad02d` | idêntico |
| `data/alexscaves/loot_table/entities/gumbeeper.json` | `ae484950b36fc225e181fb44dc5e2d8d0fbede88cd96f3746a0443a04163fdbc` | idêntico |
| `data/alexscaves/tags/block/gum_worm_blocks_digging.json` | `0dc17106283d8f9109cbb2536c85fb698db4d2258a27905cf98d9aca5322ee21` | idêntico |
| `data/alexscaves/tags/block/gum_worm_favored_digging.json` | `7e6ff89caaff0de819c21664a32d1c38af7ea4892b4aacf9b827becd33af5b53` | idêntico |
| `data/alexscaves/tags/entity_type/candy_mobs.json` | `74f9df14aa4dbe81183bc64dc7716a49b36e9b91bab7391c152632af99a6439f` | idêntico |
| `data/alexscaves/tags/entity_type/glowing_entities.json` | `e7871cb77a0b9113ad571e44bf1baa0dee221b017fc3d3d2161990d691035819` | idêntico |
| `data/alexscaves/tags/entity_type/seafloor_denizens.json` | `8f688e5ac71562265abe6ab76c0ad339318709e1a774ec382b926ee2f137f6f5` | idêntico |
| `data/alexscaves/tags/item/gingerbread_man_steals.json` | `59c2591008e62e6bb91011202fa7aa2200fd950f9da55d309dbf0bea243682f8` | idêntico |
| `data/alexscaves/tags/worldgen/structure/gingerbread_men_wander_through.json` | `dfaecfccafbb3bea98469da42500e2c916192f44a7e774b80ab54c508f138c1d` | idêntico |
| `data/alexscaves/worldgen/biome/abyssal_chasm.json` | `541769de5d56ef890e0b20fb317a6602f1ac32ca0d87c949ef5bbba5fd74d830` | idêntico |
| `data/alexscaves/worldgen/biome/candy_cavity.json` | `bfec5318955206c4dcc2dd7cf6790b3bda58974e8260d2a725ba14adc88ba38c` | idêntico |
| `data/alexscaves/worldgen/structure/gingerbread_town.json` | `7a183853a5ef8dfb64d99d1ed4bd2003d5056b0e0e2de2c33c5f8b1668ee55d7` | idêntico |
| `data/c/tags/entity_type/creepers.json` | `fd4a42811712fdf8299ae294b6c8e985ab4f09f523d917c4ec6ab6333c6863fa` | idêntico |
| `data/minecraft/tags/entity_type/fall_damage_immune.json` | `bd98175dd579814c774eb23f1fd208073a3443453837c2850050f50c92e35aa5` | idêntico |

## Limites

Revisão estática manual. Nada foi executado em jogo. `ACCompat.*`, comportamento herdado das classes do Minecraft, itens produzidos pelas criaturas e valores de configuração não foram reinspecionados aqui.
