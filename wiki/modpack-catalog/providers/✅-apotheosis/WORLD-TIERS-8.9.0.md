# World Tiers — contrato técnico diferencial 8.9.0

## Proveniência e limites

Minecraft 1.21.1, NeoForge. Identidade física reutilizada de [EVIDENCE-8.9.0-PHYSICAL-DRIFT.md](EVIDENCE-8.9.0-PHYSICAL-DRIFT.md): Apotheosis-1.21.1-8.9.0.jar, SHA-1 `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71`, SHA-256 `23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e`. A modlist histórica #030 permanece 8.8.0; o dossiê físico posterior identifica 8.9.0. Não houve nova leitura do JAR, nem se afirma equivalência binária da fonte. Fonte oficial [8.9.0](https://github.com/Shadows-of-Fire/Apotheosis/tree/7dd7cec26830074f1745529eb8f1f533092733d0) e [comparação 8.8.0→8.9.0](https://github.com/Shadows-of-Fire/Apotheosis/compare/e825cd9dcb9a6fff5e163659812ff32390e343a6...7dd7cec26830074f1745529eb8f1f533092733d0); contratos históricos e tabelas completas em [WORLD-TIERS-8.8.0.md](WORLD-TIERS-8.8.0.md).

## Prova diferencial

Árvores Git recursivas não truncadas: comparação dos caminhos pertinentes e blobs SHA-1; para os arquivos alterados, inspeção do diff oficial. Os 27 ajustes stock, cinco raridades e seis advancements de progressão (incluindo root) mantêm conteúdo. O enum, pesos, seleção e consumidores próprios de tier mantêm os corpos relevantes. AdventureEvents acrescenta poda de toggles no slot FEET, sincronização de toggles e atualização antigravidade; applyMissedTierAugments e despacho de dano por tier permanecem. Apoth registra novos componentes/attachments alheios ao tier. Invader corrige regras de spawn nulas para itens cursed; BOSS_KEY permanece. LivingEntityMixin acrescenta supressão de atributos do jogador: toggles stock de botas abrangem movimento e step height (Steadfast, Surefooted e Unhurried; não incluem knockback resistance), não os atributos dos perfis. Não presumir essa ausência em datapacks futuros. O escopo é a configuração stock, não o datapack efetivamente carregado.

