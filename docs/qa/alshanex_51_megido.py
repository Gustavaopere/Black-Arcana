#!/usr/bin/env python3
"""Replay Megido's cast, native chain and Ball Lightning paths on publisher 5.1."""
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
        / 'EXACT-5.1-MEGIDO.json')
ID = 'alshanex_familiars:megido'
SPELL = 'spells/MegidoSpell'
CHAIN = 'entity/misc/MegidoEntity'
ORB = 'entity/spells/ball_lightning/BallLightning'
REGISTRY = 'registries/EntityRegistry'
TAGS = 'data/alshanex_familiars/tags/irons_spellbooks/spells/'
STATION_ONLY = TAGS + 'station_only_roll.json'
MAGE_ATTACK = TAGS + 'mage/attack.json'
PROVIDER_RESOURCES = (
    STATION_ONLY, MAGE_ATTACK, *(TAGS + 'mage/' + name + '.json' for name in ('defense', 'movement', 'support')),
    'assets/alshanex_familiars/lang/en_us.json',
)
IRON_RESOURCES = (
    'data/irons_spellbooks/damage_type/lightning_magic.json',
    'data/irons_spellbooks/tags/damage_type/lightning_magic.json',
    'data/neoforge/tags/damage_type/is_magic.json',
)

PROVIDER_CAST = {
    'registry/PetSpellRegistry': {
        '<clinit>': [(50, 'class ' + BASE + SPELL), (57, 'registerSpell:'), (60, 'Field MEGIDO:')],
    },
    SPELL: {
        '<init>': [
            (11, 'String megido'), (27, 'SpellRarity.UNCOMMON:'), (33, 'SchoolRegistry.LIGHTNING_RESOURCE:'),
            (39, 'bipush 10'), (44, 'double 20.0d'), (57, 'bipush 7'), (59, 'Field manaCostPerLevel:I'),
            (63, 'bipush 6'), (65, 'Field baseSpellPower:I'), (69, 'iconst_1'), (70, 'Field spellPowerPerLevel:I'),
            (74, 'bipush 10'), (76, 'Field castTime:I'), (80, 'bipush 25'), (82, 'Field baseManaCost:I'),
        ],
        'getCastType': [(0, 'CastType.LONG:')],
        'getDamage': [(0, 'aload_0'), (1, 'iload_1'), (2, 'aload_2'),
                      (3, 'getSpellPower:(ILnet/minecraft/world/entity/Entity;)F'), (6, 'freturn')],
        'getRange': [(0, 'float 15.0f')],
        'getRadius': [(0, 'float 10.0f')],
        'getMaxConnections': [(0, 'int 2147483647')],
        'getUniqueInfo': [], 'getSpellResource': [],
        'allowCrafting': [(0, 'iconst_0')], 'allowLooting': [(0, 'iconst_0')],
        'checkPreCastConditions': [(5, 'bipush 30'), (7, 'float 0.35f'), (9, 'Utils.preCastTargetHelper:')],
        'onCast': [
            (2, 'MagicData.getAdditionalCastData:'), (12, 'ifeq 277'), (28, 'TargetEntityCastData.getTarget:'),
            (35, 'ifnull 277'), (38, 'bipush 8'), (43, 'getRadius:'), (77, 'double 4.0d'),
            (90, 'if_icmpge 226'), (93, 'Math.random:'), (106, 'Math.random:'), (132, 'Math.cos:'),
            (157, 'Math.sin:'), (166, 'Math.random:'), (184, 'BallLightning."<init>":'),
            (204, 'BallLightning.setPos:'), (209, 'fconst_0'), (210, 'BallLightning.setDamage:'),
            (216, 'Level.addFreshEntity:'), (219, 'pop'), (223, 'goto 86'),
            (234, 'MegidoEntity."<init>":'), (244, 'getDamage:'), (247, 'MegidoEntity.setDamage:'),
            (253, 'getRange:'), (256, 'MegidoEntity.range:F'), (264, 'getMaxConnections:'),
            (267, 'MegidoEntity.maxConnections:I'), (273, 'Level.addFreshEntity:'), (276, 'pop'),
            (285, 'AbstractSpell.onCast:'),
        ],
    },
    'entity/MagePetEntity': {
        'registerGoals': [],
        'createAttackGoal': [(73, 'SpellRegistry.LIGHTNING_BOLT_SPELL:'), (94, 'WizardAttackGoal.setSingleUseSpell:'),
                             (97, 'PetSpellRegistry.MEGIDO:'), (108, 'sipush 400'), (111, 'sipush 500'),
                             (115, 'f2i'), (117, 'f2i'), (118, 'WizardAttackGoal.setSingleUseSpell:')],
        'getCompendiumSpells': [(77, 'SpellRegistry.LIGHTNING_BOLT_SPELL:'), (96, 'PetSpellRegistry.MEGIDO:')],
    },
}
PROVIDER_CHAIN = {
    'entity/misc/MegidoEntity': {
        '<init>': [],
        '<clinit>': [(0, 'SpellRegistry.CHAIN_LIGHTNING_SPELL:'), (3, 'Field SPELL:')],
        'getSpeed': [(0, 'fconst_0')],
        'shouldBeSaved': [(0, 'iconst_0')],
        'tick': [
            (1, 'AbstractMagicProjectile.tick:'), (5, 'Field tickCount:I'), (8, 'iconst_1'),
            (9, 'isub'), (15, 'Level.isClientSide:'), (18, 'ifne 339'), (22, 'bipush 6'),
            (24, 'irem'), (25, 'ifne 339'), (29, 'ifne 132'), (34, 'Field initialVictim:'),
            (37, 'doHurt:'), (133, 'bipush 70'), (135, 'if_icmpge 339'),
            (139, 'Field lastVictims:'), (146, 'List.size:'), (152, 'isub'), (153, 'List.get:'),
            (163, 'class io/redspace/ironsspellbooks/entity/spells/ball_lightning/BallLightning'),
            (166, 'ifeq 183'), (176, 'getClosestEntity:'), (190, 'getRandomBall:'),
            (195, 'ifnull 339'), (199, 'Field hits:I'), (203, 'Field maxConnections:I'),
            (206, 'if_icmpge 339'), (211, 'Entity.distanceToSqr:'), (215, 'Field range:F'),
            (219, 'Field range:F'), (222, 'fmul'), (224, 'dcmpg'), (225, 'ifge 339'),
            (230, 'doHurt:'),
        ],
        'getClosestEntity': [
            (6, 'Entity.getBoundingBox:'), (10, 'AABB.inflate:'), (15, 'InvokeDynamic #0:test:'),
            (20, 'Level.getEntities:'), (41, 'InvokeDynamic #1:test:'), (46, 'Stream.filter:'),
            (52, 'InvokeDynamic #2:applyAsDouble:'), (60, 'Stream.min:'), (76, 'ifnonnull 136'),
            (86, 'InvokeDynamic #3:test:'), (91, 'Stream.filter:'), (105, 'List.isEmpty:'),
            (124, 'Random.nextInt:'), (127, 'List.get:'),
        ],
        'getRandomBall': [
            (6, 'Entity.getBoundingBox:'), (10, 'AABB.inflate:'), (15, 'InvokeDynamic #4:test:'),
            (20, 'Level.getEntities:'), (41, 'InvokeDynamic #5:test:'), (46, 'Stream.filter:'),
            (60, 'List.isEmpty:'), (65, 'ifne 91'), (79, 'Random.nextInt:'), (82, 'List.get:'),
            (98, 'InvokeDynamic #6:test:'), (103, 'Stream.filter:'),
            (109, 'InvokeDynamic #7:applyAsDouble:'), (117, 'Stream.min:'),
        ],
        'lambda$getClosestEntity$0': [(2, 'if_acmpeq 17'), (7, 'canHitEntity:'), (10, 'ifeq 17')],
        'lambda$getClosestEntity$1': [
            (1, 'class io/redspace/ironsspellbooks/entity/spells/ball_lightning/BallLightning'),
            (4, 'ifne 11'), (7, 'iconst_1'), (11, 'iconst_0'),
        ],
        'lambda$getClosestEntity$2': [(2, 'Entity.distanceToSqr:')],
        'lambda$getClosestEntity$3': [(1, 'class io/redspace/ironsspellbooks/entity/spells/ball_lightning/BallLightning')],
        'lambda$getRandomBall$4': [(2, 'if_acmpeq 17'), (7, 'canHitEntity:'), (10, 'ifeq 17')],
        'lambda$getRandomBall$5': [(1, 'class io/redspace/ironsspellbooks/entity/spells/ball_lightning/BallLightning')],
        'lambda$getRandomBall$6': [
            (1, 'class io/redspace/ironsspellbooks/entity/spells/ball_lightning/BallLightning'),
            (4, 'ifne 11'), (7, 'iconst_1'), (11, 'iconst_0'),
        ],
        'lambda$getRandomBall$7': [(2, 'Entity.distanceToSqr:')],
        'canHitEntity': [
            (1, 'class net/minecraft/world/entity/LivingEntity'), (4, 'ifeq 34'),
            (7, 'aload_1'), (9, 'getOwner:'), (12, 'DamageSources.isFriendlyFireBetween:'),
            (15, 'ifne 34'), (20, 'getOwner:'), (23, 'if_acmpeq 34'),
            (28, 'AbstractMagicProjectile.canHitEntity:'), (31, 'ifne 41'),
            (35, 'class io/redspace/ironsspellbooks/entity/spells/ball_lightning/BallLightning'),
            (38, 'ifeq 45'), (41, 'iconst_1'), (45, 'iconst_0'),
        ],
        'doHurt': [
            (2, 'Field hits:I'), (5, 'iconst_1'), (6, 'iadd'), (7, 'Field hits:I'),
            (11, 'class io/redspace/ironsspellbooks/entity/spells/ball_lightning/BallLightning'),
            (14, 'ifne 45'), (19, 'Field damage:F'), (22, 'Field SPELL:'),
            (33, 'aload_0'), (35, 'getOwner:'), (38, 'AbstractSpell.getDamageSource:'),
            (41, 'DamageSources.applyDamage:'), (44, 'pop'), (105, 'MagicManager.spawnParticles:'),
            (109, 'Field lastVictims:'), (113, 'List.add:'),
        ],
    },
}

