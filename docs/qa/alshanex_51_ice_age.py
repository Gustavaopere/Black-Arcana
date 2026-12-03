#!/usr/bin/env python3
"""Verify Ice Age, its freezing consumers and the channeling host on publisher 5.1."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import zipfile

from alexscaves_1010_armor_material_audit import ClassReader, canonical, require, unique_pairs
from alshanex_403_archmage_ritual_contract import BASE
from alshanex_403_end_mayhem import IRON_PREFIX, LIB_PREFIX, audit_jar
from alshanex_51_end_mayhem import CP_OPERAND, disassemble
from alshanex_51_fire_fist import IRONS, LIBRARY, PUBLISHER

SEAL = (Path(__file__).resolve().parents[2] / 'wiki/modpack-catalog/providers/✅-alshanex-familiars'
        / 'EXACT-5.1-ICE-AGE.json')
SPELL = 'spells/IceAgeSpell'
FROZEN = 'entity/misc/FrozenEntity'
ENTITY_REGISTRY = 'registry/EntityRegistry'
BLOCK_REGISTRY = 'registry/BlockRegistry'
MIXINS = 'alshanex_familiars.mixins.json'
SPELL_TAG_PREFIX = 'data/alshanex_familiars/tags/irons_spellbooks/spells/frostling/'
PROVIDER_RESOURCES = (
    MIXINS,
    'data/alshanex_familiars/tags/entity_type/freezeable_entities.json',
    'data/alshanex_familiars/tags/block/block_freeze_blacklist.json',
    'data/alshanex_familiars/tags/block/freeze_destroyable.json',
    'data/alshanex_familiars/tags/block/freeze_ignore.json',
    'data/minecraft/tags/entity_type/freeze_immune_entity_types.json',
    'data/minecraft/tags/entity_type/freeze_hurts_extra_types.json',
    *(SPELL_TAG_PREFIX + name + '.json' for name in ('attack', 'defense', 'movement', 'support')),
)
IRON_RESOURCES = (
    'data/irons_spellbooks/damage_type/ice_magic.json',
    'data/irons_spellbooks/tags/damage_type/ice_magic.json',
    'data/neoforge/tags/damage_type/is_magic.json',
)

PROVIDER_METHODS = {
    'registry/PetSpellRegistry': {
        '<clinit>': [(24, 'class ' + BASE + SPELL), (31, 'registerSpell:'), (34, 'Field ICE_AGE:')],
        'registerSpell': [(4, 'AbstractSpell.getSpellName:'), (13, 'DeferredRegister.register:')],
        'lambda$registerSpell$0': [(0, 'aload_0'), (1, 'areturn')],
    },
    SPELL: {
        '<init>': [
            (11, 'String ice_age'), (21, 'Field initialRadius:I'), (32, 'SpellRarity.COMMON:'),
            (38, 'SchoolRegistry.ICE_RESOURCE:'), (44, 'bipush 10'), (49, 'double 20.0d'),
            (62, 'iconst_1'), (63, 'Field manaCostPerLevel:I'), (67, 'iconst_5'),
            (68, 'Field baseSpellPower:I'), (72, 'iconst_1'), (73, 'Field spellPowerPerLevel:I'),
            (77, 'bipush 55'), (79, 'Field castTime:I'), (83, 'iconst_5'), (84, 'Field baseManaCost:I'),
        ],
        'allowCrafting': [(0, 'iconst_0')], 'allowLooting': [(0, 'iconst_0')],
        'getCastType': [(0, 'CastType.CONTINUOUS:')],
        'getCastTime': [(1, 'Field castTime:I'), (4, 'iconst_5'), (6, 'imul'), (7, 'iadd')],
        'getDamage': [(0, 'fconst_1'), (4, 'getSpellPower:'), (7, 'float 0.4f'), (10, 'fmul'), (11, 'fadd')],
        'getRadius': [(0, 'float 6.0f'), (4, 'iconst_2'), (5, 'imul'), (7, 'float 0.75f'), (10, 'fmul'), (11, 'fadd')],
        'getUniqueInfo': [], 'getSpellResource': [],
        'onCast': [(8, 'AbstractSpell.onCast:')],
        'onServerCastTick': [
            (2, 'ifnull 54'), (7, 'MagicData.getCastDurationRemaining:'), (10, 'iconst_1'),
            (12, 'bipush 10'), (14, 'irem'), (15, 'ifne 54'), (23, 'iconst_2'), (25, 'Field initialRadius:I'),
            (36, 'getRadius:'), (40, 'ifgt 54'), (51, 'freezeAround:'),
        ],
        'onServerCastComplete': [(1, 'iconst_0'), (2, 'Field initialRadius:I'), (13, 'AbstractSpell.onServerCastComplete:')],
        'freezeAround': [
            (118, 'double 4.0d'), (124, 'AABB.inflate:'), (134, 'Level.getEntities:'),
            (148, 'List.forEach:'), (154, 'LivingEntity.blockPosition:'), (161, 'FrozenUtils.freezeSurroundingBlocks:'),
        ],
        'lambda$freezeAround$0': [
            (2, 'DamageSources.isFriendlyFireBetween:'), (11, 'iconst_1'), (12, 'Utils.hasLineOfSight:'),
        ],
        'lambda$freezeAround$1': [
            (18, 'LivingEntity.distanceToSqr:'), (26, 'ifge 300'), (32, 'DamageSources.isFriendlyFireBetween:'),
            (40, 'class ' + BASE + FROZEN), (59, 'DamageSources.applyDamage:'), (62, 'pop'),
            (141, 'LivingEntity.getMaxHealth:'), (150, 'iflt 168'), (161, 'getDamage:'), (165, 'ifgt 300'),
            (181, 'AlshanexFamiliarsTags.FREEZING_WHITELIST:'), (193, 'FrozenEntity.buildFrozenEntity:'),
            (246, 'FrozenEntity.setShatterDamage:'), (251, 'sipush 200'), (254, 'FrozenEntity.setDeathTimer:'),
            (275, 'LivingEntity.addEffect:'), (281, 'LivingEntity.kill:'),
            (289, 'LivingEntity.remove:'), (296, 'Level.addFreshEntity:'), (299, 'pop'),
        ],
        'getDamageSource': [(6, 'bipush 80'), (8, 'SpellDamageSource.setFreezeTicks:')],
        'shouldAIStopCasting': [(2, 'Mob.distanceToSqr:'), (5, 'double 120.0d'), (9, 'ifle 16')],
    },
    ENTITY_REGISTRY: {
        '<clinit>': [(395, 'String frozen_entity'), (402, 'DeferredRegister.register:'), (405, 'Field FROZEN_ENTITY:')],
        'lambda$static$23': [(11, 'float 0.5f'), (13, 'float 0.5f'), (15, 'EntityType$Builder.sized:'),
                             (18, 'bipush 64'), (20, 'EntityType$Builder.clientTrackingRange:')],
    },
    FROZEN: {
        '<init>': [(25, 'iconst_m1'), (26, 'Field deathTimer:I')],
        'buildFrozenEntity': [], 'getFrozenEntitySize': [], 'setDeathTimer': [], 'setShatterDamage': [],
        'getSummoner': [], 'setSummoner': [], 'readAdditionalSaveData': [], 'addAdditionalSaveData': [],
        'tick': [(86, 'refreshDimensions:'), (100, 'Field deathTimer:I'), (113, 'Field deathTimer:I'),
                 (134, 'float 100.0f'), (137, 'hurt:')],
        'hurt': [(26, 'Field shatterProjectileDamage:F'), (29, 'spawnIcicleShards:'), (38, 'discard:')],
        'spawnIcicleShards': [
            (0, 'bipush 8'), (3, 'sipush 360'), (7, 'idiv'), (25, 'double 0.55d'),
            (35, 'float 0.5235988f'), (38, 'Vec3.xRot:'), (55, 'Vec3.yRot:'), (69, 'getSummoner:'),
            (80, 'IcicleProjectile.setDamage:'), (87, 'IcicleProjectile.setDeltaMovement:'), (102, 'double 0.5d'),
            (160, 'IcicleProjectile.moveTo:'), (165, 'iconst_0'), (166, 'IcicleProjectile.setNoGravity:'),
            (175, 'Level.addFreshEntity:'), (178, 'pop'),
        ],
    },
    'mixin/FrozenLivingEntityMixin': {
        'modifyDimensions': [(19, 'FrozenEntity.getFrozenEntitySize:'), (22, 'CallbackInfoReturnable.setReturnValue:')],
    },
    'util/AlshanexFamiliarsTags': {
        '<clinit>': [(45, 'String freezeable_entities'), (61, 'String block_freeze_blacklist'),
                     (77, 'String freeze_destroyable'), (93, 'String freeze_ignore')],
    },
    'util/FrozenUtils': {
        'freezeSurroundingBlocks': [
            (121, 'ifgt 354'), (126, 'AlshanexFamiliarsTags.BLOCK_FREEZE_BLACKLIST:'), (162, 'isIceOrSnow:'),
            (170, 'AlshanexFamiliarsTags.FREEZE_IGNORE:'), (187, 'Block.isShapeFullBlock:'), (193, 'Direction.values:'),
            (247, 'AlshanexFamiliarsTags.FREEZE_DESTROYABLE:'), (293, 'Level.setBlockAndUpdate:'),
            (341, 'Level.setBlockAndUpdate:'), (399, 'ServerConfigs.SPELL_GREIFING:'),
            (423, 'Level.setBlockAndUpdate:'), (439, 'Level.setBlockAndUpdate:'), (478, 'Level.setBlockAndUpdate:'),
        ],
        'isIceOrSnow': [],
    },
    BLOCK_REGISTRY: {
        '<clinit>': [(107, 'String ice_surface_block'), (117, 'Field ICE_SURFACE_BLOCK:')],
        'lambda$static$1': [(0, 'class ' + BASE + 'block/IceSurfaceBlock'), (13, 'float 0.5f'),
                            (24, 'float 0.98f'), (32, 'BlockBehaviour$Properties.randomTicks:'),
                            (35, 'PushReaction.DESTROY:')],
    },
    'block/IceSurfaceBlock': {
        'randomTick': [(2, 'iconst_2'), (15, 'melt:'), (43, 'melt:')],
        'melt': [(4, 'DimensionType.ultraWarm:'), (25, 'Level.setBlockAndUpdate:')],
        'updateShape': [],
    },
    'entity/FrostlingPetEntity': {
        'registerGoals': [(6, 'initializeAttackGoal:')],
        'createAttackGoal': [(56, 'PetSpellRegistry.ICE_AGE:'), (67, 'sipush 400'), (70, 'sipush 600'),
                             (74, 'f2i'), (76, 'f2i'), (77, 'WizardAttackGoal.setSingleUseSpell:')],
        'getCompendiumSpells': [(77, 'PetSpellRegistry.ICE_AGE:')],
    },
}

IRON_METHODS = {
    'api/spells/AbstractSpell': {
        'getManaCost': [(1, 'baseManaCost:'), (5, 'manaCostPerLevel:'), (15, 'MANA_MULTIPLIER:'),
                        (27, 'dmul'), (28, 'd2i')],
        'getSpellPower': [(6, 'POWER_MULTIPLIER:'), (35, 'AttributeRegistry.SPELL_POWER:'),
                          (50, 'SchoolType.getPowerFor:'), (56, 'baseSpellPower:'),
                          (60, 'spellPowerPerLevel:'), (78, 'd2f')],
        'getEffectiveCastTime': [(10, 'CastType.CONTINUOUS:'), (13, 'if_acmpeq 34'),
                                 (35, 'CAST_TIME_REDUCTION:'), (44, 'getCastTime:'),
                                 (51, 'Math.round:')],
        'getSpellCooldown': [(1, 'COOLDOWN_IN_SECONDS:'), (13, 'double 20.0d')],
        'attemptInitiateCast': [(1, 'Level.isClientSide:'), (39, 'canBeCastedBy:'),
                               (87, 'checkPreCastConditions:'), (96, 'SpellPreCastEvent'),
                               (149, 'getEffectiveCastTime:')],
        'canBeCastedBy': [],
        'checkPreCastConditions': [],
        'getDamageSource': [],
        'castSpell': [(36, 'getManaCost:'), (55, 'IEventBus.post:'),
                      (63, 'CastSource.consumesMana:'), (84, 'ModConfigSpec$ConfigValue.get:'),
                      (103, 'SpellOnCastEvent.getManaCost:'), (109, 'Math.max:'),
                      (118, 'MagicData.setMana:'), (142, 'SpellOnCastEvent.getSpellLevel:'),
                      (150, 'onCast:'), (225, 'IMagicManager.addCooldown:')],
        'onCast': [],
        'onClientCast': [],
        'onServerCastComplete': [(2, 'MagicData.resetCastingState:'),
                                 (20, 'OnCastFinishedPacket')],
    },
    'api/spells/SpellData': {'<init>': [], 'getLevel': [(1, 'spellLevel:')]},
    'api/spells/SchoolType': {'getPowerFor': [], 'getResistanceFor': []},
    'api/registry/SchoolRegistry': {'<clinit>': [(189, 'ISSDamageTypes.ICE_MAGIC:')]},
    'api/magic/MagicData': {
        'initiateCast': [(2, 'castingSpellLevel:'), (12, 'castDurationRemaining:'),
                         (18, 'castSource:'), (41, 'SyncedSpellData.setIsCasting:')],
        'isCasting': [(4, 'SyncedSpellData.isCasting:')],
        'getCastingSpellLevel': [(1, 'castingSpellLevel:')],
        'handleCastDuration': [(6, 'isub'), (7, 'castDurationRemaining:'),
                               (14, 'ifgt 22'), (19, 'castDurationRemaining:')],
        'resetCastingState': [(12, 'castDurationRemaining:'), (41, 'SyncedSpellData.setIsCasting:'),
                              (59, 'ServerPlayer.stopUsingItem:')],
    },
    'capabilities/magic/MagicManager': {
        'tick': [(20, 'Level.players:'), (40, 'List.forEach:')],
        'lambda$tick$0': [(1, 'class net/minecraft/server/level/ServerPlayer'),
                          (49, 'SpellRegistry.getSpell:'), (153, 'CastType.CONTINUOUS:'),
                          (164, 'bipush 10'), (166, 'irem'), (183, 'CastSource.consumesMana:'),
                          (201, 'AbstractSpell.getManaCost:'), (205, 'imul'), (207, 'fsub'),
                          (231, 'AbstractSpell.castSpell:'), (264, 'AbstractSpell.onServerCastComplete:'),
                          (288, 'AbstractSpell.castSpell:'), (293, 'MagicData.handleCastDuration:'),
                          (312, 'MagicData.getCastingSpellLevel:'), (318, 'AbstractSpell.onServerCastTick:')],
        'getEffectiveSpellCooldown': [(1, 'COOLDOWN_REDUCTION:'), (18, 'SWORDS_CD_MULTIPLIER:'),
                                      (33, 'getSpellCooldown:'), (41, 'Utils.softCapFormula:'),
                                      (50, 'd2i')],
        'addCooldown': [(11, 'SpellCooldownAddedEvent$Pre'), (34, 'CastSource.SCROLL:'),
                        (42, 'isCanceled:'), (51, 'getEffectiveCooldown:'),
                        (66, 'PlayerCooldowns.addCooldown:'), (93, 'SpellCooldownAddedEvent$Post')],
    },
    'api/util/Utils': {
        'hasLineOfSight': [],
        'lambda$hasLineOfSight$5': [(1, 'Entity.canBeCollidedWith:'), (8, 'Entity.canBeHitByProjectile:')],
        'checkEntityIntersecting': [(1, 'Entity.isMultipartEntity:'),
                                    (56, 'AABB.clip:'), (104, 'AABB.clip:')],
        'softCapFormula': [(1, 'double 1.5d'), (12, 'double -0.25d'), (21, 'double 2.0d')],
    },
    'damage/DamageSources': {
        'applyDamage': [(25, 'SpellDamageEvent'), (43, 'IEventBus.post:'),
                        (51, 'SpellDamageEvent.isCanceled:'), (61, 'SpellDamageEvent.getAmount:'),
                        (75, 'getResist:'), (119, 'isFriendlyFireBetween:'), (137, 'LivingEntity.hurt:')],
        'isFriendlyFireBetween': [(23, 'IMagicSummon.getSummoner:'), (48, 'IMagicSummon.getSummoner:'),
                                   (62, 'Entity.isPassengerOfSameVehicle:'), (96, 'Player.canHarmPlayer:'),
                                   (125, 'PlayerTeam.isAllowFriendlyFire:'), (139, 'Entity.isAlliedTo:')],
        'getResist': [(1, 'SPELL_RESIST:'), (23, 'SchoolType.getResistanceFor:'),
                      (28, 'Utils.softCapFormula:')],
        'postHitEffects': [(18, 'SpellDamageSource.hasPostHitEffects:'),
                           (80, 'SpellDamageSource.getFreezeTicks:'), (88, 'LivingEntity.canFreeze:'),
                           (98, 'LivingEntity.getTicksFrozen:'), (105, 'iconst_2'),
                           (106, 'imul'), (108, 'LivingEntity.setTicksFrozen:')],
    },
    'damage/SpellDamageSource': {
        '<init>': [], 'getHolderFromResource': [], 'source': [],
        'setFreezeTicks': [(2, 'freezeTicks:')],
        'getFreezeTicks': [(1, 'freezeTicks:')],
        'hasPostHitEffects': [(17, 'getFreezeTicks:'), (20, 'ifle 27')],
    },
    'spells/ice/IcicleSpell': {
        '<init>': [],
        'getDamageSource': [(3, 'AbstractSpell.getDamageSource:'),
                            (6, 'bipush 80'), (8, 'SpellDamageSource.setFreezeTicks:')],
    },
    'entity/spells/icicle/IcicleProjectile': {
        '<init>': [],
        'getSpeed': [(0, 'float 1.4f')],
        'onHitEntity': [(2, 'AbstractMagicProjectile.onHitEntity:'), (10, 'getDamage:'),
                        (13, 'SpellRegistry.ICICLE_SPELL:'), (26, 'getOwner:'),
                        (29, 'AbstractSpell.getDamageSource:'), (32, 'DamageSources.applyDamage:'),
                        (39, 'consumeEntityImpact:')],
        'onHitBlock': [(2, 'AbstractMagicProjectile.onHitBlock:'), (6, 'discard:')],
    },
    'registries/EntityRegistry': {
        '<clinit>': [(150, 'String icicle'), (153, 'InvokeDynamic #104:get:'),
                     (161, 'ICICLE_PROJECTILE:')],
        'lambda$static$8': [(0, 'InvokeDynamic #87:create:'), (11, 'float 0.5f'),
                            (13, 'float 0.5f'), (15, 'EntityType$Builder.sized:'),
                            (18, 'bipush 64'), (25, 'String icicle')],
    },
    'entity/spells/AbstractMagicProjectile': {
        'tick': [(24, 'sipush 300'), (31, 'discard:'),
                 (58, 'handleHitDetection:'), (62, 'travel:')],
        'canHitEntity': [], 'handleHitDetection': [], 'raycastForEntitiesAlongPath': [],
        'travel': [], 'onHit': [], 'onHitEntity': [], 'getDamage': [], 'setDamage': [],
        'getDefaultGravity': [(0, 'double 0.05d')],
        'consumeEntityImpact': [(1, 'isRemoved:'), (10, 'tryRedirectFromEntityRicochet:'),
                                (22, 'pierceOrDiscard:')],
        'setInfinitePiercing': [(1, 'iconst_m1'), (2, 'setPierceLevel:')],
        'pierceOrDiscard': [(1, 'getPierceLevel:'), (13, 'setPierceLevel:'),
                            (20, 'ifne 27'), (24, 'discard:')],
    },
    'entity/mobs/goals/WizardAttackGoal': {
        'setSingleUseSpell': [(11, 'RandomSource.nextIntBetweenInclusive:'),
                              (16, 'singleUseDelay:'), (27, 'RandomSource.nextIntBetweenInclusive:'),
                              (32, 'singleUseLevel:')],
        'doSpellAction': [(23, 'singleUseDelay:'), (34, 'IMagicEntity.setHasUsedSingleAttack:'),
                          (48, 'singleUseLevel:'), (51, 'IMagicEntity.initiateCastSpell:'),
                          (115, 'Math.max:')],
        'tick': [(129, 'handleAttackLogic:'), (139, 'singleUseDelay:')],
        'handleAttackLogic': [(54, 'doSpellAction:'), (99, 'LivingEntity.isDeadOrDying:'),
                              (121, 'AbstractSpell.shouldAIStopCasting:'),
                              (131, 'IMagicEntity.cancelCast:')],
    },
    'entity/mobs/abstract_spell_casting_mob/AbstractSpellCastingMob': {
        'initiateCastSpell': [(35, 'SpellData."<init>":'), (60, 'Level.isClientSide:'),
                              (83, 'checkPreCastConditions:'), (228, 'getEffectiveCastTime:'),
                              (231, 'CastSource.MOB:'), (237, 'MagicData.initiateCast:'),
                              (273, 'onServerPreCast:')],
        'customServerAiStep': [(141, 'MagicData.handleCastDuration:'),
                               (169, 'SpellData.getLevel:'), (177, 'onServerCastTick:'),
                               (260, 'castComplete:'), (276, 'CastType.CONTINUOUS:'),
                               (291, 'bipush 10'), (293, 'irem'),
                               (316, 'CastSource.MOB:'), (323, 'AbstractSpell.onCast:')],
        'cancelCast': [(11, 'Level.isClientSide:'), (19, 'cancelCastAnimation:'),
                       (63, 'castComplete:')],
        'castComplete': [(4, 'Level.isClientSide:'), (41, 'onServerCastComplete:'),
                         (51, 'MagicData.resetCastingState:')],
    },
    'config/ServerConfigs': {
        '<clinit>': [(645, 'String spellGriefing'), (648, 'iconst_0'),
                     (649, 'ModConfigSpec$Builder.define:'), (652, 'Field SPELL_GREIFING:')],
    },
}

LIB_METHODS = {
    'entity/AbstractSpellCastingPet': {
        'getOriginalQualityValues': [(5, 'float 0.1f'), (11, 'float 0.3f')],
        'getTrinketQualityValues': [(5, 'float 0.4f'), (11, 'float 0.6f')],
        'initializeAttackGoal': [], 'updateGoalSafely': [],
    },
    'compendium/FamiliarCompendium': {
        'spellsOf': [(9, 'AbstractSpellCastingPet.getCompendiumSpells:'), (50, 'AbstractSpell.getSpellResource:')],
    },
}

LIVING = 'Lnet/minecraft/world/entity/LivingEntity;'
ENTITY = 'Lnet/minecraft/world/entity/Entity;'
ENTITY_TYPE = 'Lnet/minecraft/world/entity/EntityType;'
LEVEL = 'Lnet/minecraft/world/level/Level;'
WAVE = f'({LEVEL}I{LIVING}I)V'
BLOCK = 'Lnet/minecraft/world/level/block/Block;'
ABSTRACT_SPELL = f'L{IRON_PREFIX}api/spells/AbstractSpell;'
BOOTSTRAP_TARGETS = {
    'registry/PetSpellRegistry': (
        ('registerSpell', f'({ABSTRACT_SPELL})Ljava/util/function/Supplier;', 8, 6,
         'registry/PetSpellRegistry', 'lambda$registerSpell$0', f'({ABSTRACT_SPELL}){ABSTRACT_SPELL}'),
    ),
    SPELL: (
        ('freezeAround', WAVE, 129, 6, SPELL, 'lambda$freezeAround$0', f'({LIVING}{LEVEL}{ENTITY})Z'),
        ('freezeAround', WAVE, 143, 5, SPELL, 'lambda$freezeAround$1', f'({LIVING}II{LEVEL}{ENTITY})V'),
    ),
    ENTITY_REGISTRY: (
        ('<clinit>', '()V', 397, 6, ENTITY_REGISTRY, 'lambda$static$23', f'(){ENTITY_TYPE}'),
        ('lambda$static$23', f'(){ENTITY_TYPE}', 0, 8, FROZEN, '<init>', f'({ENTITY_TYPE}{LEVEL})V'),
    ),
    BLOCK_REGISTRY: (
        ('<clinit>', '()V', 109, 6, BLOCK_REGISTRY, 'lambda$static$1', f'(){BLOCK}'),
    ),
}


def provider_bindings(jar, java):
    result = {}
    with zipfile.ZipFile(jar) as archive:
        for owner, bindings in BOOTSTRAP_TARGETS.items():
            reader = ClassReader(archive.read(BASE + owner + '.class'))
            bodies = disassemble(java, jar, BASE + owner)
            for method, descriptor, offset, kind, target, name, target_descriptor in bindings:
                opcode, operand, _ = bodies[(method, descriptor)][offset]
                constant = CP_OPERAND.fullmatch(operand)
                require(opcode == 'invokedynamic' and constant is not None, 'missing bootstrap: ' + method)
                cp_index = int(constant[1])
                require(reader.pool[cp_index][0] == 18, 'unexpected constant type: ' + method)
                _, index, signature = reader.resolve(cp_index)
                bootstrap = reader.attributes['bootstrap_methods'][index]
                expected = {'reference_kind': kind, 'reference': [10, BASE + target, [12, name, target_descriptor]]}
                require(bootstrap['handle']['reference'][1] == 'java/lang/invoke/LambdaMetafactory'
                        and bootstrap['handle']['reference'][2][1] == 'metafactory'
                        and bootstrap['arguments'][1] == expected, 'bootstrap target drift: ' + method)
                result[f'{owner}.{method}@{offset}'] = {
                    'index': index, 'signature': signature, 'bootstrap': bootstrap,
                }
        spell = ClassReader(archive.read(BASE + SPELL + '.class'))
        require({'access': 2, 'name': 'initialRadius', 'descriptor': 'I'} in spell.fields,
                'wave radius field is no longer private instance int')
        mixins = json.loads(archive.read(MIXINS), object_pairs_hook=unique_pairs)
        require(mixins['required'] and mixins['package'] == BASE.replace('/', '.') + 'mixin'
                and 'FrozenLivingEntityMixin' in mixins['mixins'], 'frozen dimensions mixin is not configured')
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('alshanex', 'irons', 'familiarslib'):
        parser.add_argument('--' + name, type=Path, required=True)
    parser.add_argument('--javap', default='javap')
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--verify', action='store_true')
    mode.add_argument('--output', type=Path)
    args = parser.parse_args()
    evidence = canonical({
        'schema_version': 1, 'spell_id': 'alshanex_familiars:ice_age',
        'alshanex_version': '5.1', 'irons_version': '3.16.4', 'familiarslib_version': '2.1',
        'artifact_identity': 'EXACT_PUBLISHER_ONLY', 'installed_artifact_identity': 'NOT_VERIFIED',
        'claim_scope': 'STATIC_TECHNICAL_CATALOG_ONLY', 'mutating_hook': 'NOT_VERIFIED',
        'physical_qa': 'NOT_TESTED', 'perk_certification': 'NOT_CERTIFIED',
        'mutation': 'NO_MUTATION', 'provider_universe_closed': False,
        'alshanex': audit_jar(args.alshanex, PUBLISHER, args.javap, BASE, PROVIDER_METHODS, PROVIDER_RESOURCES),
        'bindings': provider_bindings(args.alshanex, args.javap),
        'irons': audit_jar(args.irons, IRONS, args.javap, IRON_PREFIX, IRON_METHODS, IRON_RESOURCES),
        'familiarslib': audit_jar(args.familiarslib, LIBRARY, args.javap, LIB_PREFIX, LIB_METHODS),
    })
    if args.verify:
        require(evidence == SEAL.read_text(encoding='utf-8'), 'Ice Age 5.1 seal drift')
    else:
        args.output.write_text(evidence, encoding='utf-8')
    print('PASS: Ice Age publisher 5.1 channeling, targeting, frozen entities, shards and terrain')


if __name__ == '__main__':
    main()
