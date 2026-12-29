# Evidência de comportamento de entidades, lote 3 (1.0.10)

Recorte: Ferrouslime, Deep One, Deep One Knight, Deep One Mage e Forsaken. Substitui o documento de mesmo nome retirado em 2026-12-27, que citava traços ausentes do repositório e do CI.

## Artefato e execuções

- `alexscaves-1.0.10-neoforge+1.21.1.jar` (CurseForge 1645389, arquivo 8856293; 75.279.314 bytes; SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`; SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`).
- Criaturas, goals e navegação: [CI run 52003331692, job 160788469978](https://github.com/Gustavaopere/Black-Arcana/actions/runs/52003331692/job/160788469978), HEAD `de351f7c01bf4e44fc934e55fa89945e8c4162a7`, `trace.txt` SHA-256 `a65f66d9837033c453091cd655a7a6bd2597ef845d8fef51a938a935ede08fb8`.
- Sacrifício do Vesper: [CI run 52057940733, job 160964019435](https://github.com/Gustavaopere/Black-Arcana/actions/runs/52057940733/job/160964019435), HEAD `71c37aa8`, `trace.txt` SHA-256 `4fafd39e1c99297dff35f3f13af68254c8c4472150038c38e963944e5be9a2ea`.
- Reputação (`DeepOneReaction`, `ACWorldData`) e altar abissal: [CI run 52172495639, job 161330657814](https://github.com/Gustavaopere/Black-Arcana/actions/runs/52172495639/job/161330657814), HEAD `e347c54c23c04e0f0551501af76e954999bbd2ec`, `trace.txt` SHA-256 `8300889b30ffba4406e08f595800388b5196bd34a041e043e11aaf205bf01e57`.
- Tags e tabelas de troca: [CI run 52292043353, job 161717717260](https://github.com/Gustavaopere/Black-Arcana/actions/runs/52292043353/job/161717717260), HEAD `fa713b3a78972000053be5d36da5e05b4644a054`, `trace.txt` SHA-256 `3c4e73167770318676bc0addcccfbe93e37d0591baa76c9521110aeb6fc95252`.
- Extrator: `docs/qa/alexscaves_1010_entity_probe.py` (`javap` sobre o JAR conferido por SHA-256). Os artefatos do CI expiram em 14 dias; o extrator refaz o traço.

## Membros traçados

Última coluna: comparação com o mesmo caminho no manifesto publisher 1.1.3. Igualdade de um membro não prova paridade das dependências. `DeepOneBaseEntity` difere: as três fichas Deep One descrevem só a 1.0.10.

| Membro | SHA-256 | 1.1.3 |
|---|---|---|
| `server/block/blockentity/AbyssalAltarBlockEntity.class` | `1f048b3dc9cb4d390d724d4c9908adfd03e2c363820422983ca6131a80875ff4` | idêntico |
| `server/entity/ai/DeepOneAttackGoal.class` | `faecfb5c73ca0b382fc9c40ddc96dd30b2a723214d888514c5aa1608b2610a48` | idêntico |
| `server/entity/ai/DeepOneBarterGoal.class` | `f86444439e9c2a27af705b2f360fe34e23a813600bdfe96f53157b6684ff8c77` | idêntico |
| `server/entity/ai/DeepOneDisappearGoal.class` | `423eb3ebbf4f2900e07ddde8b3bf6565905503bf039248e22b440815b5d4b66c` | idêntico |
| `server/entity/ai/DeepOneReactToPlayerGoal$1.class` | `4851152f595ecfb2de58f8231df61d9342d1da0cd16e4967bf2cd425e6004888` | idêntico |
| `server/entity/ai/DeepOneReactToPlayerGoal.class` | `5297f695b8ff2302bd88a5723303808b97bc0af2cbbed5d0ab4c80358fdec467` | idêntico |
| `server/entity/ai/DeepOneTargetHostilePlayersGoal.class` | `d2ec8538d80a19768b41b41c07b3f66e3c3d510304e2048a0db55dbd3b7bbd32` | idêntico |
| `server/entity/ai/DeepOneWanderGoal.class` | `3b0f3d772686ae9b6f1899db52083aa6147d03a34bfb683ae0a382afc22162c7` | idêntico |
| `server/entity/ai/ForsakenAttackGoal.class` | `48cfdd6c370f68550d0d7af768466f99f330e8fd4f825a520411a1bc5d70fb55` | idêntico |
| `server/entity/ai/ForsakenRandomlyJumpGoal.class` | `fef046cfb1b6de2bc67d81ce2f5c7dcf5120798be4acaf48f4728981922baa45` | idêntico |
| `server/entity/ai/SemiAquaticPathNavigator.class` | `eaf33373e430899fc9978c605c95570438a7387f312add6306abe170eb24659e` | idêntico |
| `server/entity/ai/VerticalSwimmingMoveControl.class` | `ecb1753147d2160b44fc3e447a64076a1c579df2f2c8be83772b525f93c83f34` | idêntico |
| `server/entity/living/DeepOneBaseEntity$HurtByHostileTargetGoal.class` | `f59a5972c1c2ce0563c4a8d4eb841800b6163d41f440e8182214e8d372585935` | difere |
| `server/entity/living/DeepOneBaseEntity$PathNavigator.class` | `4351cfd128474307fb200d4cccd55833fee65fe7ede0355c6842dca8b1ffd141` | difere |
| `server/entity/living/DeepOneBaseEntity.class` | `185df23946292e403300849222018480a3cc1397ee6d6d60e0b28abc40e97470` | difere |
| `server/entity/living/DeepOneEntity.class` | `745cdea0175d313fae6082a6c1fed67d0afd2e6e9e2964cbf637c0afb066ca2f` | idêntico |
| `server/entity/living/DeepOneKnightEntity$1.class` | `03f2164067abe3bb1c829452d1fe9aab513c748386137111d9b9c80796fe3c9f` | idêntico |
| `server/entity/living/DeepOneKnightEntity.class` | `e8a3648a5d342c9a098b58894c57a323eb74ae5d5c1c599b1850d1e114b5bab6` | idêntico |
| `server/entity/living/DeepOneMageEntity$1.class` | `5b26635bec4ab46c1c57003704fce5af820ac1b80b099c481bbfe819a1102622` | idêntico |
| `server/entity/living/DeepOneMageEntity$2.class` | `a88f82e72dd02edefdf790d32d3ae3f99a87da20679c0cb4f7177588dc8830f9` | idêntico |
| `server/entity/living/DeepOneMageEntity$FlightMoveController.class` | `e1094e3a73ab91d43169856ca48d536ab0d2271b10a4e27a58315f7813968023` | idêntico |
| `server/entity/living/DeepOneMageEntity.class` | `377458076aa8723d0b7b14c78c32bf8061e75f60c7f3b58c5345ec75978c1966` | idêntico |
| `server/entity/living/FerrouslimeEntity$FormGoal.class` | `789189a15c1900beaa6d76236315e6281fe0d75c676e1d041d55e520a1761ab6` | idêntico |
| `server/entity/living/FerrouslimeEntity$MeleeGoal.class` | `1e91d32c9a7afcaed8eb8a7c148eca1cad614273a1eb40f36de17676cd2e3756` | idêntico |
| `server/entity/living/FerrouslimeEntity$MoveController.class` | `8dda3550eef25330a97d8d077d35d6c6c291fb863b27f8b78dfe5401d6cfe89f` | idêntico |
| `server/entity/living/FerrouslimeEntity.class` | `edae8c5da6ba553f04039bfc49d421392dd99327e634b43c34b62d9307a2302f` | idêntico |
| `server/entity/living/ForsakenEntity.class` | `72981b25b3af251b3ee66b6ef16b650997359ff94673ad500256b2d1cee0cde1` | idêntico |
| `server/entity/living/VesperEntity.class` | `f1128d482b2013588516db32da72551e231b9a5bb24a9a8d0181d2a6d30f218f` | idêntico |
| `server/entity/util/DeepOneReaction.class` | `5898cd4286885ad85e92065f68bff883131e921af295b781b806e076ff1e54dc` | idêntico |
| `server/level/storage/ACWorldData.class` | `ddb140795a4a38e077575effb858c2f7664780f11046475335ca132200b031f5` | idêntico |
| `data/alexscaves/advancement/alexscaves/defeat_forsaken.json` | `260d0d163bb248206a92d808fca11f30480128966b68a624ad8b2b6d903f51d2` | idêntico |
| `data/alexscaves/loot_table/entities/deep_one.json` | `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a` | idêntico |
| `data/alexscaves/loot_table/entities/deep_one_knight.json` | `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a` | idêntico |
| `data/alexscaves/loot_table/entities/deep_one_mage.json` | `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a` | idêntico |
| `data/alexscaves/loot_table/entities/ferrouslime.json` | `1d82aff0e265976a2ebc05eca0b989d318655fcd3693c62563737e7a416ab16c` | idêntico |
| `data/alexscaves/loot_table/entities/forsaken.json` | `a1dc1bc63d22f05ccc69fd410ea3e808ac8da7e6ce00b597203cd14531b44adb` | idêntico |
| `data/alexscaves/loot_table/gameplay/deep_one_barter.json` | `eb208ca3660daed76aaf13dfeba2cdef15bbce90ae3d2c235ecb63a4480042ac` | idêntico |
| `data/alexscaves/loot_table/gameplay/deep_one_knight_barter.json` | `57c4a14e6a92f963e726ed92136034a091bdf8929398e8ba2b9d94a6c302c818` | idêntico |
| `data/alexscaves/loot_table/gameplay/deep_one_mage_barter.json` | `18682ca468355f61eda02c903fdb9c0dfbda88094c5caf343b1ae5ef437c44eb` | idêntico |
| `data/alexscaves/tags/damage_type/deep_one_ignores.json` | `3769b819d717cdc5f0912c76e0e21c92661dfcb452f759c0eb3992903e497aea` | idêntico |
| `data/alexscaves/tags/entity_type/forsaken_ignores.json` | `f68ad72f5ae970bf57b53a78f234257d4949e92a772e7669efa5dc2e0ce428b7` | idêntico |
| `data/alexscaves/tags/entity_type/weak_to_forsaken_sonic_attack.json` | `603c74730688b3a8fbe59e6452f0f161a7c373d5556c33d3a1713a7be5eb1023` | idêntico |
| `data/alexscaves/tags/item/deep_one_barters.json` | `5b32b3b22a7189730260469cab99040e5f546a9d545040fee5cb7738bfe12c28` | idêntico |
| `data/alexscaves/worldgen/biome/abyssal_chasm.json` | `541769de5d56ef890e0b20fb317a6602f1ac32ca0d87c949ef5bbba5fd74d830` | idêntico |
| `data/alexscaves/worldgen/biome/magnetic_caves.json` | `452f7f87a3cd576e0212301b15856c79a4cb2e77b5012141270473c25e31314d` | idêntico |
| `data/minecraft/tags/entity_type/can_breathe_under_water.json` | `72c8d0775f0a0c5659d60876ff508d06759ecb221c1649c63f902d5be9826067` | difere |

## Limites

Revisão estática manual. Nada foi executado em jogo. `ACCompat.*`, comportamento herdado de `Monster`/`PathfinderMob`, projéteis já fichados em outros documentos e valores de configuração não foram reinspecionados aqui.