IRON_ORB = {
    'entity/spells/ball_lightning/BallLightning': {
        '<init>': [],
        'getSpeed': [(0, 'float 0.6f')],
        'tick': [
            (1, 'AbstractMagicProjectile.tick:'), (5, 'Field tickCount:I'), (8, 'bipush 100'),
            (10, 'if_icmple 49'), (14, 'discard:'),
        ],
        'handleHitDetection': [
            (1, 'getDeltaMovement:'), (6, 'position:'), (12, 'Vec3.add:'),
            (26, 'ClipContext$Block.COLLIDER:'), (29, 'ClipContext$Fluid.NONE:'), (36, 'Level.clip:'),
            (46, 'HitResult$Type.MISS:'), (49, 'if_acmpeq 61'), (55, 'onHit:'), (58, 'goto 158'),
            (67, 'getBoundingBox:'), (70, 'double 0.25d'), (73, 'AABB.inflate:'),
            (77, 'InvokeDynamic #0:test:'), (82, 'Level.getEntities:'), (98, 'Iterator.hasNext:'),
            (149, 'EntityHitResult."<init>":'), (152, 'onHit:'), (155, 'goto 96'),
        ],
        'canHitEntity': [
            (2, 'AbstractMagicProjectile.canHitEntity:'), (5, 'ifeq 20'), (10, 'canHitVictim:'),
        ],
        'canHitVictim': [
            (1, 'Field victims:'), (5, 'Entity.getUUID:'), (8, 'HashMap.get:'), (16, 'ifnull 33'),
            (20, 'Entity.tickCount:I'), (27, 'isub'), (28, 'bipush 10'), (30, 'if_icmplt 37'),
        ],
        'onHitEntity': [
            (2, 'AbstractMagicProjectile.onHitEntity:'), (6, 'EntityHitResult.getEntity:'),
            (23, 'DamageSources.ignoreNextKnockback:'), (28, 'getDamage:'),
            (31, 'SpellRegistry.BALL_LIGHTNING_SPELL:'), (42, 'aload_0'),
            (44, 'getOwner:'), (47, 'AbstractSpell.getDamageSource:'), (50, 'DamageSources.applyDamage:'),
            (53, 'pop'), (55, 'Field victims:'), (59, 'Entity.getUUID:'),
            (63, 'Entity.tickCount:I'), (69, 'HashMap.put:'),
        ],
        'onHitBlock': [
            (2, 'AbstractMagicProjectile.onHitBlock:'), (5, 'BallLightning$1.$SwitchMap$'),
            (9, 'BlockHitResult.getDirection:'), (16, 'tableswitch {'),
            (63, 'isNoGravity:'), (69, 'double -1.0d'), (75, 'double -0.800000011920929d'),
            (82, 'setDeltaMovement:'), (93, 'double -1.0d'), (101, 'setDeltaMovement:'),
            (114, 'double -1.0d'), (120, 'setDeltaMovement:'),
            (125, 'Field bounces:I'), (128, 'iconst_1'), (129, 'iadd'),
            (131, 'Field bounces:I'), (134, 'bipush 6'), (136, 'if_icmplt 143'), (140, 'discard:'),
        ],
    },
    'entity/spells/ball_lightning/BallLightning$1': {
        '<clinit>': [
            (12, 'Direction.UP:'), (18, 'iconst_1'), (27, 'Direction.DOWN:'), (33, 'iconst_2'),
            (42, 'Direction.EAST:'), (48, 'iconst_3'), (57, 'Direction.WEST:'), (63, 'iconst_4'),
            (72, 'Direction.NORTH:'), (78, 'iconst_5'), (87, 'Direction.SOUTH:'), (93, 'bipush 6'),
        ],
    },
    'registries/EntityRegistry': {
        '<clinit>': [
            (1031, 'String chain_lightning'), (1033, 'InvokeDynamic #157:get:'),
            (1041, 'Field CHAIN_LIGHTNING:'), (1223, 'String ball_lightning'),
            (1225, 'InvokeDynamic #169:get:'), (1233, 'Field BALL_LIGHTNING:'),
        ],
        'lambda$static$61': [
            (0, 'InvokeDynamic #34:create:'), (11, 'fconst_1'), (12, 'fconst_1'),
            (13, 'EntityType$Builder.sized:'), (16, 'bipush 64'), (23, 'String chain_lightning'),
        ],
        'lambda$static$73': [
            (0, 'InvokeDynamic #22:create:'), (11, 'float 1.1f'), (13, 'float 1.1f'),
            (15, 'EntityType$Builder.sized:'), (18, 'bipush 64'), (25, 'String ball_lightning'),
        ],
    },
    'entity/spells/AbstractMagicProjectile': {
        'tick': [
            (1, 'Projectile.tick:'), (21, 'Field tickCount:I'), (24, 'sipush 300'),
            (27, 'if_icmple 35'), (31, 'discard:'), (58, 'handleHitDetection:'), (62, 'travel:'),
        ],
        'canHitEntity': [
            (1, 'getOwner:'), (7, 'Projectile.canHitEntity:'), (15, 'if_acmpeq 42'),
            (19, 'ifnull 38'), (24, 'Entity.isAlliedTo:'), (32, 'Entity.isAlliedTo:'),
        ],
        'handleHitDetection': [
            (24, 'ClipContext$Block.COLLIDER:'), (27, 'ClipContext$Fluid.NONE:'), (34, 'Level.clip:'),
            (63, 'raycastForEntitiesAlongPath:'), (146, 'ProjectileImpactEvent.isCanceled:'),
            (155, 'onHit:'), (183, 'onHit:'),
        ],
        'onHitEntity': [(2, 'Projectile.onHitEntity:'), (6, 'shouldPierceShields:'), (63, 'onHitBlock:')],
        'setDamage': [(2, 'Field damage:F')],
        'getDamage': [(1, 'Field damage:F')],
    },
}

