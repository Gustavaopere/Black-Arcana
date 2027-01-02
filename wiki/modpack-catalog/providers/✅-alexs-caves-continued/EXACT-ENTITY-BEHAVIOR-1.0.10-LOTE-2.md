# Evidência de comportamento de entidades, lote 2 (1.0.10)

Recorte: Atlatitan, Candicorn, Caramel Cube (com a poça `melted_caramel`) e Corrodent. Substitui o documento de mesmo nome retirado em 2026-12-27, que citava traços ausentes do repositório e do CI.

## Artefato e execuções

- `alexscaves-1.0.10-neoforge+1.21.1.jar` (CurseForge 1645389, arquivo 8856293; 75.279.314 bytes; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`).
- Criaturas e goals: [CI run 51840314569, job 160269320447](https://github.com/Gustavaopere/Black-Arcana/actions/runs/51840314569/job/160269320447), HEAD `79565c03f38`, `trace.txt` SHA-256 `94c646ed26ad40c5e171fc48a32708c1378a182b7554020b89d5d932b401c031`.
- Partes, mensagem de tecla, poça e tag de bloco: [CI run 52003331692, job 160788469978](https://github.com/Gustavaopere/Black-Arcana/actions/runs/52003331692/job/160788469978), HEAD `de351f7c01bf4e44fc934e55fa89945e8c4162a7`, `trace.txt` SHA-256 `a65f66d9837033c453091cd655a7a6bd2597ef845d8fef51a938a935ede08fb8`.
- Dano multiparte e `ACMultipartEntity`: [CI run 52004308900, job 160791627500](https://github.com/Gustavaopere/Black-Arcana/actions/runs/52004308900/job/160791627500), HEAD `03fee491c3d`, `trace.txt` SHA-256 `ea3fe78d5f1a1e6d8ff7bd3ba9ef57fbcdcab0a1d756f0f628d3c44fff6377ee`.
- Extrator: `docs/qa/alexscaves_1010_entity_probe.py` (`javap` sobre o JAR conferido por SHA-256). Os artefatos do CI expiram em 14 dias; o extrator refaz o traço.

## Membros traçados

Última coluna: comparação com o mesmo caminho no manifesto publisher 1.1.3. Igualdade de um membro não prova paridade das dependências.

| Membro | SHA-256 | 1.1.3 |
|---|---|---|
| `server/entity/ai/AnimalBreedEggsGoal.class` | `daa6e190d82914a08ea0f9d69c5c1af4cc914803c3b31d8d6dc02354031c1033` | idêntico |
| `server/entity/ai/AnimalHurtByTargetDefendBabiesGoal.class` | `64b44e9b2ac12e31a25a27d54ca188d5ce1fcba5c7bde079a708326094d59255` | idêntico |
| `server/entity/ai/AnimalLayEggGoal.class` | `5a785404cdedd5d28940835d4691404fdddc578e1936be0e04fd9d4f3ecfe9d8` | idêntico |
| `server/entity/ai/AtlatitanMeleeGoal.class` | `fe48cd68617b0ad5db38a562922629d9a08a0e72d05f59994c8b2280630068ae` | idêntico |
| `server/entity/ai/AtlatitanNibbleTreesGoal.class` | `dbd937c64c4f7190f390390dc7cc5847a1c4f22fba15c59f4055e8ebaa6daace` | idêntico |
| `server/entity/ai/CandicornMeleeGoal.class` | `09ed75480a4a2b08221ea0c5f0d3075cd7fb5885ff387e47f45ce33e18d9ae5e` | idêntico |
| `server/entity/ai/CorrodentAttackGoal.class` | `bb22fcc6535c8bb9c34bb953e7b044109ae3a2b992aa8b1cb1c3cfaf41900476` | idêntico |
| `server/entity/ai/CorrodentDigRandomlyGoal.class` | `d24d0fcf3ff68ed99d549c0fa41a5c65a73f4e2a0f11a09c1ef2bfa48489d6c0` | idêntico |
| `server/entity/ai/CorrodentFearLightGoal.class` | `72e57df6c5dd7af59d1a6127882126e4e5db5b947d48cb5e7f9ec594505daf95` | idêntico |
| `server/entity/ai/LookForwardsGoal.class` | `dd4dac5e0e48dd421df59d61cc4af9f122aa7f07b4bbfdbfcde3bb918e77c7f5` | idêntico |
| `server/entity/ai/MobTarget3DGoal.class` | `8a11ca3c6cf4baa6d8ab336557a09167a9272b0a11091f1c3e413ba8056ac14e` | idêntico |
| `server/entity/item/MeltedCaramelEntity.class` | `2338b0a8f579fbe8d71974c8a157c322598d3f17f50e1f6af4e352b7d9186512` | idêntico |
| `server/entity/living/AtlatitanEntity$1.class` | `ae4d1ff00bbb41d35b5e38f5f41403379ab0b1844345c27eda4b8cf0844985b7` | idêntico |
| `server/entity/living/AtlatitanEntity.class` | `0c5aa93e4db1dc3d8ecc2f8ee0575b1ef015395310665575fefe05298d1ace0d` | difere |
| `server/entity/living/CandicornEntity$1.class` | `cbc1dbefc51aa7fa4f7b6df8dc2792a1448cc3d9f8281e999013c6feed815be3` | idêntico |
| `server/entity/living/CandicornEntity$2.class` | `8dfc7d929b884067a8f7e7df97bde5a68a20f9268991778dd531cc2ee44416c0` | idêntico |
| `server/entity/living/CandicornEntity.class` | `280379cf4f8faf7e6757bde5c931f2139032f0f96cf955e88f911efe07bf6bb6` | difere |
| `server/entity/living/CaramelCubeEntity$AttackGoal.class` | `90ad800c71c2ab6f291f545934e053644bdb15f5c84c0de5ed645b5a34cf7e2a` | idêntico |
| `server/entity/living/CaramelCubeEntity$FloatGoal.class` | `5cd357827d269e06fba1445dab2dad76fb5ef03ee84dfd7b51e3c45eb3282453` | idêntico |
| `server/entity/living/CaramelCubeEntity$KeepOnJumpingGoal.class` | `dd35bc28389aee417b754754e07827d469dec31861dfbfc72a6a0cfb67003384` | idêntico |
| `server/entity/living/CaramelCubeEntity$MoveHelper.class` | `7e9000920b9e90915ce111ee227ec02a1e7f74ec987808fb0e6e71e9a4c07aba` | idêntico |
| `server/entity/living/CaramelCubeEntity$RandomDirectionGoal.class` | `784f9133b64be99afcd3744934803ab3f15aadc3ec184ee12a588f3134f2fe01` | idêntico |
| `server/entity/living/CaramelCubeEntity.class` | `8b2d804f4526ed380c0378077f22aad6ece1442aec6bb0ee7bb752090644e914` | idêntico |
| `server/entity/living/CorrodentEntity$DiggingMoveControl.class` | `fe0a82eb03e51c82d75586d665acf460082f77dee350514a471cb30a1b3de8dc` | idêntico |
| `server/entity/living/CorrodentEntity$DiggingNodeEvaluator.class` | `f48c08f199ac57ea633938548b9804ad2bc385ab635e52ca2f4e6b94c8682b45` | idêntico |
| `server/entity/living/CorrodentEntity$Navigator.class` | `746ef430ee2c07c98add65caa9a11242d193d78e66d937335c7923c3ae5d37e7` | idêntico |
| `server/entity/living/CorrodentEntity.class` | `f337f8f0433783e4606d60d0b690adcd5e6069c6f691924eb09dcf8ef106c58d` | idêntico |
| `server/entity/living/CorrodentTailEntity.class` | `665878b3c4912cf45a0bddf749c8df40e2ebe6bdde7863ffc1c0de65a91b5056` | idêntico |
| `server/entity/living/DinosaurEntity.class` | `26eaee0b19fdb8990a07f22f51082a8be0374a1419b3097ca66bd119ef69eb54` | idêntico |
| `server/entity/living/SauropodBaseEntity$SauropodMoveHelper.class` | `8123da4f29853db8e1d53f06ff3329df26e6f3e8d846f2db3ff675c6767b282d` | difere |
| `server/entity/living/SauropodBaseEntity.class` | `1886f552c8bfa48ef71f65a527ed5df0d3b0afe05f0337a57c0debf42df6112c` | difere |
| `server/entity/living/SauropodPartEntity.class` | `1d8d6eb11cc21a17c0b5aaf42530ceb641db3ae7a43c1d7c57689d22c44cb749` | idêntico |
| `server/entity/util/ACMultipartEntity.class` | `e1eaace7d12b2ca4ae293eccb933ff3389c1c60179b331a7c428229353b62c78` | idêntico |
| `server/message/MountedEntityKeyMessage.class` | `a6263c39f0525dc3757a465b820df2e4a591cf86039ee0af6abeeeaccc9110b8` | idêntico |
| `server/message/MultipartEntityMessage.class` | `80b85cf0eb8822a2815bc4a02bc7e5cb0751bd2920e8dfc17fe96bc5c37343aa` | idêntico |
| `data/alexscaves/advancement/alexscaves/defeat_corrodent.json` | `550185608c5af597850770b1d2f7eb2edda618d69c55859d3148774fa749a78e` | idêntico |
| `data/alexscaves/advancement/alexscaves/tame_candicorn.json` | `dcf47e05bd7b1b8dcf128fa511d729b05c50a9b47e4e0d8627bd7a004bd34ae8` | idêntico |
| `data/alexscaves/loot_table/entities/atlatitan.json` | `9761b330ce36398271af1d9d8b14deba2b6641a03cabe14231093300a0138b9b` | idêntico |
| `data/alexscaves/loot_table/entities/candicorn.json` | `36808af611f25ce17784c749cfe49d20ffe5709a80989bcb5cec270157648a7d` | idêntico |
| `data/alexscaves/loot_table/entities/caramel_cube.json` | `3ab93a94bd778692df625d6ecc63b15de7dbd160a6f90f6cba429a2d7710e3ae` | idêntico |
| `data/alexscaves/loot_table/entities/corrodent.json` | `2a884cb12695bd53861eba588130ac6ef8e3939e2403d53179f916a533973557` | idêntico |
| `data/alexscaves/tags/block/corrodent_blocks_digging.json` | `f6398c1fe93a3788926dd9bf2e903860148460b1807d03cc0879641240d3383c` | idêntico |

## Limites

Revisão estática manual. Nada foi executado em jogo. `ACCompat.*`, comportamento herdado de `Monster`/`TamableAnimal` e valores de configuração não foram inspecionados.
