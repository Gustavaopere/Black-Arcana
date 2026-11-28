# Radgill Bucket

**Estado:** ⚠️ PARCIAL / STATIC_DISCOVERY_ONLY. `static_contract=NOT_CERTIFIED; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; NO_MUTATION`. Não constitui nova raiz semântica certificada.

**Autoridade:** Alex's Caves Continued (`alexscaves`) 1.0.10, Minecraft 1.21.1 / NeoForge / Java 21. Modlist sibling #19; publisher `alexscaves-1.0.10-neoforge+1.21.1.jar`, SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`, SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c32e9f2e95bffae0e7c`. [Replay](https://github.com/Gustavaopere/Black-Arcana/actions/runs/45653331096/job/139343330423), HEAD `b5bc7f2d5f70fe485036dc7e79285fa96ae7867b`, duas saídas idênticas de 335.054 bytes, SHA-256 `a9afad89d2771265dfbb4f86c2981bba8d204943e053d4364af82af69c5a7f41`. [Dossiê](../EXACT-MARINE-FISH-MOTH-1.0.10.md). Sem novo dump físico ou configuração efetiva.

## Identidade e descrição funcional

`alexscaves:radgill_bucket`; owner `ModFishBucketItem`; factory `ACItemRegistry.lambda$static$55`, Code SHA-256 `d7729687750c047d200bb210236a4297426cad16d43e8e27a3403f58ca9bfc4b`. [Registro](../systems/item-registry.md). Transporte/liberação de entidade. Descrição interpretativa do binário. Modelo `assets/alexscaves/models/item/radgill_bucket.json`, SHA-256 `455f241e4831a32153c1c710dd27f080908d24d1c2d54e12bd183f82d7b2164e`, apenas apresentação.

Factory referencia ACEntityRegistry.RADGILL; fluido `ACFluidRegistry.ACID_FLUID_SOURCE` diretamente @7; craftRemainder BUCKET.

## Ativação, efeitos, targeting e estado

ModFishBucketItem extends MobBucketItem; construtor resolve suppliers EntityType e Fluid, fornece BUCKET_EMPTY_FISH e stacksTo(1), guarda supplier de entidade. checkExtraContent exige ServerLevel, chama spawnFish @15 e solicita GameEvent.ENTITY_PLACE @25. spawnFish chama EntityType.spawn @24 com stack, Player nulo, posição, MobSpawnType.BUCKET e flags true/false. Se retorno implementa Bucketable, ACCompat.getOrCreateTag da stack → loadFromBucketTag @50 e setFromBucket(true) @58. addExtraAttributes @67 ocorre fora desse ramo; seu corpo próprio e appendHoverText são no-op. SweetishFishBucketItem é subclass direta e exige ficha/análise própria. Uma solicitação de spawn por execução; sem raio, AOE, dano, duração, scaling, comando ou vínculo de invocador próprios demonstrados.

## Custos, integração e limites

Custo final, retorno do balde, aquisição, captura, aceitação de spawn, restauração de componentes e fluido dependem da engine e do EntityType individual. Não inferir consumo ou captura pelo callback de soltura. MobBucketItem controla o uso herdado. Investigar save/load de Bucketable, dispensers, proteções de mundo e o supplier de fluido. NO_MUTATION: não duplicar entidade, reexecutar checkExtraContent, atribuir owner de summon ou creditar Mastery por tentativa. Não é nova magia de invocação.

## Localizadores de evidência

Classfile SHA-256 `9d22e586625f298993fbbf86b59ff2369cc3dccd9a9115b23d52778ed4c112dc`.

| Método e descritor | Instruções | Code SHA-256 |
|---|---:|---|
| `<init>(Ljava/util/function/Supplier;Ljava/util/function/Supplier;Lnet/minecraft/world/item/Item$Properties;)V` | 16 | `224e2c3aaea571fa844d2996289b095aefd92c68998d23270ce802f918d7eef4` |
| `appendHoverText(Lnet/minecraft/world/item/ItemStack;Lnet/minecraft/world/item/Item$TooltipContext;Ljava/util/List;Lnet/minecraft/world/item/TooltipFlag;)V` | 1 | `149488d869cbef080602a371ab0d39d97af103fb726aaeb02ccd36c06f494e5d` |
| `checkExtraContent(Lnet/minecraft/world/entity/player/Player;Lnet/minecraft/world/level/Level;Lnet/minecraft/world/item/ItemStack;Lnet/minecraft/core/BlockPos;)V` | 15 | `9afd208eba966e70dffc5385cd7ea9cfe66cc0b4cbe2d5629ff94fee058eb89b` |
| `spawnFish(Lnet/minecraft/server/level/ServerLevel;Lnet/minecraft/world/item/ItemStack;Lnet/minecraft/core/BlockPos;)V` | 32 | `bd106b4cdeed0c33da4a95b9fe241ce074bebe0f7404a8d863d9ded5a9233945` |
| `addExtraAttributes(Lnet/minecraft/world/entity/Entity;Lnet/minecraft/world/item/ItemStack;)V` | 1 | `149488d869cbef080602a371ab0d39d97af103fb726aaeb02ccd36c06f494e5d` |

