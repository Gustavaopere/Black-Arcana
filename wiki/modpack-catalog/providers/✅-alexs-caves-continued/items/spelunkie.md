# Spelunkie

**Contrato estático:** ✅ `CERTIFIED_STATIC_7_AXES / STATIC_TECHNICAL_CATALOG_ONLY` (candidato à CI e merge). `mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; perk_certification=NOT_CERTIFIED; NO_MUTATION`. Sem nova raiz semântica. Os estados parciais abaixo são checkpoints históricos, superados pela seção de fechamento causal.

**Autoridade:** Alex's Caves Continued (alexscaves) 1.0.10, Minecraft 1.21.1 / NeoForge / Java 21; modlist sibling #19. Publisher `alexscaves-1.0.10-neoforge+1.21.1.jar`, SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`, SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c32e9f2e95bffae0e7c`. [Replay](https://github.com/Gustavaopere/Black-Arcana/actions/runs/45748227744/job/139669398914), HEAD `247a4c7adec94b3c99a28fd1aadb668b07dc3ef3`, dois relatórios byte-idênticos de 156.541 bytes, SHA-256 `2bd27341d274f749e8c80b0a0e77e6f37571a92545293d910e7b47deb1cdb945`. [Dossiê](../EXACT-QUARRY-RADIANT-FOOD-1.0.10.md). Sem novo dump instalado ou configuração efetiva.

## Identidade e descrição funcional

`alexscaves:spelunkie`; owner `RadiationRemovingFoodItem`; factory `ACItemRegistry.lambda$static$64`, Code SHA-256 `1ee7980eccd745100779b6563c43ddf9cb8c0f8184a61b2d52b8c7bee1f6a338`. [Registro](../systems/item-registry.md). Alimento que solicita recuperação de vida condicionada à irradiação. Descrição interpretativa do binário.

## Perfil e ativação

A factory usa ACFoodBuilder.food(Properties, ACFoods.SPELUNKIE); N=2, m=0.1. fast; sem efeito declarado pelo builder. use e sons delegam caminho normal, animação EAT. Tempo nominal 16 ticks pela referência FoodProperties. [ACFoods](../systems/foods.md) e [Food Builder](../systems/food-builder.md) têm contratos estáticos próprios; meat/sound não chegam ao builder de FoodProperties; som explícito é do owner quando aplicável. Sem bowl declarado. Quantidade consumida, autoridade de lado, aceite efetivo de efeitos, cancelamento e conversões de recipiente pertencem ao caminho herdado, não verificados fisicamente.

## Recuperação de vida e Irradiated

finishUsingItem(ItemStack,Level,LivingEntity) lê IRRADIATED via ACCompat.effect e getEffect @15, propriedades ACCompat.food @22. Se qualquer um nulo, delega Item.finishUsingItem. Se presentes, calcula min(maxHealth, health + ceil(nutrition×1.5F+1F)), float no produto e soma antes do ceil double; conversão f2d/d2f e Math.min(float,float). Solicita setHealth @70 **antes** de Item.finishUsingItem @77. Recuperação nominal com N=2: +4 HP, limitada à vida máxima; sem leitura de amplifier/duração, sem removeEffect, sem chamada heal. Não há guarda explícita de lado nesse corpo. Não assumir cura de irradiação, execução em vítima remota ou recepção efetiva. [Irradiated](../effects/irradiated.md) documenta cancelamento de LivingHealEvent em não resistentes; setHealth não é a chamada heal aqui, não certifica todos os hooks/eventos externos. O efeito nativo permanece sujeito ao seu próprio lifecycle.

## Integração e pendências

Target é consumidor LivingEntity. Sem projétil, dano, AOE, LOS, mana, cooldown ou XP próprios demonstrados. Não duplicar setHealth, não reexecutar finishUsingItem, não transformar recuperação em remoção/amplifier de status. Verificar engine, alteração de componentes, limites e autoridade do consumo, emissão de eventos, coexistência com efeitos, cancelamento e Mastery. Perks de recuperação/nutrição são apenas conceituais; NO_MUTATION. Advancement eat_radiation_foods declara os três IDs em critérios consume_item; não é prova de cura ou pagamento de Mastery.

