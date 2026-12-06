#!/usr/bin/env python3
"""Replay the Alshanex 5.1 familiar survival contract against pinned publishers."""

import argparse
import json
from pathlib import Path
import zipfile

from alexscaves_1010_action_contract_audit import class_metadata
from alexscaves_1010_armor_material_audit import canonical, require, unique_pairs
from alshanex_403_archmage_ritual_contract import BASE
from alshanex_403_end_mayhem import IRON_PREFIX, LIB_PREFIX, audit_jar
from alshanex_51_fire_fist import IRONS, LIBRARY, PUBLISHER

HANDLER = 'event/FamiliarsStunHandler'
LIBRARY_HANDLER = 'event/FamiliarDeathEventHandler'
PET = 'entity/AbstractSpellCastingPet'
SEAL = Path(__file__).with_suffix('.json')
HOURGLASS = 'alshanex_familiars:cracked_hourglass'
TRINKET_TAG = 'data/curios/tags/item/familiar_trinket.json'
HOURGLASS_RECIPE = 'data/alshanex_familiars/recipe/alchemist_cauldron/cracked_hourglass.json'
LANGUAGE = 'assets/alshanex_familiars/lang/en_us.json'
ENGLISH_LABELS = {
    'guide.alshanex_familiars.familiologist_armor': 'Familiologist Armor',
    'item.alshanex_familiars.familiar_helmet': 'Familiologist Helmet',
    'item.alshanex_familiars.familiar_chestplate': 'Familiologist Chestplate',
    'item.alshanex_familiars.familiar_leggings': 'Familiologist Leggings',
    'item.alshanex_familiars.familiar_boots': 'Familiologist Boots',
    'item.alshanex_familiars.cracked_hourglass': 'Cracked Hourglass',
    'item.alshanex_familiars.cracked_hourglass.desc':
        'Halves the amount of time that familiars stay stunned when Familiologist Armor Set equipped.',
}

ALSHANEX_METHODS = {
    HANDLER: {
        'onLivingDeath': [
            (1, 'LivingDeathEvent.getEntity:'), (7, 'Level.isClientSide:'), (10, 'ifeq 14'),
            (20, 'class ' + LIB_PREFIX + PET), (23, 'ifeq 154'),
            (32, 'AbstractSpellCastingPet.getSummoner:'), (37, 'class net/minecraft/server/level/ServerPlayer'),
            (40, 'ifeq 154'), (49, 'ArmorSetUtils.hasCompleteFamiliarSet:'), (52, 'ifeq 154'),
            (56, 'FamiliarRoster.of:'), (62, 'AbstractSpellCastingPet.getUUID:'),
            (65, 'FamiliarRoster.hasFamiliar:'), (68, 'ifeq 154'),
            (73, 'FamiliarManager.refreshSummonedFamiliars:'), (76, 'iconst_1'),
            (78, 'FamiliarRoster.getSummonedFamiliarCount:'), (81, 'Math.max:'),
            (86, 'Config.STUN_TIME_PER_FAMILIAR:'), (95, 'Integer.intValue:'),
            (98, 'bipush 20'), (100, 'imul'), (107, 'imul'),
            (111, 'ItemRegistry.CRACKED_HOURGLASS:'), (122, 'CurioUtils.isWearingCurio:'),
            (125, 'ifeq 134'), (130, 'iconst_2'), (131, 'idiv'),
            (136, 'AbstractSpellCastingPet.getMaxHealth:'), (139, 'AbstractSpellCastingPet.setHealth:'),
            (143, 'iconst_1'), (144, 'LivingDeathEvent.setCanceled:'),
            (148, 'iconst_1'), (151, 'AbstractSpellCastingPet.setStunned:'),
        ],
    },
    'Config': {'<clinit>': [
        (18, 'String stunTimePerFamiliar'), (20, 'iconst_5'), (21, 'iconst_1'),
        (22, 'int 2147483647'), (24, 'ModConfigSpec$Builder.defineInRange:'),
        (27, 'Field STUN_TIME_PER_FAMILIAR:'),
    ]},
    'AlshanexFamiliarsMod': {'<init>': [
        (98, 'ModConfig$Type.SERVER:'), (101, 'Config.SPEC:'), (104, 'ModContainer.registerConfig:'),
    ]},
    'util/ArmorSetUtils': {'hasCompleteFamiliarSet': [
        (0, 'AFArmorSets.FAMILIAR_SET:'), (4, 'ArmorSetDefinition.isFullSetEquipped:'),
    ]},
    'registry/AFArmorSets': {'<clinit>': [
        (4, 'String familiar_armor'), (6, 'ItemRegistry.FAMILIAR_HELMET:'),
        (9, 'ItemRegistry.FAMILIAR_CHESTPLATE:'), (12, 'ItemRegistry.FAMILIAR_LEGGINGS:'),
        (15, 'ItemRegistry.FAMILIAR_BOOTS:'), (31, 'Field FAMILIAR_SET:'),
    ]},
    'registry/ItemRegistry': {'<clinit>': [
        (351, 'String cracked_hourglass'), (359, 'DeferredRegister.register:'),
        (362, 'Field CRACKED_HOURGLASS:'), (1159, 'String familiar_helmet'),
        (1170, 'Field FAMILIAR_HELMET:'), (1176, 'String familiar_chestplate'),
        (1187, 'Field FAMILIAR_CHESTPLATE:'), (1193, 'String familiar_leggings'),
        (1204, 'Field FAMILIAR_LEGGINGS:'), (1210, 'String familiar_boots'),
        (1221, 'Field FAMILIAR_BOOTS:'),
    ]},
}

