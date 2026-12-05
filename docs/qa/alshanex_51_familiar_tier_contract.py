"""Exact native consumers of the Alshanex 5.1 familiar magic tier recipes."""

from __future__ import annotations

import json
import zipfile

from alexscaves_1010_armor_material_audit import digest, require, unique_pairs
from alshanex_403_archmage_ritual_contract import BASE
from alshanex_403_end_mayhem import IRON_PREFIX, LIB_PREFIX, audit_jar
from alshanex_51_fire_fist import IRONS, LIBRARY, PREFIX, PUBLISHER, SEAL as INVENTORY_SEAL, read_recipe
from alshanex_51_megido import scoped_bytecode

HISTORICAL_TIER_SEAL = INVENTORY_SEAL.with_name('EXACT-4.0.3-REMAINING-RITUALS.json')

ITEM_REGISTRY = 'registry/ItemRegistry'
COMPONENTS = 'registry/ComponentRegistry'
CONSUMABLE = 'util/consumables/FamiliarConsumableComponent'
INTEGRATION = 'util/consumables/FamiliarConsumableIntegration'
SYSTEM = 'util/consumables/FamiliarConsumableSystem'
DATA = SYSTEM + '$ConsumableData'
TYPE = SYSTEM + '$ConsumableType'
FACTORY_DESCRIPTOR = '()Lnet/minecraft/world/item/Item;'
LIMIT_DESCRIPTOR = f'(L{LIB_PREFIX}{DATA};L{LIB_PREFIX}{TYPE};)I'
UPGRADES = {
    'magic_power_tier_2': (1057, 59, 37, 'SPELL_POWER', 2, 'RARE', '328b2a4879e22a6b7a66393a3958e5937ddc617a539a8fe8cf740addc5c67d26'),
    'magic_power_tier_3': (1074, 60, 38, 'SPELL_POWER', 3, 'EPIC', '673bc997e74167cb874959a7ab7f73ea2773a31dd4b4c6e6fbf4b742344561b1'),
    'magic_resist_tier_2': (1108, 62, 40, 'SPELL_RESIST', 2, 'RARE', 'cb6635b9812bfc828d52e474917ce55dd74b0fd28161a5c93e77be8a8daf2d04'),
    'magic_resist_tier_3': (1125, 63, 41, 'SPELL_RESIST', 3, 'EPIC', 'b526e59f225d56a4737745854eda875ce97c6acdf146fec7411b25dc5e09e465'),
}

TIER_CENTERS = {
    name: 'alshanex_familiars:' + name[:-1] + str(upgrade[4] - 1)
    for name, upgrade in UPGRADES.items()
}
TIER_OUTPUTS = {name: {'id': f'alshanex_familiars:{name}'} for name in UPGRADES}
TIER_PRESERVED_INGREDIENTS = {
    name: {'irons_spellbooks:divine_soulshard'}
    for name, upgrade in UPGRADES.items() if upgrade[4] == 3
}

GUIDE_RESOURCES = ('assets/alshanex_familiars/lang/en_us.json',
                   'assets/alshanex_familiars/guide/entries/upgrades/power_essences.json',
                   'assets/alshanex_familiars/guide/entries/upgrades/resist_essences.json')

UPGRADE_PROVIDER_METHODS = {ITEM_REGISTRY: {'<clinit>': []}}
upgrade_registry = UPGRADE_PROVIDER_METHODS[ITEM_REGISTRY]
upgrade_factories = []
for name, (offset, bootstrap, factory, kind, tier, rarity, _) in UPGRADES.items():
    method = f'lambda$static${factory}'
    upgrade_registry['<clinit>'].extend([
        (offset, f'String {name}'), (offset + 3, f'InvokeDynamic #{bootstrap}:get:'),
        (offset + 8, 'DeferredRegister.register:'), (offset + 11, f'Field {name.upper()}:'),
    ])
    upgrade_registry[method] = [
        (11, 'bipush 64'), (16, f'Rarity.{rarity}:'), (22, 'ComponentRegistry.FAMILIAR_CONSUMABLE:'),
        (37, f'ConsumableType.{kind}:'), (40, f'iconst_{tier}'),
        (41, 'FamiliarConsumableComponent."<init>":'), (44, 'Item$Properties.component:'),
    ]
    upgrade_factories.append(('<clinit>', '()V', offset + 3, 6, BASE + ITEM_REGISTRY, method, FACTORY_DESCRIPTOR))
