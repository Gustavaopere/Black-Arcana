# Loot Entry Twilight Dimension Override

**Estado:** ⚠️ condicionado — Twilight Forest não localizado na modlist declarada; precedência de datapacks não testada. NO_MUTATION.

## Identidade e proveniência

Apothic Compats 0.2.4.2, `apothic_compats-0.2.4.2.jar`, CF 8483936, SHA-1 declarado `46d3699a4af63531fe84c69fdd2623fbe71fbc75`; MC 1.21.1, NeoForge 21.1.250, Java 21. SHA-256/paridade binária não comprovados. Source addon 0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4, host Apotheosis 8.8.0 e825cd9dcb9a6fff5e163659812ff32390e343a6. Produtor addon [TwilightAffixLootProvider.java](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/main/java/ianm1647/apothic_compats/data/twilight/TwilightAffixLootProvider.java) blob bc9abcb4d4bb79db1036bda1d60a429505f80c2a; host [TwilightAffixLootProvider.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/data/twilight/TwilightAffixLootProvider.java) blob b7ccf0471ed52653044f59ebc3263559c70fec53.

## Objeto semântico e parâmetros

Uma regra de compatibilidade de dimensão sobre 46 IDs existentes do host; nenhum novo ID de loot. Não duplicar os 46 objetos do host como itens/perks do addon. Todos os 46 pares foram reconstruídos e verificados por hash Git de ambos os repositórios. Única diferença de conteúdo JSON: adição de `constraints.dimensions = ["twilightforest:twilight_forest"]`. Gate `neoforge:mod_loaded twilightforest`, codec `apotheosis:affix_loot_entry`, stack count 1, ID do item `twilightforest:<nome>`, rarities omitido. Os weights de cada ID permanecem idênticos aos do host, conforme tabela.