LIBRARY_METHODS = {
    'util/familiars/FamiliarDeathStorageHandler': {'notifyFamiliarDeath': [
        (4, 'Level.isClientSide:'), (12, 'AbstractSpellCastingPet.getUUID:'),
        (46, 'ServerLevel.getBlockEntity:'), (51, 'class ' + LIB_PREFIX + 'block/entity/AbstractFamiliarStorageBlockEntity'),
        (66, 'AbstractFamiliarStorageBlockEntity.handleFamiliarDeath:'),
    ]},
    'block/entity/AbstractFamiliarStorageBlockEntity': {'handleFamiliarDeath': [
        (19, 'Field outsideFamiliars:'), (23, 'Set.remove:'),
        (30, 'Field storedFamiliars:'), (34, 'Set.remove:'),
        (45, 'ifeq 139'), (59, 'FamiliarSavedData.removeHoused:'),
        (64, 'setChanged:'), (68, 'syncToClient:'), (136, 'ServerPlayer.displayClientMessage:'),
    ]},
    LIBRARY_HANDLER: {'onLivingDeath': [
        (7, 'Level.isClientSide:'), (20, 'class ' + LIB_PREFIX + PET),
        (32, 'AbstractSpellCastingPet.getSummoner:'), (56, 'FamiliarAdvancementsHelper.hasRevivalAdvancement:'),
        (71, 'float 80.0f'), (83, 'fdiv'), (91, 'float 80.0f'), (93, 'fsub'),
        (103, 'MagicData.setMana:'), (124, 'LivingDeathEvent.setCanceled:'), (130, 'findBoundSoulLink:'),
        (152, 'LivingDeathEvent.setCanceled:'), (158, 'ItemStack.shrink:'), (179, 'findBoundSoulLink:'),
        (199, 'LivingDeathEvent.setCanceled:'), (204, 'ItemStack.shrink:'), (221, 'handleDeath:'),
    ]},
    'util/armor_sets/ArmorSetDefinition': {'isFullSetEquipped': [
        (1, 'EquipmentSlot.HEAD:'), (9, 'EquipmentSlot.CHEST:'),
        (17, 'EquipmentSlot.LEGS:'), (26, 'EquipmentSlot.FEET:'),
        (35, 'ItemStack.isEmpty:'), (46, 'Field helmet:'), (54, 'if_acmpne 134'),
        (58, 'ItemStack.isEmpty:'), (69, 'Field chestplate:'), (77, 'if_acmpne 134'),
        (82, 'ItemStack.isEmpty:'), (94, 'Field leggings:'), (102, 'if_acmpne 134'),
        (107, 'ItemStack.isEmpty:'), (119, 'Field boots:'), (127, 'if_acmpne 134'),
    ]},
    'data/FamiliarRoster': {
        'of': [(5, 'AttachmentRegistry.PLAYER_FAMILIAR_DATA:'), (15, 'FamiliarSavedData.get:')],
        'hasFamiliar': [(5, 'FamiliarSavedData.contains:')],
        'getFamiliarIds': [(4, 'FamiliarSavedData.ids:')],
        'getSummonedFamiliarCount': [(4, 'PlayerFamiliarData.getSummonedFamiliarCount:')],
        'retainSummoned': [(5, 'PlayerFamiliarData.retainSummoned:')],
        'addSummonedFamiliar': [(5, 'PlayerFamiliarData.addSummonedFamiliar:')],
    },
    'data/PlayerFamiliarData': {'getSummonedFamiliarCount': [
        (1, 'Field summonedFamiliarIds:'), (4, 'Set.size:'),
    ]},
    'util/familiars/FamiliarManager': {'refreshSummonedFamiliars': [
        (1, 'ServerPlayer.serverLevel:'), (14, 'FamiliarRoster.getFamiliarIds:'),
        (49, 'ServerLevel.getEntity:'), (56, 'class ' + LIB_PREFIX + PET),
        (71, 'AbstractSpellCastingPet.getSummoner:'), (74, 'ifnull 98'),
        (79, 'AbstractSpellCastingPet.getSummoner:'), (83, 'LivingEntity.is:'), (86, 'ifeq 98'),
        (92, 'Set.add:'), (108, 'InvokeDynamic #0:test:'),
        (113, 'FamiliarRoster.retainSummoned:'), (123, 'InvokeDynamic #1:accept:'), (128, 'Set.forEach:'),
    ]},
    'util/CurioUtils': {
        'isWearingCurio': [(1, 'CuriosApi.getCuriosInventory:'), (5, 'InvokeDynamic #0:apply:'), (10, 'Optional.map:'),
                           (13, 'iconst_0'), (17, 'Optional.orElse:')],
        'lambda$isWearingCurio$1': [(2, 'InvokeDynamic #9:test:'),
                                   (7, 'ICuriosItemHandler.findCurios:'), (12, 'List.isEmpty:')],
        'lambda$isWearingCurio$0': [(1, 'ifnull 16'), (6, 'ItemStack.is:')],
    },
    PET: {
        'getOwnerUUID': [(4, 'Field DATA_ID_OWNER_UUID:'), (7, 'SynchedEntityData.get:')],
        'getSummoner': [(5, 'Field cachedSummoner:'), (9, 'getOwnerUUID:'), (12, 'OwnerHelper.getAndCacheOwner:')],
        'setStunned': [(4, 'Field DATA_STUNNED:'), (11, 'SynchedEntityData.set:'), (15, 'ifeq 38'),
                       (20, 'Field stunTimer:'), (24, 'aconst_null'), (25, 'setTarget:'),
                       (32, 'PathNavigation.stop:'), (39, 'iconst_0'), (40, 'Field stunTimer:')],
        'isStunned': [(4, 'Field DATA_STUNNED:'), (7, 'SynchedEntityData.get:')],
        'tick': [(1, 'AbstractSpellCastingMob.tick:'), (58, 'Level.isClientSide:'), (65, 'isStunned:'),
                 (76, 'spawnStunParticles:'), (83, 'Level.isClientSide:'), (90, 'isStunned:'),
                 (97, 'handleStunTick:')],
        'handleStunTick': [(1, 'isStunned:'), (14, 'MagicData.isCasting:'), (23, 'cancelCast:'),
                           (27, 'Field stunTimer:'), (30, 'ifle 64'), (39, 'isub'), (40, 'Field stunTimer:'),
                           (47, 'ifgt 64'), (53, 'setStunned:'), (58, 'getMaxHealth:'), (61, 'heal:')],
        'hurt': [(2, 'isInvulnerableTo:')],
        'isInvulnerableTo': [(12, 'isAlliedTo:'), (21, 'isStunned:'), (24, 'ifeq 29'), (27, 'iconst_1')],
        'isImmobile': [(8, 'isStunned:')],
        'canAttack': [(1, 'isImmobile:')],
        'canBeAffected': [(1, 'isStunned:'), (7, 'iconst_0')],
        'travel': [(1, 'isImmobile:'), (8, 'Vec3.ZERO:')],
        'isPickable': [(1, 'isStunned:')],
        'canBeSeenAsEnemy': [(1, 'isStunned:')],
        'addAdditionalSaveData': [(320, 'String IsStunned'), (327, 'CompoundTag.putBoolean:'),
                                  (331, 'String StunTimer'), (338, 'CompoundTag.putInt:')],
        'readAdditionalSaveData': [(541, 'String IsStunned'), (544, 'CompoundTag.contains:'),
                                   (547, 'ifeq 578'), (551, 'String StunTimer'),
                                   (554, 'CompoundTag.contains:'), (557, 'ifeq 578'),
                                   (565, 'CompoundTag.getBoolean:'), (572, 'CompoundTag.getInt:'),
                                   (575, 'setStunned:')],
        'die': [(4, 'Level.isClientSide:'), (7, 'ifne 14'), (11, 'onDeathHelper:'),
                (15, 'getIsInHouse:'), (21, 'ifeq 35'), (25, 'Field housePosition:'),
                (28, 'ifnull 35'), (32, 'FamiliarDeathStorageHandler.notifyFamiliarDeath:'),
                (37, 'AbstractSpellCastingMob.die:')],
        'onDeathHelper': [(17, 'LivingEntity.getCombatTracker:'), (20, 'CombatTracker.getDeathMessage:'),
                          (35, 'GameRules.RULE_SHOWDEATHMESSAGES:'), (41, 'ifeq 71'),
                          (45, 'getSummoner:'), (52, 'class net/minecraft/server/level/ServerPlayer'),
                          (55, 'ifeq 71'),
                          (68, 'ServerPlayer.sendSystemMessage:')],
    },
}