UPGRADE_PROVIDER_BINDINGS = {ITEM_REGISTRY: tuple(upgrade_factories)}

UPGRADE_LIBRARY_METHODS = {
    COMPONENTS: {
        '<clinit>': [(3, 'String familiarslib'), (14, 'String familiar_consumable'), (24, 'Field FAMILIAR_CONSUMABLE:')],
        'lambda$static$0': [(3, 'FamiliarConsumableComponent.CODEC:'), (6, 'DataComponentType$Builder.persistent:'),
                            (9, 'FamiliarConsumableComponent.STREAM_CODEC:'),
                            (12, 'DataComponentType$Builder.networkSynchronized:')],
    },
    CONSUMABLE: {
        '<init>': [(6, 'Field type:'), (11, 'Field tier:')],
        'getBonus': [(8, 'ConsumableType.getTierBonus:')],
        'getLimit': [(8, 'ConsumableType.getTierLimit:')],
        'lambda$static$0': [(4, 'String type'), (19, 'iconst_1'), (20, 'iconst_3'),
                            (21, 'Codec.intRange:'), (24, 'String tier')],
    },
    'entity/AbstractSpellCastingPet': {
        'mobInteract': [(2, 'Player.getItemInHand:'), (7, 'getIsInHouse:'),
                        (64, 'AbstractFamiliarStorageBlockEntity.isOwner:'),
                        (87, 'FamiliarConsumableIntegration.handleConsumableInteraction:'),
                        (286, 'Level.isClientSide:'), (293, 'getOwnerUUID:'),
                        (307, 'UUID.equals:'), (310, 'ifeq 775'),
                        (352, 'FamiliarConsumableIntegration.handleConsumableInteraction:')],
        'addAdditionalSaveData': [(343, 'FamiliarConsumableIntegration.saveConsumableData:')],
        'readAdditionalSaveData': [(206, 'FamiliarConsumableIntegration.loadConsumableData:'),
                                   (313, 'FamiliarConsumableIntegration.applyConsumableModifiers:')],
    },
    'block/entity/AbstractFamiliarStorageBlockEntity': {
        'isOwner': [(1, 'Field ownerUUID:'), (4, 'ifnull 25'), (12, 'ServerPlayer.getUUID:'), (15, 'UUID.equals:')],
    },
    INTEGRATION: {
        'handleConsumableInteraction': [
            (1, 'getConsumableComponent:'), (9, 'InteractionResult.PASS:'), (17, 'Level.isClientSide:'),
            (35, 'ConsumableData.getValue:'), (41, 'FamiliarConsumableComponent.getLimit:'),
            (50, 'if_icmplt 113'), (109, 'InteractionResult.FAIL:'), (119, 'getMaxUsableTier:'),
            (130, 'if_icmple 198'), (194, 'InteractionResult.FAIL:'), (222, 'FamiliarConsumableComponent.getBonus:'),
            (234, 'Math.min:'), (247, 'ConsumableData.setValue:'), (253, 'updateConsumableData:'),
            (259, 'FamiliarConsumableSystem.applyAttributeModifiers:'), (276, 'iconst_1'), (277, 'ItemStack.shrink:'),
            (358, 'spawnConsumableEffects:'), (361, 'InteractionResult.SUCCESS:'),
            (365, 'InteractionResult.CONSUME:'),
        ],
        'getMaxUsableTier': [],
        'getConsumableComponent': [(1, 'ComponentRegistry.FAMILIAR_CONSUMABLE:')],
        'getConsumableData': [(1, 'AbstractSpellCastingPet.getUUID:'), (9, 'Map.get:'), (25, 'loadFromEntityNBT:')],
        'loadFromEntityNBT': [(4, 'String FamiliarConsumableData'), (23, 'loadConsumableDataFromNBT:')],
        'updateConsumableData': [(2, 'saveToEntityNBT:')],
        'saveToEntityNBT': [(1, 'AbstractSpellCastingPet.getUUID:'), (10, 'Map.put:'),
                            (26, 'saveConsumableDataToNBT:'), (33, 'String FamiliarConsumableData')],
        'saveConsumableData': [(6, 'getConsumableData:'), (12, 'saveConsumableDataToNBT:')],
        'loadConsumableData': [(6, 'loadConsumableDataFromNBT:'), (12, 'saveToEntityNBT:')],
        'applyConsumableModifiers': [(1, 'getConsumableData:'), (7, 'FamiliarConsumableSystem.applyAttributeModifiers:')],
    },
    SYSTEM: {
        '<clinit>': [(20, 'String familiarslib'), (22, 'String consumable_spell_power'),
                     (32, 'String consumable_spell_resist')],
        'applyAttributeModifiers': [
            (1, 'removeAllConsumableModifiers:'),
            (124, 'AttributeRegistry.SPELL_POWER:'), (150, 'Field CONSUMABLE_SPELL_POWER_ID:'),
            (140, 'double 100.0d'), (143, 'ddiv'), (155, 'ADD_MULTIPLIED_BASE:'),
            (167, 'AttributeInstance.addPermanentModifier:'),
            (185, 'AttributeRegistry.SPELL_RESIST:'), (211, 'Field CONSUMABLE_SPELL_RESIST_ID:'),
            (201, 'double 100.0d'), (204, 'ddiv'), (216, 'ADD_MULTIPLIED_BASE:'),
            (228, 'AttributeInstance.addPermanentModifier:'),
        ],
        'removeAllConsumableModifiers': [
            (71, 'Field CONSUMABLE_SPELL_POWER_ID:'), (87, 'AttributeInstance.removeModifier:'),
            (106, 'Field CONSUMABLE_SPELL_RESIST_ID:'), (123, 'AttributeInstance.removeModifier:'),
        ],
    },
    DATA: {
        'getValue': [(77, 'Field spellPower:B'), (80, 'sipush 255'), (88, 'Field spellResist:B'), (91, 'sipush 255')],
        'setValue': [(1, 'sipush 255'), (5, 'Math.min:'), (8, 'Math.max:')],
        'saveToNBT': [(21, 'String consumableSpellPower'), (27, 'CompoundTag.putByte:'),
                      (31, 'String consumableSpellResist'), (37, 'CompoundTag.putByte:')],
        'loadFromNBT': [(31, 'String consumableSpellPower'), (33, 'CompoundTag.getByte:'),
                        (41, 'String consumableSpellResist'), (43, 'CompoundTag.getByte:')],
    },
    TYPE: {
        '<clinit>': [(106, 'String SPELL_POWER'), (115, 'iconst_3'), (119, 'iconst_5'),
                     (123, 'bipush 15'), (131, 'bipush 15'), (136, 'bipush 30'), (141, 'bipush 45'),
                     (149, 'Field SPELL_POWER:'), (156, 'String SPELL_RESIST'), (165, 'iconst_3'),
                     (169, 'iconst_5'), (173, 'bipush 15'), (181, 'bipush 15'), (186, 'bipush 30'),
                     (191, 'bipush 45'), (199, 'Field SPELL_RESIST:')],
        'getTierBonus': [(1, 'Field tierBonuses:'), (6, 'isub'), (7, 'iaload')],
        'getTierLimit': [(1, 'Field tierLimits:'), (6, 'isub'), (7, 'iaload')],
        'getMaxTier': [(1, 'Field tierBonuses:'), (4, 'arraylength')],
    },
}
UPGRADE_LIBRARY_OVERLOADS = {
    INTEGRATION: {
        ('getMaxUsableTier', LIMIT_DESCRIPTOR): [
            (2, 'ConsumableData.getValue:'), (7, 'ConsumableType.getMaxTier:'),
            (19, 'ConsumableType.getTierLimit:'), (22, 'if_icmpge 27'),
            (26, 'ireturn'), (27, 'iinc 3, -1'), (33, 'iconst_0'),
        ],
    },
}
UPGRADE_LIBRARY_BINDINGS = {
    COMPONENTS: (
        ('<clinit>', '()V', 16, 6, LIB_PREFIX + COMPONENTS, 'lambda$static$0',
         '()Lnet/minecraft/core/component/DataComponentType;'),
    ),
}

