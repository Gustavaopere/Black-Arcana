#!/usr/bin/env python3
"""Replay the 5.1 manual altar, typed eggs and identity vessel on pinned publishers."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import zipfile

from alexscaves_1010_action_contract_audit import class_metadata
from alexscaves_1010_armor_material_audit import canonical, require, unique_pairs
from alshanex_403_archmage_ritual_contract import BASE
from alshanex_403_end_mayhem import IRON_PREFIX, LIB_PREFIX, audit_jar
from alshanex_51_fire_fist import IRONS, LIBRARY, PUBLISHER, PREFIX, SEAL as INVENTORY_SEAL, read_recipe
from alshanex_51_megido import scoped_bytecode

SEAL = INVENTORY_SEAL.with_name('EXACT-5.1-RITUAL-ALTAR.json')
TYPED_EGGS = {
    'archmage_shard': 'alshanex_familiars:archmage_pet',
    'dragon_warrior_shard': 'alshanex_familiars:dragon_warrior_pet',
    'druid_shard': 'alshanex_familiars:druid_pet',
}
DUPLICATE_VESSEL = 'duplicate_identity_vessel'
VESSEL_ITEM = 'familiarslib:identity_vessel'
PRESERVED_INGREDIENTS = {
    'druid_shard': {'minecraft:spore_blossom'},
    DUPLICATE_VESSEL: {VESSEL_ITEM, 'irons_spellbooks:arcane_rune', 'minecraft:sculk_catalyst'},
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
                     (30, 'String archmage_pet'), (37, 'DeferredRegister.register:'),
                     (40, 'Field ARCHMAGE_PET:'), (94, 'String druid_pet'),
                     (101, 'DeferredRegister.register:'), (104, 'Field DRUID_PET:'),
                     (219, 'String dragon_warrior_pet'),
                     (226, 'DeferredRegister.register:'), (229, 'Field DRAGON_WARRIOR_PET:')],
        'lambda$static$1': [(8, 'EntityType$Builder.of:'), (13, 'EntityType$Builder.sized:'),
                            (27, 'String archmage_pet'), (35, 'EntityType$Builder.build:')],
        'lambda$static$5': [(8, 'EntityType$Builder.of:'), (13, 'EntityType$Builder.sized:'),
                            (27, 'String druid_pet'), (35, 'EntityType$Builder.build:')],
        'lambda$static$12': [(8, 'EntityType$Builder.of:'), (13, 'EntityType$Builder.sized:'),
                             (27, 'String dragon_warrior_pet'), (35, 'EntityType$Builder.build:')],
    },
    EGG_ARCHMAGE: {'<init>': [(3, 'AbstractFlyingSpellCastingPet."<init>":')]},
    EGG_DRAGON_WARRIOR: {'<init>': [(3, 'AbstractFlyingMeleeSpellCastingPet."<init>":')]},
    EGG_DRUID: {'<init>': [(3, 'AbstractTerrestrianSpellCastingPet."<init>":')]},
}

EGG_PROVIDER_BINDINGS = {
    EGG_ENTITY_REGISTRY: (
        ('<clinit>', '()V', 32, 6, BASE + EGG_ENTITY_REGISTRY, 'lambda$static$1', f'(){EGG_ENTITY_TYPE}'),
        ('<clinit>', '()V', 96, 6, BASE + EGG_ENTITY_REGISTRY, 'lambda$static$5', f'(){EGG_ENTITY_TYPE}'),
        ('<clinit>', '()V', 221, 6, BASE + EGG_ENTITY_REGISTRY, 'lambda$static$12', f'(){EGG_ENTITY_TYPE}'),
        ('lambda$static$1', f'(){EGG_ENTITY_TYPE}', 0, 8, BASE + EGG_ARCHMAGE, '<init>', EGG_CREATE),
        ('lambda$static$5', f'(){EGG_ENTITY_TYPE}', 0, 8, BASE + EGG_DRUID, '<init>', EGG_CREATE),
        ('lambda$static$12', f'(){EGG_ENTITY_TYPE}', 0, 8, BASE + EGG_DRAGON_WARRIOR, '<init>', EGG_CREATE),
    ),
}

EGG_LIBRARY_METHODS = {
    EGG_COMPONENTS: {
        '<clinit>': [(0, 'Registries.DATA_COMPONENT_TYPE:'), (3, 'String familiarslib'),
                     (94, 'String familiar_identity'), (101, 'DeferredRegister.register:'),
                     (104, 'Field FAMILIAR_IDENTITY:'), (158, 'String familiar_type'), (165, 'DeferredRegister.register:'),
                     (168, 'Field FAMILIAR_TYPE:')],
        'lambda$static$5': [(3, 'FamiliarIdentity.CODEC:'), (6, 'DataComponentType$Builder.persistent:'),
                            (9, 'FamiliarIdentity.STREAM_CODEC:'),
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
        'useOn': [(17, 'isBound:'), (23, 'familiarType:'), (38, 'ifne 74'), (43, 'ifnull 74'),
                  (51, 'Level.getBlockEntity:'), (58, 'class ' + LIB_PREFIX + EGG_BED),
                  (80, 'AbstractFamiliarBedBlockEntity.isBedTaken:'), (83, 'ifeq 121'),
                  (122, 'Level.isClientSide:'), (125, 'ifne 217'),
                  (130, 'ifeq 146'), (134, 'ComponentRegistry.BOUND_FAMILIAR:'),
                  (157, 'DefaultedRegistry.getKey:'), (164, 'Player.getUUID:'),
                  (176, 'FamiliarEggColors.defaultColor:'), (179, 'BoundFamiliar.fresh:'),
                  (189, 'Level.getGameTime:'), (192, 'AbstractFamiliarBedBlockEntity.placeEgg:'),
                  (196, 'iconst_1'), (197, 'ItemStack.shrink:')],
    },
    EGG_BOUND: {
        'fresh': [],
        'type': [(4, 'String id'), (6, 'CompoundTag.getString:'), (9, 'ResourceLocation.tryParse:')],
        'owner': [(1, 'Field owner:')],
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
        'tick': [(26, 'ServerLevel.getGameTime:'), (29, 'AbstractFamiliarBedBlockEntity.getEggProgress:'),
                 (36, 'fconst_1'), (38, 'ifge 190'), (198, 'BoundFamiliar.owner:'),
                 (201, 'PlayerList.getPlayer:'), (208, 'ifnull 220'),
                 (213, 'ServerPlayer.serverLevel:'), (217, 'if_acmpeq 221'),
                 (287, 'FamiliarRoster.canTameMoreFamiliars:'),
                 (321, 'FamiliarManager.refreshSummonedFamiliars:'),
                 (326, 'FamiliarRoster.getSummonedFamiliarCount:'), (329, 'bipush 10'),
                 (331, 'if_icmplt 355'), (440, 'BoundFamiliar.fresh:'), (451, 'hatchNew:')],
        'hatchNew': [(1, 'BoundFamiliar.type:'), (20, 'DefaultedRegistry.getOptional:'),
                     (42, 'EntityType.create:'), (53, 'class ' + LIB_PREFIX + 'entity/AbstractSpellCastingPet'),
                     (88, 'popEgg:'), (93, 'AbstractFamiliarBedBlockEntity.takeEgg:'),
                     (98, 'AbstractFamiliarBedBlockEntity.getSleepPosition:'),
                     (143, 'AbstractSpellCastingPet.moveTo:'), (149, 'ServerPlayer.getUUID:'),
                     (152, 'AbstractSpellCastingPet.setOwnerUUID:'), (157, 'setPersistenceRequired:'),
                     (163, 'ServerLevel.addFreshEntity:'), (166, 'pop'), (174, 'float 0.5f'),
                     (177, 'AbstractSpellCastingPet.setHealth:'), (198, 'FamiliarRoster.tryAddTamedFamiliar:'),
                     (201, 'ifne 223'), (206, 'AbstractSpellCastingPet.discard:'), (215, 'long 6000l'),
                     (218, 'lsub'), (219, 'AbstractFamiliarBedBlockEntity.placeEgg:'),
                     (230, 'FamiliarRoster.addSummonedFamiliar:'),
                     (260, 'FamiliarCompendium.discover:'), (266, 'AbstractSpellCastingPet.onAdoptedBy:')],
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
        vessel = json.loads(archive.read(recipes[DUPLICATE_VESSEL]['path']), object_pairs_hook=unique_pairs)
    require(recipes == prior, 'publisher ritual inventory drift')
    certified = {name: recipes[name] for name in (*TYPED_EGGS, DUPLICATE_VESSEL)}
    for name, data in certified.items():
        inputs = data['peripheral_inputs']
        preserved = {item['ingredient'] for item in inputs if not item['consume']}
        require(len({item['ingredient'] for item in inputs}) == 4
                and all(item['count'] == 1 for item in inputs)
                and preserved == PRESERVED_INGREDIENTS.get(name, set()), 'manual recipe inputs drift: ' + name)
    for recipe, entity in TYPED_EGGS.items():
        data = recipes[recipe]
        require(data['central_item'] == 'minecraft:sniffer_egg'
                and data['result_item'] == 'familiarslib:familiar_egg'
                and data['familiar_type_declared'] == entity, 'typed egg recipe drift: ' + recipe)
    require(vessel['central_item'] == {'item': VESSEL_ITEM}
            and vessel['result'] == {'id': VESSEL_ITEM, 'count': 1}, 'identity vessel recipe drift')
    return {
        'publisher_roster_reference': INVENTORY_SEAL.name,
        'publisher_recipe_resource_sha256': {name: data['resource_sha256'] for name, data in recipes.items()},
        'certified_manual_rituals': certified,
        'duplicate_vessel_declared_result': vessel['result'],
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
    alshanex = audit_jar(args.alshanex, PUBLISHER, args.javap, BASE, ALTAR_METHODS | EGG_PROVIDER_METHODS | VESSEL_AUTOMATOR_METHODS)
    irons = audit_jar(args.irons, IRONS, args.javap, IRON_PREFIX, IRON_PARTICLES)
    library = audit_jar(args.familiarslib, LIBRARY, args.javap, LIB_PREFIX, EGG_LIBRARY_METHODS | VESSEL_LIBRARY_METHODS)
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
        'vessel_library_bytecode': scoped_bytecode(args.familiarslib, args.javap, LIB_PREFIX,
                                                    {}, VESSEL_LIBRARY_BINDINGS),
        'vessel_metadata': vessel_metadata(args.familiarslib),
        'irons_visual_bytecode': scoped_bytecode(args.irons, args.javap, IRON_PREFIX,
                                                 IRON_PARTICLE_OVERLOADS, IRON_PARTICLE_BINDINGS),
        **ritual_resources(args.alshanex, alshanex['publisher_artifact']),
    })
    if args.verify:
        require(result == SEAL.read_text(encoding='utf-8'), 'Alshanex 5.1 altar seal drift')
    else:
        args.output.write_text(result, encoding='utf-8')
    print('PASS: exact Alshanex 5.1 manual altar, typed egg and identity vessel contracts')


if __name__ == '__main__':
    main()
