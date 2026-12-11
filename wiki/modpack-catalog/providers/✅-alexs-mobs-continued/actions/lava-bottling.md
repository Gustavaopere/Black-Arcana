# Lava Bottling

**Estado:** ⚠️ PARTIAL — contrato técnico estático N2 ainda não certificado; NO_MUTATION.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, NeoForge 1.21.1; JAR `alexsmobs-2.1.13-neoforge+1.21.1.jar`, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`, 27452738 bytes; modlist #021, sem nova inspeção física. AMItemRegistry class SHA-256 `739e00a4421a01af6e85d44885c708c618ba5e7ce6ccafd55e749e5b3a293b40`, <clinit> Code `4dc3e8f5633bf7c1ec4651822f3b62b73a3594673826389a10c6f9239a855eb4`. Registro `alexsmobs:lava_bottle` @750–761, bootstrap103, factory lambda$static$8 Code `10cf4ad09fb8626e5b627b61f77d51a5d895fc24f5154e1c42f6bef470dfa5a9`: Item comum, stacksTo(1). Raiz de ação própria no evento de uso de frasco de vidro, não o efeito [Lava Vision](../effects/lava-vision.md).

## Ativação, efeitos, targeting e custos

`ServerEvents.onUseItem(Lnet/neoforged/neoforge/event/entity/player/PlayerInteractEvent$RightClickItem;)V`, class SHA-256 `4f13bb5d1a6cadf465a549e674c9899a059986a5bbf5555cef3809eed954e634`, Code `28c7ba1b1f1f039b4536f41f13d4b14d27dff4dc87a152ebd4eddd98be818c16` @72–279: vidro vazio, AMConfig.lavaBottleEnabled, rayTrace(Level,Player,ClipContext.Fluid.SOURCE_ONLY) BLOCK, Level.mayInteract(player,pos) e FluidTags.LAVA. Emite ITEM_INTERACT_START, BOTTLE_FILL NEUTRAL vol/pitch1 e stat ITEM_USED(GLASS_BOTTLE); solicita player.igniteForSeconds(6.0f) @205 antes de addItem de lava bottle1; false solicita spawnAtLocation de nova stack1 (retorno ignorado), swing da mão do evento, shrink1 do frasco original salvo creative. Não há setBlock/consumo de fluido, cancelamento ou guarda explícita de lado nesse ramo. Não presumir dispatch físico, duplicação ou duração efetiva de fogo. Nenhum mana/cooldown próprio demonstrado.

Default lavaBottleEnabled=true no CommonConfig <init> @172–184 Code `d755b2b14f83001d4d4dd78fb8f9a313898d8915daaa1e568a42e530846e4cf8`; AMConfig <clinit> @805–806 Code `49a2464e24f80e2d045b70e2b92fe08f967b24f021d72745d9a1cb09bb75fc16`; bake @3294–3309 Code `b89468d06d8df2a9b46a400a2d51e6999bea76170216f03fcaf4d8f15b096066`. Artifacts 16461571566 e 16469479390. Valor configurado em instalação não verificado.

## Boundary e validação

Integração futura observar tentativa do provider, sem replicar débito/drop/ignição ou suprimir checagem de permissão. Falta corpo de rayTrace, alcance/geométrica e boundary stock de igniteForSeconds/addItem. Hook NOT_VERIFIED, QA NOT_TESTED, NO_MUTATION. CI [48694682816](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48694682816) SUCCESS no HEAD `c1013f613b07b1793ea5bfcd4d7e86fa094599b8`; artifact 16476939385, ZIP SHA-256 `0ea19be724ebf055608ccc14f4f52d269470d4bf5b02c4eb8335575868fb65b4`, interoperability-followup.json SHA-256 `29a45a9a2d58a11636cb64dc49fbd91469318726b8a4f0d66a0d658087fbdcf3`; ambos recalculados. Grupo `final_registry_disposition`, registry_census. Artifact histórico 11202548934, CI 36949047824, ZIP SHA-256 `e134c3ba8552fad8c0f174cf2dcd23eb112294a46506bdd1f8bceec6c5e8d31d`, javap-all-item-bytecode.txt SHA-256 `16261dfe7463a42a9c3d98cdecbca16fb3129cf46db8b3198e006c760f500a07`, mesmo publisher SHA-exato. Reproduzir docs/qa/alexsmobs_230_differential.py, grupo residual_item_boundaries e host-followup.