ATTRIBUTES = 'api/registry/AttributeRegistry'
ATTRIBUTE = 'Lnet/minecraft/world/entity/ai/attributes/Attribute;'
MODIFICATION_EVENT = 'Lnet/neoforged/neoforge/event/entity/EntityAttributeModificationEvent;'
ENTITY_TYPE = 'Lnet/minecraft/world/entity/EntityType;'
HOLDER = 'Lnet/neoforged/neoforge/registries/DeferredHolder;'
TIER_HOST_METHODS = {
    'api/spells/AbstractSpell': {
        'getSpellPower': [
            (6, 'SpellConfigParameter.POWER_MULTIPLIER:'), (15, 'Double.floatValue:'),
            (21, 'class net/minecraft/world/entity/LivingEntity'), (24, 'ifeq 55'),
            (35, 'AttributeRegistry.SPELL_POWER:'), (38, 'LivingEntity.getAttributeValue:'),
            (50, 'SchoolType.getPowerFor:'), (56, 'Field baseSpellPower:'),
            (60, 'Field spellPowerPerLevel:'), (65, 'isub'), (66, 'imul'), (67, 'iadd'),
            (70, 'dmul'), (73, 'dmul'), (77, 'dmul'), (78, 'd2f'),
        ],
        'getEntityPowerMultiplier': [
            (1, 'SpellConfigParameter.POWER_MULTIPLIER:'), (15, 'ifnonnull 20'),
            (21, 'AttributeRegistry.SPELL_POWER:'), (34, 'SchoolType.getPowerFor:'),
            (41, 'fmul'), (45, 'dmul'),
        ],
    },
    'damage/DamageSources': {
        'applyDamage': [
            (1, 'class net/minecraft/world/entity/LivingEntity'), (4, 'ifeq 141'),
            (13, 'class io/redspace/ironsspellbooks/damage/SpellDamageSource'), (16, 'ifeq 141'),
            (43, 'IEventBus.post:'), (51, 'SpellDamageEvent.isCanceled:'),
            (61, 'SpellDamageEvent.getAmount:'), (72, 'AbstractSpell.getSchoolType:'),
            (75, 'getResist:'), (78, 'fmul'), (119, 'isFriendlyFireBetween:'),
            (137, 'LivingEntity.hurt:'), (144, 'Entity.hurt:'),
        ],
        'getResist': [
            (1, 'AttributeRegistry.SPELL_RESIST:'), (4, 'LivingEntity.getAttributeValue:'),
            (9, 'ifnonnull 20'), (12, 'fconst_2'), (14, 'Utils.softCapFormula:'), (18, 'fsub'),
            (20, 'fconst_2'), (23, 'SchoolType.getResistanceFor:'), (27, 'dmul'),
            (28, 'Utils.softCapFormula:'), (32, 'fsub'),
        ],
    },
    'api/spells/SchoolType': {
        'getPowerFor': [(5, 'Field powerAttribute:'), (8, 'AttributeMap.hasAttribute:'),
                        (19, 'LivingEntity.getAttributeValue:'), (25, 'dconst_1')],
        'getResistanceFor': [(5, 'Field resistanceAttribute:'), (8, 'AttributeMap.hasAttribute:'),
                             (19, 'LivingEntity.getAttributeValue:'), (25, 'dconst_1')],
    },
    'api/util/Utils': {
        'softCapFormula': [(1, 'double 1.5d'), (5, 'ifgt 12'), (8, 'dload_0'),
                           (12, 'double -0.25d'), (18, 'dsub'), (19, 'ddiv'),
                           (20, 'dmul'), (21, 'double 2.0d'), (24, 'dadd')],
    },
    ATTRIBUTES: {
        '<clinit>': [(62, 'String spell_power'), (69, 'DeferredRegister.register:'),
                     (78, 'String spell_resist'), (85, 'DeferredRegister.register:')],
        'lambda$static$3': [(4, 'String attribute.irons_spellbooks.spell_power'), (6, 'dconst_1'),
                            (7, 'double -100.0d'), (10, 'double 100.0d'), (17, 'MagicPercentAttribute.setSyncable:')],
        'lambda$static$4': [(4, 'String attribute.irons_spellbooks.spell_resist'), (6, 'dconst_1'),
                            (7, 'double -100.0d'), (10, 'double 100.0d'), (17, 'MagicPercentAttribute.setSyncable:')],
        'modifyEntityAttributes': [(1, 'EntityAttributeModificationEvent.getTypes:'), (10, 'List.forEach:')],
        'lambda$modifyEntityAttributes$9': [(3, 'DeferredRegister.getEntries:'), (13, 'Collection.forEach:')],
        'lambda$modifyEntityAttributes$8': [(3, 'EntityAttributeModificationEvent.has:'),
                                           (6, 'ifne 15'), (12, 'EntityAttributeModificationEvent.add:')],
    },
    'entity/mobs/abstract_spell_casting_mob/AbstractSpellCastingMob': {
        'customServerAiStep': [(248, 'aload_0'), (249, 'CastSource.MOB:'), (256, 'AbstractSpell.onCast:'),
                               (315, 'aload_0'), (316, 'CastSource.MOB:'), (323, 'AbstractSpell.onCast:')],
    },
}
TIER_HOST_BINDINGS = {
    ATTRIBUTES: (
        ('<clinit>', '()V', 64, 6, IRON_PREFIX + ATTRIBUTES, 'lambda$static$3', f'(){ATTRIBUTE}'),
        ('<clinit>', '()V', 80, 6, IRON_PREFIX + ATTRIBUTES, 'lambda$static$4', f'(){ATTRIBUTE}'),
        ('modifyEntityAttributes', f'({MODIFICATION_EVENT})V', 5, 6, IRON_PREFIX + ATTRIBUTES,
         'lambda$modifyEntityAttributes$9', f'({MODIFICATION_EVENT}{ENTITY_TYPE})V'),
        ('lambda$modifyEntityAttributes$9', f'({MODIFICATION_EVENT}{ENTITY_TYPE})V', 8, 6, IRON_PREFIX + ATTRIBUTES,
         'lambda$modifyEntityAttributes$8', f'({MODIFICATION_EVENT}{ENTITY_TYPE}{HOLDER})V'),
    ),
}

