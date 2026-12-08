# Reconciliação do inventário — Apotheosis 8.8.0 / 8.9.0

## Autoridade e limites
- Modlist publicada: [revisão d487474675ac20a6fd11491c9e26fc1a031302e0](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/d487474675ac20a6fd11491c9e26fc1a031302e0/PROJECT-INSTRUCTIONS/modlist/modlist.md), blob Git 333c985699cd54cf0a7b622ff4d531f144507d73, #030 Apotheosis-1.21.1-8.8.0.jar, 8.8.0, SHA-1 histórico 1e4837fcaf24fe73dba1082656736d872690b303. Registro Apothic Compats afirma upgrade 8.9.0 bloqueado. Dossiê individual v8.8.0 blob ea82780c430d257ca4f9e331d5ddd4e491516f2c.
- Prova física anterior [04/12, 8.9.0](EVIDENCE-8.9.0-PHYSICAL-DRIFT.md), SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e. Não prova a versão atualmente instalada diante da divergência explícita.
- Revisões oficiais [8.8.0](https://github.com/Shadows-of-Fire/Apotheosis/tree/e825cd9dcb9a6fff5e163659812ff32390e343a6) e [8.9.0](https://github.com/Shadows-of-Fire/Apotheosis/tree/7dd7cec26830074f1745529eb8f1f533092733d0). Duas árvores Git recursivas sem truncamento. Comparação por path e blob SHA-1, não equivalência binária de JAR ou dependências. A auditoria de cobertura usa o HEAD ae82c4f8a8c8d8995fbd4c52dc33bda87a86ee9f do PR canônico #1356.

## Comparação de famílias de recursos stock
Base: src/generated/resources/data/apotheosis/. Somente blobs JSON; arquivos iguais significam conteúdo Git igual, não garantia de semântica de runtime.

| Família | 8.8.0 | 8.9.0 | Blobs iguais | Modificados | Adicionados | Removidos |
|---|---:|---:|---:|---:|---:|---:|
| advancement | 11 | 11 | 11 | 0 | 0 | 0 |
| affix_loot_entries | 96 | 96 | 96 | 0 | 0 | 0 |
| affixes | 94 | 99 | 93 | 1 | 5 | 0 |
| apothic_augments | 1 | 1 | 1 | 0 | 0 | 0 |
| apothic_elites | 4 | 4 | 4 | 0 | 0 | 0 |
| apothic_invaders | 31 | 31 | 31 | 0 | 0 | 0 |
| data_maps | 2 | 2 | 2 | 0 | 0 | 0 |
| gateways | 5 | 5 | 5 | 0 | 0 | 0 |
| gear_sets | 43 | 48 | 39 | 3 | 6 | 1 |
| gems | 23 | 23 | 21 | 2 | 0 | 0 |
| jukebox_song | 3 | 3 | 3 | 0 | 0 | 0 |
| loot_modifiers | 6 | 6 | 6 | 0 | 0 | 0 |
| loot_table | 14 | 14 | 14 | 0 | 0 | 0 |
| painting_variant | 5 | 5 | 5 | 0 | 0 | 0 |
| purity_weights | 1 | 1 | 1 | 0 | 0 | 0 |
| rarities | 5 | 5 | 5 | 0 | 0 | 0 |
| rarity_override | 1 | 1 | 1 | 0 | 0 | 0 |
| recipe | 141 | 141 | 141 | 0 | 0 | 0 |
| rogue_spawners | 9 | 9 | 9 | 0 | 0 | 0 |
| tier_augments | 27 | 27 | 27 | 0 | 0 | 0 |
| wanderer_trades | 36 | 36 | 36 | 0 | 0 | 0 |

### Deltas materiais
- affixes: `M affixes/armor/attribute/timekeeping.json`, `A affixes/boots/ability/steadfast.json`, `A affixes/boots/ability/surefooted.json`, `A affixes/boots/ability/unhurried.json`, `A affixes/weapon/attribute/nullifying.json`, `A affixes/weapon/attribute/runebreaking.json`.
- gear_sets: `M gear_sets/pinnacle/enchanted_netherite.json`, `M gear_sets/pinnacle/enchanted_yeti.json`, `M gear_sets/pinnacle/ranged/enchanted_netherite.json`, `A gear_sets/pinnacle/apothic/enchanted_netherite.json`, `A gear_sets/pinnacle/apothic/enchanted_yeti.json`, `A gear_sets/pinnacle/ranged/apothic/enchanted_netherite.json`, `A gear_sets/pinnacle/ranged/enchanted_yeti.json`, `A gear_sets/pinnacle/spawners/enchanted_netherite.json`, `A gear_sets/pinnacle/spawners/enchanted_yeti.json`, `D gear_sets/apotheosis/ranged/enchanted_netherite.json`.
- gems: `M gems/core/lunar.json`, `M gems/the_end/mageslayer.json`.
Java src/main/java: 327 arquivos na release 8.9.0, 293 blobs iguais, 26 modificados, 8 adicionados, 1 removido. Alterações abaixo são pistas de revisão dirigida, não novas habilidades:
- Modificados: `AdventureEvents.java`, `Apoth.java`, `Apotheosis.java`, `affix/AffixHelper.java`, `affix/AffixRegistry.java`, `client/AdventureKeys.java`, `client/AdventureModuleClient.java`, `compat/PatchouliCompat.java`, `compat/jei/AdventureJEIPlugin.java`, `compat/jei/GemCuttingCategory.java`, `compat/jei/SalvagingCategory.java`, `compat/spawners/ApothicSpawnersCompat.java`, `data/AffixProvider.java`, `data/GearSetProvider.java`, `data/GemProvider.java`, `data/WandererTradesProvider.java`, `data/twilight/TwilightGearSetProvider.java`, `mixin/LivingEntityMixin.java`, `mobs/types/Invader.java`, `recipe/MaliceRecipe.java`, `socket/gem/bonus/GemBonus.java`, `socket/gem/storage/GemCaseMenu.java`, `socket/gem/storage/GemCaseScreen.java`, `socket/gem/storage/GemCaseTile.java`, `socket/gem/storage/GemUpgradeMatch.java`, `util/NameHelper.java`.
- Adicionados: `affix/effect/AttributeToggleAffix.java`, `attachments/AttributeToggles.java`, `compat/jei/StoneformingCategory.java`, `item/SpawnerChainItem.java`, `mixin/AttributeInstanceMixin.java`, `net/AttributeTogglesPayload.java`, `socket/gem/bonus/special/AntiGravityArrowBonus.java`, `util/AttributeInstanceExt.java`.
- Removido: `compat/jei/ApothSmithingCategory.java`.

A versão declarada não tem os cinco novos afixos; timekeeping, Lunar, Mageslayer, Spawner Chain (classe nova), seleção de gear sets, eventos, Malice e Gem Case exigem distinção de versão. Não subtrair simplesmente cinco do denominador nem migrar automaticamente certificados 8.9.0 para 8.8.0. Deltas causais anteriores preservados em [affixes](EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md), [gemas](GEMS-LUNAR-MAGESLAYER-8.9.0.md), [invaders](INVADERS-8.9.0.md) e [Gem Case](EVIDENCE-8.9.0-GEM-CASE-CROSSBOW.md).

## Rastreabilidade de perfis individuais 8.9.0
Mapeamento de nomes de recursos para fichas por path, normalização underscore/hífen e, para elites/invaders, sufixo/prefixo de dimensão conforme organização do catálogo. Unicidade verificada: 199 recursos em oito famílias, 199 fichas distintas, 189 certificados e 10 parciais. Validação de conteúdo continua nos dossiês e certificados existentes, não foi substituída pela comparação nominal.

| Família | Recurso JSON | Ficha | Contrato no HEAD auditado | Blob 8.9.0 |
|---|---|---|---|---|
| affixes | armor/attribute/adamantine.json | [ficha](affixes/armor/attribute/adamantine.md) | certificado | 461694c0e676af9ea54dfb39d1faeddc9f0ea629 |
| affixes | armor/attribute/aquatic.json | [ficha](affixes/armor/attribute/aquatic.md) | certificado | 5cbc730e1d1dee3cba4c5662adbb2ab7d784dead |
| affixes | armor/attribute/blessed.json | [ficha](affixes/armor/attribute/blessed.md) | certificado | bbfb43120befa2a6eb94b134058585a3b6c1d009 |
| affixes | armor/attribute/elastic.json | [ficha](affixes/armor/attribute/elastic.md) | certificado | 2931ca7f81e3a60e769c06281b2334f2feeabfc4 |
| affixes | armor/attribute/fireproof.json | [ficha](affixes/armor/attribute/fireproof.md) | certificado | c73cf3daf3583d82869f87dc4ee3f9b54aac3872 |
| affixes | armor/attribute/fortunate.json | [ficha](affixes/armor/attribute/fortunate.md) | certificado | 301c4041fa9bc1a96336eea80f23aa6cc285d266 |
| affixes | armor/attribute/gravitational.json | [ficha](affixes/armor/attribute/gravitational.md) | certificado | b08ca05135b4d333708e3aaf59545a716cfe02c1 |
| affixes | armor/attribute/ironforged.json | [ficha](affixes/armor/attribute/ironforged.md) | certificado | d05e31a42efa6c4d9da19d29f589eb2184d3337a |
| affixes | armor/attribute/oxygenated.json | [ficha](affixes/armor/attribute/oxygenated.md) | certificado | a0ef87688bd22f1a090a74c15920793a2857bbeb |
| affixes | armor/attribute/spiritual.json | [ficha](affixes/armor/attribute/spiritual.md) | certificado | 1fe6041922eb53b50d171b94531633e993a2a8bd |
| affixes | armor/attribute/stalwart.json | [ficha](affixes/armor/attribute/stalwart.md) | certificado | 92630f3a09c5e02037f168a9a34a09fd816c52a9 |
| affixes | armor/attribute/steel_touched.json | [ficha](affixes/armor/attribute/steel-touched.md) | certificado | 6e24ea09b45130bdf1bacff3e1b6803a372bc442 |
| affixes | armor/attribute/timekeeping.json | [ficha](affixes/armor/attribute/timekeeping.md) | certificado | 53a5fac45766448dd523e2ac041747b9cfea95a5 |
| affixes | armor/attribute/unbound.json | [ficha](affixes/armor/attribute/unbound.md) | certificado | 9eca3f1beb5061fe667c254e4d9f7b411eacb527 |
| affixes | armor/attribute/windswept.json | [ficha](affixes/armor/attribute/windswept.md) | certificado | 65fdcb3b280248db06609c43a7bb16effa50f1e5 |
| affixes | armor/attribute/winged.json | [ficha](affixes/armor/attribute/winged.md) | certificado | 928ef1c4c137a5eac462d7aa8dd15ac0b13a8ea1 |
| affixes | armor/dmg_reduction/blast_forged.json | [ficha](affixes/armor/dmg_reduction/blast-forged.md) | certificado | c5244ecab9dacc33f3b58713eff7a9ffadfc0620 |
| affixes | armor/dmg_reduction/blockading.json | [ficha](affixes/armor/dmg_reduction/blockading.md) | certificado | b1679f066901a4f490f1ca0ca4a9fec92b4be5c9 |
| affixes | armor/dmg_reduction/deflective.json | [ficha](affixes/armor/dmg_reduction/deflective.md) | certificado | 13c1b98c8050515450472b8786bcf0af77d8d73c |
| affixes | armor/dmg_reduction/feathery.json | [ficha](affixes/armor/dmg_reduction/feathery.md) | certificado | a01c99a7dd4f51846a7a18b387ae0d72322e5967 |
| affixes | armor/dmg_reduction/grounded.json | [ficha](affixes/armor/dmg_reduction/grounded.md) | certificado | 75d38f3a990259991ff05814ce67bdb45d7d3123 |
| affixes | armor/dmg_reduction/runed.json | [ficha](affixes/armor/dmg_reduction/runed.md) | certificado | 3943e5beda26655f8dd27e061e61543b8e632798 |
| affixes | armor/mob_effect/blinding.json | [ficha](affixes/armor/mob_effect/blinding.md) | certificado | fc79cdfa4b634f1178ec8fb598f8408046cdf5d2 |
| affixes | armor/mob_effect/bolstering.json | [ficha](affixes/armor/mob_effect/bolstering.md) | certificado | 859bdad644afead6269389ccdd522e9fdcaa3b94 |
| affixes | armor/mob_effect/bursting.json | [ficha](affixes/armor/mob_effect/bursting.md) | certificado | 8f562dc22072972af0ef33c9a672171ab2b2bb9c |
| affixes | armor/mob_effect/nimble.json | [ficha](affixes/armor/mob_effect/nimble.md) | certificado | 82995d06db6577d690b0c515b45d230115667b9b |
| affixes | armor/mob_effect/revitalizing.json | [ficha](affixes/armor/mob_effect/revitalizing.md) | certificado | 4a187b54b9b2eea75f45e421372d719082f8130a |
| affixes | boots/ability/steadfast.json | [ficha](affixes/boots/ability/steadfast.md) | certificado | 6dfe71cab528a10cf552222f8e56a672938d2cae |
| affixes | boots/ability/surefooted.json | [ficha](affixes/boots/ability/surefooted.md) | certificado | 6c99650d0d6960703fe16c5e3740af00d91ca289 |
| affixes | boots/ability/unhurried.json | [ficha](affixes/boots/ability/unhurried.md) | certificado | 37b61efbf1a94173ec9790be5212cd29a5e3992b |
| affixes | breaker/ability/enlightened.json | [ficha](affixes/breaker/ability/enlightened.md) | certificado | 44f0e840f02721c0fdc55719695ac1b86efbad35 |
| affixes | breaker/ability/sandforming.json | [ficha](affixes/breaker/ability/sandforming.md) | certificado | 97ec6260d640b8c2239afb82888196cdcfccca82 |
| affixes | breaker/ability/stoneforming.json | [ficha](affixes/breaker/ability/stoneforming.md) | certificado | e034b59450bc04a89e6aa7650c884798aa3ab9b5 |
| affixes | breaker/ability/supermassive.json | [ficha](affixes/breaker/ability/supermassive.md) | certificado | 45919d595e4254a8e66d34673f8351251ed98686 |
| affixes | breaker/attribute/destructive.json | [ficha](affixes/breaker/attribute/destructive.md) | certificado | b308d1019bba61ba1d2580d9b0584732db3124b2 |
| affixes | breaker/attribute/experienced.json | [ficha](affixes/breaker/attribute/experienced.md) | certificado | 8ab0126870af83b2a347acf0bb1bb56239c23201 |
| affixes | breaker/attribute/lengthy.json | [ficha](affixes/breaker/attribute/lengthy.md) | certificado | 72c7fbe482b509f8b95e6f63fea18faa9b01651a |
| affixes | breaker/attribute/submerged.json | [ficha](affixes/breaker/attribute/submerged.md) | certificado | 92a3c2f6f5e5c4f3f6a8a81a07b83027e7b33d2d |
| affixes | breaker/effect/omnetic.json | [ficha](affixes/breaker/effect/omnetic.md) | certificado | 690c11e604fb24d2f92ab8ca39c2076077a83618 |
| affixes | breaker/effect/radial.json | [ficha](affixes/breaker/effect/radial.md) | certificado | 9337240109f675442bc7053aec8eeb6fe566e499 |
| affixes | breaker/enchantment/prosperous.json | [ficha](affixes/breaker/enchantment/prosperous.md) | certificado | 24e54b4874c60ed163cbc316be44b3409212c87c |
| affixes | breaker/mob_effect/spelunkers.json | [ficha](affixes/breaker/mob_effect/spelunkers.md) | certificado | 92407c8c88e30ebd85df90ba3bab6f5bbedb2c7c |
| affixes | breaker/mob_effect/swift.json | [ficha](affixes/breaker/mob_effect/swift.md) | certificado | c9928783e6267426442a3b290e905b26ba1c9d1e |
| affixes | generic/attribute/lucky.json | [ficha](affixes/generic/attribute/lucky.md) | certificado | 653a7f78f236db59cb4c3fd20010cb81d375fec4 |
| affixes | generic/telepathic.json | [ficha](affixes/generic/telepathic.md) | certificado | 39c1bcc2be9c88a6b0f65e90e938635407209d87 |
| affixes | melee/attribute/berserking.json | [ficha](affixes/melee/attribute/berserking.md) | certificado | 5571ca964ccbdae873c3f9669e11980d156e28be |
| affixes | melee/attribute/forceful.json | [ficha](affixes/melee/attribute/forceful.md) | certificado | 6cfb7b7de58e0c35102ee631dbe338c19a5d8150 |
| affixes | melee/attribute/giant_slaying.json | [ficha](affixes/melee/attribute/giant_slaying.md) | certificado | 390c67a512a3e8ef0529471a8c7eb008970a42ec |
| affixes | melee/attribute/glacial.json | [ficha](affixes/melee/attribute/glacial.md) | certificado | b7a0beba3a54d8eb8d12c3fe29dd2c864646d0b5 |
| affixes | melee/attribute/graceful.json | [ficha](affixes/melee/attribute/graceful.md) | certificado | a35129ac4ff5a2d1be84cb7b7964f2e800ce024e |
| affixes | melee/attribute/infernal.json | [ficha](affixes/melee/attribute/infernal.md) | certificado | 8a73922f5b912febab9b02cefe9dc0641873cb89 |
| affixes | melee/attribute/intricate.json | [ficha](affixes/melee/attribute/intricate.md) | certificado | be63889195b483d0b2cbc62e547bfb2d402c98cc |
| affixes | melee/attribute/lacerating.json | [ficha](affixes/melee/attribute/lacerating.md) | certificado | a72fa1ec35dc8bc961d0a1c6210c60ca8f46d261 |
| affixes | melee/attribute/lengthy.json | [ficha](affixes/melee/attribute/lengthy.md) | certificado | 67525f568b041417abbb0fb6a92c025dbf27899b |
| affixes | melee/attribute/murderous.json | [ficha](affixes/melee/attribute/murderous.md) | certificado | 23613af17b6fb69e7b8507bf28d989b7b8dd52c8 |
| affixes | melee/attribute/piercing.json | [ficha](affixes/melee/attribute/piercing.md) | certificado | ec1ffa1f143118084d57bdefeddfd5d70207dede |
| affixes | melee/attribute/vampiric.json | [ficha](affixes/melee/attribute/vampiric.md) | certificado | 5b16d7c23c7f998ba9c17866c1dc56169aa40883 |
| affixes | melee/attribute/violent.json | [ficha](affixes/melee/attribute/violent.md) | certificado | 6bbb6fb5c42bb8f2dbdca69b1ebb23a65cc5c992 |
| affixes | melee/cleaving.json | [ficha](affixes/melee/cleaving.md) | certificado | 38e8cac4d2117d422cb6c7906679e09fde3b496e |
| affixes | melee/executing.json | [ficha](affixes/melee/executing.md) | certificado | ade38c2cd73d5345661d12c265a4f40be4229883 |
| affixes | melee/festive.json | [ficha](affixes/melee/festive.md) | certificado | 1b36340a24ee5254f91d4988c3f775516b311d80 |
| affixes | melee/mob_effect/bloodletting.json | [ficha](affixes/melee/mob_effect/bloodletting.md) | certificado | 2a28503d4d7d53fb4e8984f1e88ba55681acec42 |
| affixes | melee/mob_effect/caustic.json | [ficha](affixes/melee/mob_effect/caustic.md) | certificado | 6acbd7bb1df7447dfe14888bab91dafa5bea2db5 |
| affixes | melee/mob_effect/elusive.json | [ficha](affixes/melee/mob_effect/elusive.md) | certificado | 963d5131cf4edbe94cd793908218d3c6f6d9f163 |
| affixes | melee/mob_effect/omniscient.json | [ficha](affixes/melee/mob_effect/omniscient.md) | certificado | a7dcc95bf8db7dbabb33eee20911c6511416d572 |
| affixes | melee/mob_effect/sophisticated.json | [ficha](affixes/melee/mob_effect/sophisticated.md) | certificado | 258909e980b2ec092353168860be57f12021b168 |
| affixes | melee/mob_effect/weakening.json | [ficha](affixes/melee/mob_effect/weakening.md) | certificado | 4c96e10eb414c7cb5f1589b4d98a2c09db4d120d |
| affixes | melee/thunderstruck.json | [ficha](affixes/melee/thunderstruck.md) | certificado | e762e8fce3f5b3217c4b2bf01cd4530ba0d86429 |
| affixes | ranged/attribute/agile.json | [ficha](affixes/ranged/attribute/agile.md) | certificado | 1fb24d8c82d5b8072d21065709cf67cb48f66cae |
| affixes | ranged/attribute/elven.json | [ficha](affixes/ranged/attribute/elven.md) | certificado | eba4645c862769532e50c494edb97be0498bc681 |
| affixes | ranged/attribute/streamlined.json | [ficha](affixes/ranged/attribute/streamlined.md) | certificado | 0fbb4a4c9bdf24665aeb852da0a684c0ee32da0c |
| affixes | ranged/attribute/windswept.json | [ficha](affixes/ranged/attribute/windswept.md) | certificado | 7f01db1214d27dbf7a9f2d259da1c81c4af88125 |
| affixes | ranged/enchantment/prosperous.json | [ficha](affixes/ranged/enchantment/prosperous.md) | certificado | c54071c8cd57ad63e4788c22a8c584cb05cad459 |
| affixes | ranged/magical.json | [ficha](affixes/ranged/magical.md) | certificado | 07fb58faf8bfb8db945cbe8fff839cce5eee76b5 |
| affixes | ranged/mob_effect/acidic.json | [ficha](affixes/ranged/mob_effect/acidic.md) | certificado | 3009e45ff07c1e8f6210739c71ad02ff774b7d6a |
| affixes | ranged/mob_effect/blighted.json | [ficha](affixes/ranged/mob_effect/blighted.md) | certificado | 012f7791bff84964fe698ec7784c3af3829ee461 |
| affixes | ranged/mob_effect/deathbound.json | [ficha](affixes/ranged/mob_effect/deathbound.md) | certificado | 809caa38d8062230d3c4e93c085dcdd2df774267 |
| affixes | ranged/mob_effect/ensnaring.json | [ficha](affixes/ranged/mob_effect/ensnaring.md) | certificado | d4b9eaa8db035391c098dfadf9a79d2a91829093 |
| affixes | ranged/mob_effect/fleeting.json | [ficha](affixes/ranged/mob_effect/fleeting.md) | certificado | cb7da42dc35a1eec0e98236bf9cba9c0bd1b0d72 |
| affixes | ranged/mob_effect/grievous.json | [ficha](affixes/ranged/mob_effect/grievous.md) | certificado | e33ee504c4e4313ff2f385b4201ad0d3f546f5df |
| affixes | ranged/mob_effect/ivy_laced.json | [ficha](affixes/ranged/mob_effect/ivy_laced.md) | certificado | 368e21e0e01364ecc61c00b833650dce32ba056c |
| affixes | ranged/mob_effect/shulkers.json | [ficha](affixes/ranged/mob_effect/shulkers.md) | certificado | 3f4990e4e1b9bd6f91c80f9d5a070ba6f0e9d69d |
| affixes | ranged/spectral.json | [ficha](affixes/ranged/spectral.md) | certificado | b976009fed09132eaf7220467c9911a79d541450 |
| affixes | shears/effect/gardening.json | [ficha](affixes/shears/effect/gardening.md) | certificado | fdf18f6b7aadc27fbed93950ce901c62edfe4eab |
| affixes | shears/effect/leafforming.json | [ficha](affixes/shears/effect/leafforming.md) | certificado | b0540807a11c3db47affd150d1e86be35c372c80 |
| affixes | shield/attribute/ironforged.json | [ficha](affixes/shield/attribute/ironforged.md) | certificado | d8ef49fa4ffaed9451d5a056df49e5cf5b7e780e |
| affixes | shield/attribute/stalwart.json | [ficha](affixes/shield/attribute/stalwart.md) | certificado | 01cf1f2ce24e69f8266c552429583c006df77a6a |
| affixes | shield/attribute/steel_touched.json | [ficha](affixes/shield/attribute/steel_touched.md) | certificado | 1fe4a32e320402c3fb9cd9d9b0d9e145f89d5900 |
| affixes | shield/catalyzing.json | [ficha](affixes/shield/catalyzing.md) | certificado | 23b2bec435be9b32b97196461f948fb5ebf65f15 |
| affixes | shield/mob_effect/devilish.json | [ficha](affixes/shield/mob_effect/devilish.md) | certificado | 9d3e1d41e690a489c0a81c5b1c210abaae43ead6 |
| affixes | shield/mob_effect/galvanizing.json | [ficha](affixes/shield/mob_effect/galvanizing.md) | certificado | 32bafc5e91c8100e70a368cf8284091eca989cab |
| affixes | shield/mob_effect/reinforcing.json | [ficha](affixes/shield/mob_effect/reinforcing.md) | certificado | 62fa129eed56ea071a720da2fef027f063e34096 |
| affixes | shield/mob_effect/venomous.json | [ficha](affixes/shield/mob_effect/venomous.md) | certificado | ddd6d99648f187b8dbc128fb4057bac8b9ef3efa |
| affixes | shield/mob_effect/withering.json | [ficha](affixes/shield/mob_effect/withering.md) | certificado | 0ac2ef771023c84fb2c2d2ddca44f98594171d35 |
| affixes | shield/psychic.json | [ficha](affixes/shield/psychic.md) | certificado | be786d70499a112ca79959e43ebb2c289cd644c5 |
| affixes | shield/retreating.json | [ficha](affixes/shield/retreating.md) | certificado | aa80141edb0676d555d943ea67f066fdc3cc8fc1 |
| affixes | weapon/attribute/nullifying.json | [ficha](affixes/weapon/attribute/nullifying.md) | certificado | 20132b81211306571f3875cd0a9408468704bbd8 |
| affixes | weapon/attribute/runebreaking.json | [ficha](affixes/weapon/attribute/runebreaking.md) | certificado | c5590bddfa8796236ef1710a7b6cb09858c35143 |
| affixes | weapon/attribute/shredding.json | [ficha](affixes/weapon/attribute/shredding.md) | certificado | bd65ba8bef5f22688af75948b132ca85191b5306 |
| apothic_augments | random_affix_items.json | [ficha](augmentations/random_affix_items.md) | certificado | e15c4d2cc4751c4d6be172ae66d6b07555ae9287 |
| apothic_elites | overworld/craig.json | [ficha](elites/craig.md) | certificado | 23fb1ca67a491f97be1c7a4f292c50f28b34bc01 |
| apothic_elites | overworld/honeyed_archer.json | [ficha](elites/honeyed_archer.md) | certificado | 4002ecd4e8a1b6aa0ce73c5bb3770da9b62d0913 |
| apothic_elites | overworld/undead_knight.json | [ficha](elites/undead_knight.md) | certificado | 679c0c7df4d6e51b2885449129942f604512f071 |
| apothic_elites | the_nether/withering_archer.json | [ficha](elites/withering_archer.md) | certificado | 748c4428087a9f363675f07564196500f1cf9535 |
| apothic_invaders | overworld/bogged.json | [ficha](invaders/bogged-overworld.md) | certificado | ff68e7df141cbd5cd014be7c7a24e36cbf170810 |
| apothic_invaders | overworld/bogged_in_wet.json | [ficha](invaders/bogged-in-wet-overworld.md) | certificado | bbe13e639bd90ab0284a28bc2bbef275aba8d18b |
| apothic_invaders | overworld/breeze.json | [ficha](invaders/breeze-overworld.md) | certificado | 3392752a0ba467ff66db55607dd2d7ff4ec3accb |
| apothic_invaders | overworld/enderman.json | [ficha](invaders/enderman-overworld.md) | certificado | 25eaeb4fe5e8867a6a393752e702a8c8726a72e4 |
| apothic_invaders | overworld/husk.json | [ficha](invaders/husk-overworld.md) | certificado | f3ac28c6ecced81a81ba227d7e969d8bbad1e6ec |
| apothic_invaders | overworld/husk_in_dry.json | [ficha](invaders/husk-in-dry-overworld.md) | certificado | a988b39168a163abd66373944fdd236f5aec2d58 |
| apothic_invaders | overworld/skeleton.json | [ficha](invaders/skeleton-overworld.md) | certificado | 3148b572ae84927ff0d0f5dc6b721036cce580ef |
| apothic_invaders | overworld/stray.json | [ficha](invaders/stray-overworld.md) | certificado | 10b03ba15a3854c9448a0c5d00c14d7c64bba06f |
| apothic_invaders | overworld/stray_in_cold.json | [ficha](invaders/stray-in-cold-overworld.md) | certificado | 1f8763d993b2c6350611bfab4848c0be3c39047d |
| apothic_invaders | overworld/vindicator.json | [ficha](invaders/vindicator-overworld.md) | certificado | d550c460df9527551210f2b23c75f57397275f7f |
| apothic_invaders | overworld/wolf.json | [ficha](invaders/wolf-overworld.md) | certificado | bc8093f96d4600ef98f522ce0da684484d294987 |
| apothic_invaders | overworld/zombie.json | [ficha](invaders/zombie-overworld.md) | certificado | c690ae0d15c5cb2a3ba47b3f8ecbcb99e18db3b5 |
| apothic_invaders | the_end/enderman.json | [ficha](invaders/enderman-the-end.md) | certificado | 55cc8f11d70898daf73c027b78c24e587e1ed640 |
| apothic_invaders | the_end/endermite.json | [ficha](invaders/endermite-the-end.md) | certificado | 81363ec0127eb27d34f8440faa1e4ac6b52f5a1b |
| apothic_invaders | the_end/evoker.json | [ficha](invaders/evoker-the-end.md) | certificado | dacc150e1a6f044fc262f9f3f51eaf2a7f917202 |
| apothic_invaders | the_end/phantom.json | [ficha](invaders/phantom-the-end.md) | certificado | c6dc71c13a540196460f7a87745cf5ec65799e6c |
| apothic_invaders | the_end/shulker.json | [ficha](invaders/shulker-the-end.md) | certificado | 398d05d5bf9b338728c6b8e0a940ce8f8c6a557a |
| apothic_invaders | the_nether/blaze.json | [ficha](invaders/blaze-the-nether.md) | certificado | 26b4550a9c377dd60839813577acc96d89d1d2b6 |
| apothic_invaders | the_nether/piglin.json | [ficha](invaders/piglin-the-nether.md) | certificado | 40146e437bea0592c9478555f91fbe591bb486e1 |
| apothic_invaders | the_nether/piglin_brute.json | [ficha](invaders/piglin-brute-the-nether.md) | certificado | aae880c47102faff814d9153b1fc94edc6d7d82e |
| apothic_invaders | the_nether/wither_skeleton.json | [ficha](invaders/wither-skeleton-the-nether.md) | certificado | 641746f2a0747c7b7e5dda843574bc3c4ad02e23 |
| apothic_invaders | the_nether/zoglin.json | [ficha](invaders/zoglin-the-nether.md) | certificado | a22556f3d4fef332cffb0b9a838c84f940683b49 |
| apothic_invaders | the_nether/zombified_piglin.json | [ficha](invaders/zombified-piglin-the-nether.md) | certificado | be03b59590b56ff7c63d815b9bb0f9b6dab8a744 |
| apothic_invaders | twilight/carminite_golem.json | [ficha](invaders/carminite-golem-twilight.md) | parcial | 6ac82f8ee0b47814d007c37256934336afc3d048 |
| apothic_invaders | twilight/goblin_knight.json | [ficha](invaders/goblin-knight-twilight.md) | parcial | 592b8c32f9c389086478a82b1e87abee3d48e4d5 |
| apothic_invaders | twilight/helmet_crab.json | [ficha](invaders/helmet-crab-twilight.md) | parcial | 998645fa9869e22af7b9a63c00a2ac43c93a3f51 |
| apothic_invaders | twilight/kobold.json | [ficha](invaders/kobold-twilight.md) | parcial | a5c96cd48e3f6e2fd17f1b60d1301453880f4a03 |
| apothic_invaders | twilight/redcap.json | [ficha](invaders/redcap-twilight.md) | parcial | edead25b75b6cce957197a2cfe376f3899aa243a |
| apothic_invaders | twilight/redcap_sapper.json | [ficha](invaders/redcap-sapper-twilight.md) | parcial | 28c8cadc537ed2cc447260a84284ce15f71c1b37 |
| apothic_invaders | twilight/skeleton.json | [ficha](invaders/skeleton-twilight.md) | parcial | 0f65294ef7f0954edf3c64d71149be9fcaf0615b |
| apothic_invaders | twilight/skeleton_druid.json | [ficha](invaders/skeleton-druid-twilight.md) | parcial | 02339816534427e25ba6349ea0493665fd99d5a0 |
| gems | core/ballast.json | [ficha](gems/core/ballast.md) | certificado | d33fa0856ea060f4fde927578e78b123e8e26213 |
| gems | core/brawlers.json | [ficha](gems/core/brawlers.md) | certificado | e8ad7a625649f7db56661b8eec66f502a56c0b35 |
| gems | core/breach.json | [ficha](gems/core/breach.md) | certificado | f0481c3e5f71b3b0269893e9e440714a2afbda7b |
| gems | core/combatant.json | [ficha](gems/core/combatant.md) | certificado | 81d2b30b9e21a864ddfd13f631024d52ccdb86d3 |
| gems | core/guardian.json | [ficha](gems/core/guardian.md) | certificado | 2775ff691148bdbb93ea07d291927cd08feaa10d |
| gems | core/lightning.json | [ficha](gems/core/lightning.md) | certificado | 678ef131c370f8451fb73262f461dc4d9f2bb863 |
| gems | core/lunar.json | [ficha](gems/core/lunar.md) | certificado | cda7993e4475eba357753b5eb05c6015b0e2c00b |
| gems | core/samurai.json | [ficha](gems/core/samurai.md) | certificado | 9e9ef9a8f291472cc56e5ac89f2a06ff9dd09e30 |
| gems | core/slipstream.json | [ficha](gems/core/slipstream.md) | certificado | 5920aabc99a985a4b2a1d2a913690b022013de4b |
| gems | core/solar.json | [ficha](gems/core/solar.md) | certificado | 4eab04ef61de60b1adbc9c411a950ad457a99c9c |
| gems | core/splendor.json | [ficha](gems/core/splendor.md) | certificado | df5380aee2702874b3c100a49a5df03ce839d237 |
| gems | core/tyrannical.json | [ficha](gems/core/tyrannical.md) | certificado | 3b0b4dc6e8863183a1f300d7ff44e82087d7a364 |
| gems | core/warlord.json | [ficha](gems/core/warlord.md) | certificado | c203dd177f0094459cb62b52118f48598bef47b9 |
| gems | overworld/earth.json | [ficha](gems/overworld/earth.md) | certificado | f7974e9defe5f8d90662533a628e95aaf88d3c4a |
| gems | overworld/royalty.json | [ficha](gems/overworld/royalty.md) | certificado | c0d78f19c780e41604ecf1c71887eaaeb6d4ae58 |
| gems | overworld/verdant_ruin.json | [ficha](gems/overworld/verdant_ruin.md) | certificado | 3f064623a048a7e4e8717bc3576eace920f6ebc6 |
| gems | the_end/endersurge.json | [ficha](gems/the_end/endersurge.md) | certificado | a9693493623b6c2c977af0b40606b0dc04176af1 |
| gems | the_end/mageslayer.json | [ficha](gems/the_end/mageslayer.md) | certificado | 86117a75b6664f1810822a5e22f082609dd3d2e4 |
| gems | the_nether/blood_lord.json | [ficha](gems/the_nether/blood_lord.md) | certificado | 10d6791d977f5573a6a6bfd676f5f72be8113281 |
| gems | the_nether/inferno.json | [ficha](gems/the_nether/inferno.md) | certificado | 9c16ffc38322c54c19c6e119dd1e7afc4ca13b1c |
| gems | the_nether/molten_breach.json | [ficha](gems/the_nether/molten_breach.md) | certificado | f1a6440f4c6191c8ef1e5d9415982e9509683c2b |
| gems | twilight/forest.json | [ficha](gems/twilight/forest.md) | parcial | 2a6e74d0eaf9cecd596eeac12deb80f1a3e1c8db |
| gems | twilight/queen.json | [ficha](gems/twilight/queen.md) | parcial | f646a64d349249760a40b29bd172151950c9afb6 |
| rarities | common.json | [ficha](rarities/common.md) | certificado | c566fe7e3169ce5dd2296e1f78e6ae4edef60b5c |
| rarities | epic.json | [ficha](rarities/epic.md) | certificado | c9c6cf98fa371a9f71389e4b4b9a35ec17d34f82 |
| rarities | mythic.json | [ficha](rarities/mythic.md) | certificado | 30c8b6557ea4c52721a8e1f5c262b158c46d3009 |
| rarities | rare.json | [ficha](rarities/rare.md) | certificado | e717dce11087a0d6a586f4a9e851259c4216df1d |
| rarities | uncommon.json | [ficha](rarities/uncommon.md) | certificado | 9579be30f28635ec5ddd0b8d37a7871651c8d0f0 |
| rogue_spawners | brutal/husk.json | [ficha](rogue-spawners/brutal-husk.md) | certificado | 8657043e0cccf9daa0c87a3a768027fd5d612fb6 |
| rogue_spawners | brutal/pillager.json | [ficha](rogue-spawners/brutal-pillager.md) | certificado | 9860bbfa3608969fe32f6cc8ac90a3144d3d862b |
| rogue_spawners | brutal/rotating.json | [ficha](rogue-spawners/brutal-rotating.md) | certificado | 26054ebf1f882b7e9bca43a7394359bf731fc16e |
| rogue_spawners | brutal/zombie.json | [ficha](rogue-spawners/brutal-zombie.md) | certificado | 76f1b685fbff737d3a284890ad14b975c0610760 |
| rogue_spawners | swarm/baby_zombie.json | [ficha](rogue-spawners/swarm-baby-zombie.md) | certificado | 4c872fcbe2332e55de2595aa4301bd316ebaa193 |
| rogue_spawners | swarm/cave_spider.json | [ficha](rogue-spawners/swarm-cave-spider.md) | certificado | 1b47c2096d3806f93171fc66f18ddb77ed0d7e2b |
| rogue_spawners | swarm/fast_cave_spider.json | [ficha](rogue-spawners/swarm-fast-cave-spider.md) | certificado | 4a11450ebd7fe4064abe4444f898c44e83a0f53d |
| rogue_spawners | swarm/silverfish.json | [ficha](rogue-spawners/swarm-silverfish.md) | certificado | 1ded4d894cda648b8d92c2043971dec1464f05d6 |
| rogue_spawners | swarm/spider.json | [ficha](rogue-spawners/swarm-spider.md) | certificado | d1ba0d2a24ec09a6dea3d27ffbc35254bff55e43 |
| tier_augments | ascent/armor.json | [ficha](tier-augments/ascent-armor.md) | certificado | 4909122430ca95b59c9ef0b62f8c13e4fc111a66 |
| tier_augments | ascent/armor_pierce.json | [ficha](tier-augments/ascent-armor-pierce.md) | certificado | b46de5adc0e24157dc9e61fd3900adf95383cc04 |
| tier_augments | ascent/experience.json | [ficha](tier-augments/ascent-experience.md) | certificado | d3cbfbb160ede5bcd999d11e73862d7544e225a6 |
| tier_augments | ascent/luck.json | [ficha](tier-augments/ascent-luck.md) | certificado | 9f97a28ae6e0d8f02c3a27e94b0765725eadf3f4 |
| tier_augments | ascent/max_eterna.json | [ficha](tier-augments/ascent-max-eterna.md) | certificado | 39819830d884c812c3df3f5783d50099dedca87a |
| tier_augments | frontier/armor.json | [ficha](tier-augments/frontier-armor.md) | certificado | e17f88caa48a846c37d28a75006460be49d0a749 |
| tier_augments | frontier/experience.json | [ficha](tier-augments/frontier-experience.md) | certificado | 2e3f447469f269e0c8b2e913ee95394051355758 |
| tier_augments | frontier/luck.json | [ficha](tier-augments/frontier-luck.md) | certificado | 2f76f277aafdfe50ca2d21f59d294f5bcf47f2b1 |
| tier_augments | frontier/max_eterna.json | [ficha](tier-augments/frontier-max-eterna.md) | certificado | 57bc6b00c1c8fd5d790d5dbaa29c6012ee405f9a |
| tier_augments | haven/max_eterna.json | [ficha](tier-augments/haven-max-eterna.md) | certificado | de87ee51e280bb79346942f88072481d38755490 |
| tier_augments | pinnacle/armor.json | [ficha](tier-augments/pinnacle-armor.md) | certificado | 7128351a6cfecc35c660270c82822631a0b6fde5 |
| tier_augments | pinnacle/armor_pierce.json | [ficha](tier-augments/pinnacle-armor-pierce.md) | certificado | a26f9a4f0c25fe8efd70b7f790cb32e4a18fdab5 |
| tier_augments | pinnacle/armor_toughness.json | [ficha](tier-augments/pinnacle-armor-toughness.md) | certificado | 943e56465b086464d56765931b8db89f09515a5b |
| tier_augments | pinnacle/experience.json | [ficha](tier-augments/pinnacle-experience.md) | certificado | 237076e3e64f6bf2a8ad804da61db4828253dfbb |
| tier_augments | pinnacle/luck.json | [ficha](tier-augments/pinnacle-luck.md) | certificado | 779c6fe26ffc22fa2434c490131956a70d07d31f |
| tier_augments | pinnacle/magic_reduction.json | [ficha](tier-augments/pinnacle-magic-reduction.md) | certificado | dd18c180e9fc6d5de32b8e4771ba1a8140caea12 |
| tier_augments | pinnacle/physical_reduction.json | [ficha](tier-augments/pinnacle-physical-reduction.md) | certificado | 5288dd50d772855fd33440e8981931bacca17b81 |
| tier_augments | pinnacle/prot_pierce.json | [ficha](tier-augments/pinnacle-prot-pierce.md) | certificado | a5bf5a6a72f61ba86807a7ff0ab760ab72c114ee |
| tier_augments | summit/armor.json | [ficha](tier-augments/summit-armor.md) | certificado | 41dfe859bbffbacf832ee43a801bb6a81062b1e4 |
| tier_augments | summit/armor_pierce.json | [ficha](tier-augments/summit-armor-pierce.md) | certificado | d329e2b9840380acb81f8fb09ab00cc9278a4e35 |
| tier_augments | summit/armor_toughness.json | [ficha](tier-augments/summit-armor-toughness.md) | certificado | 27d20c3827c05850d617293b7c5aa900a2df2289 |
| tier_augments | summit/experience.json | [ficha](tier-augments/summit-experience.md) | certificado | af23bd13278316f3b807af19905d1db996de109a |
| tier_augments | summit/luck.json | [ficha](tier-augments/summit-luck.md) | certificado | 666d3f91fec2eb87015839ddd1f78557daa63136 |
| tier_augments | summit/magic_reduction.json | [ficha](tier-augments/summit-magic-reduction.md) | certificado | 3333adf88ac851896d14d31f82aacbe731221fef |
| tier_augments | summit/max_eterna.json | [ficha](tier-augments/summit-max-eterna.md) | certificado | aeeb57b70a861a1bf1d78a2ece3e1096a22bbbc3 |
| tier_augments | summit/physical_reduction.json | [ficha](tier-augments/summit-physical-reduction.md) | certificado | 61aef97f082ecc2768e8bd07fee4e68970f5cb19 |
| tier_augments | summit/prot_pierce.json | [ficha](tier-augments/summit-prot-pierce.md) | certificado | 1030178b5774adc03e32792ea85fab23e989a37d |

## Outros 63 objetos individuais
5 World Tiers, 30 itens/ações, 7 rotas de loot, 13 mecânicas, 4 sistemas de trades e 4 de worldgen. Todos com certificado estático 8.9.0. Referência: [índice](INDEX.md) e ledger. Total 262/252, isto é, 262 fichas e 252 certificados. Dos certificados: 78 SHA_EXACT_BINARY_BEHAVIOR, 21 PINNED_SOURCE_PLUS_SHA_EXACT_BINARY_IDENTITY e 153 PINNED_SOURCE_WITH_RELEASE_SHA_ONLY. Não são certificados de instalação, hook ou QA.

## Delimitações semânticas e condicionais
- 96 affix_loot_entries, 48 gear_sets, 36 wanderer_trades, 141 receitas, 6 loot modifiers, 14 loot tables e overrides: recursos que parametrizam as rotas de loot, geração, progressão, comércio, perfis e raridades já documentadas; não contar uma ficha por JSON automaticamente. Ver [loot](EVIDENCE-8.9.0-LOOT-DISTRIBUTION.md), [pools](EVIDENCE-8.9.0-AFFIX-LOOT-POOLS.md), [trades](EVIDENCE-8.9.0-WANDERER-TRADES.md), [progressão](EVIDENCE-8.9.0-ITEM-PROGRESSION.md), [upgrades](EVIDENCE-8.9.0-SIZED-SMITHING-UPGRADES.md), [salvaging](EVIDENCE-8.9.0-GEM-CUTTING-SALVAGING.md). BasicGemCuttingRecipe sem instância stock, Unnaming cosmético conforme dossiês. Triggers de advancement, predicados, comandos administrativos/debug, data maps, componentes, attachments, payloads, registries e classes auxiliares não são por si objetos independentes. Efeitos relevantes dos consumidores têm suas próprias fichas (ex.: caps, gates, proteção, storage, upgrade, loot).
- Música/partículas/painting, apresentação cliente e itens puramente cosméticos não constituem habilidade. Gem, charms, sigils, runas e materiais econômicos são tratados pelas ações/perfis; danos execute e psychic fazem parte dos respectivos consumidores de afixos. Addons instalados (Apothic Compats, Apotheosis x Iron's Spellbooks Compat) possuem ownership separado: não somar os seus registros ao stock nativo.
- Dez Twilight preservados como parciais (Forest, Queen e oito invaders). Modlist não lista twilightforest; build pin file 5983260 = 4.6.2941, não instalação. PENDÊNCIA — REQUER NAVEGAÇÃO EXTERNA para artefato publisher caso a dependência seja confirmada; download indisponível nesta sessão e fonte candidata não vinculada à release exata. Não repetir investigação do host externo ausente como requisito automático.
- Cinco Gateways inventariados separadamente em [dossiê condicional](EVIDENCE-8.9.0-SPAWNER-CHAIN-OPTIONAL-GATEWAYS.md). A modlist não lista gateways; não assumir registro ativo nem reduzir o recorte atual removendo fichas parciais. Se dependências forem confirmadas, ampliar os contratos aplicáveis com identificação e consumidores do host exato.

## Reprodução e estado de encerramento
Usar GitHub tree API GET /repos/Shadows-of-Fire/Apotheosis/git/trees/{revision}?recursive=1 e árvore do HEAD de catálogo; conferir truncated=false, comparar os blobs por path, enumerar as famílias sob a base indicada e verificar os vínculos ao ledger. O mapa não comprova todos os datapacks nem igualdade física. O recorte está rastreado, mas o universo instalado permanece não fechado por divergência de versões e dez condicionais sem versão instalada demonstrada. Nenhuma alteração de certificados anteriores; manter PR #1356 aberto, NO_MUTATION / NOT_VERIFIED / NOT_TESTED, sem merge parcial.

## Complemento de reconciliação — deltas causais na versão declarada

Modlist e dossiê relidos na main `d487474675ac20a6fd11491c9e26fc1a031302e0`: blob índice `333c985699cd54cf0a7b622ff4d531f144507d73`, #030 Apotheosis 8.8.0, #001 NeoForge 21.1.250; dossiê blob `ea82780c430d257ca4f9e331d5ddd4e491516f2c`. Não foi encontrada linha top-level para Twilight Forest/Gateways na modlist. Isso sustenta a não inclusão automática de dependências opcionais, não prova ausência em runtime ou em distribuição embutida.

A leitura dos corpos da release 8.8.0 permitiu explicitar diferenças materiais nas fichas existentes: [Sigil of Malice](items/sigil-of-malice.md) (seleção, reset sempre obrigatório e RNG), [Gem Case Storage](mechanics/gem-case-storage.md) (materiais temporários do menu), [Gem Case Upgrade](mechanics/gem-case-upgrade.md) (assinatura Container e remoções, não handler persistente) e [Spawner Chain](items/spawner-chain.md) (classe de registro, imunidade adicional somente em 8.9.0). Os links nas fichas apontam para blobs das duas releases. Nenhuma identidade, contagem, certificado ou status anterior foi alterado. Não confundir este complemento de fonte com certificação binária da 8.8.0 ou com solução da divergência instalada.

## Recuperação do certificado histórico e atualização da autoridade documental

Modlist publicada relida em [49a5f8195ad53bcb3b4471b9156fc5b04b2eec8f](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/49a5f8195ad53bcb3b4471b9156fc5b04b2eec8f/PROJECT-INSTRUCTIONS/modlist/modlist.md), blob `aa179a21013ca7baa679b3b39afeb0767ee18176`: #030 permanece Apotheosis 8.8.0, #034 AA 2.10.1, #444 Placebo 9.9.2. Não se encontrou declaração top-level de Twilight Forest ou Gateways to Eternity nesta leitura; não presume ausência física fora do inventário. A autoridade para a fila do catálogo permanece a modlist, com divergência explícita frente ao snapshot físico de 04/12.

Recuperação direta do [manifesto histórico imutável](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/meta/PERK-READY-CERTIFICATIONS.json), blob `6c67d078c5123dfd36fbf7cbe03b5c5b0546bbf4`: 123 entradas COMPLETE_PERK_READY da 8.8.0, todas com SHA-1 `1e4837fcaf24fe73dba1082656736d872690b303` e revisão oficial `Shadows-of-Fire/Apotheosis@e825cd9dcb9a6fff5e163659812ff32390e343a6` (94 afixos, 18 gemas, 1 world tier, 1 augmentation, 5 raridades e 4 elites). As cinco entradas restantes daquele manifesto eram 8.9.0, não incluídas nesse total. O manifesto atual do PR seleciona um certificado por caminho e tem 252 entradas 8.9.0; não adicionar 123 ao numerador, substituir certificados recentes, nem interpretar 252 como cobertura 8.8.0. Para recuperar a evidência por objeto, consultar o caminho da ficha e os sete campos do registro histórico no commit imutável, inclusive versões antigas das fichas naquele mesmo commit. A evidência dos três templates foi complementada em [dossiê de ferraria](EVIDENCE-8.9.0-SIZED-SMITHING-UPGRADES.md): 35 blobs coincidentes e registros específicos iguais; prova limitada aos contratos de fonte das três ações. Não altera os numeradores do manifesto vigente.

## Complemento — comércio e limites de sync da dependência declarada

[Evidência diferencial dos quatro contratos de comércio](EVIDENCE-8.9.0-WANDERER-TRADES.md#complemento-diferencial--versão-declarada-880--placebo-992): 36 recursos gerados e 37 Java blobs em loot/tiers/trades idênticos; comparação dos registros, mixin de spawn e fronteira Placebo 9.9.2/9.9.4. O registry de definições wanderer_trades é não sincronizado nas duas versões; não extrapolar para os demais registries. A diferença de validação de holders e sync opcional impede declarar equivalência global. Nenhum numerador ou certificado alterado.

## Complemento — rotas de loot da versão declarada

[Evidência diferencial das sete rotas de loot](EVIDENCE-8.9.0-LOOT-DISTRIBUTION.md#complemento-diferencial-da-versão-declarada-880): 124/124 JSONs iguais, registros de codecs presentes na 8.8.0, classes de geração e sete suportes invariantes; diferenças dos codecs de afixos/gemas e flags de sync delimitadas. Não igualar distribuição final, não transferir certificados, não altera contagens.

## Aplicabilidade condicional na modlist atual

[Gate Twilight e loader Placebo/NeoForge](EVIDENCE-8.9.0-LOOT-CATEGORIES-AND-TWILIGHT-BOUNDARIES.md#prova-estática-do-gate-de-carregamento-880-e-890) demonstram 10/10 condições stock lidas diretamente e avaliadas antes do registro; ramo negativo aplicável à composição declarada se a lista e os recursos forem efetivos. [Gate Gateways](EVIDENCE-8.9.0-SPAWNER-CHAIN-OPTIONAL-GATEWAYS.md#delimitação-do-gate-de-host-ausente--versão-declarada) distingue registro condicional de compat de condições JSON (cinco recursos de perfil sem condições de topo). Modlist nova mantém as versões históricas, sem ambas dependências. Não alterar contagens/certificados nem afirmar ausência em runtime.

## Complemento — worldgen e rogue spawners na versão declarada

[Worldgen](EVIDENCE-8.9.0-WORLDGEN-REWARDS.md#complemento-880--fronteira-causal-de-worldgen-e-spawner) confirma 30/30 recursos e nove Java blobs iguais, com NPE potencial de Invader.initBoss na 8.8.0 antes de finalização e após consumo do bloco no caminho Boss Spawner. [Rogue spawners](EVIDENCE-8.9.0-ROGUE-SPAWNERS.md#complemento-880--perfis-e-dependência-efetivamente-declarada) confirma 9/9 perfis e invariância dos consumidores relevantes, com Spawners 1.4.0 declarado. Nenhuma mudança de certificado/contagem.

## Complemento — versão declarada dos Invaders

[Reconciliação causal 8.8.0](INVADERS-8.8.0.md#complemento-causal--versão-declarada-880-dos-invaders) documenta 31/31 JSONs, 15/16 Java blobs, diferença de rules nulo, quatro gear sets históricos lidos diretamente, seis suportes Placebo iguais e fronteiras AA 2.10.1. A modlist atual d1de8f878c48240b12764cde34a7679d51fa5cbc mantém #030 8.8.0 e #033 explicitamente registra upgrade bloqueado e 8.8.0 físico. Priorizar 8.8.0 como versão declarada sem apagar a evidência 8.9.0; não recontar objetos.

## Certificados por versão — reconciliação do manifesto

A modlist atual d1de8f878c48240b12764cde34a7679d51fa5cbc (#030 e bloqueio explícito #033) define a versão instalada declarada como 8.8.0. O manifesto de certificações possui uma entrada por caminho de ficha. Para preservar evidência sem duplicar identidade, a prova 8.9.0 dos 252 registros permanece integralmente recuperável no [manifesto pinado baef61e](https://github.com/Gustavaopere/Black-Arcana/blob/baef61e45ac83de5efe0289244a148b29e91f49a/wiki/modpack-catalog/meta/PERK-READY-CERTIFICATIONS.json) (blob b2f39413c657ad88c35dde0c28d80129523591d0). Os 123 registros 8.8.0 previamente certificados permanecem no [manifesto histórico 5e13e8d](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/meta/PERK-READY-CERTIFICATIONS.json) (blob 6c67d078c5123dfd36fbf7cbe03b5c5b0546bbf4). Todos os 136 caminhos de evidência destes 123 registros ainda existem; 123 blobs de fichas mudaram na migração, 13 suportes permaneceram iguais. Não equivaler automaticamente as versões.

Neste lote, as 23 entradas Invaders não Twilight do manifesto ativo passam a identificar 8.8.0 (fonte e825cd9dcb9a6fff5e163659812ff32390e343a6, SHA-1 1e4837fcaf24fe73dba1082656736d872690b303, PINNED_SOURCE_WITH_RELEASE_SHA_ONLY), fundamentadas na [prova causal histórica](INVADERS-8.8.0.md) e nas 23 fichas individuais já complementadas. Não se trata de transferência automática: JSONs, método alterado, dependências e gear sets históricos foram demonstrados antes do registro. Os certificados 8.9.0 anteriores permanecem no commit pinado; os 229 demais registros ativos continuam 8.9.0. O recorte misto 252/262 é medida de fichas detectadas com certificado em alguma versão, não percentual de cobertura atual 8.8.0. Sem duplicar os 123 históricos, o conjunto de certificados 8.8.0 comprovados em manifestos pinados compreende 146 identidades distintas (123 históricos + 23 recém-certificados), ainda sem denominador integral fechado. O índice gerado conta fichas, não versões; não promover provider. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Certificação ativa — World Tiers e Tier Augments 8.8.0

Os cinco World Tiers e os 27 ajustes individuais têm contrato específico da versão declarada em [WORLD-TIERS-8.8.0.md](WORLD-TIERS-8.8.0.md), [evidência diferencial](WORLD-TIERS-8.9.0.md) e [individualização](EVIDENCE-8.9.0-TIER-AUGMENT-OBJECTS.md). As 32 fichas possuem complemento explícito 8.8.0; os consumidores de AA 2.10.1 e AE 1.6.2 resolvem a fronteira histórica sem exigir nova inspeção binária. Atualizadas 32 entradas do manifesto ativo, todas no grau PINNED_SOURCE_WITH_RELEASE_SHA_ONLY. A versão 8.9.0 segue preservada no manifesto pinado anteriormente. Total ativo 55 registros 8.8.0 e 197 registros 8.9.0; união não duplicada com os 123 históricos = 177 identidades 8.8.0 (Pinnacle já constava do histórico). Recorte misto permanece 252/262; não é fechamento do universo aplicável. Modlist atual 44fb4488cc4dd6a316f13e3ed29dc070086f0b3a, blob 940e5ccf954b423b6805d130980cc8c0fdcf7661. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Restabelecimento de certificados históricos na versão declarada

A modlist [44fb4488](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/44fb4488cc4dd6a316f13e3ed29dc070086f0b3a/PROJECT-INSTRUCTIONS/modlist/modlist.md), blob 940e5ccf954b423b6805d130980cc8c0fdcf7661, mantém 8.8.0, inclusive bloqueio explícito de upgrade. Recuperados 122 certificados já emitidos para o mesmo JAR SHA-1 1e4837fcaf24fe73dba1082656736d872690b303 e fonte e825cd9dcb9a6fff5e163659812ff32390e343a6: 94 afixos, 18 gemas, 1 augmentation, 5 raridades e 4 elites. Pinnacle já reconciliado no lote de tiers; não contado novamente. Não é nova inspeção, promoção de grau ou transferência entre releases: restaura-se o registro original, seus sete eixos e os limites de escopo. Todos os 135 caminhos de evidência do lote foram localizados nas árvores Git completas do commit histórico e do HEAD precedente; os hashes abaixo apontam à prova original, não afirmam igualdade do texto atual. As fichas atuais contêm evidências multiversão; rótulos antigos "vigente"/"instalada" em seções de 04–05/12 referentes a 8.9.0 devem ser lidos como snapshots daquela auditoria, não autoridade atual. Para valores 8.8.0, a prova imutável e a seção histórica correspondente prevalecem sobre os deltas 8.9.0. Exemplos verificados: Timekeeping não inclui shield na 8.8.0; Lunar conserva cold_damage em trident e não tem anti_gravity_arrow; Mageslayer usa valores anteriores de penetração; Craig usa gear sets históricos; Vampiric conserva a cadeia de cura AA 2.10.1.

O [manifesto original](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/meta/PERK-READY-CERTIFICATIONS.json) (blob 6c67d078c5123dfd36fbf7cbe03b5c5b0546bbf4) é a fonte de todos os campos restaurados. O [manifesto 8.9.0](https://github.com/Gustavaopere/Black-Arcana/blob/baef61e45ac83de5efe0289244a148b29e91f49a/wiki/modpack-catalog/meta/PERK-READY-CERTIFICATIONS.json) permanece imutável. No manifesto ativo: 177 contratos 8.8.0 e 75 contratos 8.9.0, 252 identidades distintas, 10 Twilight parciais. Ainda não há denominador integral da versão declarada; nenhuma mudança de índices numéricos. As evidências 8.9.0 não foram apagadas. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

### Fichas certificadas originais (proveniência imutável)

| Ficha atual | Blob da ficha 8.8.0 certificada | Prova histórica |
|---|---|---|
| [affixes/armor/attribute/adamantine.md](affixes/armor/attribute/adamantine.md) | `e744770e31502163e9e5001067c4fa02dbd14aa4` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/armor/attribute/adamantine.md) |
| [affixes/armor/attribute/aquatic.md](affixes/armor/attribute/aquatic.md) | `52db23641751237142f8123108d0792ce6a39135` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/armor/attribute/aquatic.md) |
| [affixes/armor/attribute/blessed.md](affixes/armor/attribute/blessed.md) | `42b98725b6396e85a393933c6fe4ad0ad321e208` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/armor/attribute/blessed.md) |
| [affixes/armor/attribute/elastic.md](affixes/armor/attribute/elastic.md) | `81015ae3201e6240610e79d0227216d9d2efacc7` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/armor/attribute/elastic.md) |
| [affixes/armor/attribute/fireproof.md](affixes/armor/attribute/fireproof.md) | `6562de0789a3593929a0ac559875c8f209477575` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/armor/attribute/fireproof.md) |
| [affixes/armor/attribute/fortunate.md](affixes/armor/attribute/fortunate.md) | `f44f8ad31e15c16581aeef660c08df9a1adac17d` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/armor/attribute/fortunate.md) |
| [affixes/armor/attribute/gravitational.md](affixes/armor/attribute/gravitational.md) | `54070e23ecd9d192e2175b86cd35330ed66f1b51` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/armor/attribute/gravitational.md) |
| [affixes/armor/attribute/ironforged.md](affixes/armor/attribute/ironforged.md) | `e8dfadfbc0e2f66989fd35400bd6933328a2dc28` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/armor/attribute/ironforged.md) |
| [affixes/armor/attribute/oxygenated.md](affixes/armor/attribute/oxygenated.md) | `5f35bd3acc57832325db20e564034a672dad2224` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/armor/attribute/oxygenated.md) |
| [affixes/armor/attribute/spiritual.md](affixes/armor/attribute/spiritual.md) | `16a52610ee8ebaebf6327b35a45e3b7b2b3508a5` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/armor/attribute/spiritual.md) |
| [affixes/armor/attribute/stalwart.md](affixes/armor/attribute/stalwart.md) | `0827df7bc52a8d4bad1c5d0b830513d5877e432c` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/armor/attribute/stalwart.md) |
| [affixes/armor/attribute/steel-touched.md](affixes/armor/attribute/steel-touched.md) | `eb3e42f947b3a1d0f86c2745c5d0d2f651d268b8` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/armor/attribute/steel-touched.md) |
| [affixes/armor/attribute/timekeeping.md](affixes/armor/attribute/timekeeping.md) | `0b2e4be4c50698e7bbf1a6c6980f374f390c8baa` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/armor/attribute/timekeeping.md) |
| [affixes/armor/attribute/unbound.md](affixes/armor/attribute/unbound.md) | `7ce0ff2e22eca64c6e3d2fb61f54b62dcac262f2` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/armor/attribute/unbound.md) |
| [affixes/armor/attribute/windswept.md](affixes/armor/attribute/windswept.md) | `0b1154b05080c5828d118afb35a250238627a792` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/armor/attribute/windswept.md) |
| [affixes/armor/attribute/winged.md](affixes/armor/attribute/winged.md) | `7254355a8fe4e4fb976d4922d0484a83d7d656cc` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/armor/attribute/winged.md) |
| [affixes/armor/dmg_reduction/blast-forged.md](affixes/armor/dmg_reduction/blast-forged.md) | `32b17a469b293fd4de3e7d6be0c913bd8e8c8ce1` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/armor/dmg_reduction/blast-forged.md) |
| [affixes/armor/dmg_reduction/blockading.md](affixes/armor/dmg_reduction/blockading.md) | `482a5af894e026168fc4e09933e3994a89b29029` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/armor/dmg_reduction/blockading.md) |
| [affixes/armor/dmg_reduction/deflective.md](affixes/armor/dmg_reduction/deflective.md) | `adaee73d34173fa9c187e17204ac5a1261ca0b54` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/armor/dmg_reduction/deflective.md) |
| [affixes/armor/dmg_reduction/feathery.md](affixes/armor/dmg_reduction/feathery.md) | `fadb85d5b03b12e3f58ff68aeb1a93c4626d6845` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/armor/dmg_reduction/feathery.md) |
| [affixes/armor/dmg_reduction/grounded.md](affixes/armor/dmg_reduction/grounded.md) | `742e4b12818c5fb3a2794984610e8c4252ab02cf` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/armor/dmg_reduction/grounded.md) |
| [affixes/armor/dmg_reduction/runed.md](affixes/armor/dmg_reduction/runed.md) | `f521fb74ee590145d9ce3237f353facc48218d2d` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/armor/dmg_reduction/runed.md) |
| [affixes/armor/mob_effect/blinding.md](affixes/armor/mob_effect/blinding.md) | `e23abc42ad5aa3bde60232ff18db325a9ccc56ac` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/armor/mob_effect/blinding.md) |
| [affixes/armor/mob_effect/bolstering.md](affixes/armor/mob_effect/bolstering.md) | `ae33d2d768f275220cbaabf0ed8f7d53cd6a80f8` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/armor/mob_effect/bolstering.md) |
| [affixes/armor/mob_effect/bursting.md](affixes/armor/mob_effect/bursting.md) | `44b7b6b434e1fb765105cb6c63b89471941bb48e` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/armor/mob_effect/bursting.md) |
| [affixes/armor/mob_effect/nimble.md](affixes/armor/mob_effect/nimble.md) | `a909ea42498a6f789d3611934c112cb5e67fb423` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/armor/mob_effect/nimble.md) |
| [affixes/armor/mob_effect/revitalizing.md](affixes/armor/mob_effect/revitalizing.md) | `e3b42376c73e080fa0f551256bb97385ad107b39` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/armor/mob_effect/revitalizing.md) |
| [affixes/breaker/ability/enlightened.md](affixes/breaker/ability/enlightened.md) | `154624cc91494f9d32f93c562f6fc4714afb9cc1` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/breaker/ability/enlightened.md) |
| [affixes/breaker/ability/sandforming.md](affixes/breaker/ability/sandforming.md) | `e6019e85bad29b80dff1ccb575e1572de33d5bd6` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/breaker/ability/sandforming.md) |
| [affixes/breaker/ability/stoneforming.md](affixes/breaker/ability/stoneforming.md) | `82f8934e8f229f1365e47dc93a41ebab71536ae4` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/breaker/ability/stoneforming.md) |
| [affixes/breaker/ability/supermassive.md](affixes/breaker/ability/supermassive.md) | `34dbf44fdb7ad404e0485a62a7d68ecfc53cdd2b` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/breaker/ability/supermassive.md) |
| [affixes/breaker/attribute/destructive.md](affixes/breaker/attribute/destructive.md) | `f7234c84981f167fcc6467c9be6ff4d0cdac318c` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/breaker/attribute/destructive.md) |
| [affixes/breaker/attribute/experienced.md](affixes/breaker/attribute/experienced.md) | `d57d7f6a0cb690fff54405ed32f38fe1d37e1495` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/breaker/attribute/experienced.md) |
| [affixes/breaker/attribute/lengthy.md](affixes/breaker/attribute/lengthy.md) | `5f93158efca9df27cdb75896630058f312e56a56` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/breaker/attribute/lengthy.md) |
| [affixes/breaker/attribute/submerged.md](affixes/breaker/attribute/submerged.md) | `eea945c2831ff4bd280650bfa95f261b5d81f724` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/breaker/attribute/submerged.md) |
| [affixes/breaker/effect/omnetic.md](affixes/breaker/effect/omnetic.md) | `f439613affe899e65b01172ba2eb449af5659909` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/breaker/effect/omnetic.md) |
| [affixes/breaker/effect/radial.md](affixes/breaker/effect/radial.md) | `5291e1a1c15115535409dd06a7fcab85ce5da2a4` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/breaker/effect/radial.md) |
| [affixes/breaker/enchantment/prosperous.md](affixes/breaker/enchantment/prosperous.md) | `844636cb7e39a718c6881a48741de1070e2db2da` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/breaker/enchantment/prosperous.md) |
| [affixes/breaker/mob_effect/spelunkers.md](affixes/breaker/mob_effect/spelunkers.md) | `ee0366b6693726cb703386f084fffd24924457b5` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/breaker/mob_effect/spelunkers.md) |
| [affixes/breaker/mob_effect/swift.md](affixes/breaker/mob_effect/swift.md) | `27610ba68abea04924747c9752d33a56f5f2e1b0` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/breaker/mob_effect/swift.md) |
| [affixes/generic/attribute/lucky.md](affixes/generic/attribute/lucky.md) | `18fb014eadfd2ae8fe8f1889bbefb0abe9b97f77` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/generic/attribute/lucky.md) |
| [affixes/generic/telepathic.md](affixes/generic/telepathic.md) | `3c12989737e71d436d0e1f8e6430da0c6795ea9d` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/generic/telepathic.md) |
| [affixes/melee/attribute/berserking.md](affixes/melee/attribute/berserking.md) | `0149f65a84968c108e1e15616dbc5a3e619ea2d9` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/melee/attribute/berserking.md) |
| [affixes/melee/attribute/forceful.md](affixes/melee/attribute/forceful.md) | `44e25c9cbc1f89d39a15985381d979ac6b24fa0e` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/melee/attribute/forceful.md) |
| [affixes/melee/attribute/giant_slaying.md](affixes/melee/attribute/giant_slaying.md) | `f4ec6f182aee60f82c55a2a967fe115d45024641` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/melee/attribute/giant_slaying.md) |
| [affixes/melee/attribute/glacial.md](affixes/melee/attribute/glacial.md) | `6e0b090ffb73b40b56a892228c7643fb72ac010e` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/melee/attribute/glacial.md) |
| [affixes/melee/attribute/graceful.md](affixes/melee/attribute/graceful.md) | `b85972a2824cb0686bce8fed3c9a0a185abd097e` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/melee/attribute/graceful.md) |
| [affixes/melee/attribute/infernal.md](affixes/melee/attribute/infernal.md) | `462646279c215266734bd090ea59f5213685aad0` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/melee/attribute/infernal.md) |
| [affixes/melee/attribute/intricate.md](affixes/melee/attribute/intricate.md) | `cdb9d160ce542a7d6cf7e7d8921ba6fbe9ca5750` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/melee/attribute/intricate.md) |
| [affixes/melee/attribute/lacerating.md](affixes/melee/attribute/lacerating.md) | `908b91ce7de955e3051ef7556c54aa1dea40d374` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/melee/attribute/lacerating.md) |
| [affixes/melee/attribute/lengthy.md](affixes/melee/attribute/lengthy.md) | `7d99e4d46e28546a6372572faecaf3fa40a15727` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/melee/attribute/lengthy.md) |
| [affixes/melee/attribute/murderous.md](affixes/melee/attribute/murderous.md) | `410b3a86b45f7533ca0b379a0d03fd6290d5ee32` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/melee/attribute/murderous.md) |
| [affixes/melee/attribute/piercing.md](affixes/melee/attribute/piercing.md) | `7d9395fd6a00b349646fb2470f6044ff64681fb5` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/melee/attribute/piercing.md) |
| [affixes/melee/attribute/vampiric.md](affixes/melee/attribute/vampiric.md) | `645870e16f03489e4fe697a1d0b685fc61db7daa` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/melee/attribute/vampiric.md) |
| [affixes/melee/attribute/violent.md](affixes/melee/attribute/violent.md) | `81f43e847da39b8e3b9d747c62d2d95f0abcb93e` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/melee/attribute/violent.md) |
| [affixes/melee/cleaving.md](affixes/melee/cleaving.md) | `a3961538aa6733bedb951880a7ff5ef0944ed082` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/melee/cleaving.md) |
| [affixes/melee/executing.md](affixes/melee/executing.md) | `55ea66daa7f2d6e7e6e17e5f55949ac0efe73e2f` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/melee/executing.md) |
| [affixes/melee/festive.md](affixes/melee/festive.md) | `202554621a7d0c7461ba96d42dc79fcc675ac4a6` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/melee/festive.md) |
| [affixes/melee/mob_effect/bloodletting.md](affixes/melee/mob_effect/bloodletting.md) | `746aa65ddd6076d4f4801f1b45e72388ec10370a` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/melee/mob_effect/bloodletting.md) |
| [affixes/melee/mob_effect/caustic.md](affixes/melee/mob_effect/caustic.md) | `d1e698d97b4e6df62b6d4d2870e0288290a40c35` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/melee/mob_effect/caustic.md) |
| [affixes/melee/mob_effect/elusive.md](affixes/melee/mob_effect/elusive.md) | `9f5cbbc00abf40725aef401c6b5689d51d44bc28` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/melee/mob_effect/elusive.md) |
| [affixes/melee/mob_effect/omniscient.md](affixes/melee/mob_effect/omniscient.md) | `110b7189adf6551c0ca696911134f8d8a729537b` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/melee/mob_effect/omniscient.md) |
| [affixes/melee/mob_effect/sophisticated.md](affixes/melee/mob_effect/sophisticated.md) | `78c0b65c1e4e805b67caa3d0d7201bcb27f6ad72` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/melee/mob_effect/sophisticated.md) |
| [affixes/melee/mob_effect/weakening.md](affixes/melee/mob_effect/weakening.md) | `46eb3e162c113e2603d751c7962837a3e12ad29d` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/melee/mob_effect/weakening.md) |
| [affixes/melee/thunderstruck.md](affixes/melee/thunderstruck.md) | `43b5a4cc7386c7789044b6d2dfabceb21e48b13b` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/melee/thunderstruck.md) |
| [affixes/ranged/attribute/agile.md](affixes/ranged/attribute/agile.md) | `cfccf25806f57abaf22e6dda077b0ba1f1d0ee0f` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/ranged/attribute/agile.md) |
| [affixes/ranged/attribute/elven.md](affixes/ranged/attribute/elven.md) | `4520b471aff776dd4be6028f35d1e28345bae2a3` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/ranged/attribute/elven.md) |
| [affixes/ranged/attribute/streamlined.md](affixes/ranged/attribute/streamlined.md) | `135518125f5d2dfc29c19e82b7ee4d902a1a0adf` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/ranged/attribute/streamlined.md) |
| [affixes/ranged/attribute/windswept.md](affixes/ranged/attribute/windswept.md) | `ba42901f6749a8629bbb8929106f22bfab2309b3` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/ranged/attribute/windswept.md) |
| [affixes/ranged/enchantment/prosperous.md](affixes/ranged/enchantment/prosperous.md) | `9aa9c988d124b06357068c6606363b25371c9c08` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/ranged/enchantment/prosperous.md) |
| [affixes/ranged/magical.md](affixes/ranged/magical.md) | `c6d4a04d9142ff1c50c7106a392adca9621864b4` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/ranged/magical.md) |
| [affixes/ranged/mob_effect/acidic.md](affixes/ranged/mob_effect/acidic.md) | `eabd04d027d4fdbe7ac8f1db005046c8e00dae97` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/ranged/mob_effect/acidic.md) |
| [affixes/ranged/mob_effect/blighted.md](affixes/ranged/mob_effect/blighted.md) | `515496c59130021ab767c66b133a0b7d9e266e3a` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/ranged/mob_effect/blighted.md) |
| [affixes/ranged/mob_effect/deathbound.md](affixes/ranged/mob_effect/deathbound.md) | `ab2471f33c5be34142b24d16dcf426e122aed1c7` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/ranged/mob_effect/deathbound.md) |
| [affixes/ranged/mob_effect/ensnaring.md](affixes/ranged/mob_effect/ensnaring.md) | `e4d6d8f658ef200e39128fdca8d83341374740df` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/ranged/mob_effect/ensnaring.md) |
| [affixes/ranged/mob_effect/fleeting.md](affixes/ranged/mob_effect/fleeting.md) | `7c3f414204ee9dc69cb3f0703bff135f7a94e369` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/ranged/mob_effect/fleeting.md) |
| [affixes/ranged/mob_effect/grievous.md](affixes/ranged/mob_effect/grievous.md) | `a02bbcd2a015057c1ecb597c4ad31b0fa45ce491` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/ranged/mob_effect/grievous.md) |
| [affixes/ranged/mob_effect/ivy_laced.md](affixes/ranged/mob_effect/ivy_laced.md) | `3b4f2557648337d6592802f8ff73a839240685c4` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/ranged/mob_effect/ivy_laced.md) |
| [affixes/ranged/mob_effect/shulkers.md](affixes/ranged/mob_effect/shulkers.md) | `3dfceb294ebb51a52b4dacab97ea549927995794` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/ranged/mob_effect/shulkers.md) |
| [affixes/ranged/spectral.md](affixes/ranged/spectral.md) | `78fced68450aac6725f91ec1a75884fa1fc4cc26` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/ranged/spectral.md) |
| [affixes/shears/effect/gardening.md](affixes/shears/effect/gardening.md) | `79cf6bcb4087623c7067dca937957c07f5214b2f` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/shears/effect/gardening.md) |
| [affixes/shears/effect/leafforming.md](affixes/shears/effect/leafforming.md) | `e273152464be70b320684cd80d1442e9c5cb033d` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/shears/effect/leafforming.md) |
| [affixes/shield/attribute/ironforged.md](affixes/shield/attribute/ironforged.md) | `a796a1d6e422abef7f5e9e6486529cf886fc6363` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/shield/attribute/ironforged.md) |
| [affixes/shield/attribute/stalwart.md](affixes/shield/attribute/stalwart.md) | `acd9547e4bf5b1b4c7f3fa2a9731800e64f8741b` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/shield/attribute/stalwart.md) |
| [affixes/shield/attribute/steel_touched.md](affixes/shield/attribute/steel_touched.md) | `f1401dd66a00a24dbfd637f06f08aef4a76b14c2` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/shield/attribute/steel_touched.md) |
| [affixes/shield/catalyzing.md](affixes/shield/catalyzing.md) | `78c8ea55aec0adfd3eda6afb1ffebb7cfb0f629e` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/shield/catalyzing.md) |
| [affixes/shield/mob_effect/devilish.md](affixes/shield/mob_effect/devilish.md) | `1d6bc6baa4f34f1e9e607c144322cff130baa930` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/shield/mob_effect/devilish.md) |
| [affixes/shield/mob_effect/galvanizing.md](affixes/shield/mob_effect/galvanizing.md) | `920aa9576b03e6449aeb85f54b0db0c30279e2c0` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/shield/mob_effect/galvanizing.md) |
| [affixes/shield/mob_effect/reinforcing.md](affixes/shield/mob_effect/reinforcing.md) | `d5d5ce5811b589fb6f28eeff3a95f9967830def0` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/shield/mob_effect/reinforcing.md) |
| [affixes/shield/mob_effect/venomous.md](affixes/shield/mob_effect/venomous.md) | `010b39bc07c9a5638193c9977185deb962e8a7ae` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/shield/mob_effect/venomous.md) |
| [affixes/shield/mob_effect/withering.md](affixes/shield/mob_effect/withering.md) | `b46b856c5f4f84650eb39d5b4bb6fb38bb6efbde` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/shield/mob_effect/withering.md) |
| [affixes/shield/psychic.md](affixes/shield/psychic.md) | `1b7f9b3705ebc63f9645372995048addeeacfa01` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/shield/psychic.md) |
| [affixes/shield/retreating.md](affixes/shield/retreating.md) | `e409bd3378b8d9cd3576d93f83565f888c6b718c` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/shield/retreating.md) |
| [affixes/weapon/attribute/shredding.md](affixes/weapon/attribute/shredding.md) | `f00933fcac15bfb5f9c03f5db602174e660943f3` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/affixes/weapon/attribute/shredding.md) |
| [augmentations/random_affix_items.md](augmentations/random_affix_items.md) | `e753017802abb65926c41565f4d41b9bb22255e1` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/augmentations/random_affix_items.md) |
| [elites/craig.md](elites/craig.md) | `e393304f8cf0f4a7eb5c17354711ab3b356dd6a1` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/elites/craig.md) |
| [elites/honeyed_archer.md](elites/honeyed_archer.md) | `d3e78014975c358bb694bb74c3fe801e44f6bda6` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/elites/honeyed_archer.md) |
| [elites/undead_knight.md](elites/undead_knight.md) | `3da81412728a0e5f3bab100692371a8447cbcd8b` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/elites/undead_knight.md) |
| [elites/withering_archer.md](elites/withering_archer.md) | `24ca3af805ef8815dcd72ad3f2a180fdd5a13d7c` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/elites/withering_archer.md) |
| [gems/core/ballast.md](gems/core/ballast.md) | `39ca1e1d6aea4626fb90948caad33ded1b9c677f` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/gems/core/ballast.md) |
| [gems/core/brawlers.md](gems/core/brawlers.md) | `42150a7d6267a8ff0352b1dd163fd61c243e97b8` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/gems/core/brawlers.md) |
| [gems/core/breach.md](gems/core/breach.md) | `c264c5d51a20afb76cb46fb47c96c693cb504423` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/gems/core/breach.md) |
| [gems/core/combatant.md](gems/core/combatant.md) | `1cc2037df11b07ddc9b1d8a5d9eeed47bf334f00` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/gems/core/combatant.md) |
| [gems/core/guardian.md](gems/core/guardian.md) | `0c3719b0cb1a013cf664dd5445a3d77411bbbaa3` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/gems/core/guardian.md) |
| [gems/core/lightning.md](gems/core/lightning.md) | `91469c0bb5f0e438014ec573f172251b8907a78b` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/gems/core/lightning.md) |
| [gems/core/lunar.md](gems/core/lunar.md) | `fade0f5fb2432f0163d4842bec8160cf3555d12e` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/gems/core/lunar.md) |
| [gems/core/samurai.md](gems/core/samurai.md) | `b22d0a0c0f53eac30dc3a05a4c35901d12bee84a` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/gems/core/samurai.md) |
| [gems/core/slipstream.md](gems/core/slipstream.md) | `cddaf9a714aa4f19ba0294917ac2fe7408e5b042` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/gems/core/slipstream.md) |
| [gems/core/solar.md](gems/core/solar.md) | `bbd95a1f205806f0da074d50f68e9746dd009eea` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/gems/core/solar.md) |
| [gems/core/splendor.md](gems/core/splendor.md) | `345ab7bc54e7bd1ca05b5898e294309021fcb4d3` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/gems/core/splendor.md) |
| [gems/core/tyrannical.md](gems/core/tyrannical.md) | `ce8d7539b597a9b4ad59fb0206f2d7d69c025c2f` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/gems/core/tyrannical.md) |
| [gems/core/warlord.md](gems/core/warlord.md) | `5302b5fecdae2d1b9b263e4ab16ec7b8694024da` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/gems/core/warlord.md) |
| [gems/overworld/earth.md](gems/overworld/earth.md) | `d3d1482a2c428026d7b772a6ce975d3158213660` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/gems/overworld/earth.md) |
| [gems/overworld/verdant_ruin.md](gems/overworld/verdant_ruin.md) | `07a33eeb40f7b43fcaa70da44f96bf3a69dbf4eb` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/gems/overworld/verdant_ruin.md) |
| [gems/the_end/endersurge.md](gems/the_end/endersurge.md) | `261dd99a84173c1b2de41d82a9d07441c742469e` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/gems/the_end/endersurge.md) |
| [gems/the_end/mageslayer.md](gems/the_end/mageslayer.md) | `1e8c14aecd72af8b004fb3350b77bed799ac6558` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/gems/the_end/mageslayer.md) |
| [gems/the_nether/molten_breach.md](gems/the_nether/molten_breach.md) | `c5929eb4041eb065ed15cbc6e48e4cf9173d9c44` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/gems/the_nether/molten_breach.md) |
| [rarities/common.md](rarities/common.md) | `c71b59c73f0de0003976ccd8c9f4df26fa72d2be` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/rarities/common.md) |
| [rarities/epic.md](rarities/epic.md) | `3a9c13c31143ce0bd89dc9e055d6ef7e0dd7bb1e` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/rarities/epic.md) |
| [rarities/mythic.md](rarities/mythic.md) | `8cbf7494fe956ce430658994bfc54cc5c96cdccb` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/rarities/mythic.md) |
| [rarities/rare.md](rarities/rare.md) | `348c47e1f94ee64fb42c3716db92a51681ff5200` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/rarities/rare.md) |
| [rarities/uncommon.md](rarities/uncommon.md) | `c4a4e917f7e524c5dfc15018963c7b1bb81773a6` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/rarities/uncommon.md) |