IRONS_METHODS = {
    'util/OwnerHelper': {'getAndCacheOwner': [
        (5, 'LivingEntity.isAlive:'), (18, 'class net/minecraft/server/level/ServerLevel'),
        (31, 'ServerLevel.getEntity:'), (38, 'class net/minecraft/world/entity/LivingEntity'),
    ]},
    'entity/mobs/abstract_spell_casting_mob/AbstractSpellCastingMob': {
        'cancelCast': [(1, 'isCasting:'), (11, 'Level.isClientSide:'), (29, 'Field DATA_CANCEL_CAST:'),
                       (59, 'SynchedEntityData.set:'), (63, 'castComplete:')],
        'castComplete': [(7, 'ifne 47'), (14, 'ifnull 54'), (40, 'iconst_0'), (41, 'AbstractSpell.onServerCastComplete:'),
                         (51, 'MagicData.resetCastingState:'), (56, 'Field castingSpell:')],
    },
}


def death_registration(archive, owner, mod_id, priority):
    metadata = class_metadata(archive.read(owner + '.class'))
    descriptor = '(Lnet/neoforged/neoforge/event/entity/living/LivingDeathEvent;)V'
    methods = [entry for entry in metadata['methods']
               if entry['name'] == 'onLivingDeath' and entry['descriptor'] == descriptor]
    require(len(methods) == 1 and methods[0]['access'] & 0x0009 == 0x0009,
            'missing public static LivingDeathEvent handler: ' + owner)
    annotation = {
        'visibility': 'RuntimeVisibleAnnotations',
        'type': 'Lnet/neoforged/bus/api/SubscribeEvent;',
        'values': {'priority': {'enum': ['Lnet/neoforged/bus/api/EventPriority;', priority]}},
    }
    subscriber = {
        'visibility': 'RuntimeVisibleAnnotations',
        'type': 'Lnet/neoforged/fml/common/EventBusSubscriber;',
        'values': {'modid': {'tag': 's', 'constant': mod_id}},
    }
    require(annotation in methods[0]['annotations'], 'death handler annotation drift: ' + owner)
    require(subscriber in metadata['annotations'], 'death handler modid drift: ' + owner)
    return {'handler': annotation, 'subscriber': subscriber}


