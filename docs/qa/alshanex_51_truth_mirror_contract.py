"""Pinned Alshanex 5.1 Truth Mirror resource, registry, and native reveal evidence."""

from __future__ import annotations

import json
import zipfile

from alexscaves_1010_armor_material_audit import digest, require, unique_pairs
from alshanex_403_archmage_ritual_contract import BASE
from alshanex_403_end_mayhem import IRON_PREFIX, LIB_PREFIX, audit_jar
from alshanex_51_fire_fist import IRONS, LIBRARY, PREFIX, PUBLISHER, SEAL as INVENTORY_SEAL, read_recipe
from alshanex_51_megido import scoped_bytecode

NAME = 'truth_mirror'
CENTER = 'irons_spellbooks:visibility_ring'
OUTPUT = {'id': 'alshanex_familiars:truth_mirror'}
RECIPE = PREFIX + NAME + '.json'
GUIDE = 'assets/alshanex_familiars/guide/entries/items/truth_mirror.json'
LANGUAGE = 'assets/alshanex_familiars/lang/en_us.json'
ADVANCEMENT = 'data/alshanex_familiars/advancement/alshanex_familiars/impostor.json'
HISTORICAL_SEAL = INVENTORY_SEAL.with_name('EXACT-4.0.3-REMAINING-RITUALS.json')
MIRROR = 'item/TruthMirror'
ITEM_REGISTRY = 'registry/ItemRegistry'
ENTITY_REGISTRY = 'registry/EntityRegistry'
ILLUSIONIST = 'entity/IllusionistPetEntity'
PET = 'entity/AbstractSpellCastingPet'
TRIGGERS = 'registry/CriteriaTriggersRegistry'
SIMPLE_TRIGGER = 'advancements/SimpleAdvancementTrigger'
IRON_ITEM_REGISTRY = 'registries/ItemRegistry'
VISIBILITY_RING = 'item/curios/VisibilityRing'
ENTITY_TYPE = 'Lnet/minecraft/world/entity/EntityType;'
LEVEL = 'Lnet/minecraft/world/level/Level;'
LIVING = 'Lnet/minecraft/world/entity/LivingEntity;'
UUID = 'Ljava/util/UUID;'
ITEM_PROPERTIES = 'Lnet/minecraft/world/item/Item$Properties;'
SERVER_PLAYER = 'Lnet/minecraft/server/level/ServerPlayer;'
TRIGGER_INSTANCE = f'L{LIB_PREFIX}{SIMPLE_TRIGGER}$TriggerInstance;'

