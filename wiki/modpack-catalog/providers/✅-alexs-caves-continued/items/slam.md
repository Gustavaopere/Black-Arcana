# Slam

**Contrato estático:** ✅ `CERTIFIED_STATIC_7_AXES / STATIC_TECHNICAL_CATALOG_ONLY` (candidato à CI e merge), produtor individual de efeito ao consumir. `mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; perk_certification=NOT_CERTIFIED; NO_MUTATION`. Provider OPEN; zero novas raízes.

**Autoridade:** Alex's Caves Continued (alexscaves) 1.0.10, Minecraft 1.21.1 / NeoForge / Java 21; modlist sibling #19. Publisher `alexscaves-1.0.10-neoforge+1.21.1.jar`, SHA-1 `6960b299a39a039ac8a5eb9b07be4ad0e3e0a570`, SHA-256 `36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c32e9f2e95bffae0e7c`. [Replay](https://github.com/Gustavaopere/Black-Arcana/actions/runs/45748227744/job/139669398914), HEAD `247a4c7adec94b3c99a28fd1aadb668b07dc3ef3`, dois relatórios byte-idênticos de 156.541 bytes, SHA-256 `2bd27341d274f749e8c80b0a0e77e6f37571a92545293d910e7b47deb1cdb945`. [Dossiê](../EXACT-QUARRY-RADIANT-FOOD-1.0.10.md). Sem novo dump instalado ou configuração efetiva.

## Identidade e descrição funcional

`alexscaves:slam`; owner `RadiationRemovingFoodItem`; factory `ACItemRegistry.lambda$static$65`, Code SHA-256 `a2ed034a1d56a99a005cfae5480389ac42ac12aaff2b62885fa0f41b1217211e`. [Registro](../systems/item-registry.md). Alimento que solicita recuperação de vida condicionada à irradiação. Descrição interpretativa do binário.

## Perfil e ativação

A factory usa ACFoodBuilder.food(Properties, ACFoods.SLAM); N=4, m=0.5. meat; DAMAGE_BOOST (Strength) 400 ticks, p=1 nominal. use, getUseAnimation e sons delegam caminho normal (EAT para animação). Tempo padrão nominal 32 ticks pela referência FoodProperties. [ACFoods](../systems/foods.md) e [Food Builder](../systems/food-builder.md) têm contratos estáticos próprios; meat/sound não chegam ao builder de FoodProperties; som explícito é do owner quando aplicável. Sem bowl declarado. Quantidade consumida, autoridade de lado, aceite efetivo de efeitos, cancelamento e conversões de recipiente pertencem ao caminho herdado, não verificados fisicamente.

## Recuperação de vida e Irradiated

finishUsingItem(ItemStack,Level,LivingEntity) lê IRRADIATED via ACCompat.effect e getEffect @15, propriedades ACCompat.food @22. Se qualquer um nulo, delega Item.finishUsingItem. Se presentes, calcula min(maxHealth, health + ceil(nutrition×1.5F+1F)), float no produto e soma antes do ceil double; conversão f2d/d2f e Math.min(float,float). Solicita setHealth @70 **antes** de Item.finishUsingItem @77. Recuperação nominal com N=4: +7 HP, limitada à vida máxima; sem leitura de amplifier/duração, sem removeEffect, sem chamada heal. Não há guarda explícita de lado nesse corpo. Não assumir cura de irradiação, execução em vítima remota ou recepção efetiva. [Irradiated](../effects/irradiated.md) documenta cancelamento de LivingHealEvent em não resistentes; setHealth não é a chamada heal aqui, não certifica todos os hooks/eventos externos. O efeito nativo permanece sujeito ao seu próprio lifecycle.

## Integração e pendências

Target é consumidor LivingEntity. Sem projétil, dano, AOE, LOS, mana, cooldown ou XP próprios demonstrados. Não duplicar setHealth, não reexecutar finishUsingItem, não transformar recuperação em remoção/amplifier de status. Verificar engine, alteração de componentes, limites e autoridade do consumo, emissão de eventos, coexistência com efeitos, cancelamento e Mastery. Perks de recuperação/nutrição são apenas conceituais; NO_MUTATION. Advancement eat_radiation_foods declara os três IDs em critérios consume_item; não é prova de cura ou pagamento de Mastery.

## Aquisição declarativa

