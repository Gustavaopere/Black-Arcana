# equipment-modifier-composition — Apothic Attributes

**Estado:** ✅ contrato técnico estático de fonte.

## 1. Identidade e proveniência

Minecraft 1.21.1 / NeoForge / Java 21; Apothic Attributes 2.10.1, `ApothicAttributes-1.21.1-2.10.1.jar`; SHA-1 físico histórico `6a6b84d09801621df5cc2c8a68f35bd93a6cda0f` (proveniência; não releitura do binário). Subsistema bonus_attribute_modifiers (legado), bonus_stack_attribute_modifiers, registries entity_equipment_slot/entity_slot_group e StackAttributeModifiersEvent experimental. [Proveniência](../EVIDENCE-AND-PROVENANCE.md).

## 2. Ativação e condições

ItemAttributeModifierEvent HIGH: bonusModifiers adiciona componente legado; stackAttrModifierCompat converte e.build() e publica StackAttributeModifiersEvent; se hasChanges, limpa e repovoa vanilla apenas grupos conversíveis. bonusStackModifiers HIGH adiciona componente novo no evento. Ambos handlers HIGH; não presumir ordem relativa além do código/priority. Pode executar no cliente e servidor.

## 3. Efeitos primários e secundários

Novo codec: modifiers list + show_in_tooltip opcional true, alternativa lista; entry type, AttributeModifier MAP_CODEC, slot default ANY. withModifierAdded substitui entradas com mesmo (attribute,id) independente de slot. Event builder add recusa duplicado, replace troca entrada, remove/removeIf/clear; getModifiers view somente leitura; build preserva tooltip. fromVanilla converte via EquipmentSlotCompat e builder default true. hasChanges significa builder criado, não necessariamente alteração material. affixModifiers LOW adiciona modificador zero de alcance base mainhand quando arma tem base AD e não base reach; ElytraItem sem atributo Elytra Flight ganha +1 CHEST (ver ficha). AttributeHelper.modify usa addPermanentModifier se instância existe; três wrappers de operações e ID único, sem guarda server explícita.

## 4. Parâmetros e fórmulas

7 slots vanilla: mainhand, offhand, head, chest, legs, feet, body. 11 grupos: any (todos registrados), any_vanilla (7), mainhand/offhand/head/chest/legs/feet/body (um cada), hand (duas mãos), armor (head,chest,legs,feet). toVanilla(ANY)→ANY, fromVanilla(ANY)→ANY_VANILLA; desconhecido null. EntitySlotGroup.test = HolderSet.contains; VanillaEquipmentSlot.getStacks = List.of(entity.getItemBySlot). Atributos: B=base+Σ ADD_VALUE; C=B+B×Σ ADD_MULTIPLIED_BASE; final clamp host(C×Π(1+ADD_MULTIPLIED_TOTAL)).

## 5. Grafo técnico, targeting e consumidores

ALObjects.Components / BuiltInRegs → StackAttributeModifiers.Entry → ItemAttributeModifierEvent / StackAttributeModifiersEvent → EquipmentSlotCompat → host AttributeInstance. Curios condicional em ficha própria. Comando /apoth add_bonus_modifier <attribute> <op> <value> <slot> exige permissão 2, jogador, atributo/grupo válidos; usa main hand e float, id apothic_attributes:command_generated_ + random int, set componente novo, retorna 0. Não é perk autorizado.

## 6. Autoria, estado e persistência

Ambos componentes persistent + networkSynchronized + cacheEncoding. Registries sync(true). Stack modifiers persistidos no item, não no cast; modificadores permanentes de AttributeHelper no host. Mesmo ID/atributo pode substituir ou ser recusado conforme produtor; não garantir deduplicação de fontes distintas.

## 7. Interoperabilidade e custos

Sem mana/cooldown; comando administrativo e equipamento não são cast. Não executar comandos ou mutar componentes/registries no catálogo. NO_MUTATION; hook NOT_VERIFIED; QA NOT_TESTED. Não implementar mixin, duplicar efeito, alterar settlement ou presumir configuração física. A integração futura exige homologação separada.

## 8. Validação e pendências

Inspeção de fonte fixada em 686361b2c7b0e76bf4158890bb8a2e42ef805622: [ALObjects.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/api/ALObjects.java); [AttributeEvents.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/impl/AttributeEvents.java); [StackAttributeModifiers.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/modifiers/StackAttributeModifiers.java); [StackAttributeModifiersEvent.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/modifiers/StackAttributeModifiersEvent.java); [EquipmentSlotCompat.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/modifiers/EquipmentSlotCompat.java); [EntityEquipmentSlot.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/modifiers/EntityEquipmentSlot.java); [EntitySlotGroup.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/modifiers/EntitySlotGroup.java); [VanillaEquipmentSlot.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/modifiers/VanillaEquipmentSlot.java); [BonusModifierCommand.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/commands/BonusModifierCommand.java); [AttributeHelper.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/api/AttributeHelper.java). Reproduzir com `git show 686361b2c7b0e76bf4158890bb8a2e42ef805622:src/main/java/dev/shadowsoffire/apothic_attributes/api/ALObjects.java` no repositório oficial. Sem confirmação de JAR local, config/datapack efetivo, execução física ou hook externo. Contrato limitado à árvore de fonte e às condições descritas.
