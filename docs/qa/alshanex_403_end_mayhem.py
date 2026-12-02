#!/usr/bin/env python3
"""Replay the End Mayhem cast, periodic selection and seven projectile paths."""
from __future__ import annotations

import argparse
from pathlib import Path
import zipfile

from alshanex_403_archmage_ritual_contract import BASE, LIBRARY, PROVIDER, inspect_class, verify_artifact
from alexscaves_1010_armor_material_audit import canonical, digest, require

SEAL = (Path(__file__).resolve().parents[2] / 'wiki/modpack-catalog/providers/✅-alshanex-familiars'
        / 'EXACT-4.0.3-END-MAYHEM.json')
IRONS = (13890046, '017fd8140c477f9ae602cf95594f1c23bef1d6e3',
         '13d644474ddba4f8478b4ce68294687fd509c994b3f344a224142b102dbe6f73')
IRON_PREFIX = 'io/redspace/ironsspellbooks/'
LIB_PREFIX = 'net/alshanex/familiarslib/'
SPELL = 'spells/EndMayhemSpell'
EFFECT = 'effects/EndMayhemEffect'
MISC = 'entity/misc/'
PROJECTILE = 'entity/spells/'

ALSHANEX_METHODS = {
    SPELL: {
        '<init>': [(11, 'String end_mayhem'), (27, 'SpellRarity.RARE:'), (33, 'SchoolRegistry.ENDER_RESOURCE:'),
                   (39, 'bipush 8'), (44, 'double 120.0d'), (57, 'bipush 10'), (63, 'bipush 8'),
                   (69, 'iconst_1'), (74, 'bipush 40'), (80, 'bipush 70')],
        'getCastType': [(0, 'CastType.LONG:')],
        'getUniqueInfo': [(15, 'EndMayhemEffect.getDamageFromAmplifier:')],
        'getDefaultConfig': [], 'getSpellResource': [], 'allowCrafting': [], 'allowLooting': [],
        'getCastStartSound': [],
        'onCast': [(5, 'EffectRegistry.MAYHEM:'), (11, 'getDurationTicks:'), (17, 'getAmplifierForLevel:'),
                   (26, 'LivingEntity.addEffect:'), (29, 'pop'), (38, 'AbstractSpell.onCast:')],
        'getAmplifierForLevel': [(0, 'bipush 8'), (8, 'getEntityPowerMultiplier:'), (12, 'f2i')],
        'getDurationTicks': [(0, 'float 20.0f'), (2, 'iconst_2'), (10, 'getEntityPowerMultiplier:'),
                             (15, 'float 20.0f'), (18, 'f2i')],
    },
    EFFECT: {
        'shouldApplyEffectTickThisTick': [(1, 'bipush 30'), (3, 'irem')],
        'applyEffectTick': [(24, 'AABB.inflate:'), (33, 'Level.getEntitiesOfClass:'), (62, 'List.subList:'),
                            (302, 'Level.addFreshEntity:'), (307, 'FrozenUtils.getMagicProjectile:'),
                            (337, 'AbstractMagicProjectile.shoot:'), (347, 'AbstractMagicProjectile.setDamage:'),
                            (356, 'Level.addFreshEntity:'), (359, 'pop')],
        'getmaxNumberOfEntities': [(1, 'bipush 10')],
        'getDamageFromAmplifier': [(4, 'fconst_1'), (20, 'getEntityPowerMultiplier:'), (25, 'bipush 7'),
                                   (31, 'float 7.0f')],
        'lambda$applyEffectTick$0': [(2, 'DamageSources.isFriendlyFireBetween:'), (10, 'distanceToSqr:'),
                                   (13, 'double 100.0d'), (17, 'ifge 24')],
        'setupPortalEntity': [(5, 'bipush 15'), (7, 'VisualPortalEntity."<init>":')],
    },
    'registry/PetSpellRegistry': {
        '<clinit>': [(76, 'class ' + BASE + SPELL), (86, 'Field MAYHEM:')], 'registerSpell': [],
    },
    'registry/EffectRegistry': {
        '<clinit>': [(14, 'String end_mayhem'), (24, 'Field MAYHEM:')],
        'lambda$static$0': [(0, 'class ' + BASE + EFFECT), (4, 'MobEffectCategory.HARMFUL:')],
    },
    'registry/EntityRegistry': {
        '<clinit>': [(299, 'String end_stone_entity'), (315, 'String dragon_egg_entity'),
                     (331, 'String chorus_flower_entity'), (347, 'String purpur_bricks_entity'),
                     (363, 'String purpur_pilar_entity'), (379, 'String dragon_circle'),
                     (427, 'String visual_portal')],
        **{f'lambda$static${index}': [(13, 'EntityType$Builder.sized:')]
           for index in (17, 18, 19, 20, 21, 25)},
        'lambda$static$22': [(15, 'EntityType$Builder.sized:')],
    },
    'util/FrozenUtils': {
        'getMagicProjectile': [(9, 'bipush 20'), (11, 'Random.nextInt:'), (14, 'iconst_1'),
                               (18, 'iconst_1'), (22, 'DragonEggEntity'), (36, 'iconst_2'),
                               (40, 'ChorusFlowerEntity'), (54, 'bipush 6'), (59, 'EndStoneEntity'),
                               (73, 'bipush 9'), (78, 'PurpurBricksEntity'), (92, 'bipush 12'),
                               (97, 'PurpurPilarEntity'), (111, 'bipush 16'), (116, 'MagicArrowProjectile'),
                               (129, 'MagicMissileProjectile')],
    },
    MISC + 'DragonEggEntity': {
        '<init>': [], 'tick': [], 'getSpeed': [], 'horizontalDistanceSqr': [],
        'onHitEntity': [(44, 'DamageSources.applyDamage:'), (50, 'invulnerableTime:'), (185, 'bipush 100'),
                        (194, 'float 0.1f'), (197, 'DragonCircleEntity.setDamage:'), (204, 'DragonCircleEntity.setRadius:'),
                        (224, 'Level.addFreshEntity:')],
        'onHitBlock': [(141, 'bipush 100'), (153, 'DragonCircleEntity.setDamage:'),
                       (159, 'DragonCircleEntity.setRadius:'), (179, 'Level.addFreshEntity:')],
        'lambda$onHitEntity$0': [], 'lambda$onHitEntity$1': [],
        'lambda$onHitBlock$2': [], 'lambda$onHitBlock$3': [],
    },
    MISC + 'DragonCircleEntity': {'<init>': [], 'applyEffect': [(43, 'LivingEntity.hurt:')]},
    MISC + 'ChorusFlowerEntity': {
        '<init>': [], 'tick': [], 'getSpeed': [], 'onHitBlock': [],
        'onHitEntity': [(56, 'DamageSources.applyDamage:'), (70, 'bipush 16'),
                        (201, 'EventHooks.onChorusFruitTeleport:'), (223, 'LivingEntity.randomTeleport:'),
                        (277, 'discard:')],
    },
    MISC + 'VisualPortalEntity': {
        '<init>': [], 'tick': [(80, 'discard:')], 'setTicksToLive': [], 'onAntiMagic': [],
        'onRemovedFromLevel': [], 'readAdditionalSaveData': [], 'addAdditionalSaveData': [],
    },
    'entity/DragonWarriorPetEntity': {
        'createAttackGoal': [(200, 'WarlockAttackGoal.setSingleUseSpell:')],
    },
}