def tier_recipe_parity(jar):
    raw_history = HISTORICAL_TIER_SEAL.read_bytes()
    history = json.loads(raw_history, object_pairs_hook=unique_pairs)['additional_ritual_recipes']
    recipe_hashes = {}
    with zipfile.ZipFile(jar) as archive:
        for name, upgrade in UPGRADES.items():
            path = f'{PREFIX}{name}.json'
            facts = read_recipe(archive, path)
            result = json.loads(archive.read(path), object_pairs_hook=unique_pairs)['result']
            require(facts['central_item'] == TIER_CENTERS[name] and result == TIER_OUTPUTS[name],
                    'tier recipe inputs or output drift: ' + name)
            checksum = facts['resource_sha256']
            require(checksum == upgrade[-1] == history[name]['resource_sha256'],
                    'tier recipe historical parity drift: ' + name)
            recipe_hashes[name] = checksum
    return {'report': HISTORICAL_TIER_SEAL.name, 'report_sha256': digest(raw_history),
            'matching_recipe_sha256': recipe_hashes}


def audit_familiar_tiers(alshanex, irons, familiarslib, javap):
    """Return the native tier proof separately from the shared altar and egg checks."""
    return {
        'alshanex': audit_jar(alshanex, PUBLISHER, javap, BASE, UPGRADE_PROVIDER_METHODS, GUIDE_RESOURCES),
        'familiarslib': audit_jar(familiarslib, LIBRARY, javap, LIB_PREFIX, UPGRADE_LIBRARY_METHODS),
        'irons': audit_jar(irons, IRONS, javap, IRON_PREFIX, TIER_HOST_METHODS),
        'provider_bytecode': scoped_bytecode(alshanex, javap, BASE, {}, UPGRADE_PROVIDER_BINDINGS),
        'library_bytecode': scoped_bytecode(familiarslib, javap, LIB_PREFIX,
                                           UPGRADE_LIBRARY_OVERLOADS, UPGRADE_LIBRARY_BINDINGS),
        'irons_bytecode': scoped_bytecode(irons, javap, IRON_PREFIX, {}, TIER_HOST_BINDINGS),
        'historical_recipe_parity': tier_recipe_parity(alshanex),
    }
