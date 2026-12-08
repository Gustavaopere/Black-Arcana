# Familiar Boots

**✅ Contrato técnico estático individual · Alshanex 5.1.**

## Identidade e ativação

`alshanex_familiars:familiar_boots`; ItemRegistry.<clinit> @1210, factory `lambda$static$46()Lnet/alshanex/alshanex_familiars/item/armor/FamiliarArmorItem;`, code SHA-256 `173a8f5d0b79a161b68955e4018190de55982bb996f5415e0222a52cf69b484a`. Factory instancia FamiliarArmorItem com holder FAMILIAR_ARMOR_MATERIAL, ArmorItem.Type.BOOTS e AttributeContainer. Slot FEET; não é Curio nem cast. Publisher pinado no [dossiê](../EXACT-5.1-NATIVE-ITEM-CONSUMERS.md).

## Parâmetros e consumidor

Defesa 3 (ARMOR ADD_VALUE); ARMOR_TOUGHNESS 0; material knockbackResistance 0 (não cria modificador positivo), enchantability 20; repair ingredient vazio no material. MAX_MANA +125 ADD_VALUE para o portador. A factory não define durabilidade própria explicitamente; não inferir durabilidade final ou reparação além do material. `FamiliarLinkedArmorItem.<init>` armazena supplier memoizado; `getDefaultAttributeModifiers` retorna ItemAttributeModifiers. `lambda$new$0` usa ArmorMaterial.getDefense(type), toughness, EquipmentSlotGroup.bySlot(type.getSlot), ids de slot e AttributeContainer.createModifier(slot name) @183–200. Consumo de mana por cast continua no Iron's, sem débito próprio desta peça. Sem alvo inimigo, raio ou projétil: atributo do portador no slot correspondente.

`FamiliarArmorItem.initializeSpellContainer` restringe criação a CHESTPLATE; esta peça não cria slot de magia nessa rotina.

## Aquisição e integração

Recipe stock `data/alshanex_familiars/recipe/familiar_boots.json`, SHA-256 `dadbd0903e514e059239a07f410edf45e82ef288203e7c93aa64f1eb2d47dfd1`, smithing_transform: template `alshanex_familiars:crystal_berry`, base `irons_spellbooks:wizard_boots`, addition `irons_spellbooks:arcane_essence`, saída 1. Set completo participa de [sobrevivência](../systems/familiologist-familiar-survival.md) e [compartilhamento de atributos](../systems/familiologist-attribute-sharing.md); a peça isolada não concede automaticamente os efeitos do conjunto. Não duplicar bônus de mana ou registrar equip como cast/Mastery. Nenhum hook homologado.

## Validação

[Run 47596409251 / job 145914310754](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47596409251/job/145914310754), success; material, factory, recipe e construção de modificadores SHA-exatos, com localizadores no dossiê. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `provider_universe_closed=false`.
