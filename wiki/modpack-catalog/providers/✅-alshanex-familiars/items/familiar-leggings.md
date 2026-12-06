# Familiar Leggings

**✅ Contrato técnico estático individual · Alshanex 5.1.**

## Identidade e ativação

`alshanex_familiars:familiar_leggings`; ItemRegistry.<clinit> @1193, factory `lambda$static$45()Lnet/alshanex/alshanex_familiars/item/armor/FamiliarArmorItem;`, code SHA-256 `1098efb914a17e7fec5ad3226e64429c260ff3fa6e6a25e37ec8f04f1716e078`. Factory instancia FamiliarArmorItem com holder FAMILIAR_ARMOR_MATERIAL, ArmorItem.Type.LEGGINGS e AttributeContainer. Slot LEGS; não é Curio nem cast. Publisher pinado no [dossiê](../EXACT-5.1-NATIVE-ITEM-CONSUMERS.md).

## Parâmetros e consumidor

Defesa 6 (ARMOR ADD_VALUE); ARMOR_TOUGHNESS 0; material knockbackResistance 0 (não cria modificador positivo), enchantability 20; repair ingredient vazio no material. MAX_MANA +125 ADD_VALUE para o portador. A factory não define durabilidade própria explicitamente; não inferir durabilidade final ou reparação além do material. `FamiliarLinkedArmorItem.<init>` armazena supplier memoizado; `getDefaultAttributeModifiers` retorna ItemAttributeModifiers. `lambda$new$0` usa ArmorMaterial.getDefense(type), toughness, EquipmentSlotGroup.bySlot(type.getSlot), ids de slot e AttributeContainer.createModifier(slot name) @183–200. Consumo de mana por cast continua no Iron's, sem débito próprio desta peça. Sem alvo inimigo, raio ou projétil: atributo do portador no slot correspondente.

`FamiliarArmorItem.initializeSpellContainer` restringe criação a CHESTPLATE; esta peça não cria slot de magia nessa rotina.

## Aquisição e integração

Recipe stock `data/alshanex_familiars/recipe/familiar_leggings.json`, SHA-256 `cc01cefafc056bc022b9b240e066ab047100265a5ed571d610df507e4f91c4c8`, smithing_transform: template `alshanex_familiars:crystal_berry`, base `irons_spellbooks:wizard_leggings`, addition `irons_spellbooks:arcane_essence`, saída 1. Set completo participa de [sobrevivência](../systems/familiologist-familiar-survival.md) e [compartilhamento de atributos](../systems/familiologist-attribute-sharing.md); a peça isolada não concede automaticamente os efeitos do conjunto. Não duplicar bônus de mana ou registrar equip como cast/Mastery. Nenhum hook homologado.

## Validação

[Run 47596409251 / job 145914310754](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47596409251/job/145914310754), success; material, factory, recipe e construção de modificadores SHA-exatos, com localizadores no dossiê. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `provider_universe_closed=false`.