IRON_TARGET = {
    'api/util/Utils': {
        'preCastTargetHelper': [],
        'lambda$preCastTargetHelper$10': [(0, 'iconst_1'), (1, 'ireturn')],
        'canHitWithRaycast': [(1, 'Entity.isPickable:'), (8, 'Entity.isAlive:'), (15, 'Entity.isSpectator:')],
        'checkEntityIntersecting': [
            (1, 'Entity.isMultipartEntity:'), (8, 'Entity.getParts:'),
            (51, 'AABB.inflate:'), (56, 'AABB.clip:'), (77, 'aload_0'),
            (80, 'EntityHitResult."<init>":'), (99, 'AABB.inflate:'),
            (104, 'AABB.clip:'), (145, 'BlockHitResult.miss:'),
        ],
    },
    'api/util/RaycastBuilder': {
        '<init>': [(15, 'InvokeDynamic #0:test:'), (20, 'Field filter:')],
        'range': [
            (12, 'Entity.getEyePosition:'), (23, 'Entity.getLookAngle:'),
            (26, 'Vec3.normalize:'), (31, 'Vec3.scale:'), (38, 'Vec3.add:'),
            (41, 'Field end:'),
        ],
        'performRaycast': [
            (50, 'ClipContext$Block.COLLIDER:'), (53, 'ClipContext$Fluid.NONE:'),
            (63, 'Level.clip:'), (68, 'BlockHitResult.getLocation:'), (87, 'AABB.expandTowards:'),
            (113, 'Level.getEntities:'), (157, 'Field bbInflation:F'),
            (160, 'Utils.checkEntityIntersecting:'), (210, 'List.sort:'), (218, 'List.get:'),
        ],
    },
    'capabilities/magic/TargetEntityCastData': {
        '<init>': [(6, 'LivingEntity.getUUID:'), (9, 'Field targetUUID:')],
        'reset': [(0, 'return')],
        'getTarget': [(2, 'Field targetUUID:'), (5, 'ServerLevel.getEntity:'),
                      (8, 'class net/minecraft/world/entity/LivingEntity')],
        'getTargetUUID': [(1, 'Field targetUUID:')],
        'getTargetPosition': [(2, 'getTarget:'), (7, 'ifnonnull 14'), (15, 'LivingEntity.position:')],
    },
    'api/magic/MagicData': {
        'getAdditionalCastData': [(1, 'Field additionalCastData:')],
        'setAdditionalCastData': [(2, 'Field additionalCastData:')],
        'resetAdditionalCastData': [(11, 'ICastData.reset:'), (17, 'aconst_null'), (18, 'Field additionalCastData:')],
        'resetCastingState': [(45, 'resetAdditionalCastData:')],
        'initiateCast': [(7, 'Field castDuration:I'), (12, 'Field castDurationRemaining:I')],
        'handleCastDuration': [(6, 'isub'), (14, 'ifgt 22'), (18, 'iconst_0'), (19, 'Field castDurationRemaining:I')],
        'saveNBTData': [(1, 'String mana'), (22, 'String cooldowns'), (46, 'String recasts'),
                        (66, 'SyncedSpellData.saveNBTData:')],
        'loadNBTData': [(2, 'String mana'), (12, 'String cooldowns'), (41, 'String recasts'),
                        (76, 'SyncedSpellData.loadNBTData:')],
    },
    'api/spells/AbstractSpell': {
        'getCastTime': [(13, 'Field castTime:I')],
        'getEffectiveCastTime': [
            (16, 'double 2.0d'), (20, 'AttributeRegistry.CAST_TIME_REDUCTION:'),
            (26, 'Utils.softCapFormula:'), (29, 'dsub'), (44, 'getCastTime:'),
            (50, 'fmul'), (51, 'Math.round:'),
        ],
        'attemptInitiateCast': [
            (87, 'checkPreCastConditions:'), (124, 'SpellPreCastEvent.isCanceled:'),
            (149, 'getEffectiveCastTime:'), (164, 'MagicData.initiateCast:'),
        ],
        'onServerCastComplete': [(2, 'MagicData.resetCastingState:')],
    },
}