## Continuação — fronteira de fluido ácido e transporte

A factory SHA-exata `lambda$static$55` (replay 45653331096/job 139343330423) carrega RADGILL @4, ACFluidRegistry.ACID_FLUID_SOURCE @7, craftRemainder BUCKET @20 e stacksTo(1) @24, invoca ModFishBucketItem.<init> @27. Não confundir este supplier direto com a lambda que devolve Fluids.WATER dos baldes Gossamer/Lanternfish. O advancement `data/alexscaves/advancement/alexscaves/radgill_bucket.json`, SHA-256 `440dc92cf777150c5ea666d461ac8f8e498981f5b7d64f2a29c1bf1d09bdfcfd`, declara inventory_changed para o item e parent enter_acid_with_armor; a dependência na árvore de advancements não comprova gate do uso ou captura.

A [auditoria de Gossamer](gossamer-worm-bucket.md) na mesma engine 21.1.250 prova a rota herdada de BucketItem.use e emptyContents, incluindo targeting pelo atributo BLOCK_INTERACTION_RANGE, checks de colocação, retorno do balde e possibilidade de recusa de spawn por EntityJoinLevelEvent/UUID duplicado. Reuso condicionado ao dispatch da classe, sem transferir o certificado: para Radgill é necessário provar o FluidType/FlowingFluid real, sua eventual vaporização e o caminho de captura específico. Não transportar a exceção de água em dimensão ultraWarm ao ácido; não assumir que Bucketable.bucketMobPickup com WATER_BUCKET seja o callback efetivo.

A sonda `docs/qa/alexscaves_1010_radgill_bucket_probe.py` deriva o tipo da entidade a partir do bootstrap do registry, projeta seus métodos declarados e os consumidores relevantes da linhagem, a escrita do supplier ácido, recursos e candidatos tipados. Identidade do JAR, factory e modelo pinados, roster de 1555 classfiles, dois replays e orçamento. Resultado novo ainda pendente; nenhuma nova certificação ou raiz. `NOT_CERTIFIED / NO_MUTATION / NOT_TESTED`.

### Schema 2 aprovado — captura, atributos, fluido e persistência

[Run 46177936003/job 141080770143](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46177936003/job/141080770143), HEAD `81fc33e440503095f3627c6be0bfd4336e156a5f`: compile/self-test, publisher, projeção, replays e arquivo success. Dois relatórios de 334.764 bytes, SHA-256 `60c08f159af12b92c4af6d7b5e3967dbd554e2b0303137fe6bafbbe67ced9621`. 36/36 corpos próprios de RadgillEntity projetados, class SHA `fff81d3a6ed0e3fc3012ae6dec6f424c2be744af55284790b99c096370a20bbf`, superclass WaterAnimal (externa); três nested owners. Factory de entidade ACEntityRegistry.lambda$static$29 Code `608263058a9cc8dd3f18d4eb0040c8359bf94ab1af26982cb47bbf74edf06a00`: WATER_AMBIENT, sized(0.9F,0.6F). createAttributes Code `39f25005fa6894401cc0ec749d51718b096cdb465c2d95de0e7da5ba5e654df6` parte de Monster.createMonsterAttributes e solicita MOVEMENT_SPEED=0.25D, MAX_HEALTH=8D. Não inferir agressividade, velocidade física ou HP efetivos a partir do builder. IA e atributos do animal não são efeitos de cast do balde.

**Captura específica:** RadgillEntity.mobInteract Code `9ff435289ef0d5e0236b2bde903faad8b5f63b8cec426ad670af468f1493a1b2`: superclass @9 primeiro; se resultado consome ação, mantém retorno. Senão exige stack.getItem()==ACItemRegistry.ACID_BUCKET.get @23–34 e isAlive @38–41. Solicita som volume/pitch 1/1 @51, getBucketItemStack @55, saveToBucketTag @63, ItemUtils.createFilledResult(original,player,filled,false) @71 e setItemInHand @80. Servidor solicita FILLED_BUCKET @102; discard @106 após ramo de lado; sidedSuccess @116. Falha retorna resultado ancestral. Não é Bucketable.bucketMobPickup(WATER_BUCKET), não existe teste próprio de owner; não confundir aceitação de inventário com retorno de consumo. getBucketItemStack Code `eb5b5bf4c6c019141fa43538f7e2d7d55274520cc2f21c2f1991f3a4ad423d2e` cria RADGILL_BUCKET e copia nome quando existente.