| Caminho de fonte | Blob 8.8.0 | Blob 8.9.0 | Delta |
|---|---|---|---|
| `src/generated/resources/data/apotheosis/advancement/progression/ascent.json` | `26e724ad658852390b53417dca8e17e14b97f349` | `26e724ad658852390b53417dca8e17e14b97f349` | igual |
| `src/generated/resources/data/apotheosis/advancement/progression/frontier.json` | `d713bf7858c08eb8a7d44ed10c001a47117fd894` | `d713bf7858c08eb8a7d44ed10c001a47117fd894` | igual |
| `src/generated/resources/data/apotheosis/advancement/progression/haven.json` | `9af53e238c44e5cd29bff98b3c382d43c23df7d0` | `9af53e238c44e5cd29bff98b3c382d43c23df7d0` | igual |
| `src/generated/resources/data/apotheosis/advancement/progression/pinnacle.json` | `a74cbce63f3877454b76b687d6a1c43acde96a06` | `a74cbce63f3877454b76b687d6a1c43acde96a06` | igual |
| `src/generated/resources/data/apotheosis/advancement/progression/root.json` | `7bdb51ab5015adfa8cb1856053a596deac6b7a91` | `7bdb51ab5015adfa8cb1856053a596deac6b7a91` | igual |
| `src/generated/resources/data/apotheosis/advancement/progression/summit.json` | `2812458828800d1abe65f8a97b0858338f7049db` | `2812458828800d1abe65f8a97b0858338f7049db` | igual |
| `src/generated/resources/data/apotheosis/rarities/common.json` | `c566fe7e3169ce5dd2296e1f78e6ae4edef60b5c` | `c566fe7e3169ce5dd2296e1f78e6ae4edef60b5c` | igual |
| `src/generated/resources/data/apotheosis/rarities/epic.json` | `c9c6cf98fa371a9f71389e4b4b9a35ec17d34f82` | `c9c6cf98fa371a9f71389e4b4b9a35ec17d34f82` | igual |
| `src/generated/resources/data/apotheosis/rarities/mythic.json` | `30c8b6557ea4c52721a8e1f5c262b158c46d3009` | `30c8b6557ea4c52721a8e1f5c262b158c46d3009` | igual |
| `src/generated/resources/data/apotheosis/rarities/rare.json` | `e717dce11087a0d6a586f4a9e851259c4216df1d` | `e717dce11087a0d6a586f4a9e851259c4216df1d` | igual |
| `src/generated/resources/data/apotheosis/rarities/uncommon.json` | `9579be30f28635ec5ddd0b8d37a7871651c8d0f0` | `9579be30f28635ec5ddd0b8d37a7871651c8d0f0` | igual |
| `src/generated/resources/data/apotheosis/tier_augments/ascent/armor.json` | `4909122430ca95b59c9ef0b62f8c13e4fc111a66` | `4909122430ca95b59c9ef0b62f8c13e4fc111a66` | igual |
| `src/generated/resources/data/apotheosis/tier_augments/ascent/armor_pierce.json` | `b46de5adc0e24157dc9e61fd3900adf95383cc04` | `b46de5adc0e24157dc9e61fd3900adf95383cc04` | igual |
| `src/generated/resources/data/apotheosis/tier_augments/ascent/experience.json` | `d3cbfbb160ede5bcd999d11e73862d7544e225a6` | `d3cbfbb160ede5bcd999d11e73862d7544e225a6` | igual |
| `src/generated/resources/data/apotheosis/tier_augments/ascent/luck.json` | `9f97a28ae6e0d8f02c3a27e94b0765725eadf3f4` | `9f97a28ae6e0d8f02c3a27e94b0765725eadf3f4` | igual |
| `src/generated/resources/data/apotheosis/tier_augments/ascent/max_eterna.json` | `39819830d884c812c3df3f5783d50099dedca87a` | `39819830d884c812c3df3f5783d50099dedca87a` | igual |
| `src/generated/resources/data/apotheosis/tier_augments/frontier/armor.json` | `e17f88caa48a846c37d28a75006460be49d0a749` | `e17f88caa48a846c37d28a75006460be49d0a749` | igual |
| `src/generated/resources/data/apotheosis/tier_augments/frontier/experience.json` | `2e3f447469f269e0c8b2e913ee95394051355758` | `2e3f447469f269e0c8b2e913ee95394051355758` | igual |
| `src/generated/resources/data/apotheosis/tier_augments/frontier/luck.json` | `2f76f277aafdfe50ca2d21f59d294f5bcf47f2b1` | `2f76f277aafdfe50ca2d21f59d294f5bcf47f2b1` | igual |
| `src/generated/resources/data/apotheosis/tier_augments/frontier/max_eterna.json` | `57bc6b00c1c8fd5d790d5dbaa29c6012ee405f9a` | `57bc6b00c1c8fd5d790d5dbaa29c6012ee405f9a` | igual |
| `src/generated/resources/data/apotheosis/tier_augments/haven/max_eterna.json` | `de87ee51e280bb79346942f88072481d38755490` | `de87ee51e280bb79346942f88072481d38755490` | igual |
| `src/generated/resources/data/apotheosis/tier_augments/pinnacle/armor.json` | `7128351a6cfecc35c660270c82822631a0b6fde5` | `7128351a6cfecc35c660270c82822631a0b6fde5` | igual |
| `src/generated/resources/data/apotheosis/tier_augments/pinnacle/armor_pierce.json` | `a26f9a4f0c25fe8efd70b7f790cb32e4a18fdab5` | `a26f9a4f0c25fe8efd70b7f790cb32e4a18fdab5` | igual |
| `src/generated/resources/data/apotheosis/tier_augments/pinnacle/armor_toughness.json` | `943e56465b086464d56765931b8db89f09515a5b` | `943e56465b086464d56765931b8db89f09515a5b` | igual |
| `src/generated/resources/data/apotheosis/tier_augments/pinnacle/experience.json` | `237076e3e64f6bf2a8ad804da61db4828253dfbb` | `237076e3e64f6bf2a8ad804da61db4828253dfbb` | igual |
| `src/generated/resources/data/apotheosis/tier_augments/pinnacle/luck.json` | `779c6fe26ffc22fa2434c490131956a70d07d31f` | `779c6fe26ffc22fa2434c490131956a70d07d31f` | igual |
| `src/generated/resources/data/apotheosis/tier_augments/pinnacle/magic_reduction.json` | `dd18c180e9fc6d5de32b8e4771ba1a8140caea12` | `dd18c180e9fc6d5de32b8e4771ba1a8140caea12` | igual |
| `src/generated/resources/data/apotheosis/tier_augments/pinnacle/physical_reduction.json` | `5288dd50d772855fd33440e8981931bacca17b81` | `5288dd50d772855fd33440e8981931bacca17b81` | igual |
| `src/generated/resources/data/apotheosis/tier_augments/pinnacle/prot_pierce.json` | `a5bf5a6a72f61ba86807a7ff0ab760ab72c114ee` | `a5bf5a6a72f61ba86807a7ff0ab760ab72c114ee` | igual |
| `src/generated/resources/data/apotheosis/tier_augments/summit/armor.json` | `41dfe859bbffbacf832ee43a801bb6a81062b1e4` | `41dfe859bbffbacf832ee43a801bb6a81062b1e4` | igual |
| `src/generated/resources/data/apotheosis/tier_augments/summit/armor_pierce.json` | `d329e2b9840380acb81f8fb09ab00cc9278a4e35` | `d329e2b9840380acb81f8fb09ab00cc9278a4e35` | igual |
| `src/generated/resources/data/apotheosis/tier_augments/summit/armor_toughness.json` | `27d20c3827c05850d617293b7c5aa900a2df2289` | `27d20c3827c05850d617293b7c5aa900a2df2289` | igual |
| `src/generated/resources/data/apotheosis/tier_augments/summit/experience.json` | `af23bd13278316f3b807af19905d1db996de109a` | `af23bd13278316f3b807af19905d1db996de109a` | igual |
| `src/generated/resources/data/apotheosis/tier_augments/summit/luck.json` | `666d3f91fec2eb87015839ddd1f78557daa63136` | `666d3f91fec2eb87015839ddd1f78557daa63136` | igual |
| `src/generated/resources/data/apotheosis/tier_augments/summit/magic_reduction.json` | `3333adf88ac851896d14d31f82aacbe731221fef` | `3333adf88ac851896d14d31f82aacbe731221fef` | igual |
| `src/generated/resources/data/apotheosis/tier_augments/summit/max_eterna.json` | `aeeb57b70a861a1bf1d78a2ece3e1096a22bbbc3` | `aeeb57b70a861a1bf1d78a2ece3e1096a22bbbc3` | igual |
| `src/generated/resources/data/apotheosis/tier_augments/summit/physical_reduction.json` | `61aef97f082ecc2768e8bd07fee4e68970f5cb19` | `61aef97f082ecc2768e8bd07fee4e68970f5cb19` | igual |
| `src/generated/resources/data/apotheosis/tier_augments/summit/prot_pierce.json` | `1030178b5774adc03e32792ea85fab23e989a37d` | `1030178b5774adc03e32792ea85fab23e989a37d` | igual |
| `src/main/java/dev/shadowsoffire/apotheosis/AdventureEvents.java` | `a932667f501bca3827cf58e25b01936e66f60093` | `43efeef6adb69c200c4a031ad1c06b780bf56e2f` | alterado |
| `src/main/java/dev/shadowsoffire/apotheosis/Apoth.java` | `7a26c869e82ba1376746dffa7c5a4822d19fd3f2` | `8d769dc50cccffe83e668564c94b743c0dbbdd35` | alterado |
| `src/main/java/dev/shadowsoffire/apotheosis/mixin/LivingEntityMixin.java` | `015a97beb28b7afc34d3afb2680d1a94f351b493` | `f23648b82fe1f09e733294437aa5c97d96a353ca` | alterado |
| `src/main/java/dev/shadowsoffire/apotheosis/mobs/types/Invader.java` | `6f46c81c3a3fb517702fb5af2f69f34f5abd2f50` | `0ec3e90b6d59db937c62139c388231cecf41ea66` | alterado |
| `src/main/java/dev/shadowsoffire/apotheosis/tiers/Constraints.java` | `22d0486896e56713f42a827d6bf2fb55a3b87edf` | `22d0486896e56713f42a827d6bf2fb55a3b87edf` | igual |
| `src/main/java/dev/shadowsoffire/apotheosis/tiers/GenContext.java` | `a0c86979a54a3ecc34ce4d36b02b2049f618e103` | `a0c86979a54a3ecc34ce4d36b02b2049f618e103` | igual |
| `src/main/java/dev/shadowsoffire/apotheosis/tiers/TierCondition.java` | `5c8109e762d1dc3159057ba1a61b785843f0d895` | `5c8109e762d1dc3159057ba1a61b785843f0d895` | igual |
| `src/main/java/dev/shadowsoffire/apotheosis/tiers/TieredDynamicRegistry.java` | `f5f9cbd8f0400c819de8dec3816c44030baa6983` | `f5f9cbd8f0400c819de8dec3816c44030baa6983` | igual |
| `src/main/java/dev/shadowsoffire/apotheosis/tiers/TieredWeights.java` | `9338fd8efda0d341ab5106a0f2d9e977bf76dd51` | `9338fd8efda0d341ab5106a0f2d9e977bf76dd51` | igual |
| `src/main/java/dev/shadowsoffire/apotheosis/tiers/UnlockedTiers.java` | `05359003666924248d15b2a01f77be9d373f15f4` | `05359003666924248d15b2a01f77be9d373f15f4` | igual |
| `src/main/java/dev/shadowsoffire/apotheosis/tiers/WorldTier.java` | `967d06dd8a750aec2dab56251fd61167836e7232` | `967d06dd8a750aec2dab56251fd61167836e7232` | igual |
| `src/main/java/dev/shadowsoffire/apotheosis/tiers/augments/AttributeAugment.java` | `d97b1c8aeaee9ea5e38c807a564e8d783032197b` | `d97b1c8aeaee9ea5e38c807a564e8d783032197b` | igual |
| `src/main/java/dev/shadowsoffire/apotheosis/tiers/augments/DamageReductionAugment.java` | `08c926163163d520df6147a33567fb689b52ea28` | `08c926163163d520df6147a33567fb689b52ea28` | igual |
| `src/main/java/dev/shadowsoffire/apotheosis/tiers/augments/TierAugment.java` | `4c854f0630d99ceefa12b9f16fdc8ee53fd43c30` | `4c854f0630d99ceefa12b9f16fdc8ee53fd43c30` | igual |
| `src/main/java/dev/shadowsoffire/apotheosis/tiers/augments/TierAugmentRegistry.java` | `f4b14b842475ac247b5eae77a28cdb4567d10352` | `f4b14b842475ac247b5eae77a28cdb4567d10352` | igual |

