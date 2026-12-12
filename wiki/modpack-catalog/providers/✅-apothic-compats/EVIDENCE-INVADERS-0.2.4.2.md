# Invaders — consumidores estáticos

Addon 0.2.4.2, source `ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4`, release CF 8483936 SHA-1 declarado 46d3699a4af63531fe84c69fdd2623fbe71fbc75. Modlist ebc94bc01367bcb02a0364cfbfc33b4d4c6f78bd, blob 5886f09c5e89dc556f402de26edd017e20c705be. Fonte não prova SHA-256 ou paridade binária. Perfis de dados, não classes novas de entidades ou magias.

## Host exato

Apotheosis 8.8.0 `Shadows-of-Fire/Apotheosis@e825cd9dcb9a6fff5e163659812ff32390e343a6`, paths src/main/java/dev/shadowsoffire/apotheosis:

| Classe | Blob | Contrato |
|---|---|---|
| mobs/ApothMobEvents.java | 576ba6bdf49e67dfabd974f01d5e33113eb32e97 | FinalizeSpawnEvent; contexto jogador, NATURAL/CHUNK_GENERATION, Monster, cooldown, chance/superfície por dimensão, seleção, canSpawn, criação; sucesso cancela spawn original e atribui cooldown de grupo. |
| mobs/InvaderSpawnRules.java | b87727d90b47acb4b1755e00fe9beaad88fee82b | Data map de dimension_type, chance tier, superfície, cooldown opcional. |
| mobs/registries/InvaderRegistry.java | 7b70853d9a59f547cd625e9799b49e03b30d1287 | Registry dinâmico de invaders. |
| tiers/Constraints.java | 22d0486896e56713f42a827d6bf2fb55a3b87edf | Filtros tiers/dimensões/biomas e pelo menos um stage se não vazio. |
| tiers/TieredWeights.java | 9338fd8efda0d341ab5106a0f2d9e977bf76dd51 | Peso efetivo max(0,weight+Math.round(luck*quality)), tier omitido zero. |
| tiers/TieredDynamicRegistry.java | f5f9cbd8f0400c819de8dec3816c44030baa6983 | Sorteio ponderado do pool elegível. |
| loot/LootRarity.java | 390a466a946215d6b115c6ebd779d8fdc6900264 | random(ctx,pool) restringe RarityRegistry às chaves stats. |
| mobs/types/Invader.java | 6f46c81c3a3fb517702fb5af2f69f34f5abd2f50 | CODEC basic_data/entity/size/stats; createBoss por ID/NBT; initBoss, efeitos, atributos, nome, gear, loot e NBT; mount tratado, finalize/supporting entities TODO. |
| mobs/util/BossStats.java | d9e21068a1e1080e50808ab6716fe8af748b8837 | enchant_chance, primary/secondary, efeitos e atributos opcionais. |
| mobs/util/BasicBossData.java | 35186df00f9012f3cda32b8d241516594e671d82 | Dados de contexto, gear por tier, nome e bonus loot; [gear sets](EVIDENCE-GEAR-SETS-0.2.4.2.md). |

Placebo 9.9.2 `Shadows-of-Fire/Placebo@d0ca04e61ff805461fbc957e38f3f3741e18cdae`, paths src/main/java/dev/shadowsoffire/placebo: json/RandomAttributeModifier.java blob 83b9386cbf551e7b4d3007dac5dd81b9fe681a0e (get(nextFloat()), addPermanentModifier só se atributo presente); util/StepFunction.java blob 00b0659c44e7c625aaf78fc3c03b2684f763706c (step default .01, steps=Math.round((max-min)/step), valor min+(int)(steps*(level+0.5F/steps))*step; constantes); json/ChancedEffectInstance.java blob 4fff120e2535a5d8874974860f69ce77dc163dc5 (chance default 1, amplifier 0, ambient true, visible false; getInt(nextFloat())). Invader usa nextFloat <= chance, duração 6000 ticks para Creeper e Integer.MAX_VALUE para outros. Amplifier zero-based.

Gear sorteado por predicados, fallback conforme evidência de gear; não necessariamente perfil do addon. Slot garantido dentre seis, contador inicial 50 com tries-- <= 0; se não vazio, dropChance=2F, LootController e affix upgrade aditivo .1–.25 limitado a STANDARD_MAX_LEVEL, nível primário de encantamento. Outros slots não vazios nextFloat < enchantChance e nível secundário. Marca apoth.boss e apoth.boss.rarity, saúde max, glow opcional 3600 ticks, bonus loot. Não garantir dano/loot final, targeting de IA ou spawn físico.

## Regras stock