LIVING = 'Lnet/minecraft/world/entity/LivingEntity;'
ENTITY = 'Lnet/minecraft/world/entity/Entity;'
LEVEL = 'Lnet/minecraft/world/level/Level;'
PRECAST_PARAMS = (
    f'{LEVEL}{LIVING}L{IRON_PREFIX}api/magic/MagicData;'
    f'L{IRON_PREFIX}api/spells/AbstractSpell;IF'
)
PRECAST_SHORT = f'({PRECAST_PARAMS})Z'
PRECAST_BOOL = f'({PRECAST_PARAMS}Z)Z'
PRECAST_PREDICATE = f'({PRECAST_PARAMS}ZLjava/util/function/Predicate;)Z'
IRON_TARGET_OVERLOADS = {
    'api/util/Utils': {
        ('preCastTargetHelper', PRECAST_SHORT): [
            (8, 'iconst_1'), (9, 'preCastTargetHelper:' + PRECAST_BOOL),
        ],
        ('preCastTargetHelper', PRECAST_BOOL): [
            (10, 'InvokeDynamic #9:test:'), (15, 'preCastTargetHelper:' + PRECAST_PREDICATE),
        ],
        ('preCastTargetHelper', PRECAST_PREDICATE): [
            (1, 'LivingEntity.level:'), (5, 'RaycastBuilder.begin:'), (11, 'RaycastBuilder.range:'),
            (14, 'iconst_1'), (15, 'RaycastBuilder.checkForBlocks:'),
            (20, 'RaycastBuilder.bbInflation:'), (23, 'RaycastBuilder.build:'),
            (33, 'class net/minecraft/world/phys/EntityHitResult'),
            (51, 'class ' + IRON_PREFIX + 'entity/spells/root/PreventDismount'),
            (62, 'Entity.getFirstPassenger:'), (69, 'class net/minecraft/world/entity/LivingEntity'),
            (72, 'ifeq 86'), (86, 'goto 199'), (115, 'Predicate.test:'),
            (139, 'class net/neoforged/neoforge/entity/PartEntity'),
            (154, 'PartEntity.getParent:'), (177, 'LivingEntity.equals:'), (187, 'Predicate.test:'),
            (201, 'ifnull 336'), (211, 'TargetEntityCastData."<init>":'),
            (214, 'MagicData.setAdditionalCastData:'), (237, 'if_acmpeq 259'),
            (249, 'SyncTargetingDataPacket."<init>":'), (256, 'PacketDistributor.sendToPlayer:'),
            (334, 'iconst_1'), (338, 'ifeq 381'), (363, 'String ui.irons_spellbooks.cast_error_target'),
            (381, 'iconst_0'),
        ],
    },
}

