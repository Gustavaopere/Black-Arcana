# Hummingbird Feeder

**Estado:** ✅ COMPLETE_PERK_READY / SHA_EXACT_BINARY_BEHAVIOR — contrato estático N2 do bloco alimentador. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Identidade e proveniência

Bloco e item registrados `alexsmobs:hummingbird_feeder`, Alex's Mobs Continued 2.1.13, Minecraft 1.21.1 NeoForge/Java21, modlist #021, `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. AMBlockRegistry.<clinit> Code `626cf9194a508ec0d7c90385bb9781b05a5a47e1e5739e2e0460eec78c20a316` @48–58 registro hummingbird_feeder/registerBlockAndItem/bootstrap2 lambda$static$1. BlockHummingbirdFeeder class SHA-256 `14e4deda8c1956d5519ccaea0dca4c1f9d4396f1413ba9fd9a91acb174049453`. Census confirma recipe, loot table, advancement e tag `data/alexsmobs/tags/item/hummingbird_feeder_sweeteners.json`; membros ativos dependem do datapack, não presumidos. Raiz independente: interação de jogador cria recurso de mundo consumido por IA de hummingbird; a polinização do mob não é contada novamente nesta ficha.

## Ativação, efeitos e parâmetros

`useItemOn(ItemStack,BlockState,Level,BlockPos,Player,InteractionHand,BlockHitResult)ItemInteractionResult` Code `b203b91fbfadac4e2ac4f58b5969f254cabae4729e1e90e6dc6ebb30ded1ab7d` chama amUse e AMCompat.itemResult. `amUse(BlockState,Level,BlockPos,Player,InteractionHand,BlockHitResult)InteractionResult` Code `da0f89b387eb500a11c568dfab1e12ca0360c4d26a6fcc30c0dd9fd6672e4dcb`: lê CONTENTS, cria referência de poção WATER via AMEffectRegistry.createPotion e lê mão indicada. Água exige mesmo item e ItemStack.isSameItemSameComponents; adoçante exige tag HUMMINGNBIRD_FEEDER_SWEETENERS (grafia do campo literal).

| Estado inicial | Entrada | Estado solicitado |
|---|---|---|
| 0 | adoçante | 2 |
| 0 | poção água | 1 |
| 1 | adoçante | 3 |
| 2 | poção água | 3 |
| demais | qualquer | sem transição, FAIL |

Se transição definida, useItem ocorre antes de Level.setBlockAndUpdate, cujo bool é descartado, retorna SUCCESS; não garantir aceitação ou reembolso. useItem(Player,ItemStack,boolean)V Code `e276f41298a6be1fdcec8665840b9f131458f17c0a759cdc28703416bb7a76b1`: creative não consome nem devolve; demais, entrada água solicita Player.addItem(GLASS_BOTTLE), ignora retorno, depois shrink1; adoçante shrink1 sem garrafa. Não há fallback de drop explícito nesse helper. Sem mana/XP/cooldown próprios. Nenhum gate de lado explícito nesses corpos; não inferir execução client/server simultânea nem repetir consumo. Interação/colocação e política de mundo continuam host-owned.

## Estado, persistência e consumidor

<clinit> Code `7d04f1da27117593f9caf517a84aad00a64ca49bf3a09209cbcc54a8a7cc5330` define contents 0..3, hanging, waterlogged. Constructor Code `1435a7865daee29077365fc35e6dd1d90e9e7ce135ade0d775ffae29e2c8e8fa` inicializa CONTENTS0 e HANGINGfalse; strength .5f, lantern sound, randomTicks, noOcclusion. createBlockStateDefinition registra as três propriedades; não há block entity própria nesse corpo. Estado de bloco do host; NBT owner/caster N/A. Voxel box (4,0,4)-(12,12,12) ou hanging Ymax16, em unidades de 1/16 bloco. getStateForPlacement Code `eb549b146ecbb99e57c9e648fea7e99ccc94e61774ffd9a716eeac9d9a41a255`: percorre direções verticais, hanging se UP, exige canSurvive, WATERLOGGED se fluido WATER. canSurvive Code `cab84469fb9dda15f7d3e7786cb54ab6ea4c24cd6f9e1cad8c156a0e79135539`: suporte central na direção oposta a getBlockConnected. updateShape Code `dc5374aab063e4439a324db144f4306b987791042c0077b8dd4d985d107e09df`: agenda tick de fluido se waterlogged; vizinho de suporte alterado e !canSurvive retorna AIR, demais super. Pistão DESTROY; isPathfindable false.

Consumidor nativo [Hummingbird](../entities/hummingbird.md): EntityHummingbird$AIUseFeeder.isValidFeeder exige CONTENTS=3; goal procura POI, aproxima, sip idle>55, cropsPollinated>2 e nextInt(25)==0 mais revalidação solicita CONTENTS0. Contador e cooldown do mob alterados independentemente de sucesso de setBlockAndUpdate. Não atribuir polinização diretamente à colocação do bloco. Pontos observáveis de futura integração: amUse, useItem, CONTENTS, isValidFeeder, AIUseFeeder.tick; preservar transição, uso único de recurso e autoridade host; nenhum hook mutador homologado, fail-closed.

## Evidência e limites

[CI 48624663615](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48624663615) SUCCESS, HEAD `ae4bd3970f722baf7dde71c8d7f04ba4c87a856b`, [artifact 16446410028](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48624663615/artifacts/16446410028), ZIP SHA-256 `0f01c745753cbf60ed4b953ab1108da555d7723851ce42747498540b489c608d`, JSON SHA-256 `1d79560450e5ff48b5af93681fdfdd0fff9541e508b6319804ec9fc9aaca009c`. ZIP/JSON recalculados, digest Actions e fingerprint publisher 2.1.13 conferidos; grupo `remaining_unresolved_fauna_contracts`, reprodução `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` no HEAD citado. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

Consumidor de feeder no artifact 16428028166, CI 48594360434, grupo remaining_owned_goals_contracts; SHA-256 ZIP b45c2ad18d5dfd78909afdf485629eef688c5563d42eb06e8994eb21de56da18, JSON 1d237ec8da959600f194737867d4c1083fae1d9d4597ee7cafe0a343e858587d. A certificação refere-se aos contratos estáticos nativos, não aos membros efetivos de tags modificadas, efeitos de outros mods ou QA física.