Data map host src/generated/resources/data/apotheosis/data_maps/dimension_type/invader_spawn_rules.json blob 9ac36b9b72497adfd34086c0ae635849f674522d: overworld Haven 0, Frontier .018, Ascent .02, Summit .025, Pinnacle .03; needs_sky_or_same_vertical_slice. Addon data map blob 2cd81936ac4f3f316c7680c397beaa969c04c62e não declara overworld. Pesos stock de raridades por tier Haven/Frontier/Ascent/Summit/Pinnacle, weight/quality (rarities/*.json): uncommon blob 9579be30f28635ec5ddd0b8d37a7871651c8d0f0: 360/2.5,600/0,300/0,120/0,0/0; rare e717dce11087a0d6a586f4a9e851259c4216df1d: 40/5,100/5,500/2.5,290/2.5,100/0; epic c9c6cf98fa371a9f71389e4b4b9a35ec17d34f82: 0/0,10/0,100/5,540/5,650/2.5; mythic 30c8b6557ea4c52721a8e1f5c262b158c46d3009: 0/0,0/0,0/0,50/5,250/10. Configuração efetiva não comprovada.

## Registro Ars 5.14.0

`baileyholl/Ars-Nouveau@a4070672b58183e0a59dd86f3e20ad45dda07d24`, paths src/main/java/com/hollingsworth/arsnouveau: setup/registry/ModEntities.java blob 21e02d84f10c93cf2711e8a52f78feae4f115383 e common/lib/LibEntityNames.java bb50505e8ed3a3befbd476b2c39a1ae5a96254aa comprovam IDs e registro de atributos. Monster: common/entity/WildenGuardian.java 15bdc94368a5dbf5b2a9bd7a948e8b013b8f7c67, WildenHunter.java 7bd7a16f4a5ff93178cef469439b985114c994c8, WildenStalker.java 584bd083c7f97c653a42d8e7501f12fd4f13bd12. Bases explicitamente adicionadas: Guardian HP25 speed .25 knockback resistance .6 attack knockback 1 attack damage 4.5 armor 2; Hunter 20/.25/.6/1.5/4.5/2; Stalker HP15 speed .25 attack knockback .7 attack damage 2.5; demais herdados/condicionados. Ancient Reforging não localizado na modlist; variantes condicionadas. Reproduzir pelos blobs e revisões acima, NO_MUTATION, sem QA físico.

## Deeper and Darker 1.4.1

Tag v1.4.1 `KyaniteMods/DeeperAndDarker@f7ba235d078411a1165a8cac184adfe0ccc8cebe`; gradle.properties blob 12cad901295b7355495dc9ff119016dd56d8d197 confirma mod_version 1.4.1/MC1.21.1. src/main/java/com/kyanite/deeperdarker/content/DDEntities.java blob 81a9c879faebde1ef6a79f716c7f0925078f7503 registra shattered, shriek_worm, stalker como MONSTER. Classes content/entities/Shattered.java 8ebd21ddb951f7205e65713c4235f9d23cdbc6ba, ShriekWorm.java ae9909d221179bf2aa04d82bdad54b4cab765fd3, Stalker.java 22abcf599e63e3bbb36c0544544ff86fd0476c76 estendem Monster e declaram bases individualizadas nas fichas. Dimensão src/generated/resources/data/deeperdarker/dimension/otherside.json blob 4fa762622e11b1b3ad2566e2b610e49d2bc16773 referencia dimension_type deeperdarker:otherside (dimension_type/otherside.json 2ca3fa2f5a7b1893475064900921cdb7c131334e). Addon data map blob 2cd81936ac4f3f316c7680c397beaa969c04c62e define Otherside: 0/.013/.018/.025/.03, surface any; cooldown não sobrescrito. Variantes Ancient condicionadas. Sem inferência de IA/loot/dano final ou QA físico.

## Cataclysm 3.33 — lote 1

Source `lender544/new1.20.1@025834103d897b723de7e56b890313949606bb98` branch 1.21; gradle.properties blob 0cfe39fb4a5e431e441c499e1a138b5498da89a8 confirma mod_version 3.33/MC 1.21.1. src/main/java/com/github/L_Ender/cataclysm/init/ModEntities.java blob 679845dda69e95c66619fdfbe7b25950dcad556a registra os sete IDs como MONSTER. Classes sob entity/:

- AnimationMonster/BossMonsters/Amethyst_Crab_Entity.java e0d77b6820e315b313f6a18d4d3477405d789a9e; amethyst_crab: HP200 speed .28 attack 13 armor 10 follow20 step1.5 knockback resistance1
- InternalAnimationMonster/Ignited_Berserker_Entity.java 4cd39084ab8f17097b4f9b716a9cfa5d0b476d95; ignited_berserker: HP65 speed .32 attack7.5 armor8 follow20 step1.25 knockback resistance1
- Deepling/Coral_Golem_Entity.java be8df8d95a092524dc07b4acc4d3e9b09687b6d1; coral_golem: HP110 speed .28 attack11 armor5 follow20 step1.5 knockback resistance .8
- InternalAnimationMonster/Coralssus_Entity.java 0bacda9de96a764ab1635b99de20e33d2c069417; coralssus: HP160 speed .28 attack10 armor5 follow30 step1.25 knockback resistance1
- Deepling/Deepling_Entity.java 52a394d641b2610e8ccc740fc1f6603af3ea6c96; deepling: HP26 speed .27 attack4 follow20 knockback resistance .25
- Deepling/Deepling_Angler_Entity.java 1521a165b1c21edfad23535747a3081363522d5c; deepling_angler: HP30 speed .27 attack4 follow20 knockback resistance .25
- Deepling/Deepling_Brute_Entity.java 1a3adcd0983346bb579c395f5c08cf0cf2c23f06; deepling_brute: HP60 speed .29 attack5 follow20 armor8 knockback resistance .35

Herança pinada: LLibrary_Boss_Monster cf2269dac4b48d1ef165e96b74552d64ba49df40 → LLibrary_Monster a4a5ae2c5e91f03bf2381940d96d48673aa1283d; AbstractDeepling 3c18363dbb2caabaa4c7daf285327f7933b8664d → LLibrary_Monster; Internal_Animation_Monster 58f751f66214f3ecc3e025f5f28405fa1930fa0e e LLibrary_Monster → Animation_Monsters 3af7369bdde39fe97da667156fccdeea19b38b0b → Monster. Spawn dimensions vanilla e stats fonte; variantes Ancient não ativas. Não inferir comportamento final da IA ou efeitos de combate do target.

## Cataclysm 3.33 — lote 2

- deepling_priest: Deepling/Deepling_Priest_Entity.java `4910f28b46a829e9259d6db3c3d11d85c7ba51fc`, extends AbstractDeepling, deeplingpriest(): speed .27; attack 4; HP45; follow20; knockback resistance .25; JSON regular `052634bb64a95009fe2b7030278491133c987613`.
- deepling_warlock: Deepling/Deepling_Warlock_Entity.java `5bc254d7dbb38497edbcc7bda1bd4abb9fa3f58f`, extends AbstractDeepling, deeplingwarlock(): speed .27; attack 4; HP45; follow20; knockback resistance .25; JSON regular `3d2fc713266c183b740492bca0c58c572cfafa1a`; Ancient `10f8f508a6019c51540dd40138b7966b48c56d23`.
- draugr: InternalAnimationMonster/Draugar/Draugr_Entity.java `9ca767aec5c03d50dd9086d2896639d120dcce9b`, extends Monster, draugr(): follow30; speed .25; attack4; HP28; armor3; knockback resistance .05; JSON regular `c88b2b160dc5232603405ef43a34fc2620c2a9f5`; Ancient `4ef825939e2d66f49938c2b01fd1d9edf6106e16`.
- elite_draugr: InternalAnimationMonster/Draugar/Elite_Draugr_Entity.java `6397be23edb971c96c23abe689db002af8358110`, extends Internal_Animation_Monster, elite_draugr(): follow30; speed .27; attack5; HP32; armor3; knockback resistance .1; JSON regular `6920b031d6e0346432dfe2041a8c27d03648a103`; Ancient `fdb2312d60558c66da37d5ee10a34953b94c4a45`.
- ender_golem: AnimationMonster/BossMonsters/Ender_Golem_Entity.java `478aeb1c6feb3e1cb3f5d0f082eb3967a166397f`, extends LLibrary_Boss_Monster, ender_golem(): follow20; speed .28; attack10; HP150; armor12; step1.5; knockback resistance1; JSON regular `3052c27e61477383263b7ba1fcc25beb42fbafe7`.

Registry e heranças já pinadas. Variantes Ancient condicionadas. NO_MUTATION.

## Cataclysm 3.33 — lote 3

- endermaptera: AnimationMonster/Endermaptera_Entity.java `f1c972d5a7ebb2435db2a29de81dd82bf86ca5b3`, extends Monster, endermaptera(): speed .27; attack4; HP16; armor6; knockback resistance .25; categoria MONSTER; JSON regular `c9129d712e701e75ffe92ea7c21c63b70db20b07`; Ancient `14923fa6a8e649571732f432f355111165000968`.
- koboleton: AnimationMonster/Koboleton_Entity.java `1c66a2fcae0e841c5578c4ee6c19fda80cb3db7c`, extends Animation_Monster, koboleton(): follow15; speed .4; attack3; HP25; armor0; step1.25; knockback resistance .25; categoria MONSTER; JSON regular `e685c48d86994d8057417815487b49da5fd03dd9`; Ancient `32be42c26b8311d26447d88679f900aba8aa4d71`.
- netherite_ministrosity: Pet/Netherite_Ministrosity_Entity.java `5fadbfcac5b9dcbb3b1d9a1994c6957d44e5bec9`, extends InternalAnimationPet, ministrosity(): HP120; knockback resistance .5; armor5; follow32; speed .4; categoria CREATURE; JSON regular `d73b4536503c21c9e1279aee12b342cc90725c04`.
- modern_remnant: Pet/Modern_Remnant_Entity.java `8bdc92e933f3aaaaa56c3998bd7390e0917a0a03`, extends LLibraryAnimationPet, modernremnant(): HP150; knockback resistance .5; armor5; follow32; attack6; step1; speed .4; categoria CREATURE; JSON regular `eefc881be5ccdc8e5b5b7b033521c29de196f905`.
- the_prowler: InternalAnimationMonster/The_Prowler_Entity.java `d55943dde72432ee7997208c920a8df619250fd7`, extends Internal_Animation_Monster, the_prowler(): follow30; speed .28; attack14; HP160; armor10; step1.5; knockback resistance .95; categoria MONSTER; JSON regular `724a6d48337b7ce367f4c55896a8e81d9d66131e`.
- ignited_revenant: AnimationMonster/BossMonsters/Ignited_Revenant_Entity.java `c2fd38d04df1f11c55c179a79d6e6aaee73c878d`, extends LLibrary_Boss_Monster, ignited_revenant(): follow20; speed .28; attack6; HP80; armor12; step1.5; knockback resistance1; categoria MONSTER; JSON regular `6b4f8c82819f8dbb0a4b9e96f73f277f968e4f79`.
- royal_draugr: InternalAnimationMonster/Draugar/Royal_Draugr_Entity.java `7719be08638caa317969ef29d6139d5ab664080f`, extends Monster, royal_draugr(): follow30; speed .27; attack5; HP30; armor5; knockback resistance .1; categoria MONSTER; JSON regular `611e62ebca789fc574f1d13b96cdb5676f15cf69`.
- the_watcher: AnimationMonster/The_Watcher_Entity.java `ce4f55095e74b048e5c5d020286aaf1733540aef`, extends LLibrary_Monster, the_watcher(): follow20; speed .28; attack5; HP25; armor5; step1.25; knockback resistance .5; categoria MONSTER; JSON regular `ca6145a557157ae61cd5a6b1f62a63fb29eebc66`; Ancient `8453dc1ceef6a5e18185ce364d5cff354aa7c845`.

Dois alvos CREATURE mantidos parciais; filtro Monster sobre spawn original, createBoss carrega alvo por ID e converte para Mob. Não inferir comportamento pós-domesticação. Variantes Ancient condicionadas. NO_MUTATION.

## Cataclysm — fronteira pet e balde

Source Cataclysm 3.33 `025834103d897b723de7e56b890313949606bb98`:

| Classe/recurso | Blob | Observação |
|---|---|---|
| [AnimationPet](https://github.com/lender544/new1.20.1/blob/025834103d897b723de7e56b890313949606bb98/src/main/java/com/github/L_Ender/cataclysm/entity/Pet/AnimationPet.java) | 89cefbc786e1ea36a16db5acefd9c8784dc37bb4 | TamableAnimal, sync de command/sit, NBT, config HP/dano transitório, não remove por distância. |
| InternalAnimationPet.java | 00e7cb45c144675e951f481f9c82e67d96e23d65 | herda AnimationPet; attack state default 0. |
| LLibraryAnimationPet.java | 35a37b18ae1bdd50c1fc1bea41b098fbd4115ece | herda AnimationPet; animação. |
| Netherite_Ministrosity_Entity.java | 5fadbfcac5b9dcbb3b1d9a1994c6957d44e5bec9 | awake false, sem goal ofensivo próprio; inventário 17, tame/owner, bucket, dropEquipment. |
| Modern_Remnant_Entity.java | 8bdc92e933f3aaaaa56c3998bd7390e0917a0a03 | tame/owner, ataque consome ATTACK_DAMAGE, bucket. |
| config/CMCommonConfig.java | 560857aec3ff348c2b904c2e2de5f3fe9cf92193 | multiplicadores 1.0 declarados, carregados de config. |
| init/ModItems.java | bd09b758f1e217a52a42b5207330655822cdf624 | dois baldes via ModernRemantBucket. |
| items/ModernRemantBucket.java | 4654750958c11cc0681bacf4ef9d45df8de35e83 | consumidor de balde com checkExtraContent herdado. |
| src/main/resources/data/cataclysm/tags/entity_type/modern_remnant_target.json | 8ee787e79175a11c2064d0f2747b6606555dd4c9 | sniffer, replace=false. |

Limite específico: tags/ref NeoForge 21.1.250 e v21.1.250 não recuperadas pela API. Branch 1.21.1 em revisão `2ffbdab6d4ef41bce895fbeb14cca0795af239f0`, patch Entity.java blob `5f00155da659381df36e1f40a4445ebd6ff72715`, evidencia serialização de NeoForgeData separada de addAdditionalSaveData nessa revisão, mas não foi comprovada correspondência à instalação 21.1.250; Bucketable/MobBucketItem patches não recuperados. Não promover conclusão do ciclo de balde por analogia. Cataclysm e host específicos comprovam a fronteira até chamadas herdadas. Ministrosity/Modern Remnant continuam parciais; sem bloqueio global aos próximos perfis.

## Aether — perfis condicionados

Aether e Ancient Reforging não localizados na modlist pinada. 10 JSONs de invader em seis raízes; nenhum alvo ativo presumido. Gating de mod_loaded confirmado individualmente. Não confundir source do addon com comportamento de dependência não instalada.

- aerwhale: regular `28ed6aff3d825944c21f6ec9016f41021012a357`.
- cockatrice: regular `2a903aa586b6740d30ec93e03a330e1d8ef44ef8`; Ancient `001233cc6b08b403f05f3d5f08281a7cbb8918b9`.
- fire_minion: regular `b31daca1ab4b4c53b50f084e368713ecbae20f48`; Ancient `14997f3766b4142d0ba35897c3f7900201bf20c7`.
- sentry: regular `210bbfaa14258971078ab8f14f4546d37d37c8df`.
- valkyrie: regular `7deb5d8eef740af65ad6c1a470ae2e28cf75409e`; Ancient `87d22ec6c99a037977bb78be4adf958245d18cc8`.
- zephyr: regular `9166a3b54ee4425d6005210fba627cd2e0253691`; Ancient `d778776946b2024524b844b67e31eba65088c2d4`.

## Alex's Caves Continued 1.0.10 — lote 1

Recuperado ZIP de auditoria 11202366754 (run 36947136917), hashes.txt e jar-entries.txt. JAR físico/publisher SHA-1 6960b299a39a039ac8a5eb9b07be4ad0e3e0a570; SHA-256 36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c (conferir valor exato na ficha de identidade). O ZIP contém disassembly de itens/blocos e seams de ações, não prova atributos de cada entidade. Source pública 1.1.1 não equivale ao JAR 1.0.10; sem promoção indevida.

- brainiac: BrainiacEntity.class, loot brainiac.json; brainiac `ee2f1de0abedc5cf11f22ac2751e4b5d869e51e8`; ancient/brainiac `107041ffc939cdcd5ddc06808ea1a51dca0ae1d9`.
- caniac: CaniacEntity.class, loot caniac.json; caniac `355fee8102e4577cbe15f1ea4c2793695da6aaaf`; ancient/caniac `d323dd725232561522837a8d973a1913a0973ca3`.
- corrodent: CorrodentEntity.class, loot corrodent.json; corrodent `d1e745a53bee794db9ceb6b3a45012c26b94f415`.
- deep_one: DeepOneEntity.class, loot deep_one.json; deep_one `445e39ce8c103454d77b01c9745793c7308b3ee0`.
- deep_one_knight: DeepOneKnightEntity.class, loot deep_one_knight.json; deep_one_knight `8a939eaff92f939a844f283148e0dbb85492a1c1`; ancient/deep_one_knight `80450ae26e80c1926b4caad25931d8875c3dc4ca`.
- deep_one_mage: DeepOneMageEntity.class, loot deep_one_mage.json; deep_one_mage `8815426ed0eb2f8a0f25a6ed3c5c88e5ef15620f`; ancient/deep_one_mage `a41700691848d20224cb06ab668993d0e516618f`.

## Alex's Caves lote 2

Artifact 11202366754: classes e loot de ferrouslime, forsaken, gammaroach, gossamer, grottoceratops, gummy_bear, licowitch, magnetron confirmados; registry/atributos não comprovados. Forsaken exclusivamente Ancient. 10 JSONs individualizados, sem certificado novo.

## Alex's Caves lote 3

Artifact 11202366754: classes e loot de teletor, tremorsaurus, tremorzilla, underzealot, vallumraptor, watcher confirmados; registry/atributos não comprovados. Tremorzilla exclusivamente Ancient. 30/30 JSONs Alex's Caves individualizados, sem certificado novo.

## Alex's Mobs lote 1

Artifact 11202548934: hashes.txt confirma versão física/publisher SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd, SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8, CF 1635121/8856498, 27452738 bytes. jar-entries.txt comprova classes/loot de bunfungus, cosmaw, crimson_mosquito, dropbear, enderiophage, froststalker, gorilla; registry/atributos não comprovados. 10 JSONs, sem certificado novo.

## Alex's Mobs lote 2

Artifact 11202548934 comprova classes/loot de grizzly_bear, guster, murmur, rocky_roller, skreecher, straddler, tarantula_hawk, warped_mosco; registry/atributos não comprovados. 22/22 JSONs Alex's Mobs individualizados, sem certificado novo.

## Allthemodium lote 1

12 JSONs comprovam gate allthemodium, Ancient adicionalmente ancientreforging; nenhum localizado na modlist pinada. blaze, enderman, evoker, husk, phantom, piglin individualizados, sem certificado.

## Allthemodium lote 2

12 JSONs comprovam gate allthemodium, Ancient adicionalmente ancientreforging; nenhum localizado na modlist pinada. piglin_brute, skeleton, vindicator, witch, wither_skeleton, zoglin individualizados, sem certificado.

## Allthemodium lote 3

4 JSONs comprovam gate allthemodium, Ancient adicionalmente ancientreforging; nenhum localizado na modlist pinada. 28/28 recursos da família mapeados; sem certificado.

## Born in Chaos 1.7.6 lote 1

Artifact 11190708455 run 36919074090: hashes.txt SHA-1 73704f38ac368c03716f9cc8f537470d3b352fa2, SHA-256 a0271a24db8622434d9573c5e789d451a05c9211173885049284e1911e2499c7, CF 686437/8268280, 11842184 bytes. javap-registries.txt comprova IDs e vínculo de atributos dos oito targets, offsets nas fichas. O ID de Bloody Gladfly no recurso addon é mapeado ao verdadeiro bloody_gadfly; não inventar ID a partir do filename. Todos MONSTER, sem conteúdo do builder e sem certificação.

## Born in Chaos 1.7.6 lote 2

Artifact 11190708455: javap-registries.txt comprova IDs e vínculo de atributos de krampus, krampus_henchman, lifestealer, missioner, mother_spider, pumpkin_spirit, sir_pumpkinhead; offsets nas fichas. Missionary usa missioner, não missionary_raider. Krampus exclusivamente Ancient, demais regulares presentes. Todos MONSTER; sem conteúdo do builder e sem certificação.

## Born in Chaos 1.7.6 lote 3

Artifact 11190708455: javap-registries.txt comprova IDs e vínculo de atributos de skeleton_thrasher, supreme_bonescaller, zombie_bruiser, zombie_clown, zombie_lumberjack; offsets nas fichas. Todos MONSTER; sem conteúdo do builder e sem certificação. 26/26 JSONs Born in Chaos individualizados.

## Eternal Starlight lote 1

11 JSONs comprovam gate eternal_starlight, Ancient adicionalmente ancientreforging; nenhum localizado na modlist pinada. astral_golem, boarwarf, creteor, freeze, lonestar_skeleton, nightfall_spider, tangled individualizados, sem certificado.

## Eternal Starlight e Friends & Foes

13/13 Eternal Starlight e 6/6 Friends & Foes JSONs individualizados. Gates dos mods ausentes na modlist pinada e Ancient adicionalmente ancientreforging. Sem certificado.

## Invaders Mowzie's Mobs

6 JSONs em 4 fichas individuais; source fixado e blobs em cada ficha. Modlist declara Mowzie's Mobs 1.8.2; registry, atributos base e consumidores específicos pendentes. Ancient condicionado. 182/204 recursos invader mapeados; sem novos certificados.

## Invaders Bumblezone e Twilight Forest

7 JSONs em 6 fichas individuais; blobs e gates nas fichas. Bumblezone e Twilight Forest não localizados por nome na modlist declarada; Twilight exclusivamente Ancient no source pinado. 189/204 recursos mapeados; sem novos certificados.

## Invaders Undergarden lote 1

9 JSONs em 5 fichas individuais; blobs e gates nas fichas. Undergarden não localizado por nome na modlist declarada. 198/204 recursos mapeados; sem novos certificados.

## Invaders Undergarden lote 2

6 JSONs em 4 fichas individuais; blobs e gates nas fichas. Undergarden não localizado por nome na modlist declarada. 15/15 recursos Undergarden, 204/204 recursos invader mapeados por contagem cumulativa dos lotes. Isso não encerra certificação nem universo semântico do provider.

## Cataclysm — fechamento da fronteira de balde (21.1.250)

NeoForge exato pinado por changelog/PR #3461 em [evidência loot](EVIDENCE-LOOT-TARGET-CATEGORIES-0.2.4.2.md), commit 327897179428559b4dd7fd29ef3f9f83aa40452f. Entity.java.patch blob 5f00155da659381df36e1f40a4445ebd6ff72715 corresponde ao patch consultado anteriormente em outra revisão: serializa persistentData em NeoForgeData **fora** de addAdditionalSaveData; load lê NeoForgeData fora de readAdditionalSaveData. getPersistentData inicializa compound vazio se null. Árvore recursiva completa da revisão (truncated=false) sem patches Bucketable.java/MobBucketItem.java; 404 de ambos paths confrontado. EntityType.java.patch 1f3f299099a4424f95aed4022d7edb39e9e0961b altera criação para retornar null se spawn cancelado, não copia BUCKET_ENTITY_DATA a NeoForgeData; TamableAnimal.java.patch e55032dd54492a5b958eb1c88610089b8f060644, Animal.java.patch 38850749707b546fb6301649cdc8e58ce9705931, Mob.java.patch 5ed8d6f87ee303a0501bd4bc9046b7cbee3e3a48 e LivingEntity.java.patch 56a087a75b0478dccd5a60371c01b55791da3678 não inserem cópia de persistentData nessa rota de save/read adicional.

Espelho decompilado terceiro MC 1.21.1 [Soumeh/1.21.1-Deobfuscated@414d16968de22d168f6b636a9e8d1f80401161d7](https://github.com/Soumeh/1.21.1-Deobfuscated/tree/414d16968de22d168f6b636a9e8d1f80401161d7), não fonte oficial nem paridade física, paths minecraft/src/net/minecraft/: entity/Bucketable.java blob 166d53e973e1f2406f119a2693371f042b3328df: métodos default de cópia (Mojmap saveDefaultDataToBucketTag/loadDefaultDataFromBucketTag) CUSTOM_NAME, NoAI, Silent, NoGravity, Glowing, Invulnerable, Health; não persistentData. item/EntityBucketItem.java blob ac5c78b0c3682242642cbd261e1fb0f534e1e652 (MobBucketItem) onEmptied/checkExtraContent em ServerWorld chama spawnEntity: spawnFromItemStack com BUCKET, lê BUCKET_ENTITY_DATA, chama copyDataFromNbt/loadFromBucketTag, setFromBucket(true). entity/EntityType.java blob a5e9b0ada2eadd89c35f79476c1a8f85313cbc26: nbtCopier consulta ENTITY_DATA, componente distinto de BUCKET_ENTITY_DATA; não presumir ENTITY_DATA em balde recém-criado. entity/Entity.java blob dc889fee3bb7242db41e34558e569030236a0784: write/readCustomDataToNbt abstratos (Mojmap add/readAdditionalSaveData); não equivalem ao save/load completo. entity/mob/MobEntity.java blob f139ac5281d9d07518d9374bab88022f2276ccb1, entity/passive/TameableEntity.java blob 3d663390555a397c7c5d63d12227e1cfdb4510de, entity/passive/AnimalEntity.java blob 265b85018f8e4a4bc08f7bea6138e908f5d53ec9 e entity/LivingEntity.java blob 79979b1cb6f184fa33bc1a8e1691323b563c9cb1: cadeia de dados adicionais nativa, inclui equipamento/owner/estado e atributos conforme métodos nativos, não NeoForgeData.

Cataclysm 3.33 revisão 025834103d897b723de7e56b890313949606bb98: classes/blobs de pets, AnimationPet e ModernRemantBucket já pinados acima e reconferidos. Ministrosity.saveToBucketTag atualiza BUCKET_ENTITY_DATA via addAdditionalSaveData antes de default; Modern Remnant faz default antes de addAdditionalSaveData; ambos loadFromBucketTag chamam readAdditionalSaveData e loadDefaultDataFromBucketTag. Não chamam Entity.save/load completo nem copiam getPersistentData. getBucketItemStack cria stack nova do item correspondente. Host Invader.java blob 6f46c81c3a3fb517702fb5af2f69f34f5abd2f50 grava BOSS_KEY apoth.boss e RARITY_KEY apoth.boss.rarity em getPersistentData; ApothMobEvents.java blob 576ba6bdf49e67dfabd974f01d5e33113eb32e97 lê essas chaves para getName/getRarity/getRarityHolder e trySpawnInvader exige NATURAL/CHUNK_GENERATION de Monster original, não BUCKET.

Conclusão delimitada: na rota stock normal de captura e soltura, sem mods/listeners/components externos acrescentando dados, marcas NeoForgeData do invader não são transportadas no BUCKET_ENTITY_DATA; nova entidade não recebe as marcas antigas nessa cadeia, nem é recriada como invader por trySpawnInvader em BUCKET. Não equivale a reset total de atributos, equipamento, nome, owner, efeitos ou inventário; dados adicionais são transportados seletivamente. Não afirmar perda em runtime com mixins/datapacks externos, nem equiparar descarte da captura a morte e loot. Contrato estático do perfil pode descrever perda das marcas stock e preservar demais limites sem exigir QA físico. NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Sem paridade binária ou config efetiva.

## Mowzie's Mobs 1.8.2 — quatro perfis

Modlist #411, `mowziesmobs-1.21.1-1.8.2.jar`, [CF 7760267](https://www.curseforge.com/minecraft/mc-mods/mowzies-mobs/files/7760267). Fonte oficial pública [BobMowzie/MowziesMobs-Public@7aa17309337cbd4102efc418cba12a4983b1540c](https://github.com/BobMowzie/MowziesMobs-Public/tree/7aa17309337cbd4102efc418cba12a4983b1540c), commit 1.8.2 update; gradle.properties blob 1004cf6fa19bbf522727246d22ca3ccc00cbda07 confirma 1.8.2/MC1.21.1; não comprova paridade binária. Caminhos relativos a src/main/java/com/bobmowzie/mowziesmobs/server/.

| Arquivo | Blob | Contrato |
|---|---|---|
| entity/EntityHandler.java | f5f9878d63c2f2b56d330389ac6df6f13456efc2 | Quatro IDs MONSTER e respectivos builders em EntityAttributeCreationEvent. |
| entity/MowzieEntity.java | 9c28600bbc5603e26dcd3cbdf4eedfc7aa78c752 | Estende PathfinderMob, não Monster; constructor config e doHurtTarget. |
| entity/MowzieLLibraryEntity.java | 35e74335739a181c54aa04519ceb5472b82d1a42 | Herda MowzieEntity. |
| entity/MowzieGeckoEntity.java | 33f6e2515115e8730291223f84ec84c63d686fc9 | Herda MowzieEntity. |
| config/ConfigHandler.java | 3afbbccbafd2790a5a43f85ee9bfdd2fde09ec65 | NAGA e UMVUTHANA healthMultiplier/attackMultiplier default1. |
| entity/naga/EntityNaga.java | f9bcbe937e86ed720287163d7fa1b3d1e9c41bc6 | Builder, ranged, NBT home. |
| entity/effects/EntityPoisonBall.java | eaef2d9d1a4983e8c7c7dda82c5eae1d7fb6b147 | Dano indireto mágico usa config, não stat projectile_damage. |
| entity/effects/EntityMagicEffect.java | 7bc6c26b814f9fb598251b275194a11961df225e | Entity, caster UUID/sync/NBT; não Projectile. |
| entity/umvuthana/EntityUmvuthana.java | 6884f2cdcde6e4d9a9125f220c3f057e6dc8c5b3 | Builder, mask/weapon NBT, ataque/counter. |
| entity/umvuthana/MaskType.java | f6cd020042b53d1afbcfa28c13831d57474a428f | FURY ordinal0, inválido→MISERY. |
| entity/umvuthana/EntityUmvuthanaMinion.java | 87b5954e76d70e0b0a68fdb4c76945d0d6a9df4b | Constructor/finalize de minion. |
| entity/umvuthana/EntityUmvuthanaCrane.java | d982dba9f08d2b12fa61b5a1837128afda0f5c1f | Constructor, heal e guarda de invulnerabilidade. |
| entity/umvuthana/EntityUmvuthanaRaptor.java | cb6e5997c82952746d92be887132377318f73a4b | Builder e finalize pack. |
| ability/abilities/mob/MeleeAttackAbility.java | 924332bbf14f4504c373e42b605bce53e6c9e3cd | Alvo não nulo em targetDistance<=range, doHurtTarget no active. |

MowzieEntity adiciona ATTACK_DAMAGE a Mob.createMobAttributes; constructor adiciona transitoriamente base×(config−1) ao HP e ataque. Host Invader.createBoss (blob 6f46c81c3a3fb517702fb5af2f69f34f5abd2f50) carrega fakeNbt com id, chama initBoss, não implementa finalizeSpawn/supporting entities; re-read de dados adicionais apenas se basicData.nbt presente. Nenhum dos quatro JSONs regulares define nbt. Categoria MONSTER não equivale a extends Monster: gate de ApothMobEvents.trySpawnInvader é sobre spawn original, não sobre classe do target criado. Não exigir que o próprio Mowzie seja Monster para ser target. AABB do perfil é gate de espaço, não dimensão física comprovada.

Umvuthana attack: MeleeAttackAbility range3, dano×1, knockback×1, startup13/recovery9; counter range2.2, dano×1.2, knockback×3, startup7/recovery11, invulnerável entre start/end. MowzieEntity.doHurtTarget(Entity,float,float,boolean) lê ATTACK_DAMAGE efetivo × multiplicador, modifica por encantamentos no ServerLevel, chama hurt mobAttack(this); sucesso permite knockback e post attack. Não afirmar dano HP líquido. AA2.10.1 AttributeEvents.projDmg blob 9d20549dbbba4270ac9462a9401e71002c387968 exige Projectile direto e LivingEntity causador; Naga acid não satisfaz esse gate. Composição de atributos e clamps, gear, estados e custos conforme evidência host, sem mutação/QA. Escopo somente perfis do addon.

## Alex's Caves Continued 1.0.10 — resultado residual, lote 1

Modlist #019 e JAR CF 8856293, SHA-1 6960b299a39a039ac8a5eb9b07be4ad0e3e0a570, SHA-256 36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c. [ZIP 16427849799](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48595759071/artifacts/16427849799) SHA-256 087e957993d19e541aaef7d5decaf5177cff37da4d1755dfd57fa2f92d3121bd; javap exato de ACEntityRegistry e classes em entity.living. Registro e builder demonstrados; bases explícitas, dimensão real, fronteiras de dano/efeito/NBT nas fichas. Em particular Gossamer é alias nominal de recurso, entity stock gammaroach; não inferir target pelo nome do arquivo. Brainiac rota de dano fixo 4, Gummy Bear rota 0/1, Corrodent e Underzealot rejeitam IN_WALL; demais estados conforme fichas. O host não chama finalizeSpawn. Não transformar ausência de consumo de ATTACK_DAMAGE em mutação do mob. NO_MUTATION.

## Alex's Mobs Continued 2.1.13 — resultado residual lote 1

Modlist #020, JAR CF 8856498 SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8; [ZIP 16427748894](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48595759071/artifacts/16427748894) SHA-256 e3762882006832149e7e0fbb89f472bcd7a56eeae8df6e3d069f3d87c82db4d6. Registry AMEntityRegistry e classes em entity; offsets e bases nas fichas. Bunfungus e DropBear usam getBaseValue em ataques documentados, logo ADD_MULTIPLIED_BASE não afeta essas rotas. Cosmaw e Warped Mosco leem getAttributeValue em rotas documentadas. Não inferir multiplicação universal nem equiparar retorno doHurtTarget a dano consumado. NO_MUTATION.

## Alex's Caves Continued 1.0.10 — lote residual de registro/consumidores parciais

ZIP 16427849799 e hash do JAR reconferidos. Onze fichas complementadas com offsets de registry e builder, categoria, dimensões registradas, bases e consumidores relevantes: caniac, deep-one, deep-one-knight, deep-one-mage, ferrouslime, grottoceratops, licowitch, magnetron, teletor, tremorsaurus, vallumraptor. Sem novos certificados: fronteiras de ACCompat, DeepOneBaseEntity, DinosaurEntity, goals de combate e classes de arma/multipart ainda necessárias; não presumir o efeito final. Extrator corrigido para lista estável de classes do artefato original, mais referências causais encontradas; inclui EnhancedSkullBlockTile (superclasse dos dois tiles de Amendments). O run 48623748483/job 149428733867 falhou porque o regex dependia de '.class' na redação de Gossamer, após correção legítima do target para Gammaroach; não foi falha de hash do JAR. Mantidos teste de presença exata, verificação de hash e guardas de extração. NO_MUTATION.

## Deep Ones — consumidores compartilhados no artefato complementar

[Run 48646622395, ZIP 16459236042](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48646622395/artifacts/16459236042), SHA-256 5e6db645cdac23f596e5ac6999868518d913a13b55c908e135b0df7f5bf375e7, conferido localmente; hashes.txt confirma o mesmo JAR CF8856293 acima. Classes DeepOneBaseEntity, DeepOneAttackGoal, DeepOneReaction, DeepOneTargetHostilePlayersGoal, DeepOneDisappearGoal, InkBombEntity e as três variantes, javap -p -s -c -constants.

- DeepOneAttackGoal.canUse: alvo não nulo, vivo, sem lock de troca; tick olha alvo, startAttackBehavior, sons de agressão; a distância <=16 chama SubmarineEntity.alertSubmarineMountOf. Seleção de jogador hostil usa AGGRESSIVE e não creative; retaliação rejeita jogador HELPFUL antes de delegar à superclasse. Reaction.fromReputation: <=-10 AGGRESSIVE, <=10 STALKING, <=30 NEUTRAL, acima HELPFUL. STALKING rejeita Y > Y do mob +15; AGGRESSIVE/HELPFUL aceitam jogador, outros exigem jogador na água/bolha ou mob fora da água/bolha.
- Base.getReactionTo: summoner UUID correspondente quando summoned => HELPFUL; senão reputação. getReputationOf consulta ACWorldData no servidor, default 0 quando ausente e no cliente. addReputation soma delta antes da escrita; armazenamento/clamp downstream não estabelecido. hurt delega PathfinderMob.hurt; sucesso server-side com Player causador e sem tag DEEP_ONE_IGNORES => -5 vivo ou -15 morto. Invulnerabilidade herdada ou IN_WALL. Aliança com outros Deep Ones e jogadores HELPFUL, senão herdada. copyTarget usa último alvo/atacante do summoner quando alvo atual ausente/morto, filtrando morto, aliado, próprio summoner e Deep One.
- checkAndDealMeleeDamage(LivingEntity,F,F): LoS, distância < soma das larguras +5, mobAttack(this), dano solicitado ATTACK_DAMAGE efetivo vezes primeiro float, knockback segundo float vezes primeiro; não condiciona knockback ao retorno hurt. ACCompat.knockback delega LivingEntity.knockback. Não lê ATTACK_KNOCKBACK nesse caminho. Se alvo montado, copia deltaMovement ao veículo e solicita mesmo dano nele; não prometer perda líquida de HP nem deduplicar rotas.
- setSummonedBy grava flag, UUID e tempo; tick reduz tempo no servidor, fade 0..20, DISCARDED ao término; shouldDropExperience/shouldDropLoot true não prova drop no descarte. Host invader não equivale a summon de conch. NBT AltarXYZ, ConchSummoned, ConchUUID/ConchTime; escrita SwappedItem e leitura SwappedWeapon diferem. Troca copia mão principal antes de substituir; restauração lê swappedItem, não limpa campo nessa função.
- tick: interação com altar em animação de troca e item marcado DEEP_ONE_BARTERS, após duration-10, servidor, uma vez via spawnedLootItem; gera lista, usa primeiro item ou EMPTY, coloca no slot 0 vazio e chama onEntityInteract(this,false), senão ItemEntity; avanço de jogadores próximos (20), restauração da mão e reset da flag ao sair da animação. Não garantir conservação dos componentes/afixos através do altar.
- DeepOneDisappearGoal: cornering player vivo, não spectator, distância <10, sem lock; inicia bombCooldown 10/disappearIn 20. Blindness no jogador decrementa disappearIn e remove KILLED quando valor anterior <0; senão cooldown <0 e não swimming, startDisappearBehavior bem sucedido reseta cooldown 10/disappearIn 0. Não equiparar KILLED a DISCARDED. Base.startDisappearBehavior cria InkBomb owner this, posição prevista do alvo + delta, velocidade .5+.2*distância, inaccuracy 12, solicita spawn sem usar retorno, reputação -1. InkBomb.onHitEntity: dano thrown 0, blindness 100 ticks em LivingEntity, remove NV/conduit exceto Player creative; há ramo SubmarineEntity. onHit server cria cloud raio 2, duração 60, radiusPerTick -2/60, blindness declarada 100 e glowing 300 se glowing, descarta projétil. Não inferir duração efetiva da cloud ou owner não atribuído explicitamente.

Fronteiras restantes: ACWorldData (reputação), AbyssalAltarBlockEntity (troca), SubmarineEntity (alerta/luzes), BubbledEffect (efeito do WaterBolt); classes identificadas por chamadas/registry no disassembly, não auditadas neste ZIP. Estas fichas continuam parciais; limites explícitos de gear, owner, estado e dano preservados. NO_MUTATION.

## Deep Ones — fechamento das fronteiras compartilhadas (10/12/2026)

[Run 48653610143, ZIP 16461689958](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48653610143/artifacts/16461689958), SHA-256 `a6717f8d7f2d9aa24595acfac8c9247d3a75793547dcdd33657d24bcceed56cd` conferido localmente; hashes.txt confirma CF8856293 e SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c`. Disassembly javap -p -s -c -constants, classes abaixo. Complementa, não substitui, as evidências anteriores.

- ACWorldData.get(Level) 0–59: somente ServerLevel, DimensionDataStorage do OVERWORLD, chave alexscaves_world_data, marca dirty se não nulo. getDeepOneReputation(UUID) 0–28 retorna 0 se ausente; setDeepOneReputation(UUID,int) 0–22 usa Mth.clamp(-100,100) e grava mapa. load/acSave usam lista DeepOneReputations com UUID e Reputation; não foi observado clamp durante load. Estado de reputação compartilhado no save do mundo, não atributo do invader, não transferir autoridade ao RPG Skill Tree.
- DeepOneBarterGoal.canUse 0–253: alvo ausente/morto, idle e cooldown por avaliação; reinicia em 150+nextInt(100), não necessariamente ticks corridos. Altar cacheado válido usa cooldown 10; senão POI radius 64, Occupancy.ANY, mais próximo; valida altar inativo, slot 0 tag DEEP_ONE_BARTERS e, quando solicitado, intervalo 100 pelo lastInteractionTime. tick: distância >3 navega 1; senão last altar, trading lock 50 e para; queueItemDrop aceito (211), evento 69, onEntityInteract(mob,true), limpa slot 0 (249). queueItemDrop somente quando popStack null.
- AbyssalAltarBlockEntity.onEntityInteract(LivingEntity,boolean) 0–227 copia stack de exibição, true desativa ACTIVE se ativo, false/DeepOne ativa; grava lastInteracter, popDelay=0 e UUID do player ou lastInteractionTime. tick 85–444 no servidor, popStack não nulo e ++popDelay>6: copia stack; DeepOne troca mão para animação, coloca stack recebido em MAIN_HAND, inicia trade, adiciona +5 reputação ao placingPlayer e limpa UUID; pickup/take e descarta entidade de item temporária. Limpa popStack/lastInteracter. setItem limita ao max stack; saveAdditional inclui PopStack, PlayerUUID, slide/angle, não lastInteracter/popDelay. Base generateBarterLoot 0–46 usa LootParams THIS_ENTITY=this e PIGLIN_BARTER; tabelas alexscaves:gameplay/deep_one_barter, deep_one_knight_barter, deep_one_mage_barter. Base tick usa apenas primeiro resultado ou EMPTY; tabelas target-native recarregáveis, não bonus loot do addon. Não garantir troca de componentes, conservação de item ou drops aceitos.
- SubmarineEntity.alertSubmarineMountOf 0–38: alvo vivo e montado em Submarine, damageLevel<=3, dangerAlertTicks=100; tick 170–270 alerta sonoro a cada 20 ticks nas condições do veículo, flash por .25; 953–967 decrementa contador positivo. InkBombEntity.onHitEntity 31–45 desliga LIGHTS sincronizado do Submarine; primeiro passageiro Player pode receber blindness 100. Não é dano adicional do atributo do invader.
- BubbledEffect.shouldTick(II) true. tick(LivingEntity,int) 0–64: underwater breather ou ACCompat.isAquatic (EntityTypeTags.AQUATIC), sem tag RESISTS_BUBBLED, repõe air max e, fora do chão, deltaY -0.08. Ramo restante 64–284 não procede com water breathing ou Player abilities.invulnerable; velocidade horizontal x0.8000000119, air=max(air-2,-20), se <=-20 reseta 0, oito partículas e solicita drown 2 em 280. Amplifier não lido; sem atribuição direta ao caster nessa rota. Não confundir dano solicitado com dano HP aceito.

Fechadas as quatro fronteiras compartilhadas explicitadas no lote anterior. Para Deep One regular, a cadeia de melee, seleção, reputação, barter e fuga fica delimitada no escopo estático do perfil. Para Knight/Mage, manter pendências específicas de tridente e ciclo de projéteis/onda respectivamente. Sem QA física, sem hook mutador, sem inferência de configuração efetiva. NO_MUTATION.