LIB_METHODS = {
    'entity/AbstractSpellCastingPet': {
        'getOriginalQualityValues': [(5, 'float 0.1f'), (11, 'float 0.3f')],
        'getTrinketQualityValues': [(5, 'float 0.4f'), (11, 'float 0.6f')],
        'initializeAttackGoal': [],
    },
}

# Only the classes and resource used from previous contracts are imported.
PRIOR_CONTRACTS = {
    'EXACT-5.1-ICE-AGE.json': {
        'irons': (IRON_PREFIX, ('api/spells/AbstractSpell', 'api/spells/SchoolType', 'api/magic/MagicData',
                               'capabilities/magic/MagicManager', 'damage/DamageSources', 'damage/SpellDamageSource',
                               'entity/spells/AbstractMagicProjectile', 'entity/mobs/goals/WizardAttackGoal',
                               'entity/mobs/abstract_spell_casting_mob/AbstractSpellCastingMob'), ()),
        'familiarslib': (LIB_PREFIX, ('compendium/FamiliarCompendium',), ()),
    },
    'EXACT-5.1-ICE-CHAMBER.json': {
        'alshanex': (BASE, ('util/reroll/ArchmageRerollHelper', 'block/entity/ScrollRerollStationBlockEntity'),
                     (STATION_ONLY,)),
        'irons': (IRON_PREFIX, ('api/util/RaycastBuilder', 'api/util/Utils'), ()),
        'familiarslib': (LIB_PREFIX, ('util/HelperMethods',), ()),
    },
}