def publisher_metadata(alshanex, familiarslib):
    with zipfile.ZipFile(alshanex) as archive:
        alshanex_event = death_registration(archive, BASE + HANDLER, 'alshanex_familiars', 'HIGHEST')
        tag = json.loads(archive.read(TRINKET_TAG), object_pairs_hook=unique_pairs)
        require(tag['values'].count(HOURGLASS) == 1, 'Cracked Hourglass trinket tag drift')
        language = json.loads(archive.read(LANGUAGE), object_pairs_hook=unique_pairs)
        labels = {key: language.get(key) for key in ENGLISH_LABELS}
        require(labels == ENGLISH_LABELS, 'Familiologist or Cracked Hourglass English label drift')
    with zipfile.ZipFile(familiarslib) as archive:
        familiarslib_event = death_registration(archive, LIB_PREFIX + LIBRARY_HANDLER, 'familiarslib', 'HIGH')
        bootstraps = {}
        curios = LIB_PREFIX + 'util/CurioUtils'
        manager = LIB_PREFIX + 'util/familiars/FamiliarManager'
        for owner, expected in (
            (curios, {
                0: (6, 10, curios, 'lambda$isWearingCurio$1',
                    '(Lnet/minecraft/world/item/Item;Ltop/theillusivec4/curios/api/type/capability/ICuriosItemHandler;)Ljava/lang/Boolean;'),
                9: (6, 10, curios, 'lambda$isWearingCurio$0',
                    '(Lnet/minecraft/world/item/Item;Lnet/minecraft/world/item/ItemStack;)Z'),
            }),
            (manager, {
                0: (9, 11, 'java/util/Set', 'contains', '(Ljava/lang/Object;)Z'),
                1: (5, 10, LIB_PREFIX + 'data/FamiliarRoster', 'addSummonedFamiliar', '(Ljava/util/UUID;)V'),
            }),
        ):
            metadata = class_metadata(archive.read(owner + '.class'))
            for index, (kind, tag, target, method, descriptor) in expected.items():
                binding = metadata['bootstrap_methods'][index]
                reference = {'reference_kind': kind, 'reference': [tag, target, [12, method, descriptor]]}
                require(binding['handle']['reference'][1] == 'java/lang/invoke/LambdaMetafactory'
                        and binding['arguments'][1] == reference,
                        f'bootstrap binding drift: {owner} #{index}')
                bootstraps[f'{owner}#{index}'] = binding
    return {'alshanex_living_death': alshanex_event, 'familiarslib_living_death': familiarslib_event,
            'hourglass_trinket_tag_entry': HOURGLASS, 'english_labels': labels, 'bootstrap_bindings': bootstraps}