`data/alexscaves/recipe/slam.json` SHA-256 `7b175ec118b769b550dc8c509068e278c93afa4b31f6961df20f7b60e13f4956`. alexscaves:sulfur_dust, alexscaves:sulfur_dust, minecraft:porkchop, minecraft:bone_meal Resultado count=1. Não garante aquisição no modpack.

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

[Prova nativa](https://github.com/Gustavaopere/Black-Arcana/actions/runs/45796533259/job/139828495853), HEAD `9c16b9c73452706148f666156a815b75696311de`, dois relatórios 765.144 bytes SHA-256 `6c8e0c98af51b60fe40d3bd0b326fb909525f1780b2086740748e158b6bd20ea`; [referência vanilla](https://github.com/Gustavaopere/Black-Arcana/actions/runs/45796533259/job/139828496659), 149.285 bytes SHA `41e941487c560cc8deb700af7952801d31731c83986e56770c13f29d0dea8e67`. [Dossiê](../EXACT-FOOD-IDENTITY-KEYBIND-CLOSURE-1.0.10.md). 1555 classfiles, Fieldref exato e valores JSON; sem inferência de tags transitivas ou modpack transformado. Este checkpoint histórico permaneceu parcial.

ACCompat.food Code `49c3062c4a6ee9829b530154697caa1dd8dc98766d46b57c24b5f08d61a3ab0c` lê DataComponents.FOOD diretamente da stack @4, não lê LivingEntity. nutrition Code `38bea96f4f8b84f6c701adb5a85836930a6c46a57dd3e9885192ee4d55422781` chama nutrition() @1. Referência vanilla setHealth(F)V Code `e34add7af630cfd86f0b5d3f20d4cf9f3100f0d95568e030c434876a3faa3e43`: clamp 0..maxHealth @13, escrita SynchedEntityData @19; sem chamada heal ou gate vida>0. heal tem gate vida>0 separado. Não estender essa prova a patches externos. SLAM: censo Fieldref localiza inicializador e aba criativa; nenhuma outra referência direta ao campo encontrada no recorte (não exclui consumers genéricos). ACFoods perfil selado: N4, m bits 3f000000, DAMAGE_BOOST 400t p bits 3f800000, supplier Code `67122e697b0510ed6998ce9b2ae8e9a86ad10a93f2f3afc4134c2583a3e40c93`. Recorte encontra recipe/slam.json e loot/tags por valores, condições e referências transitivas pendentes.

## Reconciliação de fronteiras distribuídas

Fronteira de consumo distribuída: [EXACT-FOOD-STATUS-SETTLEMENT-21.1.250](../EXACT-FOOD-STATUS-SETTLEMENT-21.1.250.md). LivingEntity.completeUsingItem (Code `9f4d4e894cc5c99d6b4a371927155f8c3121cf22f3ceba886a2a095d6dd1b1ba`) verifica mão/estado de uso, copia @75, chama finishUsingItem @94 e somente depois onItemUseFinish @97; se retorno difere, setItemInHand @112, stop @116. Portanto pedido de vida pode anteceder evento Finish, sem prova de transação atômica ou rollback. Player.eat (Code `25bdfd4dbbec87b9808405d5d3f99cefaa652060659076bae301ad026d7eee94`) chama FoodData.eat @5, stats @19, critério @80, LivingEntity.eat @87 e trata usingConvertsTo. LivingEntity.eat (Code `98feaac982f2135f5f25ce1e3ed245f2c76d9e14909a0634f93d675df1b7c585`) chama addEatEffect @53 e consume @59, além de som/game event; ItemStack.consume (Code `c43042f210a955b1d190873e3a0472ece115939bbcbf5eb94bdad5f37b59f8cb`) reduz stack salvo materiais infinitos. addEatEffect (Code `ae98757e8b6d7b824801569c0c07fb499d415baf124a38f12b46c1a25fb20dec`) avalia probabilidade no servidor, copia instância e solicita addEffect; evento de aplicabilidade pode vetar. IItemStackExtension.getFoodProperties encaminha entidade ao IItemExtension; ACCompat.food no item auditado lê FOOD diretamente, logo extensões e leitura própria não devem ser equiparadas. Advancement eat_radiation_foods contém critérios dos três alimentos (SHA-256 `65354ae00dc1f3892bb40cd45b773e7c47099b08c946532496ee52b4f16727e1`); critério não é recibo de cura ou de Mastery.

ACFoods N=4, m=0.5F: saturação nominal 4; DAMAGE_BOOST duração 400 ticks, amplifier default 0, probabilidade declarada 1; pedido adicional +7 HP. Probabilidade declarada não elimina veto de aplicabilidade. Duração do status não é duração do ato de comer.

Evidência compartilhada: [matriz de reconciliação](../EXACT-CATALOG-INHERITED-BOUNDARIES-1.0.10.md). Neste checkpoint histórico não houve promoção por herança isolada. O fechamento estático individual candidato decorre do censo causal por identidade documentado a seguir; NO_MUTATION e NOT_TESTED permanecem.


## Resultado do censo causal — #1240

[Run 45903382213/job 140194260474](https://github.com/Gustavaopere/Black-Arcana/actions/runs/45903382213/job/140194260474): sete checks e dois relatórios byte-idênticos de 227.057 bytes SHA-256 `9708b284726f23dded9e4ad5268296f5ae437bd7aa115ea1bf62e7bc0abdd7a2`, 1.563 JSONs. [Dossiê](../EXACT-BLOCK-RESOURCE-ATTRIBUTION-1.0.10.md) · [Selo por ID](../EXACT-BLOCK-RESOURCE-ATTRIBUTION-SEAL-1.0.10.json).

Censo Fieldref anterior: dois sites exclusivos, ACItemRegistry.<clinit> putstatic @1389 e ACCreativeTabRegistry.lambda$static$10 getstatic @256. Sem callback independente por identidade: usa os seis corpos auditados de RadiationRemovingFoodItem. `Item.Properties` não fixa cap específico na factory, default nominal 64 pelo [referencial distribuído](../EXACT-ITEM-ENTITY-DEFAULTS-21.1.250.md). Dois efeitos separados: pedido de +7 HP se irradiado e adição declarativa de DAMAGE_BOOST (amp0, 400 ticks, p=1), a aplicação de status pelo pipeline referencial pode ser vetada. Não multiplicar dano da arma no callback do alimento; o status pertence à engine. Receita, loot toxic_ruins, critérios consume_item e tag minecraft:meat foram atribuídos a esta identidade. Não inferir loot final, dano do status em runtime transformado nem autorização de mutação.

**Fieldrefs do registry neste recorte:**

| Owner/método | Offset | Opcode | Code SHA-256 |
|---|---:|---|---|
| `ACItemRegistry.<clinit>` | 1389 | `putstatic` | `bb73db4c0f1d1c84abdf5ab1c07defd24db79e5e8c754b8c9f9ec8481a84a84a` |
| `ACCreativeTabRegistry.lambda$static$10` | 256 | `getstatic` | `4a6ee5775221aa148147d7baedc4aa322f92ac71ff99476dccb039250004171e` |

**Atribuição completa de referências literais/possíveis tags no recorte data/:**

| Recurso | Caminho JSON / relação | SHA-256 |
|---|---|---|
| `data/alexscaves/advancement/alexscaves/eat_radiation_foods.json` | `["criteria","slam","conditions","item","items",0]` · DIRECT_ID_REGISTRY_CONTEXT_REQUIRED | `65354ae00dc1f3892bb40cd45b773e7c47099b08c946532496ee52b4f16727e1` |
| `data/alexscaves/advancement/alexscaves/eat_radiation_foods.json` | `["display","icon","id"]` · DIRECT_ID_REGISTRY_CONTEXT_REQUIRED | `65354ae00dc1f3892bb40cd45b773e7c47099b08c946532496ee52b4f16727e1` |
| `data/alexscaves/loot_table/chests/toxic_ruins.json` | `["pools",0,"entries",3,"name"]` · DIRECT_ID_REGISTRY_CONTEXT_REQUIRED | `2bb1a858fc213060eb83765487b0f91093c81b7d53b7913364b1265571d3ffe3` |
| `data/alexscaves/recipe/slam.json` | `["result","id"]` · DIRECT_ID_REGISTRY_CONTEXT_REQUIRED | `7b175ec118b769b550dc8c509068e278c93afa4b31f6961df20f7b60e13f4956` |
| `data/minecraft/tags/item/meat.json` | `["values",3]` · DIRECT_ID_REGISTRY_CONTEXT_REQUIRED | `139179de8b4b7b9ba3ca67eea074e200adece9575f7cc6186f7895dc7cad5dd1` |

**Fechamento estático candidato:** identidade, comportamento próprio, parâmetros, target consumidor, custos, fronteiras de integração e validação reunidos; campo de evidência individual no ledger. A execução transformada, configurações, aceite físico e mutação permanecem não verificados. `NO_MUTATION / fail-closed`; não duplicar efeitos/consumo/XP.