ENTITY_TYPE = 'Lnet/minecraft/world/entity/EntityType;'
HIT = 'Lnet/minecraft/world/phys/HitResult;'
CHAIN_SEARCH = f'({ENTITY}D){ENTITY}'
ORB_CTOR = f'({LEVEL}{LIVING})V'
CHAIN_CTOR = f'({LEVEL}{ENTITY}{ENTITY})V'
TYPE_CTOR = f'({ENTITY_TYPE}{LEVEL})V'
PROVIDER_OVERLOADS = {
    CHAIN: {
        ('<init>', CHAIN_CTOR): [(1, 'EntityRegistry.CHAIN_LIGHTNING:'), (16, 'setOwner:'),
                                 (24, 'setPos:'), (29, 'Field initialVictim:')],
    },
}
IRON_TARGET_OVERLOADS[ORB] = {
    ('<init>', ORB_CTOR): [(1, 'EntityRegistry.BALL_LIGHTNING:'), (16, 'setOwner:')],
}
CHAIN_BINDINGS = {
    CHAIN: (
        ('getClosestEntity', CHAIN_SEARCH, 15, 5, BASE + CHAIN, 'lambda$getClosestEntity$0', f'({ENTITY}{ENTITY})Z'),
        ('getClosestEntity', CHAIN_SEARCH, 41, 6, BASE + CHAIN, 'lambda$getClosestEntity$1', f'({ENTITY})Z'),
        ('getClosestEntity', CHAIN_SEARCH, 52, 6, BASE + CHAIN, 'lambda$getClosestEntity$2', f'({ENTITY}{ENTITY})D'),
        ('getClosestEntity', CHAIN_SEARCH, 86, 6, BASE + CHAIN, 'lambda$getClosestEntity$3', f'({ENTITY})Z'),
        ('getRandomBall', CHAIN_SEARCH, 15, 5, BASE + CHAIN, 'lambda$getRandomBall$4', f'({ENTITY}{ENTITY})Z'),
        ('getRandomBall', CHAIN_SEARCH, 41, 6, BASE + CHAIN, 'lambda$getRandomBall$5', f'({ENTITY})Z'),
        ('getRandomBall', CHAIN_SEARCH, 98, 6, BASE + CHAIN, 'lambda$getRandomBall$6', f'({ENTITY})Z'),
        ('getRandomBall', CHAIN_SEARCH, 109, 6, BASE + CHAIN, 'lambda$getRandomBall$7', f'({ENTITY}{ENTITY})D'),
    ),
}
HOST_BINDINGS = {
    'api/util/Utils': (
        ('preCastTargetHelper', PRECAST_BOOL, 10, 6, IRON_PREFIX + 'api/util/Utils',
         'lambda$preCastTargetHelper$10', f'({LIVING})Z'),
    ),
    'api/util/RaycastBuilder': (
        ('<init>', f'({LEVEL}{ENTITY})V', 15, 6, IRON_PREFIX + 'api/util/Utils', 'canHitWithRaycast', f'({ENTITY})Z'),
        ('performRaycast', f'(){HIT}', 202, 5, IRON_PREFIX + 'api/util/RaycastBuilder',
         'lambda$performRaycast$0', f'({HIT})D'),
    ),
    ORB: (
        ('handleHitDetection', '()V', 77, 5, IRON_PREFIX + ORB, 'canHitEntity', f'({ENTITY})Z'),
    ),
    REGISTRY: (
        ('<clinit>', '()V', 1033, 6, IRON_PREFIX + REGISTRY, 'lambda$static$61', f'(){ENTITY_TYPE}'),
        ('<clinit>', '()V', 1225, 6, IRON_PREFIX + REGISTRY, 'lambda$static$73', f'(){ENTITY_TYPE}'),
        ('lambda$static$61', f'(){ENTITY_TYPE}', 0, 8, IRON_PREFIX + 'entity/spells/ChainLightning', '<init>', TYPE_CTOR),
        ('lambda$static$73', f'(){ENTITY_TYPE}', 0, 8, IRON_PREFIX + ORB, '<init>', TYPE_CTOR),
    ),
}