TRUTH_PROVIDER_METHODS = {
    ITEM_REGISTRY: {
        '<clinit>': [(887, 'String truth_mirror'), (890, 'InvokeDynamic #49:get:'),
                     (895, 'DeferredRegister.register:'), (898, 'Field TRUTH_MIRROR:')],
    },
    ENTITY_REGISTRY: {
        '<clinit>': [(110, 'String illusionist_pet'), (112, 'InvokeDynamic #32:get:'),
                     (117, 'DeferredRegister.register:'), (120, 'Field ILLUSIONIST_PET:')],
        'lambda$static$6': [(5, 'MobCategory.MONSTER:'), (8, 'EntityType$Builder.of:'),
                            (11, 'fconst_1'), (12, 'fconst_1'), (13, 'EntityType$Builder.sized:'),
                            (16, 'bipush 64'), (18, 'EntityType$Builder.clientTrackingRange:'),
                            (27, 'String illusionist_pet'), (35, 'EntityType$Builder.build:')],
    },
    'setup/CommonSetup': {
        'onAttributeCreate': [(115, 'EntityRegistry.ILLUSIONIST_PET:'),
                              (124, 'IllusionistPetEntity.prepareAttributes:'),
                              (130, 'EntityAttributeCreationEvent.put:')],
    },
    ILLUSIONIST: {
        '<init>': [(3, 'AbstractTerrestrianSpellCastingPet."<init>":')],
        'prepareAttributes': [(3, 'Attributes.ATTACK_DAMAGE:'), (6, 'double 3.0d'),
                              (12, 'Attributes.ATTACK_KNOCKBACK:'), (15, 'dconst_0'),
                              (19, 'Attributes.MAX_HEALTH:'), (22, 'double 30.0d'),
                              (28, 'Attributes.FOLLOW_RANGE:'), (31, 'double 24.0d'),
                              (37, 'Attributes.MOVEMENT_SPEED:'), (40, 'double 0.3d')],
    },
    MIRROR: {
        '<init>': [(8, 'Rarity.EPIC:'), (14, 'iconst_1'), (15, 'Item$Properties.stacksTo:'),
                   (18, 'iconst_3'), (19, 'Item$Properties.durability:')],
        'interactLivingEntity': [
            (1, f'class {LIB_PREFIX}{PET}'), (4, 'ifeq 495'),
            (18, 'Level.isClientSide:'), (21, 'ifne 495'), (26, 'getIsImpostor:'), (32, 'ifeq 482'),
            (37, 'getSummoner:'), (40, 'ifnonnull 233'),
            (47, 'EntityRegistry.ILLUSIONIST_PET:'), (61, 'IllusionistPetEntity."<init>":'),
            (83, 'IllusionistPetEntity.setPos:'), (93, 'IllusionistPetEntity.setYRot:'),
            (103, 'Level.addFreshEntity:'), (106, 'pop'), (112, 'ParticleTypes.POOF:'),
            (130, 'bipush 25'), (145, 'MagicManager.spawnParticles:'), (157, 'SchoolRegistry.EVOCATION:'),
            (171, 'fconst_2'), (172, 'BlastwaveParticleOptions."<init>":'),
            (200, 'MagicManager.spawnParticles:'), (205, 'RemovalReason.DISCARDED:'),
            (208, 'AbstractSpellCastingPet.remove:'), (212, 'class net/minecraft/server/level/ServerPlayer'),
            (227, 'triggerRevealAdvancement:'), (230, 'goto 482'), (235, 'getSummoner:'),
            (239, 'LivingEntity.is:'), (242, 'ifeq 482'), (249, 'EntityRegistry.ILLUSIONIST_PET:'),
            (263, 'IllusionistPetEntity."<init>":'), (272, 'getArmorStacks:'), (275, 'setArmorStacks:'),
            (282, 'getHealthStacks:'), (285, 'setHealthStacks:'), (292, 'getEnragedStacks:'),
            (295, 'setEnragedStacks:'), (302, 'getIsBlocking:'), (305, 'setIsBlocking:'),
            (312, 'getOwnerUUID:'), (315, 'setOwnerUUID:'), (335, 'IllusionistPetEntity.setPos:'),
            (345, 'IllusionistPetEntity.setYRot:'), (355, 'Level.addFreshEntity:'), (358, 'pop'),
            (364, 'ParticleTypes.POOF:'), (382, 'bipush 25'), (397, 'MagicManager.spawnParticles:'),
            (409, 'SchoolRegistry.EVOCATION:'), (423, 'fconst_2'), (424, 'BlastwaveParticleOptions."<init>":'),
            (452, 'MagicManager.spawnParticles:'), (457, 'RemovalReason.DISCARDED:'),
            (460, 'AbstractSpellCastingPet.remove:'), (464, 'class net/minecraft/server/level/ServerPlayer'),
            (479, 'triggerRevealAdvancement:'), (483, 'iconst_1'), (485, 'EquipmentSlot.MAINHAND:'),
            (488, 'ItemStack.hurtAndBreak:'), (491, 'InteractionResult.SUCCESS:'), (495, 'InteractionResult.FAIL:'),
        ],
        'triggerRevealAdvancement': [(0, 'CriteriaTriggersRegistry.ILLUSIONIST_REVEAL_TRIGGER:'),
                                     (10, 'SimpleAdvancementTrigger.trigger:')],
    },
}

TRUTH_PROVIDER_BINDINGS = {
    ITEM_REGISTRY: (('<clinit>', '()V', 890, 8, BASE + MIRROR, '<init>', '()V'),),
    ENTITY_REGISTRY: (
        ('<clinit>', '()V', 112, 6, BASE + ENTITY_REGISTRY, 'lambda$static$6', f'(){ENTITY_TYPE}'),
        ('lambda$static$6', f'(){ENTITY_TYPE}', 0, 8, BASE + ILLUSIONIST, '<init>', f'({ENTITY_TYPE}{LEVEL})V'),
    ),
}