### Dossiês históricos compartilhados

| Dossiê | Blob original | Prova |
|---|---|---|
| [ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md](ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md) | `180708cab5a5b3da1af1e1f3215bc5c989285e68` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md) |
| [ARMOR-DAMAGE-REDUCTION-AFFIXES-8.8.0.md](ARMOR-DAMAGE-REDUCTION-AFFIXES-8.8.0.md) | `4a02f1e231e1c2e1b4faeb0448ee2b43cfb2defb` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/ARMOR-DAMAGE-REDUCTION-AFFIXES-8.8.0.md) |
| [ARMOR-MOB-EFFECT-AFFIXES-8.8.0.md](ARMOR-MOB-EFFECT-AFFIXES-8.8.0.md) | `e89248cb4d55bd35b9aa05f6193eb4113dce19ed` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/ARMOR-MOB-EFFECT-AFFIXES-8.8.0.md) |
| [BREAKER-AFFIXES-8.8.0.md](BREAKER-AFFIXES-8.8.0.md) | `e9900b2cfa7a370b0ef82921174c004cd0688561` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/BREAKER-AFFIXES-8.8.0.md) |
| [CORE-GEMS-8.8.0.md](CORE-GEMS-8.8.0.md) | `99a90eccb8df8743f557c0c7c67e60631a8bf695` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/CORE-GEMS-8.8.0.md) |
| [ELITES-8.8.0.md](ELITES-8.8.0.md) | `daba990d2ff054a67657fbcd9a46957e2c5e3902` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/ELITES-8.8.0.md) |
| [GENERIC-AFFIXES-8.8.0.md](GENERIC-AFFIXES-8.8.0.md) | `58c58221bd0efbf3fd95a00d024de75b39ca01bc` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/GENERIC-AFFIXES-8.8.0.md) |
| [MELEE-ATTRIBUTE-AFFIXES-8.8.0.md](MELEE-ATTRIBUTE-AFFIXES-8.8.0.md) | `50c2785ac92e96a174e07900ecf5996498a44ec1` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/MELEE-ATTRIBUTE-AFFIXES-8.8.0.md) |
| [MELEE-EFFECT-AFFIXES-8.8.0.md](MELEE-EFFECT-AFFIXES-8.8.0.md) | `65fb2ceba805b51cb6c47862e9be429bdf9e1f51` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/MELEE-EFFECT-AFFIXES-8.8.0.md) |
| [RANGED-AFFIXES-8.8.0.md](RANGED-AFFIXES-8.8.0.md) | `029fe0f347b0672561b1bcb5cb46dd09ce5b542f` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/RANGED-AFFIXES-8.8.0.md) |
| [RARITIES-8.8.0.md](RARITIES-8.8.0.md) | `b2debe668c49be2b02996070a0cf848d16e75247` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/RARITIES-8.8.0.md) |
| [SHEARS-SHIELD-WEAPON-AFFIXES-8.8.0.md](SHEARS-SHIELD-WEAPON-AFFIXES-8.8.0.md) | `d794e4868eead15a73bf0c10e025966339cfdf8a` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/SHEARS-SHIELD-WEAPON-AFFIXES-8.8.0.md) |
| [WORLD-TIERS-8.8.0.md](WORLD-TIERS-8.8.0.md) | `e47a3dc09f2fd9ae32622857480c56d6cfd856d7` | [8.8.0](https://github.com/Gustavaopere/Black-Arcana/blob/5e13e8de43e8d48347de8ebf27153168cf6dbb62/wiki/modpack-catalog/providers/✅-apotheosis/WORLD-TIERS-8.8.0.md) |

## Reconciliação das três gemas restantes não Twilight

Royalty, Blood Lord e Inferno certificados para a versão declarada 8.8.0 após delimitação de 31 consumidores AA e Ghost Health (diff completo de seis Java modificados, sem adições/remoções de Java) e dos consumidores AE 1.6.2 específicos: [Royalty](ROYALTY-8.9.0.md#versão-declarada-880--fechamento-dos-consumidores), [Nether](GEMS-NETHER-8.9.0.md#versão-declarada-880--fechamento). Os 21 perfis de gemas não Twilight agora têm certificado ativo 8.8.0. Total ativo 180 da 8.8.0, 72 da 8.9.0; 252/262 misto. A prova anterior 8.9.0 segue no manifesto baef61e45ac83de5efe0289244a148b29e91f49a. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Reconciliação 8.8.0 — ferraria e comércio

Sete contratos de fonte 8.8.0 certificados no manifesto ativo: [items/diamond-upgrade-smithing-template.md](items/diamond-upgrade-smithing-template.md), [items/gold-upgrade-smithing-template.md](items/gold-upgrade-smithing-template.md), [items/iron-upgrade-smithing-template.md](items/iron-upgrade-smithing-template.md), [trades/affix-trade.md](trades/affix-trade.md), [trades/automatic-affix-trade.md](trades/automatic-affix-trade.md), [trades/tiered-trade.md](trades/tiered-trade.md), [trades/wandering-trader-spawn.md](trades/wandering-trader-spawn.md). Reutilização de provas específicas, sem nova inspeção binária: [ferraria](EVIDENCE-8.9.0-SIZED-SMITHING-UPGRADES.md) (30 JSONs e cinco Java blobs comuns, registros e host) e [comércio](EVIDENCE-8.9.0-WANDERER-TRADES.md) (36 JSONs, 37 Java blobs, registros, mixin e fronteira Placebo 9.9.2). A identidade 8.8.0 tem SHA-1 `1e4837fcaf24fe73dba1082656736d872690b303` e fonte `e825cd9dcb9a6fff5e163659812ff32390e343a6`. O certificado 8.9.0 anterior permanece em [`824c99f`](https://github.com/Gustavaopere/Black-Arcana/blob/824c99fbfdad51caf8e33d029ab1567fe6d800eb/wiki/modpack-catalog/meta/PERK-READY-CERTIFICATIONS.json). Ativos: 187 (8.8.0), 65 (8.9.0); 252/262 recorte misto, não universo fechado. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Certificação ativa das rotas de loot 8.8.0

Sete rotas ([loot/affix-conversion.md](loot/affix-conversion.md), [loot/affix-loot-injection.md](loot/affix-loot-injection.md), [loot/gem-entity-drops.md](loot/gem-entity-drops.md), [loot/gem-loot-injection.md](loot/gem-loot-injection.md), [loot/random-affix-item.md](loot/random-affix-item.md), [loot/random-gem.md](loot/random-gem.md), [loot/reforge-item.md](loot/reforge-item.md)) reconciliadas no manifesto ativo, com [evidência específica](EVIDENCE-8.9.0-LOOT-DISTRIBUTION.md): 124 recursos stock, 37 Java blobs e sete suportes iguais, registros e diferenças dos codecs e sync Placebo delimitados. Não implica distribuição final igual, nem paridade binária. SHA-1 1e4837fcaf24fe73dba1082656736d872690b303, fonte e825cd9dcb9a6fff5e163659812ff32390e343a6. Ativos 194 (8.8.0), 58 (8.9.0); histórico 8.9.0 preservado em baef61e. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