| ID relativo (namespace apotheosis:twilight/) | Weights | Blob addon | Blob host |
|---|---|---|---|
| `arctic_boots` | `{"ascent":{"weight":25},"summit":{"weight":25},"pinnacle":{"weight":5}}` | `9c00c8a2a61b4af173f6147000acb6cbc8fdf682` | `3466d6d8becd668f4d808d96192e3aef2d20d0e7` |
| `arctic_chestplate` | `{"ascent":{"weight":25},"summit":{"weight":25},"pinnacle":{"weight":5}}` | `ebac1722dfdd5889d6ce856c8475b8c17ca90b2f` | `f27054454168b5d2b46affb8e2a77d57b14e610c` |
| `arctic_helmet` | `{"ascent":{"weight":25},"summit":{"weight":25},"pinnacle":{"weight":5}}` | `733ecad7c2af18862ab8d4813e4c21af301e57fe` | `d40cca1273a687aaf1038f8f196ff1060909c2a8` |
| `arctic_leggings` | `{"ascent":{"weight":25},"summit":{"weight":25},"pinnacle":{"weight":5}}` | `b42a6589c4cef6e981304a3fbf403da718ff5368` | `5f2b11679ac63dcc23c4827d018b9a77ac4700bc` |
| `ender_bow` | `{"summit":{"quality":1,"weight":7},"pinnacle":{"quality":1,"weight":7}}` | `8a760fb714e201cf29da61d8d170c97bd00ea219` | `422e20c1e7c88e916fa1e8770d0074a7ca6e028d` |
| `fiery_boots` | `{"ascent":{"weight":25},"summit":{"weight":25},"pinnacle":{"weight":5}}` | `ed2607c7145cfc50ebe1ee17f13cf697f99c55e5` | `6a48903ae14c0c9ca19ffccb28eb2607d1f2d1cc` |
| `fiery_chestplate` | `{"ascent":{"weight":25},"summit":{"weight":25},"pinnacle":{"weight":5}}` | `04b66f252972acda1eae590d5b2ef4fe92eec945` | `478f19c9f0670de96910ac33b7efa752b25406d6` |
| `fiery_helmet` | `{"ascent":{"weight":25},"summit":{"weight":25},"pinnacle":{"weight":5}}` | `11233e4eb7a38f7165c3a3005e8fc6115ea76bb6` | `2d3d13bb3da67566e0398461d3b019266813645f` |
| `fiery_leggings` | `{"ascent":{"weight":25},"summit":{"weight":25},"pinnacle":{"weight":5}}` | `a3ad4241608d37bea587d37fd26b2f4dafc58fd2` | `b8131794541874a7ab752d73290aa63cdfc821f8` |
| `fiery_pickaxe` | `{"ascent":{"weight":25},"summit":{"weight":25},"pinnacle":{"weight":5}}` | `8e325e36408bb7c4dd5e7be7ecee2beef4bb3569` | `0b8d56afc5b6cfb9a76a8382226ea5a109d18ce6` |
| `fiery_sword` | `{"ascent":{"weight":25},"summit":{"weight":25},"pinnacle":{"weight":5}}` | `7474a382201ed27fd23355a8751a67d98d2bcac1` | `2b0e984d567c0c5c25c9dd1e376e87269e27c483` |
| `giant_pickaxe` | `{"summit":{"quality":1,"weight":5},"pinnacle":{"quality":2,"weight":25}}` | `ade1a53ccd8c11831722262a896eeacedfc22037` | `001939bc2acd20e7b1298f72ec810fa5faae5dd1` |
| `giant_sword` | `{"summit":{"quality":1,"weight":5},"pinnacle":{"quality":2,"weight":25}}` | `71557ca999a97420b205e4fa35671c61ba9c0dff` | `9c3489de57b87f5efe39020d4cd3b13b3d32dc79` |
| `glass_sword` | `{"summit":{"quality":1,"weight":5},"pinnacle":{"quality":2,"weight":25}}` | `a4e5e654e074e32407164931d55fa276231ca712` | `a9007a13af88e3acad0059ecca7563f7ea8b9737` |
| `ice_bow` | `{"summit":{"quality":1,"weight":7},"pinnacle":{"quality":1,"weight":7}}` | `01180fe86e21ed0061e000f8d708a7b25da02c74` | `ff2330efde297a9598d711c395cb9ea5a5e92009` |
| `ice_sword` | `{"ascent":{"weight":25},"summit":{"weight":25},"pinnacle":{"weight":5}}` | `9efcfe02f8e77b5201b5b57c650d98af2f0fef07` | `0360d78ab2b4e01240e60c3a39dcfda7c0945bac` |
| `ironwood_axe` | `{"frontier":{"quality":1,"weight":25},"ascent":{"weight":10},"summit":{"weight":10}}` | `7770709a2b6d82b522bc620938b2ff9ad490b10a` | `f27de697c2b0325e3b8ea724b126faa256f9909e` |
| `ironwood_boots` | `{"frontier":{"quality":1,"weight":25},"ascent":{"weight":10},"summit":{"weight":10}}` | `533fd24099fa748875dcabeb1c22ec3a67baf0ad` | `d9b6fa5ee95216e3650ab3cadff418c4b8507c76` |
| `ironwood_chestplate` | `{"frontier":{"quality":1,"weight":25},"ascent":{"weight":10},"summit":{"weight":10}}` | `71643ed08b89b90c96ad4dbd3692e001906dad70` | `c8e68e93ff23c00d6a9df5181f3a67570c57d256` |
| `ironwood_helmet` | `{"frontier":{"quality":1,"weight":25},"ascent":{"weight":10},"summit":{"weight":10}}` | `9a4f95027f6fc53829e8a6ecda776c317d39ca71` | `9eb89fef20c779f37e8907af76abf4eb79db62d9` |
| `ironwood_leggings` | `{"frontier":{"quality":1,"weight":25},"ascent":{"weight":10},"summit":{"weight":10}}` | `30b3eaaa335eb9aa941e92061ce05994c1b285f0` | `3fad872630bd3275e18fb7a8a35f6959dd48f23e` |
| `ironwood_pickaxe` | `{"frontier":{"quality":1,"weight":25},"ascent":{"weight":10},"summit":{"weight":10}}` | `6039156bf21cb61508d86200b56536ed492ea0bb` | `fa3be32a08b2dcffb71e830daa05fc9d9b029f5f` |
| `ironwood_shovel` | `{"frontier":{"quality":1,"weight":25},"ascent":{"weight":10},"summit":{"weight":10}}` | `179417b88521a2caf19d15883b53159c00956c44` | `f9517b71b5d1a848ca0c92f1a734d3f2e9fb1352` |
| `ironwood_sword` | `{"frontier":{"quality":1,"weight":25},"ascent":{"weight":10},"summit":{"weight":10}}` | `758ea33a4c2060f4b76907d462706e4ff547542e` | `ea8ac44b3e23c556eeff878dc6ba8f5af6ee6503` |
| `knightmetal_axe` | `{"ascent":{"weight":25},"summit":{"weight":25},"pinnacle":{"weight":5}}` | `5e8a10335fd0697430ec06b8ae97611b4eaf55f1` | `342ab24619fc2581f16987e5b9073ef1e323a871` |
| `knightmetal_boots` | `{"ascent":{"weight":25},"summit":{"weight":25},"pinnacle":{"weight":5}}` | `48a092a5b39b84561b36b8fe22c49d0e755454de` | `25846440cde1fb0c4dc7e0cb9c7944b3630991a0` |
| `knightmetal_chestplate` | `{"ascent":{"weight":25},"summit":{"weight":25},"pinnacle":{"weight":5}}` | `b2398fd62101df75f03f0752e2fa351913eb77ad` | `23f417e432cf4b40476cf629a2097b71f6a56856` |
| `knightmetal_helmet` | `{"ascent":{"weight":25},"summit":{"weight":25},"pinnacle":{"weight":5}}` | `58f20461f3673873e53fe07d897d6fd09f560000` | `329b35995bde3e7102dbefff36aeba458ff96cf9` |
| `knightmetal_leggings` | `{"ascent":{"weight":25},"summit":{"weight":25},"pinnacle":{"weight":5}}` | `30b0ab07f1358076c9dc539e03fdf3750a73dfcd` | `1de0e69bdbb3701301a3c457185fcb00d9104747` |
| `knightmetal_pickaxe` | `{"ascent":{"weight":25},"summit":{"weight":25},"pinnacle":{"weight":5}}` | `e31cddac3f9f50352f5ab5258397f3ccd8522a51` | `a78802b4b20506b3201c27ca37a95b2bd3f65f60` |
| `knightmetal_shield` | `{"ascent":{"quality":1,"weight":5},"summit":{"quality":1,"weight":5},"pinnacle":{"quality":1,"weight":5}}` | `0fe76c6d71f2c31a4d6fe1110dc4bcd324af9197` | `c8fc55efc15122a823b3f52606c75318b15c66aa` |
| `knightmetal_sword` | `{"ascent":{"weight":25},"summit":{"weight":25},"pinnacle":{"weight":5}}` | `aab7145a15b1d55ded748e9277dfe262d881c6f3` | `7ae4673b21f2bafc42311e5bec30a6b5fb35a1f8` |
| `seeker_bow` | `{"summit":{"quality":1,"weight":7},"pinnacle":{"quality":1,"weight":7}}` | `df3c12b71bfa0e1af00d663db962b8297a6bbeaa` | `edcebd44365e28be44eb71817d0887fb066fb6a1` |
| `steeleaf_axe` | `{"frontier":{"quality":1,"weight":25},"ascent":{"weight":10},"summit":{"weight":10}}` | `8c16bcdbf3c2e179052acb09287fede716b91f17` | `403a9e00a1315c630777c7477be38f3e689bbd5f` |
| `steeleaf_boots` | `{"frontier":{"quality":1,"weight":25},"ascent":{"weight":10},"summit":{"weight":10}}` | `6e4b03cc073ae4d610ee84fbff92e8891a143d1e` | `a97799f3e1e468fcd280b6795a48ef6e1023bd6c` |
| `steeleaf_chestplate` | `{"frontier":{"quality":1,"weight":25},"ascent":{"weight":10},"summit":{"weight":10}}` | `c7efda8470a1ba1edfe0c4f25447a501a6b62e43` | `740052c27fd853474344ae23e7b69b8df72ca12a` |
| `steeleaf_helmet` | `{"frontier":{"quality":1,"weight":25},"ascent":{"weight":10},"summit":{"weight":10}}` | `e16a3747f73e4001bcb2dbf0e0ded37b7c724de7` | `70070896fc641899b64cc57f35c298336b78df86` |
| `steeleaf_leggings` | `{"frontier":{"quality":1,"weight":25},"ascent":{"weight":10},"summit":{"weight":10}}` | `a1b7a4252397cbc0d99887d563dd8d184be00ad4` | `8a501d71527d743b0c0587326b464088738b6c8c` |
| `steeleaf_pickaxe` | `{"frontier":{"quality":1,"weight":25},"ascent":{"weight":10},"summit":{"weight":10}}` | `b68d0d10a9a3ef5f5f08f119c40a07accfc02a92` | `ee87cb36e205a582618a506d193d5a1cc313d79c` |
| `steeleaf_shovel` | `{"frontier":{"quality":1,"weight":25},"ascent":{"weight":10},"summit":{"weight":10}}` | `447b7cbe93c72a46f0d6d452812dbcef90864f4c` | `47fc218ceec16b839e8d56840bf08804302be5ca` |
| `steeleaf_sword` | `{"frontier":{"quality":1,"weight":25},"ascent":{"weight":10},"summit":{"weight":10}}` | `37bbeaf34ff6566cb5d6a6017494b7b673d36d48` | `eab725c3a842f464ace46a3266048ebb5d496476` |
| `triple_bow` | `{"summit":{"quality":1,"weight":7},"pinnacle":{"quality":1,"weight":7}}` | `b558efb157c02aedfdb185cccb40138e3eec89cb` | `8f08340f4ac3561515479ef109c2c8f5cdd8e22c` |
| `yeti_boots` | `{"summit":{"quality":1,"weight":5},"pinnacle":{"quality":2,"weight":25}}` | `e00a1e39e018dd1ecb21a9d9de493bd127339d62` | `c0c7a6a7a218d0946580c42160bdc56f996a471d` |
| `yeti_chestplate` | `{"summit":{"quality":1,"weight":5},"pinnacle":{"quality":2,"weight":25}}` | `e084693bc0ebe09b87960743e02e27d84877c0e0` | `45ac84ccaaa6ce6a0881108a965fe9c0c3cc8eea` |
| `yeti_helmet` | `{"summit":{"quality":1,"weight":5},"pinnacle":{"quality":2,"weight":25}}` | `6220e5022b1b7300a827eedc3e388ebb10331899` | `b6c87267b70176a4e88f92c5c074a2b9e916396b` |
| `yeti_leggings` | `{"summit":{"quality":1,"weight":5},"pinnacle":{"quality":2,"weight":25}}` | `acb8a57e909fa9a10fc86dcf782f18f4a46ac540` | `e82583e0c6e060aee64773fe4bec55389341a814` |