## Consumidor externo de Max Eterna — lacuna histórica fechada

Apothic Enchanting: revisões oficiais [1.6.2](https://github.com/Shadows-of-Fire/Apothic-Enchanting/tree/00fbcf00a2f42701645daf8906e54f67ec65a5dc) e [1.6.4](https://github.com/Shadows-of-Fire/Apothic-Enchanting/tree/3df39de4a564941b5b8856745467682ae8974e16); versões em gradle.properties. Identidade física 1.6.4 registrada no dossiê de drift: SHA-1 d88e75b60e97dae8054ee10f3a92aa2bb812b8b9, SHA-256 aff9837f45c1c981d47a9e60b780c37a151ef881937faf5f72092895104c8bbb. A análise é restrita à fronteira causal consumida pelo Apotheosis.

| Caminho de fonte | Blob 1.6.2 | Blob 1.6.4 | Delta |
|---|---|---|---|
| `src/main/java/dev/shadowsoffire/apothic_enchanting/ApothicEnchanting.java` | `fc491499a9f8ce5fb51e1ad136207c6ef78ae961` | `fc491499a9f8ce5fb51e1ad136207c6ef78ae961` | igual |
| `src/main/java/dev/shadowsoffire/apothic_enchanting/Ench.java` | `a0e95a9e7ffb909f74bfbe32451509a029fe3f03` | `a0e95a9e7ffb909f74bfbe32451509a029fe3f03` | igual |
| `src/main/java/dev/shadowsoffire/apothic_enchanting/table/ApothEnchantmentMenu.java` | `7b3796a0eb232c1aba8a3d5f563086384bcc282f` | `7b3796a0eb232c1aba8a3d5f563086384bcc282f` | igual |
| `src/main/java/dev/shadowsoffire/apothic_enchanting/table/EnchantmentTableStats.java` | `d1c61dd74f70e6deb7a2e39a54bbad0433ca5fb5` | `d1c61dd74f70e6deb7a2e39a54bbad0433ca5fb5` | igual |
| `src/main/java/dev/shadowsoffire/apothic_enchanting/table/RavenEnchantmentMenu.java` | `cffe17c03ea51645d2a1260b62be8031f6fa19d0` | `cffe17c03ea51645d2a1260b62be8031f6fa19d0` | igual |
| `src/main/java/dev/shadowsoffire/apothic_enchanting/table/RavenTableStats.java` | `ccdfc7342cdba104a715737e9c9b4db6f32b0e62` | `ccdfc7342cdba104a715737e9c9b4db6f32b0e62` | igual |

Ench registra MAX_ETERNA com base 100, intervalo [0,100], sincronizado. EnchantmentTableStats.eterna(Player) devolve min(tableEterna, atributo agregado do jogador); tableEterna() permanece bruto. ApothEnchantmentMenu.slotsChanged aplica piso 1.5 apenas ao cálculo de custos; a consulta de receita de infusão usa Eterna pessoal sem esse piso. Para receita correspondente, o custo do slot 2 é limitado por min(custo, max(ceil(Eterna exigida),3)). RavenEnchantmentMenu valida o inteiro de Eterna em [0,max] e Quanta/Arcana em [0,100]; RavenTableStats mantém os valores próprios. Portanto o ajuste do tier não é mana nem cast e não substitui as condições da mesa ou receita.

| Tier | ADD_VALUE stock | Teto isolado (base 100, sem outros modificadores) |
|---|---:|---:|
| Haven | -70 | 30 |
| Frontier | -55 | 45 |
| Ascent | -40 | 60 |
| Summit | -25 | 75 |
| Pinnacle | ausente | 100 |

O teto isolado não é Eterna garantida. Os JSONs dependem do mod carregado; o ajuste permanente é aplicado/removido por ID na troca de tier, não acumulado. Outros modificadores, clamps e valor da mesa podem reduzir/alterar o resultado.

## Consumidores AA 2.11.0

Fonte oficial [2.11.0](https://github.com/Shadows-of-Fire/Apothic-Attributes/tree/d596c092adff85c00207145d2a7a6b679e7f1275), [delta 2.10.1→2.11.0](https://github.com/Shadows-of-Fire/Apothic-Attributes/compare/686361b2c7b0e76bf4158890bb8a2e42ef805622...d596c092adff85c00207145d2a7a6b679e7f1275). Identidade física 2.11.0 SHA-1 7ff0e452e10cb582c188626a413037e63db9ca04, SHA-256 17c42bb6dd5c0d820fe090e1bb5959578cd5ab7b70caf98a2a59b319fcc7e1ba. ALCombatRules conserva os cálculos; proteção shred tem teto alterado de 1 para 0.9, não confundir com prot_pierce (0–34) usado por Summit/Pinnacle. Armor pierce 0–1000; XP base 1, 0–1000. AttributeEvents preserva multiplicação e cast inteiro de XP de bloco/mob. AttributesUtil.isPhysicalDamage permanece. Reduções do attachment são anteriores à mitigação normal; os fatores coincidentes multiplicam-se. A penetração atua sobre a defesa na fórmula existente, não constitui dano adicional independente. Ver tabelas de magnitude por tier e cadeia histórica; a classificação física/mágica segue os consumidores e tags, não uma etiqueta arbitrária de magia.

## Certificação estática

Gates, autoria servidor, escopo player/mobs, custos N/A e parâmetros estão nas cinco fichas. Pontos observáveis: WorldTier.getTier/isUnlocked, seleção do mapa de pesos, TierAugmentRegistry, EnchantmentTableStats.eterna(Player), AttributeEvents e ALCombatRules. Preservar autoridade do provider, sem bypass de advancement, duplicação de modificadores, mutação de tier ou reroll global. Grau PINNED_SOURCE_WITH_RELEASE_SHA_ONLY; NO_MUTATION, hook NOT_VERIFIED, QA NOT_TESTED. Reproduzir consultando as árvores Git e blobs acima, diff oficial e dossiê físico. Não há prova de igualdade fonte/binário, execução física ou datapack instalado. Certificação limitada aos cinco perfis stock; universo integral do provider continua aberto.