for name in ('EndStoneEntity', 'PurpurBricksEntity', 'PurpurPilarEntity'):
    ALSHANEX_METHODS[MISC + name] = {
        '<init>': [], 'tick': [], 'getSpeed': [], 'canBeCollidedWith': [], 'canBeHitByProjectile': [],
        'onHitEntity': [(2, 'AbstractMagicProjectile.onHitEntity:'), (70, 'push:'),
                        (94, 'AbstractSpell.getDamageSource:'), (97, 'DamageSources.applyDamage:'),
                        (102, 'discard:')],
        'onHitBlock': [(2, 'AbstractMagicProjectile.onHitBlock:'), (6, 'discard:')],
    }

IRON_METHODS = {
    'api/spells/AbstractSpell': {
        'getMaxLevel': [], 'getMinRarity': [], 'getSchoolType': [], 'getCastTime': [], 'getSpellPower': [], 'checkPreCastConditions': [],
        'getDamageSource': [], 'isEnabled': [], 'attemptInitiateCast': [], 'canBeCastedBy': [],
        'getManaCost': [(1, 'baseManaCost:'), (5, 'manaCostPerLevel:'), (18, 'getSpellConfigValue:')],
        'getSpellCooldown': [(4, 'getSpellConfigValue:'), (13, 'double 20.0d')],
        'getEntityPowerMultiplier': [(4, 'getSpellConfigValue:'), (21, 'AttributeRegistry.SPELL_POWER:'),
                                     (34, 'SchoolType.getPowerFor:'), (41, 'fmul'), (45, 'dmul')],
        'getEffectiveCastTime': [(26, 'Utils.softCapFormula:')],
        'castSpell': [(36, 'getManaCost:'), (103, 'SpellOnCastEvent.getManaCost:'), (118, 'MagicData.setMana:'),
                      (225, 'IMagicManager.addCooldown:')],
    },
    'api/spells/SchoolType': {'getPowerFor': [], 'getResistanceFor': []},
    'api/registry/SchoolRegistry': {'<clinit>': [(324, 'ISSDamageTypes.ENDER_MAGIC:')]},
    'damage/SpellDamageSource': {'<init>': [], 'source': [], 'getHolderFromResource': []},
    'damage/DamageSources': {
        'applyDamage': [(75, 'getResist:'), (119, 'isFriendlyFireBetween:'), (137, 'LivingEntity.hurt:')],
        'isFriendlyFireBetween': [(125, 'PlayerTeam.isAllowFriendlyFire:')], 'getResist': [],
    },
    'effect/MagicMobEffect': {'<init>': [], 'applyEffectTick': []},
    PROJECTILE + 'AbstractMagicProjectile': {
        '<init>': [], 'shoot': [], 'canHitEntity': [], 'checkDespawn': [], 'getDefaultGravity': [],
        'tick': [(24, 'sipush 300'), (31, 'discard:'), (58, 'handleHitDetection:'), (62, 'travel:')],
        'raycastForEntitiesAlongPath': [], 'handleHitDetection': [], 'getHitDetectionInflation': [],
        'travel': [], 'onHit': [], 'onHitEntity': [], 'discardHelper': [],
        'setDamage': [], 'getDamage': [], 'shouldBeSaved': [], 'collidesWithBlocks': [],
        'onAntiMagic': [], 'consumeEntityImpact': [], 'setInfinitePiercing': [], 'pierceOrDiscard': [],
    },
    PROJECTILE + 'AoeEntity': {
        '<init>': [], 'getReapplicationDelay': [], 'getDurationOnUse': [], 'tick': [],
        'checkHits': [(93, 'canHitEntity:'), (112, 'LivingEntity.distanceToSqr:'),
                      (118, 'ifge 138'), (124, 'canHitTargetForGroundContext:'), (133, 'applyEffect:')],
        'canHitEntity': [], 'canHitTargetForGroundContext': [(1, 'LivingEntity.onGround:')],
        'getRadius': [], 'getDimensions': [],
    },
    PROJECTILE + 'magic_arrow/MagicArrowProjectile': {
        '<init>': [], 'getSpeed': [(0, 'float 2.7f')], 'onHitEntity': [(45, 'DamageSources.applyDamage:')],
        'onHitBlock': [(50, 'discard:')], 'shouldPierceShields': [], 'collidesWithBlocks': [],
    },
    PROJECTILE + 'magic_missile/MagicMissileProjectile': {
        '<init>': [], 'getSpeed': [(0, 'float 2.5f')], 'onHitEntity': [(32, 'DamageSources.applyDamage:')],
        'onHitBlock': [(6, 'discard:')],
    },
    'registries/EntityRegistry': {
        '<clinit>': [(48, 'String magic_missile'), (59, 'Field MAGIC_MISSILE_PROJECTILE:'),
                     (405, 'String magic_arrow'), (416, 'Field MAGIC_ARROW_PROJECTILE:')],
        'lambda$static$2': [(11, 'float 0.5f'), (13, 'float 0.5f'), (15, 'EntityType$Builder.sized:')],
        'lambda$static$23': [(11, 'float 0.8f'), (13, 'float 0.8f'), (15, 'EntityType$Builder.sized:')],
    },
    'spells/ender/MagicArrowSpell': {'<init>': [(29, 'SchoolRegistry.ENDER_RESOURCE:')]},
    'spells/ender/MagicMissileSpell': {'<init>': [(29, 'SchoolRegistry.ENDER_RESOURCE:')]},
    'entity/mobs/abstract_spell_casting_mob/AbstractSpellCastingMob': {
        'initiateCastSpell': [(35, 'SpellData."<init>":'), (83, 'checkPreCastConditions:')],
    },
    'api/spells/SpellData': {'<init>': [], 'getLevel': [(1, 'Field spellLevel:')]},
    'entity/mobs/goals/WarlockAttackGoal': {'setSingleUseSpell': []},
    'entity/mobs/goals/WizardAttackGoal': {
        'setSingleUseSpell': [(11, 'RandomSource.nextIntBetweenInclusive:'), (16, 'Field singleUseDelay:'),
                              (27, 'RandomSource.nextIntBetweenInclusive:'), (32, 'Field singleUseLevel:')],
        'tick': [], 'doSpellAction': [], 'getNextSpellType': [],
    },
}