**Estado:** defineSynchedData inicializa FROM_BUCKET=false; setter Code `90c9e4c70ca029d7c5824e305e96457806d763fae3598c844e3a39466d0f63c6` grava flag. addAdditionalSaveData Code `a4abd2217380f64af15f73a8a1c19fcaed0f155dfeb927db627c0b02e64701f8` chama super e grava FromBucket boolean; read Code `6c59b4003bdf0fcbeca61e76ab5df3fc13b0a716a612e5405cd5569ab6839b67` chama super e restaura flag. saveToBucketTag Code `2e4f8a3ebf625b316b507c68a6547e84cf927d5caaea97e176a5f2e051ebf809` salva nome, additional data em FishBucketTag, ACCompat.setTag @55. loadFromBucketTag Code `fe9a99c0ae635d93c3e868c2a454607f2c494f595c4d3904a6a4a3ff4903de2a` restaura se contém FishBucketTag; independentemente do ramo, setAirSupply(2000) @35. O caller ModFishBucketItem marca FromBucket true após load. requiresCustomPersistence retorna super OR fromBucket; removeWhenFarAway retorna !fromBucket AND !hasCustomName. Não equivale a imortalidade ou owner/caster. Estado próprio não prova persistência de toda a árvore ancestral.

**Respiração:** isInBreathableFluid = ACCompat.isInWaterOrBubble OR isInAcid; isInAcid Code `084a916c4c627875e6aa36c5e0d8632661ebd37feff84efb9aa045e4384d7082` testa ACFluids.acidHeight(entity)>0. handleAirSupply Code `bc58e0fd3307342cb99e64caf1539285fb240b5d7351884cf78ea4bc7d5bffdc`: vivo e fora de fluido respirável decrementa argumento de air em 1, se valor chega a -20, repõe 0 e solicita hurt(dryOut,2F), retorno ignorado; demais condições repõem 500. 2000 é valor de carga após soltura, não duração garantida da respiração; chamadas do ancestral e mudanças de meio importam. DryOut é dano ao peixe, não dano ofensivo do item.

**Fluido:** ACFluidRegistry class SHA `2bc0e0b11c397ddc5d1b512c87f1263eefdf43838b93944221ef1cf79c4b3ff5`, literal acid @25/41; ACID_FLUID_TYPE @35 e ACID_FLUID_SOURCE @51. Factory lambda$static$0 Code `01374e14a51959098f7ae7c881f8595504d4572c07e76f7792590dd8ee49afe7` declara AcidFluidType, lightLevel=5, density=1024, viscosity=1024, pathType LAVA, adjacentPathType DANGER_OTHER, sons BUCKET_EMPTY/ACID_UNSUBMERGE e BUCKET_FILL/ACID_SUBMERGE. Esses parâmetros não provam dano, propagação, vaporização ou comportamento efetivo de fluido. Source factory lambda$static$1 Code `dda0f26cc1c17ca9188edfa45a1065e37051d3dd613e780cf3622b0070b7fdf5` cria BaseFlowingFluid.Source com acidProperties. [Registro de itens](../systems/item-registry.md) confirma ACID_BUCKET factory $54 e setup RADGILL_BUCKET @225 para FluidContainerDispenseItemBehavior; reusar contrato do behavior compartilhado da ficha Gossamer, não transferir automaticamente os efeitos de água.

**Recursos:** resists_acid SHA `f75a16a98bde7d1a866a145def22e4f147caa7710607eeb2cf1e25ac0a2a5a17` e resists_radiation SHA `1bb63c275f31f6744c071cda8ced3e1225401c5aa1dff2ea7fa3c7949e46a6c4` incluem alexscaves:radgill; consumidor e tag resolvida ainda não verificados. Loot de morte radgill.json SHA `38b0d365ad5d5e4bfa1d22481d1ea1e875ecfdff83f15c111cfd5ca61de12fba` um roll, item radgill e furnace_smelt condicionado a entidade em fogo; não recompensa por captura/soltura. 12 recursos literais no recorte, não universo de datapacks.

### Schema 3 preparado

Pin adicional do classfile RadgillEntity e ACFluidRegistry. Projeção dos corpos próprios de AcidFluidType, acidProperties e factories do fluido, ACFluids.acidHeight, factory ACID_BUCKET, ACPlatform.bucketItem e bridges de NBT/componentes de ACCompat. Ausência de métodos nomeados ou excesso de orçamento falha fechado; não presume comportamento por nome. Nova execução ainda pendente. `NOT_CERTIFIED / NO_MUTATION / NOT_TESTED`.
