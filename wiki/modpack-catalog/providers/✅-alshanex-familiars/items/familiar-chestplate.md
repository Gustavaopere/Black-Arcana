# Familiar Chestplate

**✅ Contrato técnico estático individual · Alshanex 5.1.**

## Identidade e ativação

`alshanex_familiars:familiar_chestplate`; ItemRegistry.<clinit> @1176, factory `lambda$static$44()Lnet/alshanex/alshanex_familiars/item/armor/FamiliarArmorItem;`, code SHA-256 `82254c608cfb3cd7490f1d3ceae45af439c0bc42b6217fb51044a1418783d792`. Factory instancia FamiliarArmorItem com holder FAMILIAR_ARMOR_MATERIAL, ArmorItem.Type.CHESTPLATE e AttributeContainer. Slot CHEST; não é Curio nem cast. Publisher pinado no [dossiê](../EXACT-5.1-NATIVE-ITEM-CONSUMERS.md).

## Parâmetros e consumidor

Defesa 8 (ARMOR ADD_VALUE); ARMOR_TOUGHNESS 0; material knockbackResistance 0 (não cria modificador positivo), enchantability 20; repair ingredient vazio no material. MAX_MANA +125 ADD_VALUE para o portador. A factory não define durabilidade própria explicitamente; não inferir durabilidade final ou reparação além do material. `FamiliarLinkedArmorItem.<init>` armazena supplier memoizado; `getDefaultAttributeModifiers` retorna ItemAttributeModifiers. `lambda$new$0` usa ArmorMaterial.getDefense(type), toughness, EquipmentSlotGroup.bySlot(type.getSlot), ids de slot e AttributeContainer.createModifier(slot name) @183–200. Consumo de mana por cast continua no Iron's, sem débito próprio desta peça. Sem alvo inimigo, raio ou projétil: atributo do portador no slot correspondente.

`FamiliarArmorItem.initializeSpellContainer(ItemStack)V` exige stack não nula, ArmorItem CHESTPLATE e ausência de container; cria ISpellContainer.create(1,true,true) @39–42, grava SPELL_CONTAINER @47–51. A receita já fornece `data:[]`, `maxSpells:1`, `mustEquip:true`, `spellWheel:true`. Não é magia inata, nem autorização para cast gratuito.

## Aquisição e integração

Recipe stock `data/alshanex_familiars/recipe/familiar_chestplate.json`, SHA-256 `a5fa2dab2b48ca57efd50fb1a77b7226f0e0b83c6cfa05eb960cbfc1c94b3657`, smithing_transform: template `alshanex_familiars:crystal_berry`, base `irons_spellbooks:wizard_chestplate`, addition `irons_spellbooks:arcane_essence`, saída 1. Set completo participa de [sobrevivência](../systems/familiologist-familiar-survival.md) e [compartilhamento de atributos](../systems/familiologist-attribute-sharing.md); a peça isolada não concede automaticamente os efeitos do conjunto. Não duplicar bônus de mana ou registrar equip como cast/Mastery. Nenhum hook homologado.

## Validação

[Run 47596409251 / job 145914310754](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47596409251/job/145914310754), success; material, factory, recipe e construção de modificadores SHA-exatos, com localizadores no dossiê. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `provider_universe_closed=false`.