LIB_METHODS = {
    'entity/AbstractSpellCastingPet': {
        'getOriginalQualityValues': [(5, 'float 0.1f'), (11, 'float 0.3f')],
        'getTrinketQualityValues': [(5, 'float 0.4f'), (11, 'float 0.6f')],
        'initializeAttackGoal': [], 'updateGoalSafely': [], 'getSummoner': [], 'isAlliedTo': [], 'isAlliedHelper': [],
    },
    'entity/AbstractFlyingMeleeSpellCastingPet': {'registerGoals': []},
}


def audit_jar(jar, pin, java, prefix, method_map, resource_paths=()):
    identity = verify_artifact(jar, pin)
    with zipfile.ZipFile(jar) as archive:
        paths = archive.namelist()
        require(len(paths) == len(set(paths)), 'duplicate archive paths')
        classes = {
            prefix + owner: inspect_class(archive, jar, java, prefix + owner, set(methods), methods)
            for owner, methods in method_map.items()
        }
        resources = {path: digest(archive.read(path)) for path in resource_paths}
    return {'publisher_artifact': identity, 'classes': classes, 'resource_sha256': resources}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--alshanex', type=Path, required=True)
    parser.add_argument('--irons', type=Path, required=True)
    parser.add_argument('--familiarslib', type=Path, required=True)
    parser.add_argument('--javap', default='javap')
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--verify', action='store_true')
    mode.add_argument('--output', type=Path)
    args = parser.parse_args()
    report = {
        'schema_version': 1, 'spell_id': 'alshanex_familiars:end_mayhem',
        'alshanex_version': '4.0.3', 'irons_version': '3.16.3', 'familiarslib_version': '1.7.1',
        'claim_scope': 'STATIC_TECHNICAL_CATALOG_ONLY', 'mutating_hook': 'NOT_VERIFIED',
        'physical_qa': 'NOT_TESTED', 'perk_certification': 'NOT_CERTIFIED',
        'mutation': 'NO_MUTATION', 'provider_universe_closed': False,
        'alshanex': audit_jar(args.alshanex, PROVIDER, args.javap, BASE, ALSHANEX_METHODS),
        'irons': audit_jar(args.irons, IRONS, args.javap, IRON_PREFIX, IRON_METHODS, (
            'data/irons_spellbooks/damage_type/ender_magic.json',
            'data/irons_spellbooks/damage_type/fire_field.json',
        )),
        'familiarslib': audit_jar(args.familiarslib, LIBRARY, args.javap, LIB_PREFIX, LIB_METHODS),
    }
    result = canonical(report)
    if args.verify:
        require(result == SEAL.read_text(encoding='utf-8'), 'End Mayhem seal drift')
    else:
        args.output.write_text(result, encoding='utf-8')
    print('PASS: SHA-exact End Mayhem cast, effect and projectile contract')


if __name__ == '__main__':
    main()
