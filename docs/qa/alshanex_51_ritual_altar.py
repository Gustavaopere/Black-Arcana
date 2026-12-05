#!/usr/bin/env python3
"""Replay the 5.1 manual altar and native consumers of its ritual outputs."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import zipfile

from alexscaves_1010_action_contract_audit import class_metadata
from alexscaves_1010_armor_material_audit import canonical, require, unique_pairs
from alshanex_403_archmage_ritual_contract import BASE
from alshanex_403_end_mayhem import IRON_PREFIX, LIB_PREFIX, audit_jar
from alshanex_51_familiar_tier_contract import TIER_CENTERS, TIER_OUTPUTS, TIER_PRESERVED_INGREDIENTS, audit_familiar_tiers
from alshanex_51_fire_fist import IRONS, LIBRARY, PUBLISHER, PREFIX, SEAL as INVENTORY_SEAL, read_recipe
from alshanex_51_megido import scoped_bytecode
from alshanex_51_ritual_eggs import ADDITIONAL_TYPED_EGGS, audit_additional_eggs
from alshanex_51_ritual_stations import STATION_OUTPUTS, audit_ritual_stations
from alshanex_51_truth_mirror_contract import CENTER as MIRROR_CENTER, NAME as MIRROR_RECIPE, OUTPUT as MIRROR_OUTPUT
from alshanex_51_truth_mirror_contract import audit_truth_mirror

SEAL = INVENTORY_SEAL.with_name('EXACT-5.1-RITUAL-ALTAR.json')
TYPED_EGGS = {
    'archmage_shard': 'alshanex_familiars:archmage_pet',
    'dragon_warrior_shard': 'alshanex_familiars:dragon_warrior_pet',
    'druid_shard': 'alshanex_familiars:druid_pet',
    'frostling_shard': 'alshanex_familiars:frostling_pet',
    'hunter_shard': 'alshanex_familiars:hunter_pet',
    'lightning_mage_shard': 'alshanex_familiars:mage_pet',
    **ADDITIONAL_TYPED_EGGS,
}
GENERIC_EGG = 'familiar_egg'
CREATE_VESSEL = 'identity_vessel'
DUPLICATE_VESSEL = 'duplicate_identity_vessel'
EGG_ITEM_ID = 'familiarslib:familiar_egg'
EGG_LOCALE = 'assets/familiarslib/lang/en_us.json'
VESSEL_ITEM = 'familiarslib:identity_vessel'
PLAIN_OUTPUTS = {
    GENERIC_EGG: {'id': EGG_ITEM_ID},
    CREATE_VESSEL: {'id': VESSEL_ITEM},
    DUPLICATE_VESSEL: {'id': VESSEL_ITEM, 'count': 1},
    MIRROR_RECIPE: MIRROR_OUTPUT,
    **{name: {'id': facts['id']} for name, facts in STATION_OUTPUTS.items()},
}
PLAIN_CENTERS = {
    GENERIC_EGG: 'minecraft:sniffer_egg',
    CREATE_VESSEL: 'alshanex_familiars:pet_soul',
    DUPLICATE_VESSEL: VESSEL_ITEM,
    MIRROR_RECIPE: MIRROR_CENTER,
    **{name: facts['center'] for name, facts in STATION_OUTPUTS.items()},
}
PRESERVED_INGREDIENTS = {
    'druid_shard': {'minecraft:spore_blossom'},
    CREATE_VESSEL: {'irons_spellbooks:arcane_rune', 'minecraft:brewer_pottery_sherd'},
    DUPLICATE_VESSEL: {VESSEL_ITEM, 'irons_spellbooks:arcane_rune', 'minecraft:sculk_catalyst'},
    **TIER_PRESERVED_INGREDIENTS,
    **{name: {item for item, consume in facts['inputs'] if not consume}
       for name, facts in STATION_OUTPUTS.items()},
}

CORE = 'block/entity/RitualCorePedestalEntity'
BLOCK = 'block/RitualCorePedestal'
HELPER = 'util/rituals/RitualHelper'
RECIPE = 'recipe_types/RitualRecipeType'
REGISTRY = 'registry/RecipeRegistry'
LEVEL = 'Lnet/minecraft/world/level/Level;'
POS = 'Lnet/minecraft/core/BlockPos;'
STACK = 'Lnet/minecraft/world/item/ItemStack;'
HOLDER_PROVIDER = 'Lnet/minecraft/core/HolderLookup$Provider;'
BLOCK_STATE = 'Lnet/minecraft/world/level/block/state/BlockState;'
INPUT = f'L{BASE}{RECIPE}$Input;'
TYPE = f'L{BASE}{RECIPE};'
INGREDIENT = f'L{BASE}{RECIPE}$RitualIngredient;'
RECIPE_LOOKUP = LEVEL + POS + STACK

ALTAR_METHODS = {
    REGISTRY: {'<clinit>': [(25, 'String ritual_recipe'), (35, 'Field RITUAL_RECIPE_SERIALIZER:'),
                            (41, 'String ritual_recipe'), (51, 'Field RITUAL_RECIPE_TYPE:')]},
    BLOCK: {
        'useItemOn': [(1, 'Level.isClientSide:'), (48, 'ItemStack.copy:'), (76, 'Player.setItemInHand:'),
                      (100, 'ItemStack.copy:'), (116, 'ItemStack.setCount:'), (129, 'ItemStack.shrink:'),
                      (138, 'Level.sendBlockUpdated:')],
        'getTicker': [(1, 'BlockEntityRegistry.RITUAL_CORE:'), (12, 'InvokeDynamic #0:tick:'),
                      (17, 'createTickerHelper:')],
        'lambda$getTicker$0': [(4, 'RitualCorePedestalEntity.tick:')],
        'triggerEvent': [(18, 'BlockEntity.triggerEvent:')],
        'onRemove': [(32, 'RitualCorePedestalEntity.drops:'), (43, 'PedestalBlock.onRemove:')],
        'getDestroyProgress': [(0, 'fconst_0')],
        'canEntityDestroy': [(0, 'iconst_0')],
    },
    CORE: {
        'setHeldItem': [(2, 'Field heldItem:'), (7, 'Field counter:'), (12, 'Field isValidRitual:'),
                        (17, 'Field itemInRecipe:'), (32, 'RitualHelper.isItemInRecipeRecipe:'),
                        (44, 'setChanged:')],
        'tick': [(1, 'Level.isClientSide:'), (10, 'clientTick:'), (44, 'RitualHelper.isValidRecipe:'),
                 (55, 'Field isValidRitual:'), (62, 'ifne 70'), (66, 'iconst_0'), (67, 'Field counter:'),
                 (80, 'setChanged:'), (94, 'bipush 100'), (105, 'iadd'), (113, 'bipush 100'),
                 (122, 'completeRitual:')],
        'completeRitual': [(6, 'RitualHelper.getResultStackForRecipe:'), (17, 'RitualHelper.getParticleForRecipe:'),
                           (24, 'ItemStack.isEmpty:'), (27, 'ifne 148'),
                           (35, 'SchoolRegistry.EVOCATION:'), (49, 'float 6.0f'),
                           (51, 'BlastwaveParticleOptions."<init>":'), (87, 'MagicManager.spawnParticles:'),
                           (112, 'Level.blockEvent:'), (117, 'RitualHelper.clearItemsFromPedestals:'),
                           (129, 'setHeldItem:'), (145, 'Level.sendBlockUpdated:'), (150, 'Field counter:'),
                           (155, 'Field itemInRecipe:'), (160, 'Field isValidRitual:')],
        'clientTick': [(22, 'bipush 100'), (61, 'RitualHelper.getParticleForRecipe:'),
                       (79, 'RitualParticleEffects.tickRitual:')],
        'triggerEvent': [(16, 'Level.isClientSide:'), (53, 'ParticleTypes.ENCHANT:'),
                         (66, 'RitualParticleEffects.completionBurst:')],
        'writeNBT': [(11, 'String heldItem'), (18, 'ItemStack.save:'), (43, 'String itemInRecipe'),
                     (53, 'String isValidRitual'), (63, 'String counter'), (73, 'String AutomatorQueue'),
                     (79, 'RitualAutomatorQueue.save:')],
        'readNBT': [(17, 'ItemStack.parseOptional:'), (30, 'Field itemInRecipe:'),
                    (40, 'Field isValidRitual:'), (50, 'Field counter:'), (63, 'RitualAutomatorQueue.load:')],
        'drops': [(28, 'Containers.dropContents:')],
        'setChanged': [(1, 'BlockEntity.setChanged:'), (28, 'Level.sendBlockUpdated:')],
    },
    HELPER: {
        'findMatchingRecipe': [(17, 'getSurroundingPedestals:'), (22, 'getItemStacksFromPedestals:'),
                               (40, 'Level.getRecipeManager:'), (56, 'RecipeManager.getAllRecipesFor:'),
                               (77, 'InvokeDynamic #1:test:'), (82, 'Stream.filter:'), (87, 'Stream.findFirst:')],
        'getResultStackForRecipe': [(19, 'getItemStacksFromPedestals:'), (39, 'findMatchingRecipe:'),
                                    (45, 'InvokeDynamic #2:apply:'), (50, 'Optional.map:'),
                                    (53, 'ItemStack.EMPTY:'), (56, 'Optional.orElse:')],
        'lambda$getResultStackForRecipe$1': [(3, 'Level.registryAccess:'), (6, 'RitualRecipeType.assemble:')],
        'lambda$findMatchingRecipe$0': [(3, 'RitualRecipeType.matches:')],
        'isValidRecipe': [(17, 'List.size:'), (22, 'iconst_4'), (31, 'findMatchingRecipe:')],
        'clearItemsFromPedestals': [(32, 'findMatchingRecipe:'), (143, 'RitualIngredient.consume:'),
                                    (197, 'Ingredient.test:'), (210, 'RitualIngredient.count:'),
                                    (213, 'if_icmplt 262'), (225, 'ItemStack.EMPTY:'),
                                    (228, 'FamiliarStatueEntity.setHeldItem:'), (254, 'Iterator.remove:')],
        'getSurroundingPedestals': [(7, 'iconst_2'), (8, 'BlockPos.north:'), (15, 'iconst_2'),
                                    (16, 'BlockPos.south:'), (23, 'iconst_2'), (24, 'BlockPos.east:'),
                                    (31, 'iconst_2'), (32, 'BlockPos.west:'), (80, 'FamiliarStatueEntity')],
        'getItemStacksFromPedestals': [(64, 'ItemStack.copy:')],
    },
    'block/entity/FamiliarStatueEntity': {
        'setHeldItem': [(2, 'Field heldItem:'), (6, 'setChanged:')],
        'writeNBT': [(18, 'ItemStack.save:')],
        'readNBT': [(17, 'ItemStack.parseOptional:')],
    },
    RECIPE: {
        'matches': [],
        'assemble': [],
        'lambda$matches$0': [(1, 'RitualIngredient.consume:'), (15, 'FItemRegistry.IDENTITY_VESSEL:'),
                             (27, 'Ingredient.test:')],
    },
    RECIPE + '$Serializer': {
        'lambda$static$0': [(4, 'String central_item'), (27, 'String inputs'), (42, 'ItemStack.CODEC:'),
                            (45, 'String result'), (68, 'String particle_type'), (73, 'ParticleTypes.ASH:')],
        '<clinit>': [(11, 'Ingredient.CONTENTS_STREAM_CODEC:'), (19, 'RitualIngredient.STREAM_CODEC:'),
                     (22, 'ByteBufCodecs.list:'), (35, 'ItemStack.STREAM_CODEC:'),
                     (46, 'ByteBufCodecs.holderRegistry:')],
    },
    RECIPE + '$RitualIngredient': {
        'lambda$static$0': [(4, 'String ingredient'), (19, 'Codec.INT:'), (22, 'String count'),
                            (24, 'iconst_1'), (41, 'Codec.BOOL:'), (44, 'String consume'), (46, 'iconst_1')],
        '<clinit>': [(11, 'Ingredient.CONTENTS_STREAM_CODEC:'), (19, 'ByteBufCodecs.VAR_INT:'),
                     (27, 'ByteBufCodecs.BOOL:')],
    },
}
ALTAR_OVERLOADS = {
    RECIPE: {
        ('matches', f'({INPUT}{LEVEL})Z'): [
            (8, 'Ingredient.test:'), (20, 'ComponentRegistry.FAMILIAR_IDENTITY:'),
            (38, 'InvokeDynamic #0:test:'), (43, 'Stream.anyMatch:'), (53, 'iconst_0'),
            (107, 'ItemStack.copy:'), (135, 'IntStream.sum:'), (161, 'IntStream.sum:'),
            (172, 'if_icmpeq 177'), (268, 'RitualIngredient.consume:'),
            (276, 'FItemRegistry.IDENTITY_VESSEL:'), (293, 'ComponentRegistry.FAMILIAR_IDENTITY:'),
            (302, 'goto 225'), (312, 'Ingredient.test:'), (325, 'Math.min:'), (334, 'ItemStack.shrink:'),
        ],
        ('assemble', f'({INPUT}{HOLDER_PROVIDER}){STACK}'): [
            (4, 'ItemStack.copy:'), (9, 'FItemRegistry.IDENTITY_VESSEL:'),
            (21, 'ifeq 93'), (59, 'ComponentRegistry.FAMILIAR_IDENTITY:'), (62, 'ItemStack.has:'),
            (77, 'ItemStack.get:'), (83, 'ItemStack.set:'), (87, 'goto 93'),
        ],
    },
}
ALTAR_BINDINGS = {
    REGISTRY: (('<clinit>', '()V', 27, 8, BASE + RECIPE + '$Serializer', '<init>', '()V'),),
    BLOCK: (
        ('getTicker', f'({LEVEL}{BLOCK_STATE}Lnet/minecraft/world/level/block/entity/BlockEntityType;)'
         'Lnet/minecraft/world/level/block/entity/BlockEntityTicker;',
         12, 6, BASE + BLOCK, 'lambda$getTicker$0', f'({LEVEL}{POS}{BLOCK_STATE}L{BASE}{CORE};)V'),
    ),
    HELPER: (
        ('findMatchingRecipe', f'({RECIPE_LOOKUP})Ljava/util/Optional;', 77, 6, BASE + HELPER,
         'lambda$findMatchingRecipe$0', f'({INPUT}{LEVEL}{TYPE})Z'),
        ('getResultStackForRecipe', f'({RECIPE_LOOKUP}){STACK}', 45, 6, BASE + HELPER,
         'lambda$getResultStackForRecipe$1', f'({INPUT}{LEVEL}{TYPE}){STACK}'),
    ),
    RECIPE: (
        ('matches', f'({INPUT}{LEVEL})Z', 38, 6, BASE + RECIPE,
         'lambda$matches$0', f'({INGREDIENT})Z'),
    ),
}

# Four stock statue blocks call the same base inventory setter from manual placement.
STATUE_PLACEMENT = [(1, 'Level.isClientSide:'), (100, 'ItemStack.copy:'),
                    (116, 'ItemStack.setCount:'), (123, 'setHeldItem:'), (129, 'ItemStack.shrink:')]
for statue in ('Archmage', 'Cleric', 'Druid', 'Hunter'):
    ALTAR_METHODS[f'block/{statue}Statue'] = {'useItemOn': STATUE_PLACEMENT}

IRON_PARTICLES = {
    'particle/BlastwaveParticleOptions': {'<init>': [], 'getScale': [(1, 'Field scale:')]},
    'capabilities/magic/MagicManager': {
        'spawnParticles': [(1, 'Level.getServer:'), (29, 'InvokeDynamic #1:accept:'), (34, 'List.forEach:')],
        'lambda$spawnParticles$1': [(23, 'ServerLevel.sendParticles:'), (26, 'pop')],
    },
}
IRON_PARTICLE_OVERLOADS = {
    'particle/BlastwaveParticleOptions': {
        ('<init>', '(Lorg/joml/Vector3f;F)V'): [(6, 'Field scale:'), (11, 'Field color:')],
    },
}
PARTICLE = 'Lnet/minecraft/core/particles/ParticleOptions;'
IRON_PARTICLE_BINDINGS = {
    'capabilities/magic/MagicManager': (
        ('spawnParticles', f'({LEVEL}{PARTICLE}DDDIDDDDZ)V', 29, 6,
         IRON_PREFIX + 'capabilities/magic/MagicManager', 'lambda$spawnParticles$1',
         f'({LEVEL}{PARTICLE}ZDDDIDDDDLnet/minecraft/server/level/ServerPlayer;)V'),
    ),
}


EGG_ENTITY_REGISTRY = 'registry/EntityRegistry'
EGG_ARCHMAGE = 'entity/ArchmagePetEntity'
EGG_DRAGON_WARRIOR = 'entity/DragonWarriorPetEntity'
EGG_DRUID = 'entity/DruidPetEntity'
EGG_FROSTLING = 'entity/FrostlingPetEntity'
EGG_HUNTER = 'entity/HunterPetEntity'
EGG_MAGE = 'entity/MagePetEntity'
EGG_COMPONENTS = 'registry/ComponentRegistry'
EGG_ITEM_REGISTRY = 'registry/FItemRegistry'
EGG_ITEM = 'item/FamiliarEggItem'
EGG_BED = 'block/entity/AbstractFamiliarBedBlockEntity'
EGG_HATCHING = 'util/familiars/FamiliarEggHatching'
EGG_BOUND = 'data/BoundFamiliar'
EGG_FLYING = 'entity/AbstractFlyingSpellCastingPet'
EGG_FLYING_MELEE = 'entity/AbstractFlyingMeleeSpellCastingPet'
EGG_TERRESTRIAN = 'entity/AbstractTerrestrianSpellCastingPet'
EGG_ENTITY_TYPE = 'Lnet/minecraft/world/entity/EntityType;'
EGG_CREATE = f'({EGG_ENTITY_TYPE}Lnet/minecraft/world/level/Level;)V'
EGG_FRESH = ('(Lnet/minecraft/resources/ResourceLocation;Ljava/util/UUID;I)'
             f'L{LIB_PREFIX}{EGG_BOUND};')

EGG_PROVIDER_METHODS = {
    EGG_ENTITY_REGISTRY: {
        '<clinit>': [(0, 'Registries.ENTITY_TYPE:'), (3, 'String alshanex_familiars'),
                     (14, 'String mage_pet'), (21, 'DeferredRegister.register:'),
                     (24, 'Field MAGE_PET:'), (30, 'String archmage_pet'), (37, 'DeferredRegister.register:'),
                     (40, 'Field ARCHMAGE_PET:'), (78, 'String hunter_pet'),
                     (85, 'DeferredRegister.register:'), (88, 'Field HUNTER_PET:'),
                     (94, 'String druid_pet'),
                     (101, 'DeferredRegister.register:'), (104, 'Field DRUID_PET:'),
                     (203, 'String frostling_pet'), (210, 'DeferredRegister.register:'),
                     (213, 'Field FROSTLING_PET:'), (219, 'String dragon_warrior_pet'),
                     (226, 'DeferredRegister.register:'), (229, 'Field DRAGON_WARRIOR_PET:')],
        'lambda$static$0': [(5, 'MobCategory.MONSTER:'), (8, 'EntityType$Builder.of:'),
                            (11, 'fconst_1'), (12, 'fconst_1'), (13, 'EntityType$Builder.sized:'),
                            (16, 'bipush 64'), (18, 'EntityType$Builder.clientTrackingRange:'),
                            (25, 'String alshanex_familiars'), (27, 'String mage_pet'),
                            (35, 'EntityType$Builder.build:')],
        'lambda$static$1': [(8, 'EntityType$Builder.of:'), (13, 'EntityType$Builder.sized:'),
                            (27, 'String archmage_pet'), (35, 'EntityType$Builder.build:')],
        'lambda$static$4': [(5, 'MobCategory.MONSTER:'), (8, 'EntityType$Builder.of:'),
                            (11, 'fconst_1'), (12, 'float 1.25f'), (14, 'EntityType$Builder.sized:'),
                            (17, 'bipush 64'), (19, 'EntityType$Builder.clientTrackingRange:'),
                            (28, 'String hunter_pet'), (36, 'EntityType$Builder.build:')],
        'lambda$static$5': [(8, 'EntityType$Builder.of:'), (13, 'EntityType$Builder.sized:'),
                            (27, 'String druid_pet'), (35, 'EntityType$Builder.build:')],
        'lambda$static$11': [(8, 'EntityType$Builder.of:'), (11, 'fconst_1'),
                             (12, 'fconst_1'), (13, 'EntityType$Builder.sized:'),
                             (16, 'bipush 64'), (18, 'EntityType$Builder.clientTrackingRange:'),
                             (27, 'String frostling_pet'), (35, 'EntityType$Builder.build:')],
        'lambda$static$12': [(8, 'EntityType$Builder.of:'), (13, 'EntityType$Builder.sized:'),
                             (27, 'String dragon_warrior_pet'), (35, 'EntityType$Builder.build:')],
    },
    EGG_ARCHMAGE: {'<init>': [(3, 'AbstractFlyingSpellCastingPet."<init>":')]},
    EGG_DRAGON_WARRIOR: {'<init>': [(3, 'AbstractFlyingMeleeSpellCastingPet."<init>":')]},
    EGG_DRUID: {'<init>': [(3, 'AbstractTerrestrianSpellCastingPet."<init>":')]},
    EGG_FROSTLING: {'<init>': [(3, 'AbstractTerrestrianSpellCastingPet."<init>":')]},
    EGG_HUNTER: {'<init>': [(3, 'AbstractTerrestrianSpellCastingPet."<init>":'), (7, 'setRandomImpostor:')]},
    EGG_MAGE: {
        '<init>': [(3, 'AbstractFlyingSpellCastingPet."<init>":'), (7, 'setRandomImpostor:')],
        'prepareAttributes': [
            (3, 'Attributes.ATTACK_DAMAGE:'), (6, 'double 3.0d'),
            (12, 'Attributes.ATTACK_KNOCKBACK:'), (15, 'dconst_0'),
            (19, 'Attributes.MAX_HEALTH:'), (22, 'double 20.0d'),
            (28, 'Attributes.FOLLOW_RANGE:'), (31, 'double 24.0d'),
            (37, 'Attributes.FLYING_SPEED:'), (40, 'double 0.15000000596046448d'),
            (46, 'Attributes.MOVEMENT_SPEED:'), (49, 'double 0.25d'),
        ],
        'getPreferredPowerAttribute': [(0, 'AttributeRegistry.LIGHTNING_SPELL_POWER:')],
    },
    'setup/CommonSetup': {
        'onAttributeCreate': [(1, 'EntityRegistry.MAGE_PET:'), (10, 'MagePetEntity.prepareAttributes:'),
                              (16, 'EntityAttributeCreationEvent.put:')],
    },
}

EGG_PROVIDER_BINDINGS = {
    EGG_ENTITY_REGISTRY: (
        ('<clinit>', '()V', 16, 6, BASE + EGG_ENTITY_REGISTRY, 'lambda$static$0', f'(){EGG_ENTITY_TYPE}'),
        ('<clinit>', '()V', 32, 6, BASE + EGG_ENTITY_REGISTRY, 'lambda$static$1', f'(){EGG_ENTITY_TYPE}'),
        ('<clinit>', '()V', 80, 6, BASE + EGG_ENTITY_REGISTRY, 'lambda$static$4', f'(){EGG_ENTITY_TYPE}'),
        ('<clinit>', '()V', 96, 6, BASE + EGG_ENTITY_REGISTRY, 'lambda$static$5', f'(){EGG_ENTITY_TYPE}'),
        ('<clinit>', '()V', 205, 6, BASE + EGG_ENTITY_REGISTRY, 'lambda$static$11', f'(){EGG_ENTITY_TYPE}'),
        ('<clinit>', '()V', 221, 6, BASE + EGG_ENTITY_REGISTRY, 'lambda$static$12', f'(){EGG_ENTITY_TYPE}'),
        ('lambda$static$0', f'(){EGG_ENTITY_TYPE}', 0, 8, BASE + EGG_MAGE, '<init>', EGG_CREATE),
        ('lambda$static$1', f'(){EGG_ENTITY_TYPE}', 0, 8, BASE + EGG_ARCHMAGE, '<init>', EGG_CREATE),
        ('lambda$static$4', f'(){EGG_ENTITY_TYPE}', 0, 8, BASE + EGG_HUNTER, '<init>', EGG_CREATE),
        ('lambda$static$5', f'(){EGG_ENTITY_TYPE}', 0, 8, BASE + EGG_DRUID, '<init>', EGG_CREATE),
        ('lambda$static$11', f'(){EGG_ENTITY_TYPE}', 0, 8, BASE + EGG_FROSTLING, '<init>', EGG_CREATE),
        ('lambda$static$12', f'(){EGG_ENTITY_TYPE}', 0, 8, BASE + EGG_DRAGON_WARRIOR, '<init>', EGG_CREATE),
    ),
}

EGG_LIBRARY_METHODS = {
    EGG_COMPONENTS: {
        '<clinit>': [(0, 'Registries.DATA_COMPONENT_TYPE:'), (3, 'String familiarslib'),
                     (94, 'String familiar_identity'), (101, 'DeferredRegister.register:'),
                     (104, 'Field FAMILIAR_IDENTITY:'), (142, 'String bound_familiar'),
                     (149, 'DeferredRegister.register:'), (152, 'Field BOUND_FAMILIAR:'),
                     (158, 'String familiar_type'), (165, 'DeferredRegister.register:'),
                     (168, 'Field FAMILIAR_TYPE:')],
        'lambda$static$5': [(3, 'FamiliarIdentity.CODEC:'), (6, 'DataComponentType$Builder.persistent:'),
                            (9, 'FamiliarIdentity.STREAM_CODEC:'),
                            (12, 'DataComponentType$Builder.networkSynchronized:')],
        'lambda$static$8': [(3, 'BoundFamiliar.CODEC:'), (6, 'DataComponentType$Builder.persistent:'),
                            (9, 'BoundFamiliar.STREAM_CODEC:'),
                            (12, 'DataComponentType$Builder.networkSynchronized:')],
        'lambda$static$9': [(3, 'ResourceLocation.CODEC:'), (6, 'DataComponentType$Builder.persistent:'),
                            (9, 'ResourceLocation.STREAM_CODEC:'),
                            (12, 'DataComponentType$Builder.networkSynchronized:')],
    },
    EGG_ITEM_REGISTRY: {
        '<clinit>': [(0, 'Registries.ITEM:'), (3, 'String familiarslib'), (78, 'String identity_vessel'),
                     (85, 'DeferredRegister.register:'), (88, 'Field IDENTITY_VESSEL:'),
                     (126, 'String familiar_egg'), (133, 'DeferredRegister.register:'),
                     (136, 'Field FAMILIAR_EGG:')],
    },
    EGG_ITEM: {
        '<init>': [(8, 'iconst_1'), (9, 'Item$Properties.stacksTo:')],
        'isBound': [(1, 'ComponentRegistry.BOUND_FAMILIAR:'), (4, 'ItemStack.has:')],
        'familiarType': [(1, 'ComponentRegistry.FAMILIAR_TYPE:'), (4, 'ItemStack.get:'),
                         (21, 'BuiltInRegistries.ENTITY_TYPE:'), (25, 'DefaultedRegistry.getOptional:')],
        'use': [(9, 'isBound:'), (12, 'ifne 26'), (17, 'familiarType:'),
                (23, 'ifeq 61'), (41, 'String message.familiarslib.familiar_egg.place_on_bed'),
                (57, 'InteractionResultHolder.fail:'), (76, 'FamiliarRecall.openRecallList:')],
        'useOn': [(17, 'isBound:'), (23, 'familiarType:'), (28, 'iload 5'), (30, 'ifne 41'),
                  (35, 'Optional.isEmpty:'), (38, 'ifne 74'), (43, 'ifnull 74'),
                  (51, 'Level.getBlockEntity:'), (58, 'class ' + LIB_PREFIX + EGG_BED),
                  (74, 'InteractionResult.PASS:'), (80, 'AbstractFamiliarBedBlockEntity.isBedTaken:'),
                  (83, 'ifeq 121'),
                  (122, 'Level.isClientSide:'), (125, 'ifne 217'),
                  (130, 'ifeq 146'), (134, 'ComponentRegistry.BOUND_FAMILIAR:'), (137, 'ItemStack.get:'),
                  (157, 'DefaultedRegistry.getKey:'), (164, 'Player.getUUID:'),
                  (176, 'FamiliarEggColors.defaultColor:'), (179, 'BoundFamiliar.fresh:'),
                  (189, 'Level.getGameTime:'), (192, 'AbstractFamiliarBedBlockEntity.placeEgg:'),
                  (196, 'iconst_1'), (197, 'ItemStack.shrink:')],
    },
    EGG_BOUND: {
        'fresh': [],
        'recalled': [(8, 'iconst_0'), (9, '"<init>":')],
        'type': [(4, 'String id'), (6, 'CompoundTag.getString:'), (9, 'ResourceLocation.tryParse:')],
        'owner': [(1, 'Field owner:')],
        'toTag': [(9, 'String familiar'), (19, 'String owner'), (29, 'String data'),
                  (35, 'CompoundTag.copy:'), (43, 'String color'), (53, 'String fresh')],
        'fromTag': [(3, 'CompoundTag.hasUUID:'), (12, 'CompoundTag.hasUUID:'),
                    (57, 'CompoundTag.getUUID:'), (63, 'CompoundTag.getUUID:'),
                    (69, 'CompoundTag.getCompound:'), (72, 'CompoundTag.copy:'),
                    (79, 'CompoundTag.getBoolean:')],
        'lambda$static$0': [(4, 'String familiar'), (22, 'String owner'), (40, 'String data'),
                            (58, 'String color'), (81, 'String fresh'), (83, 'iconst_0')],
    },
    EGG_BED: {
        'isBedTaken': [(1, 'Field isBedTaken:'), (8, 'Field hasEgg:')],
        'placeEgg': [(2, 'Field egg:'), (7, 'Field hasEgg:'), (12, 'Field eggPlacedTime:'),
                     (17, 'BoundFamiliar.color:'), (25, 'Field eggTimer:'), (29, 'markUpdated:')],
        'getEggProgress': [(2, 'Field eggPlacedTime:'), (5, 'lsub'), (7, 'float 6000.0f'),
                           (9, 'fdiv'), (10, 'fconst_0'), (11, 'fconst_1'), (12, 'Mth.clamp:')],
        'tick': [(11, 'Level.isClientSide:'), (19, 'Field egg:'), (32, 'Field eggTimer:'),
                 (39, 'bipush 20'), (41, 'irem'), (42, 'ifne 63'), (60, 'FamiliarEggHatching.tick:')],
        'loadAdditional': [(27, 'String Egg'), (41, 'BoundFamiliar.fromTag:'),
                           (78, 'String EggPlaced'), (83, 'Field eggPlacedTime:')],
        'saveAdditional': [(24, 'String Egg'), (30, 'BoundFamiliar.toTag:'),
                           (45, 'String EggPlaced'), (51, 'CompoundTag.putLong:')],
    },
    EGG_HATCHING: {
        'popEgg': [(1, 'AbstractFamiliarBedBlockEntity.takeEgg:'), (43, 'FamiliarEggItem.boundEgg:'),
                   (46, 'Containers.dropItemStack:')],
        'tick': [(26, 'ServerLevel.getGameTime:'), (29, 'AbstractFamiliarBedBlockEntity.getEggProgress:'),
                 (36, 'fconst_1'), (38, 'ifge 190'), (198, 'BoundFamiliar.owner:'),
                 (201, 'PlayerList.getPlayer:'), (208, 'ifnull 220'),
                 (213, 'ServerPlayer.serverLevel:'), (217, 'if_acmpeq 221'),
                 (229, 'BoundFamiliar.fresh:'), (241, 'FamiliarRoster.hasFamiliar:'),
                 (252, 'ServerLevel.getEntity:'), (278, 'popEgg:'),
                 (287, 'FamiliarRoster.canTameMoreFamiliars:'),
                 (321, 'FamiliarManager.refreshSummonedFamiliars:'),
                 (326, 'FamiliarRoster.getSummonedFamiliarCount:'), (329, 'bipush 10'),
                 (331, 'if_icmplt 355'), (440, 'BoundFamiliar.fresh:'), (451, 'hatchNew:'), (464, 'hatch:')],
        'hatchNew': [(1, 'BoundFamiliar.type:'), (20, 'DefaultedRegistry.getOptional:'),
                     (42, 'EntityType.create:'), (53, 'class ' + LIB_PREFIX + 'entity/AbstractSpellCastingPet'),
                     (88, 'popEgg:'), (93, 'AbstractFamiliarBedBlockEntity.takeEgg:'),
                     (98, 'AbstractFamiliarBedBlockEntity.getSleepPosition:'), (105, 'iconst_0'),
                     (109, 'AbstractSpellCastingPet.setIsImpostor:'),
                     (143, 'AbstractSpellCastingPet.moveTo:'), (149, 'ServerPlayer.getUUID:'),
                     (152, 'AbstractSpellCastingPet.setOwnerUUID:'), (157, 'setPersistenceRequired:'),
                     (163, 'ServerLevel.addFreshEntity:'), (166, 'pop'), (174, 'float 0.5f'),
                     (177, 'AbstractSpellCastingPet.setHealth:'), (198, 'FamiliarRoster.tryAddTamedFamiliar:'),
                     (201, 'ifne 223'), (206, 'AbstractSpellCastingPet.discard:'), (215, 'long 6000l'),
                     (218, 'lsub'), (219, 'AbstractFamiliarBedBlockEntity.placeEgg:'),
                     (230, 'FamiliarRoster.addSummonedFamiliar:'),
                     (260, 'FamiliarCompendium.discover:'), (266, 'AbstractSpellCastingPet.onAdoptedBy:')],
        'hatch': [(2, 'BoundFamiliar.data:'), (5, 'CompoundTag.copy:'), (18, 'EntityType.byString:'),
                  (38, 'EntityType.create:'), (49, 'class ' + LIB_PREFIX + 'entity/AbstractSpellCastingPet'),
                  (90, 'popEgg:'), (98, 'AbstractSpellCastingPet.load:'),
                  (108, 'AbstractSpellCastingPet.setUUID:'), (115, 'loadConsumableData:'),
                  (120, 'applyConsumableModifiers:'), (130, 'float 0.5f'),
                  (133, 'AbstractSpellCastingPet.setHealth:'), (138, 'String currentHealth'),
                  (151, 'String Health'), (170, 'FamiliarRoster.tryAddTamedFamiliar:'),
                  (173, 'ifne 177'), (176, 'return'), (178, 'AbstractFamiliarBedBlockEntity.takeEgg:'),
                  (228, 'FamiliarRoster.addSummonedFamiliar:'), (252, 'FamiliarManager.unmarkFamiliarAsDead:'),
                  (258, 'ServerLevel.addFreshEntity:'), (261, 'pop'), (274, 'FamiliarSync.snapshot:')],
    },
    EGG_FLYING: {'<init>': [(3, 'AbstractSpellCastingPet."<init>":')]},
    EGG_FLYING_MELEE: {'<init>': [(3, 'AbstractFlyingSpellCastingPet."<init>":')]},
    EGG_TERRESTRIAN: {'<init>': [(3, 'AbstractSpellCastingPet."<init>":')]},
}

EGG_LIBRARY_OVERLOADS = {
    EGG_BOUND: {('fresh', EGG_FRESH): [(9, 'String id'), (15, 'CompoundTag.putString:'),
                                       (22, 'UUID.randomUUID:'), (25, 'aload_1'), (28, 'iconst_1')]},
}

EGG_LIBRARY_BINDINGS = {
    EGG_COMPONENTS: (
        ('<clinit>', '()V', 160, 6, LIB_PREFIX + EGG_COMPONENTS, 'lambda$static$9',
         '()Lnet/minecraft/core/component/DataComponentType;'),
    ),
    EGG_ITEM_REGISTRY: (
        ('<clinit>', '()V', 128, 8, LIB_PREFIX + EGG_ITEM, '<init>', '()V'),
    ),
}


RECALL = 'util/familiars/FamiliarRecall'
RECALLABLE = 'data/RecallableFamiliarsData'
C2S = 'network/ServerboundRecallFamiliarPacket'
UUID = 'Ljava/util/UUID;'
PAYLOAD_CONTEXT = 'Lnet/neoforged/neoforge/network/handling/IPayloadContext;'
ENTRY = f'L{LIB_PREFIX}{RECALLABLE}$Entry;'

RECALL_LIBRARY_METHODS = {
    'util/familiars/FamiliarManager': {
        'createFamiliarNBT': [(10, 'AbstractSpellCastingPet.saveWithoutId:'),
                              (50, 'String id'), (81, 'FamiliarConsumableIntegration.saveConsumableData:'),
                              (91, 'FamiliarSnapshots.trim:')],
        'handleFamiliarDeath': [(12, 'FamiliarRoster.hasFamiliar:'), (41, 'markFamiliarAsDead:'),
                                (46, 'FamiliarRecall.recordDeath:'), (51, 'FamiliarRoster.removeTamedFamiliar:')],
        'handleReleaseFamiliar': [(7, 'FamiliarRoster.hasFamiliar:'),
                                  (122, 'desummonSpecificFamiliar:'), (129, 'FamiliarRoster.getFamiliarData:'),
                                  (132, 'FamiliarRecall.recordRelease:'), (137, 'FamiliarRoster.removeTamedFamiliar:')],
    },
    'entity/AbstractSpellCastingPet': {
        'addAdditionalSaveData': [(13, 'String ownerUUID'), (17, 'getOwnerUUID:'),
                                  (20, 'CompoundTag.putUUID:')],
        'readAdditionalSaveData': [(6, 'String ownerUUID'), (38, 'CompoundTag.getUUID:'),
                                   (41, 'setOwnerUUID:')],
    },
    'data/FamiliarRoster': {
        'maxFamiliars': [(3, 'ModConfigSpec.isLoaded:'), (9, 'FamiliarsServerConfig.MAX_FAMILIARS:'),
                         (12, 'ModConfigSpec$IntValue.get:'), (24, 'ModConfigSpec$IntValue.getDefault:')],
        'canTameMoreFamiliars': [(4, 'FamiliarSavedData.size:'), (7, 'maxFamiliars:'),
                                (10, 'if_icmpge 17')],
        'tryAddTamedFamiliar': [(5, 'FamiliarSavedData.contains:'), (12, 'canTameMoreFamiliars:'),
                                (18, 'iconst_0'), (26, 'FamiliarSavedData.put:')],
    },
    'FamiliarsServerConfig': {
        '<clinit>': [(14, 'String maxFamiliars'), (16, 'bipush 10'), (18, 'iconst_1'),
                     (19, 'bipush 50'), (21, 'ModConfigSpec$Builder.defineInRange:')],
    },
    RECALL: {
        'recordRelease': [(15, 'ServerPlayer.getUUID:'), (20, 'RecallableFamiliarsData$Kind.RELEASED:'),
                          (27, 'RecallableFamiliarsData.add:')],
        'recordDeath': [(1, 'FamiliarManager.createFamiliarNBT:'), (11, 'String currentHealth'),
                        (18, 'String Health'), (100, 'RecallableFamiliarsData$Kind.DEAD:'),
                        (108, 'RecallableFamiliarsData.add:')],
        'openRecallList': [(6, 'RecallableFamiliarsData.get:'), (10, 'ServerPlayer.getUUID:'),
                           (13, 'RecallableFamiliarsData.entriesFor:'), (23, 'ifeq 42'),
                           (27, 'String message.familiarslib.recall_shard.nothing'),
                           (94, 'RecallableFamiliarsData$Entry.familiarId:'),
                           (99, 'RecallableFamiliarsData$Entry.data:'),
                           (107, 'RecallableFamiliarsData$Kind.DEAD:'),
                           (122, 'RecallableFamiliarsData$Entry.gameTime:'), (126, 'Math.max:'),
                           (155, 'PacketDistributor.sendToPlayer:')],
        'recall': [(1, 'heldEmptyEgg:'), (6, 'ItemStack.isEmpty:'), (29, 'ServerPlayer.getUUID:'),
                   (33, 'RecallableFamiliarsData.find:'), (47, 'ifnonnull 66'),
                   (69, 'ServerPlayer.getUUID:'), (73, 'RecallableFamiliarsData.remove:'),
                   (81, 'CompoundTag.copy:'), (87, 'ComponentRegistry.BOUND_FAMILIAR:'),
                   (92, 'ServerPlayer.getUUID:'), (105, 'BoundFamiliar.recalled:'),
                   (108, 'ItemStack.set:')],
        'heldEmptyEgg': [(0, 'InteractionHand.values:'), (22, 'ServerPlayer.getItemInHand:'),
                         (32, f'class {LIB_PREFIX}{EGG_ITEM}'), (40, 'FamiliarEggItem.isBound:'),
                         (43, 'ifne 49'), (55, 'ItemStack.EMPTY:')],
    },
    RECALLABLE: {
        'get': [(1, 'ServerLevel.getDataStorage:'), (22, 'String familiarslib_recallable_familiars'),
                (24, 'DimensionDataStorage.computeIfAbsent:')],
        'add': [(10, 'Map.computeIfAbsent:'), (28, 'List.removeIf:'), (42, 'CompoundTag.copy:'),
                (52, 'List.add:'), (65, 'bipush 20'), (73, 'List.remove:(I)'), (83, 'setDirty:')],
        'entriesFor': [(5, 'Field byOwner:'), (12, 'Map.getOrDefault:'), (25, 'Collections.reverse:')],
        'find': [(1, 'Field byOwner:'), (8, 'Map.getOrDefault:'), (22, 'InvokeDynamic #4:test:'),
                 (27, 'Stream.filter:'), (32, 'Stream.findFirst:')],
        'lambda$find$2': [(1, 'RecallableFamiliarsData$Entry.familiarId:'), (5, 'UUID.equals:')],
        'remove': [(1, 'Field byOwner:'), (5, 'Map.get:'), (20, 'InvokeDynamic #5:test:'),
                   (25, 'List.removeIf:'), (54, 'setDirty:')],
        'lambda$remove$3': [(1, 'RecallableFamiliarsData$Entry.familiarId:'), (5, 'UUID.equals:')],
        'save': [(18, 'Map.forEach:'), (24, 'String players'), (27, 'CompoundTag.put:')],
        'lambda$save$4': [(9, 'String owner'), (65, 'String id'), (77, 'String kind'),
                          (92, 'String time'), (104, 'String data'), (127, 'String entries')],
        'load': [(9, 'String players'), (49, 'String owner'), (71, 'String entries'),
                 (114, 'String id'), (127, 'String kind'), (162, 'String data'), (171, 'String time')],
    },
    C2S: {
        'handle': [(8, 'IPayloadContext.enqueueWork:')],
        'lambda$handle$0': [(1, 'IPayloadContext.player:'), (8, 'class net/minecraft/server/level/ServerPlayer'),
                            (21, 'Field familiarId:'), (25, 'Field layerSlot:'), (28, 'FamiliarRecall.recall:')],
    },
}

RECALL_NBT = 'Lnet/minecraft/nbt/CompoundTag;'
RECALL_LIBRARY_BINDINGS = {
    EGG_COMPONENTS: (
        ('<clinit>', '()V', 144, 6, LIB_PREFIX + EGG_COMPONENTS, 'lambda$static$8',
         '()Lnet/minecraft/core/component/DataComponentType;'),
    ),
    RECALLABLE: (
        ('save', f'({RECALL_NBT}{HOLDER_PROVIDER}){RECALL_NBT}', 13, 6,
         LIB_PREFIX + RECALLABLE, 'lambda$save$4', '(Lnet/minecraft/nbt/ListTag;Ljava/util/UUID;Ljava/util/List;)V'),
        ('find', f'({UUID}{UUID})Ljava/util/Optional;', 22, 6, LIB_PREFIX + RECALLABLE, 'lambda$find$2', f'({UUID}{ENTRY})Z'),
        ('remove', f'({UUID}{UUID})V', 20, 6, LIB_PREFIX + RECALLABLE, 'lambda$remove$3', f'({UUID}{ENTRY})Z'),
    ),
    C2S: (
        ('handle', f'(L{LIB_PREFIX}{C2S};{PAYLOAD_CONTEXT})V', 3, 6, LIB_PREFIX + C2S,
         'lambda$handle$0', f'({PAYLOAD_CONTEXT}L{LIB_PREFIX}{C2S};)V'),
    ),
}


VESSEL_AUTOMATOR_METHODS = {
    'block/entity/RitualAutomatorBlockEntity': {
        'performCollection': [(17, 'RitualRecipeType.result:'), (20, 'ItemStack.isSameItemSameComponents:'),
                              (23, 'ifeq 76'), (35, 'RitualAutomatorQueue.isTargeted:'),
                              (45, 'RitualCorePedestalEntity.setHeldItem:'), (71, 'spawnFlyingItem:')],
        'performCleanup': [(17, 'RitualRecipeType.result:'), (20, 'ItemStack.isSameItemSameComponents:'),
                           (27, 'RitualRecipeType.centralItem:'), (32, 'Ingredient.test:'),
                           (47, 'ifne 75'), (67, 'tryReclaim:')],
    },
}
VESSEL_LIBRARY_METHODS = {
    'item/IdentityVesselItem': {
        '<init>': [(8, 'iconst_1'), (9, 'Item$Properties.stacksTo:'), (12, 'Rarity.UNCOMMON:')],
        'isFoil': [(1, 'ComponentRegistry.FAMILIAR_IDENTITY:'), (4, 'ItemStack.has:')],
    },
    'data/FamiliarIdentity': {
        '<init>': [(5, 'List.copyOf:'), (11, 'Field entityType:'), (16, 'Field colors:')],
        'lambda$static$0': [(1, 'ResourceLocation.CODEC:'), (4, 'String entity'),
                            (19, 'Codec.INT:'), (22, 'PrimitiveCodec.listOf:'), (27, 'String colors')],
        '<clinit>': [(8, 'Field CODEC:'), (11, 'ResourceLocation.STREAM_CODEC:'),
                     (19, 'ByteBufCodecs.INT:'), (43, 'Field STREAM_CODEC:')],
    },
    'event/FamiliarIdentityHandler': {
        'onEntityInteract': [(6, 'class ' + LIB_PREFIX + 'entity/AbstractSpellCastingPet'),
                             (30, 'class ' + LIB_PREFIX + 'item/IdentityVesselItem'), (44, 'setCanceled:'),
                             (48, 'AbstractSpellCastingPet.getOwnerUUID:'), (55, 'ifnull 70'), (61, 'Player.getUUID:'),
                             (64, 'UUID.equals:'), (67, 'ifne 98'), (71, 'InteractionResult.FAIL:'),
                             (106, 'InteractionResult.sidedSuccess:'),
                             (113, 'class net/minecraft/server/level/ServerPlayer'), (128, 'return'),
                             (130, 'ComponentRegistry.FAMILIAR_IDENTITY:'),
                             (150, 'extract:'), (162, 'pour:')],
        'extract': [(16, 'iconst_5'), (23, 'AbstractSpellCastingPet.getLayerColor:'),
                    (44, 'iflt 51'), (63, 'ifne 77'), (76, 'return'), (84, 'DefaultedRegistry.getKey:'),
                    (102, 'FamiliarIdentity."<init>":'), (105, 'ItemStack.set:'),
                    (114, 'iconst_5'), (121, 'iconst_m1'), (122, 'AbstractSpellCastingPet.setLayerColor:'),
                    (136, 'finish:')],
        'pour': [(7, 'DefaultedRegistry.getKey:'), (15, 'FamiliarIdentity.entityType:'),
                 (20, 'ResourceLocation.equals:'), (23, 'ifne 62'), (61, 'return'),
                 (67, 'iconst_5'), (74, 'FamiliarIdentity.color:'), (81, 'ifge 87'),
                 (90, 'AbstractSpellCastingPet.getLayerColor:'), (100, 'ifge 108'), (112, 'mix:'),
                 (115, 'AbstractSpellCastingPet.setLayerColor:'), (128, 'ItemStack.remove:'), (137, 'finish:')],
        'finish': [(12, 'Level.playSound:'), (20, 'AbstractSpellCastingPet.triggerAnim:'),
                   (24, 'FamiliarManager.updateFamiliarData:'), (32, 'FamiliarSync.snapshot:'),
                   (37, 'FamiliarCompendium.discover:')],
        'mix': [(18, 'idiv'), (38, 'idiv'), (52, 'idiv'), (56, 'max:'), (60, 'max:'),
                (66, 'fdiv'), (86, 'ifle 143'), (93, 'fdiv'), (104, 'Math.round:'),
                (107, 'Math.min:'), (135, 'Math.round:'), (138, 'Math.min:'), (155, 'ireturn')],
    },
}


VESSEL_IDENTITY = 'data/FamiliarIdentity'
VESSEL_INTERACT = 'event/FamiliarIdentityHandler'
VESSEL_RESOURCE = 'Lnet/minecraft/resources/ResourceLocation;'
VESSEL_RECORD_CODEC = '(Lcom/mojang/serialization/codecs/RecordCodecBuilder$Instance;)Lcom/mojang/datafixers/kinds/App;'
VESSEL_IDENTITY_BINDINGS = (
    ('<clinit>', '()V', 0, 6, LIB_PREFIX + VESSEL_IDENTITY, 'lambda$static$0', VESSEL_RECORD_CODEC),
    ('lambda$static$0', VESSEL_RECORD_CODEC, 11, 5, LIB_PREFIX + VESSEL_IDENTITY, 'entityType', '()' + VESSEL_RESOURCE),
    ('lambda$static$0', VESSEL_RECORD_CODEC, 34, 5, LIB_PREFIX + VESSEL_IDENTITY, 'colors', '()Ljava/util/List;'),
    ('lambda$static$0', VESSEL_RECORD_CODEC, 46, 8, LIB_PREFIX + VESSEL_IDENTITY, '<init>', f'({VESSEL_RESOURCE}Ljava/util/List;)V'),
    ('<clinit>', '()V', 14, 5, LIB_PREFIX + VESSEL_IDENTITY, 'entityType', '()' + VESSEL_RESOURCE),
    ('<clinit>', '()V', 30, 5, LIB_PREFIX + VESSEL_IDENTITY, 'colors', '()Ljava/util/List;'),
    ('<clinit>', '()V', 35, 8, LIB_PREFIX + VESSEL_IDENTITY, '<init>', f'({VESSEL_RESOURCE}Ljava/util/List;)V'),
)

VESSEL_LIBRARY_BINDINGS = {
    EGG_COMPONENTS: (
        ('<clinit>', '()V', 96, 6, LIB_PREFIX + EGG_COMPONENTS, 'lambda$static$5',
         '()Lnet/minecraft/core/component/DataComponentType;'),
    ),
    EGG_ITEM_REGISTRY: (
        ('<clinit>', '()V', 80, 8, LIB_PREFIX + 'item/IdentityVesselItem', '<init>', '()V'),
    ),
    VESSEL_IDENTITY: VESSEL_IDENTITY_BINDINGS,
}


def vessel_metadata(jar):
    with zipfile.ZipFile(jar) as archive:
        handler = class_metadata(archive.read(LIB_PREFIX + VESSEL_INTERACT + '.class'))
        identity = class_metadata(archive.read(LIB_PREFIX + VESSEL_IDENTITY + '.class'))
    fields = {field['name']: field['descriptor'] for field in identity['fields'] if not field['access'] & 0x0008}
    require(fields == {'entityType': VESSEL_RESOURCE, 'colors': 'Ljava/util/List;'},
            'vessel identity instance fields changed')
    listeners = [method for method in handler['methods'] if method['name'] == 'onEntityInteract'
                 and method['descriptor'] == '(Lnet/neoforged/neoforge/event/entity/player/PlayerInteractEvent$EntityInteract;)V']
    require(len(listeners) == 1, 'vessel listener declaration changed')
    class_annotations = handler['annotations']
    event_annotations = listeners[0]['annotations']
    visibility = 'RuntimeVisibleAnnotations'
    require({'visibility': visibility, 'type': 'Lnet/neoforged/fml/common/EventBusSubscriber;', 'values': {
        'modid': {'tag': 's', 'constant': 'familiarslib'},
        'bus': {'enum': ['Lnet/neoforged/fml/common/EventBusSubscriber$Bus;', 'GAME']},
    }} in class_annotations, 'vessel event bus changed')
    require({'visibility': visibility, 'type': 'Lnet/neoforged/bus/api/SubscribeEvent;', 'values': {
        'priority': {'enum': ['Lnet/neoforged/bus/api/EventPriority;', 'HIGHEST']},
    }} in event_annotations, 'vessel event priority changed')
    return {'identity_fields': fields, 'class_annotations': class_annotations, 'method_annotations': event_annotations}


def ritual_resources(jar, identity):
    seal = json.loads(INVENTORY_SEAL.read_bytes(), object_pairs_hook=unique_pairs)
    require(seal['publisher_artifact'] == identity, 'previous inventory uses a different Alshanex publisher')
    prior = seal['publisher_roster']['typed_ritual_recipes']
    with zipfile.ZipFile(jar) as archive:
        paths = sorted(path for path in archive.namelist() if path.startswith(PREFIX) and path.endswith('.json'))
        require(len(paths) == 19, 'publisher ritual count drift')
        recipes = {path[len(PREFIX):-5]: read_recipe(archive, path) for path in paths}
        plain_results = {
            name: json.loads(archive.read(recipes[name]['path']), object_pairs_hook=unique_pairs)['result']
            for name in PLAIN_OUTPUTS
        }
    require(recipes == prior, 'publisher ritual inventory drift')
    certified = {name: recipes[name] for name in (*TYPED_EGGS, *PLAIN_OUTPUTS, *TIER_OUTPUTS)}
    require(certified.keys() == recipes.keys(), 'certified stock ritual roster drift')
    for name, data in certified.items():
        inputs = data['peripheral_inputs']
        preserved = {item['ingredient'] for item in inputs if not item['consume']}
        require(len({item['ingredient'] for item in inputs}) == 4
                and all(item['count'] == 1 for item in inputs)
                and preserved == PRESERVED_INGREDIENTS.get(name, set()), 'manual recipe inputs drift: ' + name)
    for recipe, entity in TYPED_EGGS.items():
        data = recipes[recipe]
        require(data['central_item'] == 'minecraft:sniffer_egg'
                and data['result_item'] == EGG_ITEM_ID
                and data['familiar_type_declared'] == entity, 'typed egg recipe drift: ' + recipe)
    for name, center in TIER_CENTERS.items():
        require(recipes[name]['central_item'] == center, 'tier recipe center drift: ' + name)
    for name, result in PLAIN_OUTPUTS.items():
        require(recipes[name]['central_item'] == PLAIN_CENTERS[name] and plain_results[name] == result,
                'untyped recipe result drift: ' + name)
    return {
        'publisher_roster_reference': INVENTORY_SEAL.name,
        'publisher_recipe_resource_sha256': {name: data['resource_sha256'] for name, data in recipes.items()},
        'certified_manual_rituals': certified,
        'duplicate_vessel_declared_result': plain_results[DUPLICATE_VESSEL],
        'created_vessel_declared_result': plain_results[CREATE_VESSEL],
        'generic_egg_declared_result': plain_results[GENERIC_EGG],
        'duplicate_vessel_dynamic_component': 'familiarslib:familiar_identity',
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('alshanex', 'irons', 'familiarslib'):
        parser.add_argument('--' + name, type=Path, required=True)
    parser.add_argument('--javap', default='javap')
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--verify', action='store_true')
    mode.add_argument('--output', type=Path)
    args = parser.parse_args()
    alshanex = audit_jar(args.alshanex, PUBLISHER, args.javap, BASE,
                        ALTAR_METHODS | EGG_PROVIDER_METHODS | VESSEL_AUTOMATOR_METHODS)
    irons = audit_jar(args.irons, IRONS, args.javap, IRON_PREFIX, IRON_PARTICLES)
    library = audit_jar(args.familiarslib, LIBRARY, args.javap, LIB_PREFIX,
                        EGG_LIBRARY_METHODS | RECALL_LIBRARY_METHODS | VESSEL_LIBRARY_METHODS, (EGG_LOCALE,))
    result = canonical({
        'schema_version': 1, 'alshanex_version': '5.1', 'irons_version': '3.16.4',
        'familiarslib_version': '2.1', 'artifact_identity': 'EXACT_PUBLISHER_ONLY',
        'installed_artifact_identity': 'NOT_VERIFIED', 'claim_scope': 'STATIC_TECHNICAL_CATALOG_ONLY',
        'covered_route': 'MANUAL_ALTAR_AND_NATIVE_OUTPUT_CONSUMERS', 'ritual_automator': 'NOT_CERTIFIED',
        'mutating_hook': 'NOT_VERIFIED', 'physical_qa': 'NOT_TESTED', 'perk_certification': 'NOT_CERTIFIED',
        'mutation': 'NO_MUTATION', 'provider_universe_closed': False,
        'alshanex': alshanex, 'irons': irons, 'familiarslib': library,
        'altar_bytecode': scoped_bytecode(args.alshanex, args.javap, BASE, ALTAR_OVERLOADS, ALTAR_BINDINGS),
        'egg_factory_bytecode': scoped_bytecode(args.alshanex, args.javap, BASE, {}, EGG_PROVIDER_BINDINGS),
        'egg_library_bytecode': scoped_bytecode(args.familiarslib, args.javap, LIB_PREFIX,
                                                 EGG_LIBRARY_OVERLOADS, EGG_LIBRARY_BINDINGS),
        'recall_library_bytecode': scoped_bytecode(args.familiarslib, args.javap, LIB_PREFIX, {}, RECALL_LIBRARY_BINDINGS),
        'vessel_library_bytecode': scoped_bytecode(args.familiarslib, args.javap, LIB_PREFIX,
                                                    {}, VESSEL_LIBRARY_BINDINGS),
        'vessel_metadata': vessel_metadata(args.familiarslib),
        'familiar_tier_bytecode': audit_familiar_tiers(args.alshanex, args.irons, args.familiarslib, args.javap),
        'additional_egg_bytecode': audit_additional_eggs(args.alshanex, args.irons, args.javap),
        'truth_mirror_bytecode': audit_truth_mirror(args.alshanex, args.irons, args.familiarslib, args.javap),
        'station_bytecode': audit_ritual_stations(args.alshanex, args.familiarslib, args.javap),
        'irons_visual_bytecode': scoped_bytecode(args.irons, args.javap, IRON_PREFIX,
                                                 IRON_PARTICLE_OVERLOADS, IRON_PARTICLE_BINDINGS),
        **ritual_resources(args.alshanex, alshanex['publisher_artifact']),
    })
    if args.verify:
        require(result == SEAL.read_text(encoding='utf-8'), 'Alshanex 5.1 altar seal drift')
    else:
        args.output.write_text(result, encoding='utf-8')
    print('PASS: exact Alshanex 5.1 manual altar and native recipe outputs')


if __name__ == '__main__':
    main()