## Ativação, efeitos e fronteiras

Se o recurso addon for a versão efetivamente selecionada no reload, a rota contextual AffixLootRegistry.getRandomItem(GenContext) usa Constraints.eval e elimina esses 46 perfis fora da dimensão Twilight. Dentro dela os pesos não mudam: max(0, weight+Math.round(luck*quality)); quality default 0, tiers omitidos zero. Pool/modifier explícito pode não aplicar constraints da entrada; não anunciar bloqueio absoluto de geração. Categoria NONE é inválida. LootController decide raridade e regras e gera cópia da stack; não há custo, cast, dano ou status próprios, nem novo item do addon. Autoridade host sobre reload, loot, RNG e componentes; target sobre item e dimensão.

## Interoperabilidade e validação

Boundary observável: recurso de dados com mesmo ID, Constraints.test, AffixLootRegistry.getRandomItem, LootController e seleção do datapack. Não homologar mutação nem inferir qual datapack vence. [Evidência compartilhada](EVIDENCE-AFFIX-LOOT-0.2.4.2.md). 46/46 pares byte-exatos por SHA-1 Git dos JSONs reconstruídos; reproduzir por git show dos caminhos `src/generated/resources/data/apotheosis/affix_loot_entries/twilight/<nome>.json` nos dois commits e comparar após remover exclusivamente constraints do addon. Sem igualdade JAR, sem QA física ou gate comprovadamente ativo. Sem certificação. NO_MUTATION, fail-closed.