def audit(alshanex, familiarslib, irons, javap):
    return {
        'schema_version': 1, 'artifact_identity': 'EXACT_PUBLISHER_ONLY',
        'installed_artifact_identity': 'NOT_VERIFIED', 'claim_scope': 'STATIC_TECHNICAL_CATALOG_ONLY',
        'mutating_hook': 'NOT_VERIFIED', 'physical_qa': 'NOT_TESTED', 'perk_certification': 'NOT_CERTIFIED',
        'mutation': 'NO_MUTATION', 'provider_universe_closed': False,
        'alshanex_5_1': audit_jar(alshanex, PUBLISHER, javap, BASE, ALSHANEX_METHODS,
                                 (TRINKET_TAG, HOURGLASS_RECIPE, LANGUAGE)),
        'familiarslib_2_1': audit_jar(familiarslib, LIBRARY, javap, LIB_PREFIX, LIBRARY_METHODS),
        'irons_3_16_4': audit_jar(irons, IRONS, javap, IRON_PREFIX, IRONS_METHODS),
        'publisher_metadata': publisher_metadata(alshanex, familiarslib),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--alshanex', type=Path, required=True)
    parser.add_argument('--familiarslib', type=Path, required=True)
    parser.add_argument('--irons', type=Path, required=True)
    parser.add_argument('--javap', default='javap')
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--verify', action='store_true')
    mode.add_argument('--output', type=Path)
    args = parser.parse_args()
    evidence = canonical(audit(args.alshanex, args.familiarslib, args.irons, args.javap))
    if args.verify:
        require(evidence == SEAL.read_text(encoding='utf-8'), 'Alshanex 5.1 familiar survival seal drift')
    else:
        args.output.write_text(evidence, encoding='utf-8')
    print('PASS: Alshanex 5.1 familiar survival and FamiliarsLib 2.1 death listener')


if __name__ == '__main__':
    main()