TRUTH_LIBRARY_METHODS = {
    PET: {
        'getSummoner': [(5, 'Field cachedSummoner:'), (9, 'getOwnerUUID:'), (12, 'OwnerHelper.getAndCacheOwner:')],
        'getOwnerUUID': [(4, 'Field DATA_ID_OWNER_UUID:'), (19, 'Optional.orElseGet:')],
        'setOwnerUUID': [(4, 'Field DATA_ID_OWNER_UUID:'), (8, 'Optional.ofNullable:'), (11, 'SynchedEntityData.set:')],
        'defineSynchedData': [(6, 'Field DATA_ID_OWNER_UUID:'), (9, 'Optional.empty:'),
                              (41, 'Field DATA_IMPOSTOR:'), (44, 'iconst_0'),
                              (48, 'SynchedEntityData$Builder.define:')],
        'getIsImpostor': [(4, 'Field DATA_IMPOSTOR:'), (7, 'SynchedEntityData.get:')],
        'getIsBlocking': [(1, 'FamiliarConsumableIntegration.canFamiliarBlock:')],
        'setIsBlocking': [(6, 'ConsumableType.BLOCKING:'), (21, 'ConsumableData.setValue:'),
                          (26, 'updateConsumableData:')],
        'setArmorStacks': [(6, 'ConsumableType.ARMOR:'), (13, 'ConsumableData.setValue:'),
                           (18, 'updateConsumableData:')],
        'setHealthStacks': [(6, 'ConsumableType.HEALTH:'), (13, 'ConsumableData.setValue:'),
                            (18, 'updateConsumableData:')],
        'setEnragedStacks': [(6, 'ConsumableType.ENRAGED:'), (13, 'ConsumableData.setValue:'),
                             (18, 'updateConsumableData:')],
        'updateConsumableData': [(7, 'ifne 15'), (12, 'FamiliarConsumableSystem.applyAttributeModifiers:')],
        'onRemovedFromLevel': [(15, 'getSummoner:'), (33, 'FamiliarAttributesHelper.handleFamiliarDismissed:'),
                               (47, 'FamiliarConsumableIntegration.removeConsumableModifiers:'),
                               (64, 'ParticleTypes.POOF:'), (79, 'bipush 25'),
                               (94, 'MagicManager.spawnParticles:')],
    },
    'entity/AbstractTerrestrianSpellCastingPet': {'<init>': [(3, 'AbstractSpellCastingPet."<init>":')]},
    'util/consumables/FamiliarConsumableIntegration': {
        'canFamiliarBlock': [(6, 'ConsumableType.BLOCKING:'), (9, 'ConsumableData.getValue:'), (12, 'ifle 19')],
    },
    TRIGGERS: {
        '<clinit>': [(3, 'String familiarslib'), (254, 'String illusionist_reveal'),
                     (261, 'DeferredRegister.register:'), (264, 'Field ILLUSIONIST_REVEAL_TRIGGER:')],
    },
    SIMPLE_TRIGGER: {
        'trigger': [(2, 'InvokeDynamic #0:test:'), (7, 'trigger:'), (10, 'return')],
        'lambda$trigger$0': [(0, 'iconst_1'), (1, 'ireturn')],
    },
}

TRUTH_LIBRARY_BINDINGS = {
    TRIGGERS: (('<clinit>', '()V', 256, 8, LIB_PREFIX + SIMPLE_TRIGGER, '<init>', '()V'),),
    SIMPLE_TRIGGER: (
        ('trigger', f'({SERVER_PLAYER})V', 2, 6, LIB_PREFIX + SIMPLE_TRIGGER, 'lambda$trigger$0',
         f'({TRIGGER_INSTANCE})Z'),
    ),
}