## Aquisição declarativa

`data/alexscaves/recipe/spelunkie.json` SHA-256 `8761dd34f821ab4be7053432b242b7e2658ff7435cb1151f945269ec370f6773`. alexscaves:sulfur_dust, minecraft:sugar, minecraft:sugar Resultado count=2. Não garante aquisição no modpack.

## Localizadores de evidência

Classfile SHA-256 `589f2f1732b353a52aed025d20b29d0f4e8234e58c4cb0fe9072df6a5d975dc4`.

| Método e descritor | Instruções | Code SHA-256 |
|---|---:|---|
| `<init>(Lnet/minecraft/world/item/Item$Properties;)V` | 4 | `405f81f0b51683db4ab14a729fb164a2c889439967d0bfe6248ebe8183a4873d` |
| `finishUsingItem(Lnet/minecraft/world/item/ItemStack;Lnet/minecraft/world/level/Level;Lnet/minecraft/world/entity/LivingEntity;)Lnet/minecraft/world/item/ItemStack;` | 41 | `550d0a5d6b4b79d401fbde187bc6e83f1467035d88784d44135bce79f6d9ec50` |
| `use(Lnet/minecraft/world/level/Level;Lnet/minecraft/world/entity/player/Player;Lnet/minecraft/world/InteractionHand;)Lnet/minecraft/world/InteractionResultHolder;` | 15 | `810904916f3dd43bc1974ab9e157520d1923b9409611687cd3cf7b1f5ad80568` |
| `getUseAnimation(Lnet/minecraft/world/item/ItemStack;)Lnet/minecraft/world/item/UseAnim;` | 8 | `e53be8f21a6e791b319aa27e1a766f828f2a1d7df5c867ec27c4b98d061b054d` |
| `getDrinkingSound()Lnet/minecraft/sounds/SoundEvent;` | 9 | `36a176cc7735c7e2fcb124863d65acf689fb87ec524794370353d877db61304c` |
| `getEatingSound()Lnet/minecraft/sounds/SoundEvent;` | 9 | `01180b25ba8578fc01fdab577670421cbb36a035fabcba9c0a24f9144e71aab5` |

## Evidência complementar — #1235