def prior_contracts(archives, current):
    result = {}
    for source, groups in PRIOR_CONTRACTS.items():
        report = json.loads(SEAL.with_name(source).read_bytes(), object_pairs_hook=unique_pairs)
        entries = {}
        for group, (prefix, owners, paths) in groups.items():
            prior = report[group]
            require(prior['publisher_artifact'] == current[group]['publisher_artifact'],
                    'prior publisher differs: ' + source)
            classes = {prefix + owner: prior['classes'][prefix + owner]['class_sha256'] for owner in owners}
            resources = {path: prior['resource_sha256'][path] for path in paths}
            with zipfile.ZipFile(archives[group]) as archive:
                for owner, checksum in classes.items():
                    require(digest(archive.read(owner + '.class')) == checksum, 'prior class differs: ' + owner)
                for path, checksum in resources.items():
                    require(digest(archive.read(path)) == checksum, 'prior resource differs: ' + path)
            entries[group] = {'class_sha256': classes, 'resource_sha256': resources}
        result[source] = entries
    return result


def scoped_bytecode(jar, java, prefix, overloaded, bootstraps):
    report = {}
    with zipfile.ZipFile(jar) as archive:
        for owner in sorted(set(overloaded) | set(bootstraps)):
            full_owner = prefix + owner
            reader = ClassReader(archive.read(full_owner + '.class'))
            resolved = disassemble(java, jar, full_owner)
            for (method, descriptor), anchors in overloaded.get(owner, {}).items():
                body = resolved[(method, descriptor)]
                for offset, expected in anchors:
                    opcode, operand, symbol = body[offset]
                    require(expected in symbol or ' '.join((opcode, operand)).strip() == expected,
                            f'anchor drift: {owner}.{method} @{offset}')
                report[owner + '.' + method + descriptor] = {'anchors': anchors}
            for method, descriptor, offset, kind, target_owner, name, target_desc in bootstraps.get(owner, ()):
                opcode, operand, _ = resolved[(method, descriptor)][offset]
                constant = CP_OPERAND.fullmatch(operand)
                require(opcode == 'invokedynamic' and constant is not None, 'missing bootstrap: ' + method)
                pool_index = int(constant[1])
                require(reader.pool[pool_index][0] == 18, 'unexpected bootstrap constant: ' + method)
                _, index, signature = reader.resolve(pool_index)
                binding = reader.attributes['bootstrap_methods'][index]
                expected = {'reference_kind': kind, 'reference': [10, target_owner, [12, name, target_desc]]}
                require(binding['handle']['reference'][1] == 'java/lang/invoke/LambdaMetafactory'
                        and binding['handle']['reference'][2][1] == 'metafactory'
                        and binding['arguments'][1] == expected, 'bootstrap target drift: ' + method)
                report[f'{owner}.{method}@{offset}'] = {'index': index, 'signature': signature, 'binding': binding}
    return report


