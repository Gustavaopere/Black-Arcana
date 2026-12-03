#!/usr/bin/env python3
"""Replay Ice Chamber targeting, impact branches and candidate acquisition paths."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import zipfile

from alexscaves_1010_armor_material_audit import ClassReader, canonical, digest, require, unique_pairs
from alshanex_403_archmage_ritual_contract import BASE
from alshanex_403_end_mayhem import IRON_PREFIX, LIB_PREFIX, audit_jar
from alshanex_51_end_mayhem import CP_OPERAND, disassemble
from alshanex_51_fire_fist import IRONS, LIBRARY, PUBLISHER

SEAL = (Path(__file__).resolve().parents[2] / 'wiki/modpack-catalog/providers/✅-alshanex-familiars'
        / 'EXACT-5.1-ICE-CHAMBER.json')
SHARED_SEAL = SEAL.with_name('EXACT-5.1-ICE-AGE.json')
ID = 'alshanex_familiars:ice_chamber'
SPELL = 'spells/IceChamberSpell'
RAYCAST = 'api/util/RaycastBuilder'
UTILS = 'api/util/Utils'
REROLL = 'util/reroll/ArchmageRerollHelper'
STATION = 'block/entity/ScrollRerollStationBlockEntity'
TAG_PREFIX = 'data/alshanex_familiars/tags/irons_spellbooks/spells/'
STATION_ONLY = TAG_PREFIX + 'station_only_roll.json'
FROSTLING_ATTACK = TAG_PREFIX + 'frostling/attack.json'
LANGUAGE = 'assets/alshanex_familiars/lang/en_us.json'
PROVIDER_METHODS = {
    'registry/PetSpellRegistry': {
        '<clinit>': [(37, 'class ' + BASE + SPELL), (44, 'registerSpell:'), (47, 'Field ICE_CHAMBER:')],
    },
    SPELL: {
        '<init>': [
            (11, 'String ice_chamber'), (27, 'SpellRarity.EPIC:'), (33, 'SchoolRegistry.ICE_RESOURCE:'),
            (39, 'iconst_5'), (43, 'double 15.0d'), (56, 'bipush 15'), (58, 'Field manaCostPerLevel:I'),
            (62, 'bipush 6'), (64, 'Field baseSpellPower:I'), (68, 'iconst_1'), (69, 'Field spellPowerPerLevel:I'),
            (73, 'bipush 10'), (75, 'Field castTime:I'), (79, 'bipush 25'), (81, 'Field baseManaCost:I'),
        ],
        'getCastType': [(0, 'CastType.LONG:')],
        'getRange': [(0, 'float 30.0f')],
        'getDamage': [(3, 'getSpellPower:'), (6, 'float 1.5f'), (9, 'fmul')],
        'getFreezeTime': [(3, 'getSpellPower:'), (6, 'float 15.0f'), (9, 'fmul'), (10, 'f2i')],
        'getUniqueInfo': [], 'getSpellResource': [],
        'allowCrafting': [(0, 'iconst_0')], 'allowLooting': [(0, 'iconst_0')],
        'getCastFinishSound': [(0, 'SoundRegistry.RAY_OF_FROST:')],
        'onCast': [
            (4, 'getRange:'), (7, 'iconst_1'), (8, 'float 0.15f'), (10, 'Utils.raycastForEntity:'),
            (16, 'class ' + IRON_PREFIX + 'entity/spells/ray_of_frost/RayOfFrostVisualEntity'),
            (34, 'Level.addFreshEntity:'), (37, 'pop'), (38, 'float 3.0f'),
            (47, 'HitResult$Type.ENTITY:'), (58, 'EntityHitResult.getEntity:'), (68, 'getDamage:'),
            (78, 'Entity.getTicksRequiredToFreeze:'), (84, 'getFreezeTime:'), (87, 'iadd'),
            (88, 'SpellDamageSource.setFreezeTicks:'), (91, 'DamageSources.applyDamage:'), (94, 'pop'),
            (113, 'DamageSources.isFriendlyFireBetween:'), (131, 'double 0.1d'), (136, 'iflt 154'),
            (147, 'getDamage:'), (151, 'ifgt 285'), (167, 'AlshanexFamiliarsTags.FREEZING_WHITELIST:'),
            (179, 'FrozenEntity.buildFrozenEntity:'), (232, 'FrozenEntity.setShatterDamage:'), (237, 'sipush 200'),
            (240, 'FrozenEntity.setDeathTimer:'), (261, 'LivingEntity.addEffect:'), (267, 'LivingEntity.kill:'),
            (275, 'LivingEntity.remove:'), (281, 'Level.addFreshEntity:'), (284, 'pop'),
            (287, 'Entity.blockPosition:'), (294, 'FrozenUtils.freezeSurroundingBlocks:'),
            (305, 'HitResult$Type.BLOCK:'), (308, 'if_acmpne 356'),
            (323, 'd2i'), (332, 'd2i'), (341, 'd2i'), (342, 'BlockPos."<init>":(III)V'),
            (353, 'FrozenUtils.freezeSurroundingBlocks:'), (384, 'bipush 50'),
            (393, 'MagicManager.spawnParticles:'), (404, 'AbstractSpell.onCast:'),
        ],
    },
    'entity/FrostlingPetEntity': {
        'createAttackGoal': [(0, 'AlshanexFamiliarsTags.FROSTLING_ATTACK_SPELLS:'),
                             (3, 'HelperMethods.getSpellsFromTag:'), (53, 'WizardAttackGoal.setSpells:'),
                             (84, 'fload_1'), (86, 'WizardAttackGoal.setSpellQuality:')],
        'getCompendiumSpells': [(0, 'AlshanexFamiliarsTags.FROSTLING_ATTACK_SPELLS:'),
                                (3, 'HelperMethods.getSpellsFromTag:')],
    },
    REROLL: {
        'creatableSpells': [(0, 'SpellRegistry.getEnabledSpells:'), (13, 'Stream.filter:'), (23, 'Stream.filter:')],
        'lambda$creatableSpells$0': [(1, 'SpellRegistry.none:'), (4, 'if_acmpeq 11')],
        'lambda$creatableSpells$1': [(1, 'AlshanexFamiliarsTags.STATION_ONLY_ROLL:'), (4, 'HelperMethods.isSpellInTag:'),
                                     (7, 'ifne 34'), (11, 'AbstractSpell.allowCrafting:'), (18, 'AbstractSpell.allowLooting:'),
                                     (34, 'iconst_1')],
        'supports': [(1, 'AbstractSpell.getMinRarity:'), (12, 'AbstractSpell.getMaxRarity:')],
        'reroll': [(7, 'SpellRarity.LEGENDARY:'), (14, 'bipush 100'), (16, 'RandomSource.nextInt:'), (21, 'iconst_5'), (22, 'if_icmpge 76'),
                   (79, 'creatableSpells:'), (130, 'RandomSource.nextInt:'), (168, 'AbstractSpell.getMinLevelForRarity:'),
                   (173, 'ISpellContainer.createScrollContainer:')],
        'lambda$reroll$2': [(2, 'supports:')],
    },
    STATION: {
        'tick': [(15, 'Level.isClientSide:'), (278, 'bipush 40'), (284, 'rerollHeld:')],
        'tryFetch': [(98, 'isInputCandidate:'), (111, 'iconst_1'), (113, 'IItemHandler.extractItem:')],
        'rerollHeld': [(54, 'ArchmageRerollHelper.reroll:'), (97, 'playRerollEffects:'),
                       (114, 'SpellFilter.matches:'), (148, 'startDelivery:')],
    },
    'util/AlshanexFamiliarsTags': {
        '<clinit>': [(280, 'String station_only_roll'), (288, 'Field STATION_ONLY_ROLL:'),
                     (692, 'String frostling/attack'), (701, 'Field FROSTLING_ATTACK_SPELLS:')],
    },
}
IRON_TARGET_METHODS = {
    'api/spells/AbstractSpell': {
        'getMinLevelForRarity': [(12, 'getMinRarity:'), (17, 'getMaxLevel:'), (39, 'iconst_1')],
    },
    'entity/mobs/goals/WizardAttackGoal': {
        'doSpellAction': [(78, 'getNextSpellType:'), (83, 'AbstractSpell.getMaxLevel:'),
                          (107, 'Mth.lerp:'), (111, 'f2i'), (115, 'Math.max:'),
                          (129, 'AbstractSpell.shouldAIStopCasting:'), (141, 'IMagicEntity.initiateCastSpell:')],
    },
    'api/util/Utils': {
        'raycastForEntity': [],
        'canHitWithRaycast': [
            (1, 'Entity.isPickable:'), (8, 'Entity.isAlive:'), (15, 'Entity.isSpectator:'),
        ],
        'checkEntityIntersecting': [
            (1, 'Entity.isMultipartEntity:'), (8, 'Entity.getParts:'),
            (51, 'AABB.inflate:'), (56, 'AABB.clip:'),
            (77, 'aload_0'), (80, 'EntityHitResult."<init>":'),
            (99, 'AABB.inflate:'), (104, 'AABB.clip:'),
        ],
    },
    'api/util/RaycastBuilder': {
        '<init>': [(15, 'InvokeDynamic #0:test:'), (20, 'Field filter:')],
        'begin': [(0, 'class io/redspace/ironsspellbooks/api/util/RaycastBuilder')],
        'start': [(2, 'Field start:')],
        'end': [(2, 'Field end:')],
        'checkForBlocks': [(2, 'Field checkForBlocks:Z')],
        'bbInflation': [(2, 'Field bbInflation:F')],
        'build': [(1, 'performRaycast:')],
        'performRaycast': [
            (28, 'Field checkForBlocks:Z'), (50, 'ClipContext$Block.COLLIDER:'),
            (53, 'ClipContext$Fluid.NONE:'), (63, 'Level.clip:'),
            (68, 'BlockHitResult.getLocation:'), (76, 'Entity.getBoundingBox:'),
            (87, 'AABB.expandTowards:'), (105, 'Field originEntity:'),
            (110, 'Field filter:'), (113, 'Level.getEntities:'),
            (157, 'Field bbInflation:F'), (160, 'Utils.checkEntityIntersecting:'),
            (170, 'HitResult$Type.MISS:'), (202, 'InvokeDynamic #1:applyAsDouble:'),
            (207, 'Comparator.comparingDouble:'), (210, 'List.sort:'), (217, 'iconst_0'),
            (218, 'List.get:'), (228, 'Field checkForBlocks:Z'), (234, 'aload_1'),
        ],
        'lambda$performRaycast$0': [(1, 'HitResult.getLocation:'), (8, 'Vec3.distanceToSqr:')],
    },
    'registries/EntityRegistry': {
        '<clinit>': [(1047, 'String ray_of_frost'), (1049, 'InvokeDynamic #158:get:'),
                     (1054, 'DeferredRegister.register:'), (1057, 'RAY_OF_FROST_VISUAL_ENTITY:')],
        'lambda$static$62': [(0, 'InvokeDynamic #33:create:'), (11, 'fconst_1'), (12, 'fconst_1'),
                             (13, 'EntityType$Builder.sized:'), (16, 'bipush 64'),
                             (18, 'EntityType$Builder.clientTrackingRange:')],
    },
    'entity/spells/ray_of_frost/RayOfFrostVisualEntity': {
        '<init>': [],
        'tick': [(11, 'bipush 15'), (13, 'if_icmple 20'), (17, 'discard:')],
        'shouldBeSaved': [(0, 'iconst_0')],
        'writeSpawnData': [(5, 'float 10.0f'), (8, 'f2i'), (9, 'writeInt:')],
        'readSpawnData': [(2, 'readInt:'), (6, 'float 10.0f'), (8, 'fdiv')],
    },
}

# Use these descriptor-specific anchors with the parsed disassembly. The
# existing inspect_class helper cannot anchor overloaded method names.
IRON_TARGET_OVERLOADS = {
    'api/util/Utils': {
        ('raycastForEntity', '(Lnet/minecraft/world/level/Level;Lnet/minecraft/world/entity/Entity;FZF)'
         'Lnet/minecraft/world/phys/HitResult;'): [
            (1, 'Entity.getEyePosition:'), (7, 'Entity.getLookAngle:'),
            (10, 'Vec3.normalize:'), (15, 'Vec3.scale:'), (20, 'Vec3.add:'),
            (27, 'RaycastBuilder.begin:'), (32, 'RaycastBuilder.start:'),
            (37, 'RaycastBuilder.end:'), (41, 'RaycastBuilder.checkForBlocks:'),
            (46, 'RaycastBuilder.bbInflation:'), (49, 'RaycastBuilder.build:'),
        ],
    },
    'entity/spells/ray_of_frost/RayOfFrostVisualEntity': {
        ('<init>', '(Lnet/minecraft/world/level/Level;Lnet/minecraft/world/phys/Vec3;'
         'Lnet/minecraft/world/phys/Vec3;Lnet/minecraft/world/entity/LivingEntity;)V'): [
            (1, 'EntityRegistry.RAY_OF_FROST_VISUAL_ENTITY:'), (17, 'double 0.75d'),
            (21, 'Vec3.subtract:'), (24, 'setPos:'), (30, 'Vec3.distanceTo:'),
            (34, 'Field distance:F'),
        ],
    },
}

LIB_METHODS = {
    'util/HelperMethods': {
        'getSpellsFromTag': [(8, 'SpellRegistry.getEnabledSpells:'), (43, 'Registry.getHolder:')],
        'isSpellInTag': [(12, 'AbstractSpell.getSpellResource:'), (15, 'Registry.getHolder:')],
        'lambda$isSpellInTag$1': [(2, 'Holder$Reference.is:')],
        'lambda$getSpellsFromTag$0': [(2, 'Holder$Reference.is:')],
    },
}
SHARED_CLASSES = {
    'alshanex': (BASE, ('registry/EntityRegistry', 'registry/BlockRegistry', 'entity/misc/FrozenEntity',
                        'util/FrozenUtils', 'block/IceSurfaceBlock', 'mixin/FrozenLivingEntityMixin',
                        'util/AlshanexFamiliarsTags')),
    'irons': (IRON_PREFIX, ('api/spells/AbstractSpell', 'api/registry/SchoolRegistry', 'api/spells/SchoolType',
                           'capabilities/magic/MagicManager', 'config/ServerConfigs', 'damage/DamageSources',
                           'damage/SpellDamageSource', 'entity/spells/AbstractMagicProjectile',
                           'entity/spells/icicle/IcicleProjectile', 'spells/ice/IcicleSpell',
                           'entity/mobs/goals/WizardAttackGoal')),
    'familiarslib': (LIB_PREFIX, ('entity/AbstractSpellCastingPet',)),
}


def shared_contracts(archives, current):
    prior = json.loads(SHARED_SEAL.read_bytes(), object_pairs_hook=unique_pairs)
    require(prior['spell_id'] == 'alshanex_familiars:ice_age', 'unexpected shared freezing seal')
    result = {}
    for group, (prefix, owners) in SHARED_CLASSES.items():
        evidence = prior[group]
        require(evidence['publisher_artifact'] == current[group]['publisher_artifact'],
                'shared evidence publisher drift: ' + group)
        hashes = {prefix + owner: evidence['classes'][prefix + owner]['class_sha256'] for owner in owners}
        resources = evidence['resource_sha256']
        with zipfile.ZipFile(archives[group]) as archive:
            for owner, sha256 in hashes.items():
                require(digest(archive.read(owner + '.class')) == sha256, 'shared class drift: ' + owner)
            for path, sha256 in resources.items():
                require(digest(archive.read(path)) == sha256, 'shared resource drift: ' + path)
        result[group] = {'class_sha256': hashes, 'resource_sha256': resources}
    return {'source': SHARED_SEAL.name, 'contracts': result}


def check_host_targeting(jar, java):
    result = {}
    for owner, methods in IRON_TARGET_OVERLOADS.items():
        parsed = disassemble(java, jar, IRON_PREFIX + owner)
        for (name, descriptor), anchors in methods.items():
            body = parsed[(name, descriptor)]
            for offset, expected in anchors:
                opcode, operand, symbol = body[offset]
                require(expected in symbol or ' '.join((opcode, operand)).strip() == expected,
                        f'overload anchor drift: {owner}.{name} @{offset}')
            result[owner + '.' + name] = {'descriptor': descriptor, 'anchors': anchors}

    owner = IRON_PREFIX + RAYCAST
    parsed = disassemble(java, jar, owner)
    with zipfile.ZipFile(jar) as archive:
        reader = ClassReader(archive.read(owner + '.class'))
    entity = 'Lnet/minecraft/world/entity/Entity;'
    hit = 'Lnet/minecraft/world/phys/HitResult;'
    constructor = f'(Lnet/minecraft/world/level/Level;{entity})V'
    for method, descriptor, offset, target in (
        ('<init>', constructor, 15, [6, IRON_PREFIX + UTILS, 'canHitWithRaycast', f'({entity})Z']),
        ('performRaycast', f'(){hit}', 202, [5, owner, 'lambda$performRaycast$0', f'({hit})D']),
    ):
        opcode, operand, _ = parsed[(method, descriptor)][offset]
        constant = CP_OPERAND.fullmatch(operand)
        require(opcode == 'invokedynamic' and constant is not None, 'missing raycast bootstrap: ' + method)
        tag, index, signature = reader.resolve(int(constant[1]))
        binding = reader.attributes['bootstrap_methods'][index]
        kind, target_owner, name, target_desc = target
        expect = {'reference_kind': kind, 'reference': [10, target_owner, [12, name, target_desc]]}
        require(tag == 18 and binding['handle']['reference'][1] == 'java/lang/invoke/LambdaMetafactory'
                and binding['handle']['reference'][2][1] == 'metafactory'
                and binding['arguments'][1] == expect, 'raycast bootstrap target drift: ' + method)
        result[f'{RAYCAST}.{method}@{offset}'] = {'index': index, 'signature': signature, 'binding': binding}
    return result


def acquisition_tags(jar):
    with zipfile.ZipFile(jar) as archive:
        tags = {path: json.loads(archive.read(path), object_pairs_hook=unique_pairs)
                for path in (STATION_ONLY, FROSTLING_ATTACK)}
        for path, tag in tags.items():
            require(tag['values'].count(ID) == 1, 'Ice Chamber tag membership drift: ' + path)
        language = json.loads(archive.read(LANGUAGE), object_pairs_hook=unique_pairs)
        require('spell.alshanex_familiars.ice_chamber.guide' in language, 'Ice Chamber guide key missing')
    return {path: {'values': len(tag['values']), 'contains': ID, 'replace': tag.get('replace', False)}
            for path, tag in tags.items()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('alshanex', 'irons', 'familiarslib'):
        parser.add_argument('--' + name, type=Path, required=True)
    parser.add_argument('--javap', default='javap')
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--verify', action='store_true')
    mode.add_argument('--output', type=Path)
    args = parser.parse_args()
    archives = {'alshanex': args.alshanex, 'irons': args.irons, 'familiarslib': args.familiarslib}
    current = {
        'alshanex': audit_jar(args.alshanex, PUBLISHER, args.javap, BASE, PROVIDER_METHODS,
                             (STATION_ONLY, FROSTLING_ATTACK, LANGUAGE)),
        'irons': audit_jar(args.irons, IRONS, args.javap, IRON_PREFIX, IRON_TARGET_METHODS),
        'familiarslib': audit_jar(args.familiarslib, LIBRARY, args.javap, LIB_PREFIX, LIB_METHODS),
    }
    result = canonical({
        'schema_version': 1, 'spell_id': ID, 'alshanex_version': '5.1', 'irons_version': '3.16.4',
        'familiarslib_version': '2.1', 'artifact_identity': 'EXACT_PUBLISHER_ONLY',
        'installed_artifact_identity': 'NOT_VERIFIED', 'claim_scope': 'STATIC_TECHNICAL_CATALOG_ONLY',
        'mutating_hook': 'NOT_VERIFIED', 'physical_qa': 'NOT_TESTED', 'perk_certification': 'NOT_CERTIFIED',
        'mutation': 'NO_MUTATION', 'provider_universe_closed': False, **current,
        'host_targeting': check_host_targeting(args.irons, args.javap),
        'documented_acquisition_tags': acquisition_tags(args.alshanex),
        'shared_freezing_evidence': shared_contracts(archives, current),
    })
    if args.verify:
        require(result == SEAL.read_text(encoding='utf-8'), 'Ice Chamber 5.1 seal drift')
    else:
        args.output.write_text(result, encoding='utf-8')
    print('PASS: Ice Chamber publisher 5.1, raycast, impact, inherited freezing and acquisition')


if __name__ == '__main__':
    main()
