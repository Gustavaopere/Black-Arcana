# Evidência de categorias — targets de loot instalados

Apothic Compats 0.2.4.2 source 0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4; Apotheosis 8.8.0 source e825cd9dcb9a6fff5e163659812ff32390e343a6. Reusar [cadeia de loot](EVIDENCE-AFFIX-LOOT-0.2.4.2.md).

## NeoForge 21.1.250

[Changelog Maven oficial](https://maven.neoforged.net/releases/net/neoforged/neoforge/21.1.250/neoforge-21.1.250-changelog.txt) identifica 21.1.250 com PR #3461; [PR mergeado](https://github.com/neoforged/NeoForge/pull/3461) aponta 327897179428559b4dd7fd29ef3f9f83aa40452f. Nessa revisão, src/main/java/net/neoforged/neoforge/common/ItemAbilities.java blob 767cbfe6002345d81e566e290b5da9b866d46d29 declara DEFAULT_SWORD_ACTIONS contendo SWORD_DIG, DEFAULT_SHIELD_ACTIONS contendo SHIELD_BLOCK, DEFAULT_PICKAXE_ACTIONS contendo PICKAXE_DIG, DEFAULT_SHOVEL_ACTIONS contendo SHOVEL_DIG, DEFAULT_AXE_ACTIONS com AXE_DIG/STRIP/SCRAPE/WAX_OFF. Patches sob patches/net/minecraft/world/item/: SwordItem.java.patch bcff559cf74afbd29a45959df5681ddcf495862a, ShieldItem.java.patch e22dccf461f95b95110b1c307b7e84619e3befb1, PickaxeItem.java.patch f6f3418534990067f7918eae39768e7daea6da59, ShovelItem.java.patch 8918f6983f64e1a201c5bffd7616068d50ac4676, AxeItem.java.patch 1c0545ea18e8064613d93a8b390029208e7973db. Cada patch implementa canPerformAction(ItemStack,ItemAbility) consultando seu set DEFAULT. Fonte exata por changelog/merge, não alegação de inspeção binária.

## Host

Apoth.java blob 7a26c869e82ba1376746dffa7c5a4822d19fd3f2: BREAKER=canPerformAction(PICKAXE_DIG)||canPerformAction(SHOVEL_DIG), SHIELD=SHIELD_BLOCK, MELEE_WEAPON=SWORD_DIG||getDefaultModifiers(stack).compute(1,MAINHAND)>1. getDefaultModifiers consulta DataComponents.ATTRIBUTE_MODIFIERS com fallback getDefaultAttributeModifiers(stack). BREAKER/SHIELD prioridade 1000, MELEE_WEAPON 2000. LootCategory.java blob ad198894e7937b776f5cb21f4724fef94f4073f9 ordena por priority ascendente, consulta data map antes dos predicados e primeira categoria válida. ModLootCategories.java addon blob 8b0f3e5206997465c2c25341ff8aad9eb3e6573b adiciona predicados específicos DartShooter, PotatoCannon, MalumScythe/Staff e tags/ICurio condicionados; não altera os predicados stock. Não inferir resolução efetiva na presença de datapack/mixin externo.

## Ars Nouveau 5.14.0

baileyholl/Ars-Nouveau@a4070672b58183e0a59dd86f3e20ad45dda07d24. ItemsRegistry.java 2461ddae2e29b0bc88e49ada365bee77fd2c0e9b, LibItemNames.java d5723f848439c98910b3f51c61b769dd5b2df63c: enchanters_sword e enchanters_shield. common/items/EnchantersSword.java 02e6a4e35f6300383d95f3945f1c14987d2ee59e estende SwordItem; EnchantersShield.java a78efecd261efa4065e1f75bd4a315ce2972b20e estende ShieldItem; nenhum override canPerformAction nas classes. Gate stock por herança NeoForge acima. Não certificar spells próprios do target a partir de sua entrada de loot.

## Farmer's Delight 1.3.4

vectorwing/FarmersDelight@dd8b9b0bfec916a2da88a6d64e3a37f4a02c3259; gradle.properties declara mod_version 1.3.4, MC 1.21.1, NeoForge 21.1.219+, publicação CF 8765184. src/main/java/vectorwing/farmersdelight/common/registry/ModItems.java blob 2c7bf9305f25d9d85ae9d183486ad28edba66f6b registra iron_knife, diamond_knife, netherite_knife como KnifeItem de respectivos Tiers. common/item/KnifeItem.java blob 33c4f11deda83678ae34777c23da60a04ee3f83d estende DiggerItem, canPerformAction consulta KNIFE_ACTIONS={SHEARS_CARVE,SWORD_DIG,KNIFE_DIG,KNIFE_HARVEST}. Logo gate SWORD_DIG de MELEE_WEAPON explícito, não necessário supor classe SwordItem ou fórmula de atributo. Quatro perfis de loot em dimensões distintas, não quatro facas diferentes.

## Limites

Contrato de source da geração, registry e categoria stock demonstrado. Sem paridade SHA-256, datapack efetivo, launch, hook ou QA. NO_MUTATION, fail-closed.

## Cataclysm 3.33 e Deeper and Darker 1.4.1

Cataclysm: lender544/new1.20.1@025834103d897b723de7e56b890313949606bb98; src/main/java/com/github/L_Ender/cataclysm/init/ModItems.java blob bd09b758f1e217a52a42b5207330655822cdf624 registra black_steel_axe/pickaxe/shovel/sword como AxeItem/PickaxeItem/ShovelItem/SwordItem vanilla diretos. createAttributes recebe axe 6/-3.1, pickaxe 1/-2.8, shovel 1.5/-3, sword 3/-2.4. items/Tooltier.java blob 1008ff583a305e5d593fed6cd26ee1fe8270e7a7 BLACK_STEEL SimpleTier 750 durability, mining speed 8, attack bonus 2, enchantability 25.

Deeper and Darker: KyaniteMods/DeeperAndDarker@f7ba235d078411a1165a8cac184adfe0ccc8cebe; src/main/java/com/kyanite/deeperdarker/content/DDItems.java blob a085e2f5d4ea77a961f272d6258fc825ef6c89fd registra resonarium_axe/pickaxe/shovel/sword e warden_axe/pickaxe/shovel/sword como classes vanilla diretas; createAttributes axe 5/-3, pickaxe 1/-2.8, shovel 1.5/-3, sword 3/-2.4. util/DDTiers.java blob c21f748f23d3432abbc3f7bfd827f02921da2d29: RESONARIUM uses 1601, mining speed 8.5, attack bonus 3, enchantability 11; WARDEN uses 2519, mining speed 10, attack bonus 5, enchantability 18.

Pickaxe e Shovel satisfazem gate BREAKER de prioridade 1000; Sword satisfaz SWORD_DIG (MELEE_WEAPON, 2000); source NeoForge exato acima. AxeItem tem DEFAULT_AXE_ACTIONS sem PICKAXE_DIG/SHOVEL_DIG/SWORD_DIG. Candidato MELEE_WEAPON pelo fallback getDefaultModifiers(stack).compute(1,MAINHAND)>1; inputs de createAttributes e tier confirmados, corpo vanilla exato de createAttributes e compute ainda não recuperado. [Docs NeoForge 1.21.1](https://docs.neoforged.net/docs/1.21.1/items/tools/) e [assinatura 1.21.1](https://mappings.dev/1.21.1/net/minecraft/world/item/component/ItemAttributeModifiers.html) não substituem prova do corpo. Três axes permanecem parciais. Não presumir datapack efetivo.