[Prova nativa](https://github.com/Gustavaopere/Black-Arcana/actions/runs/45796533259/job/139828495853), HEAD `9c16b9c73452706148f666156a815b75696311de`, dois relatórios 765.144 bytes SHA-256 `6c8e0c98af51b60fe40d3bd0b326fb909525f1780b2086740748e158b6bd20ea`; [referência vanilla](https://github.com/Gustavaopere/Black-Arcana/actions/runs/45796533259/job/139828496659), 149.285 bytes SHA `41e941487c560cc8deb700af7952801d31731c83986e56770c13f29d0dea8e67`. [Dossiê](../EXACT-FOOD-IDENTITY-KEYBIND-CLOSURE-1.0.10.md). 1555 classfiles, Fieldref exato e valores JSON; sem inferência de tags transitivas ou modpack transformado. Permanece parcial.

ACCompat.food Code `49c3062c4a6ee9829b530154697caa1dd8dc98766d46b57c24b5f08d61a3ab0c` lê DataComponents.FOOD diretamente da stack @4, não lê LivingEntity. nutrition Code `38bea96f4f8b84f6c701adb5a85836930a6c46a57dd3e9885192ee4d55422781` chama nutrition() @1. Referência vanilla setHealth(F)V Code `e34add7af630cfd86f0b5d3f20d4cf9f3100f0d95568e030c434876a3faa3e43`: clamp 0..maxHealth @13, escrita SynchedEntityData @19; sem chamada heal ou gate vida>0. heal tem gate vida>0 separado. Não estender essa prova a patches externos. Spelunkie: GammaroachEntity.mobInteract Code `23ba92bcf6a861083d2e30e080133bc5f2a966d8e246cd48bb5363754b772252` verifica retorno herdado, item SPELUNKIE @34, lado/target/estado fed @44–62, shrink(1) se !instabuild @78, setFed(true) @83, setLastHurtByMob e setTarget @88/93, broadcast evento 49 @103, SUCCESS. handleEntityEvent Code `da80bb889a66f31ea3c0169f390aa46010005f2f211aa89b5b08136c6ff1e29c` evento 49 produz oito partículas do item; não é dano. Lifecycle fed e condições exatas por lado/target ainda pendentes; não duplicar alimentação, status ou custo.

## Reconciliação de fronteiras distribuídas

Fronteira de consumo distribuída: [EXACT-FOOD-STATUS-SETTLEMENT-21.1.250](../EXACT-FOOD-STATUS-SETTLEMENT-21.1.250.md). LivingEntity.completeUsingItem (Code `9f4d4e894cc5c99d6b4a371927155f8c3121cf22f3ceba886a2a095d6dd1b1ba`) verifica mão/estado de uso, copia @75, chama finishUsingItem @94 e somente depois onItemUseFinish @97; se retorno difere, setItemInHand @112, stop @116. Portanto pedido de vida pode anteceder evento Finish, sem prova de transação atômica ou rollback. Player.eat (Code `25bdfd4dbbec87b9808405d5d3f99cefaa652060659076bae301ad026d7eee94`) chama FoodData.eat @5, stats @19, critério @80, LivingEntity.eat @87 e trata usingConvertsTo. LivingEntity.eat (Code `98feaac982f2135f5f25ce1e3ed245f2c76d9e14909a0634f93d675df1b7c585`) chama addEatEffect @53 e consume @59, além de som/game event; ItemStack.consume (Code `c43042f210a955b1d190873e3a0472ece115939bbcbf5eb94bdad5f37b59f8cb`) reduz stack salvo materiais infinitos. addEatEffect (Code `ae98757e8b6d7b824801569c0c07fb499d415baf124a38f12b46c1a25fb20dec`) avalia probabilidade no servidor, copia instância e solicita addEffect; evento de aplicabilidade pode vetar. IItemStackExtension.getFoodProperties encaminha entidade ao IItemExtension; ACCompat.food no item auditado lê FOOD diretamente, logo extensões e leitura própria não devem ser equiparadas. Advancement eat_radiation_foods contém critérios dos três alimentos (SHA-256 `65354ae00dc1f3892bb40cd45b773e7c47099b08c946532496ee52b4f16727e1`); critério não é recibo de cura ou de Mastery.

ACFoods N=2, m=0.1F: saturação nominal 0.4 antes de clamps/float; fast e pedido adicional +4 HP. Ramo de alimentar Gammaroach por mobInteract, já auditado acima, não é finishUsingItem do jogador. Não aplicar cura do alimento automaticamente ao mob nem debitar duas vezes.

Evidência compartilhada: [matriz de reconciliação](../EXACT-CATALOG-INHERITED-BOUNDARIES-1.0.10.md). Mantidos NOT_CERTIFIED, NO_MUTATION e NOT_TESTED; nenhuma promoção por herança isolada.


## Resultado do censo causal — #1240

[Run 45903382213/job 140194260474](https://github.com/Gustavaopere/Black-Arcana/actions/runs/45903382213/job/140194260474): sete checks e dois relatórios byte-idênticos de 227.057 bytes SHA-256 `9708b284726f23dded9e4ad5268296f5ae437bd7aa115ea1bf62e7bc0abdd7a2`, 1.563 JSONs. [Dossiê](../EXACT-BLOCK-RESOURCE-ATTRIBUTION-1.0.10.md) · [Selo por ID](../EXACT-BLOCK-RESOURCE-ATTRIBUTION-SEAL-1.0.10.json).

Censo de recursos identifica receita, loot toxic_ruins e o advancement feed_gammaroach. **Correção do gate de alimentação:** GammaroachEntity.mobInteract @44–62 permite o ramo quando (!client && getTarget()==player) OU !isFed(), após item exato e resultado ancestral diferente de SUCCESS; não é uma guarda server-only. Se esse ramo passa, débito @78 fora de instabuild, setFed(true) @83, pedidos de limpar last-hurt/target, evento 49 e SUCCESS. O estado fed e suas transições posteriores não foram projetados integralmente; não declarar duração ou docilidade garantida.

**Fieldrefs do registry neste recorte:**

| Owner/método | Offset | Opcode | Code SHA-256 |
|---|---:|---|---|
| `GammaroachEntity.handleEntityEvent` | 10 | `getstatic` | `da80bb889a66f31ea3c0169f390aa46010005f2f211aa89b5b08136c6ff1e29c` |
| `GammaroachEntity.mobInteract` | 23 | `getstatic` | `23ba92bcf6a861083d2e30e080133bc5f2a966d8e246cd48bb5363754b772252` |
| `ACItemRegistry.<clinit>` | 1372 | `putstatic` | `bb73db4c0f1d1c84abdf5ab1c07defd24db79e5e8c754b8c9f9ec8481a84a84a` |
| `ACCreativeTabRegistry.lambda$static$10` | 241 | `getstatic` | `4a6ee5775221aa148147d7baedc4aa322f92ac71ff99476dccb039250004171e` |

**Atribuição completa de referências literais/possíveis tags no recorte data/:**

| Recurso | Caminho JSON / relação | SHA-256 |
|---|---|---|
| `data/alexscaves/advancement/alexscaves/eat_radiation_foods.json` | `["criteria","spelunkie","conditions","item","items",0]` · DIRECT_ID_REGISTRY_CONTEXT_REQUIRED | `65354ae00dc1f3892bb40cd45b773e7c47099b08c946532496ee52b4f16727e1` |
| `data/alexscaves/advancement/alexscaves/feed_gammaroach.json` | `["criteria","interact","conditions","item","items",0]` · DIRECT_ID_REGISTRY_CONTEXT_REQUIRED | `010644892c8853a842bd94febac8533e9ba396d12e9d90c63824fc49105039cc` |
| `data/alexscaves/advancement/alexscaves/feed_gammaroach.json` | `["display","icon","id"]` · DIRECT_ID_REGISTRY_CONTEXT_REQUIRED | `010644892c8853a842bd94febac8533e9ba396d12e9d90c63824fc49105039cc` |
| `data/alexscaves/loot_table/chests/toxic_ruins.json` | `["pools",0,"entries",2,"name"]` · DIRECT_ID_REGISTRY_CONTEXT_REQUIRED | `2bb1a858fc213060eb83765487b0f91093c81b7d53b7913364b1265571d3ffe3` |
| `data/alexscaves/recipe/spelunkie.json` | `["result","id"]` · DIRECT_ID_REGISTRY_CONTEXT_REQUIRED | `8761dd34f821ab4be7053432b242b7e2658ff7435cb1151f945269ec370f6773` |

**Estado:** NOT_CERTIFIED / NO_MUTATION / NOT_TESTED; as lacunas indicadas acima não foram promovidas.

## Complemento causal e lacuna residual — 29/11/2026

[Replay SHA-exato distribuído 21.1.250](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46264111457/job/141350103530), HEAD `0e923570a32fdc2eef74ae90c8217943ae788a85`, success em todos os steps; dois relatórios idênticos de 1.842.358 bytes SHA-256 `42f123241f2552d1cdbcbebdb56bd61e603c4263cea1863a671bb4665c93d5e5`, selo histórico 647.857 bytes reproduzido. [Dossiê](../EXACT-FOOD-STATUS-SETTLEMENT-21.1.250.md). Modlist sibling `95115406c2b8ec3b87b4e67a3be75dd474d31ca9`, #001/#019, sem novo dump físico.

**FED:** defineSynchedData `9ae62007f385090ef677bf0252ed240d02f3fbfecb73a760b3a0f7fbaed45fef` FED=false e SPRAY_COOLDOWN=0; isFed `372394fe0c8c586d449e29fe9d837df1d09ef9ea04110bd2c9bdd20f26606ea2` e setFed `65db67b5da54c0ad5d53c7be1c0a94446b40b5da364f937593b3ec92fef11fa3` leem/gravam SynchedEntityData. mobInteract revalidado com (!client && target==player) OR !fed; limpa last-hurt/target, evento49. Save `83e78c3d22872cc3d00458aa6c484c5dcbdcfed8df64112146ead37b8803325c` e load `a03b1f49e9513ad11f0778971f9a0a0121701a715aa02c9439838bf67499465a` só gravam/leem SprayCooldown após super, não FED. tick `1cdb7abcacf1ff3a99b8c9ea58deae8551d64a5bd46f2d620be657ce63fb706b` não lê FED; decrementa cooldown, spray quando animationTick10. registerGoals `ec12fc865777a11a94dd98db5c74bf76c6f2754fb9b3fd02e61407061dcc2a68` liga IRRADIATED_TARGET via ACCompat.targetSelector a NearestAttackableTargetGoal(20,false,true), MeleeGoal/HurtByTargetGoal separados. Falta censo dos readers/writers de FED e predicado material, não toda IA. LivingEntity.setHealth 21.1.250 `ebabd8215637dd2c0919d345d16b5d57984c5b66f6e68392ea29b13cda358ba6` clamp(0,maxHealth), SynchedEntityData.set, não heal. Cura nominal +4 HP comprovada; não confundir fed com tame. Parcial somente pelo efeito de fed no targeting; NO_MUTATION.

## Fechamento causal — #1275

[Run 46268422717/job 141363571587](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46268422717/job/141363571587), HEAD `7287f6e5561d0f5ad8ed74ac6ac165a43bc85064`, todos os steps success. Dois relatórios idênticos de 1.487.704 bytes SHA-256 `60576ec5ff93f236f94787dc97d0d186df32edbccba84c2a85407cb4cfe4d741`; selos históricos 647.857 e 1.842.358 bytes reproduzidos. [Dossiê](../EXACT-FOOD-STATUS-SETTLEMENT-21.1.250.md). Modlist sibling `95115406c2b8ec3b87b4e67a3be75dd474d31ca9`, #001/#019. Distribuições publisher/NeoForge pinadas, sem novo dump instalado.

**Estado FED e alvo:** censo das 1.555 classes, nove sites tipados restritos a GammaroachEntity: <clinit> @5 IRRADIATED_TARGET e @43 FED; defineSynchedData @18; isFed/setFed @4; mobInteract @59/@83; registerGoals @123; requiresCustomPersistence @15. <clinit> Code `1949969afb088eb47f31fd34d12270c1dee23e0f8ff156b3e157f253f686f425` resolve bootstrap para lambda$static$0(LivingEntity)Z Code `cd660c92bafde194ae3b300cea0bb68263c86fbc56371a511978503254602351`: IRRADIATED via hasEffect @15 e exclusão RaycatEntity @22; não lê FED. ACCompat.targetSelector(Predicate)Predicate Code `f99858239d4e38fd12a7d76d1d7ffce3bd311a43bc78a96befa18329790f7b28` identidade. NearestAttackableTargetGoal usa predicado, intervalo de tentativa nominal 20 (não duração de pacificação), alcance do goal/atributos, sem garantia de alvo futuro. requiresCustomPersistence()Z Code `cc2c5396b7f03ca2334bb7f0d9e44f224e964618043cddd781fd31d149055233`: super OR custom name OR isFed; FED dá condição de persistência contra despawn, não é owner, tame, imunidade a dano ou NBT persistente. Nenhum reset adicional de FED observado no publisher; sem salvar FED, reconstrução da entidade volta ao default nativo. Retaliação e seleção por irradiação continuam disponíveis; limpar alvo no ato não garante docilidade futura. A alimentação é interação independente, não herda os +4 HP da ingestão.

**Conclusão:** comportamento original, limites, custo e fronteiras documentados; ausência de timer próprio e de contrato de domesticação comprovada no recorte. N/A mana, cooldown de cast, projétil, dano/AOE e owner próprios. Não reexecutar efeitos ou contabilizar Mastery por evento 49. `STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / fail-closed / NOT_TESTED`.