TRUTH_IRON_METHODS = {
    'util/OwnerHelper': {
        'getAndCacheOwner': [(1, 'ifnull 13'), (5, 'LivingEntity.isAlive:'), (8, 'ifeq 13'),
                             (14, 'ifnull 56'), (18, 'class net/minecraft/server/level/ServerLevel'),
                             (31, 'ServerLevel.getEntity:'), (38, 'class net/minecraft/world/entity/LivingEntity'),
                             (41, 'ifeq 54'), (54, 'aload_1'), (56, 'aconst_null')],
    },
    IRON_ITEM_REGISTRY: {
        '<clinit>': [(3008, 'String visibility_ring'), (3011, 'InvokeDynamic #198:apply:'),
                     (3016, 'registerItem:'), (3019, 'Field VISIBILITY_RING:')],
        'lambda$static$193': [(0, f'class {IRON_PREFIX}{VISIBILITY_RING}'), (9, 'VisibilityRing."<init>":')],
    },
    VISIBILITY_RING: {
        '<init>': [(2, 'Curios.RING_SLOT:')],
        'curioTick': [(10, 'MobEffects.BLINDNESS:'), (13, 'LivingEntity.removeEffect:'),
                      (21, 'MobEffects.DARKNESS:'), (24, 'LivingEntity.removeEffect:')],
    },
}

TRUTH_IRON_BINDINGS = {
    IRON_ITEM_REGISTRY: (
        ('<clinit>', '()V', 3011, 6, IRON_PREFIX + IRON_ITEM_REGISTRY, 'lambda$static$193',
         f'({ITEM_PROPERTIES})L{IRON_PREFIX}item/curios/CurioBaseItem;'),
    ),
}


def truth_mirror_resources(jar):
    raw_history = HISTORICAL_SEAL.read_bytes()
    history = json.loads(raw_history, object_pairs_hook=unique_pairs)
    with zipfile.ZipFile(jar) as archive:
        recipe = read_recipe(archive, RECIPE)
        raw = json.loads(archive.read(RECIPE), object_pairs_hook=unique_pairs)
        require(recipe['central_item'] == CENTER and raw['result'] == OUTPUT,
                'Truth Mirror center or declared result drift')
        require(recipe['particle'] == 'minecraft:enchanted_hit'
                and recipe['peripheral_inputs'] == [
                    {'ingredient': ingredient, 'count': 1, 'consume': True}
                    for ingredient in ('minecraft:gold_ingot', 'irons_spellbooks:mithril_ingot',
                                       'irons_spellbooks:shriving_stone', 'irons_spellbooks:divine_pearl')
                ], 'Truth Mirror ingredient or particle drift')
        advancement = json.loads(archive.read(ADVANCEMENT), object_pairs_hook=unique_pairs)
        require(advancement['criteria'] == {'reveal_illusionist': {'trigger': 'familiarslib:illusionist_reveal'}}
                and advancement['rewards'] == {'experience': 50}, 'Truth Mirror advancement drift')
        class_hash = digest(archive.read(BASE + MIRROR + '.class'))
    require(recipe['resource_sha256'] == history['additional_ritual_recipes'][NAME]['resource_sha256']
            and class_hash == history['provider_classes'][BASE + MIRROR]['class_sha256'],
            'Truth Mirror historical parity drift')
    return {
        'recipe_sha256': recipe['resource_sha256'],
        'class_sha256': class_hash,
        'historical_seal_sha256': digest(raw_history),
        'historical_seal': HISTORICAL_SEAL.name,
        'advancement_criterion': 'familiarslib:illusionist_reveal',
        'advancement_experience': 50,
    }


def audit_truth_mirror(alshanex, irons, familiarslib, javap):
    return {
        'alshanex': audit_jar(alshanex, PUBLISHER, javap, BASE, TRUTH_PROVIDER_METHODS,
                             (RECIPE, ADVANCEMENT, GUIDE, LANGUAGE)),
        'irons': audit_jar(irons, IRONS, javap, IRON_PREFIX, TRUTH_IRON_METHODS),
        'familiarslib': audit_jar(familiarslib, LIBRARY, javap, LIB_PREFIX, TRUTH_LIBRARY_METHODS),
        'provider_bytecode': scoped_bytecode(alshanex, javap, BASE, {}, TRUTH_PROVIDER_BINDINGS),
        'library_bytecode': scoped_bytecode(familiarslib, javap, LIB_PREFIX, {}, TRUTH_LIBRARY_BINDINGS),
        'irons_bytecode': scoped_bytecode(irons, javap, IRON_PREFIX, {}, TRUTH_IRON_BINDINGS),
        'resource_and_historical_parity': truth_mirror_resources(alshanex),
    }