def acquisition(jar):
    with zipfile.ZipFile(jar) as archive:
        station = json.loads(archive.read(STATION_ONLY), object_pairs_hook=unique_pairs)
        mage = json.loads(archive.read(MAGE_ATTACK), object_pairs_hook=unique_pairs)
        require(station['values'].count(ID) == 1, 'Megido missing from station tag')
        require({'irons_spellbooks:ball_lightning', 'irons_spellbooks:chain_lightning'} <= set(mage['values']),
                'mage attack roster drift')
        language = json.loads(archive.read(PROVIDER_RESOURCES[-1]), object_pairs_hook=unique_pairs)
        require('spell.alshanex_familiars.megido' in language, 'Megido language key missing')
    return {'station_only_roll': {'contains': ID, 'size': len(station['values'])},
            'mage_attack_spell_ids': mage['values']}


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
        'alshanex': audit_jar(args.alshanex, PUBLISHER, args.javap, BASE,
                             PROVIDER_CAST | PROVIDER_CHAIN, PROVIDER_RESOURCES),
        'irons': audit_jar(args.irons, IRONS, args.javap, IRON_PREFIX,
                          IRON_TARGET | IRON_ORB, IRON_RESOURCES),
        'familiarslib': audit_jar(args.familiarslib, LIBRARY, args.javap, LIB_PREFIX, LIB_METHODS),
    }
    result = canonical({
        'schema_version': 1, 'spell_id': ID, 'alshanex_version': '5.1', 'irons_version': '3.16.4',
        'familiarslib_version': '2.1', 'artifact_identity': 'EXACT_PUBLISHER_ONLY',
        'installed_artifact_identity': 'NOT_VERIFIED', 'claim_scope': 'STATIC_TECHNICAL_CATALOG_ONLY',
        'mutating_hook': 'NOT_VERIFIED', 'physical_qa': 'NOT_TESTED', 'perk_certification': 'NOT_CERTIFIED',
        'mutation': 'NO_MUTATION', 'provider_universe_closed': False, **current,
        'chain_bytecode': scoped_bytecode(args.alshanex, args.javap, BASE, PROVIDER_OVERLOADS, CHAIN_BINDINGS),
        'host_bytecode': scoped_bytecode(args.irons, args.javap, IRON_PREFIX, IRON_TARGET_OVERLOADS, HOST_BINDINGS),
        'acquisition': acquisition(args.alshanex),
        'prior_evidence': prior_contracts(archives, current),
    })
    if args.verify:
        require(result == SEAL.read_text(encoding='utf-8'), 'Megido 5.1 seal drift')
    else:
        args.output.write_text(result, encoding='utf-8')
    print('PASS: Megido publisher 5.1 cast data, targeting, chain and Ball Lightning')


if __name__ == '__main__':
    main()
