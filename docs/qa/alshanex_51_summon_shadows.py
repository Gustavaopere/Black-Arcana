#!/usr/bin/env python3
"""Replay Summon Shadows spawn, recast, expiry and owner paths on publisher 5.1."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import zipfile

from alexscaves_1010_armor_material_audit import canonical, digest, require, unique_pairs
from alshanex_403_archmage_ritual_contract import BASE
from alshanex_403_end_mayhem import IRON_PREFIX, LIB_PREFIX, audit_jar
from alshanex_51_fire_fist import IRONS, LIBRARY, PUBLISHER
from alshanex_51_megido import scoped_bytecode

SEAL = (Path(__file__).resolve().parents[2] / 'wiki/modpack-catalog/providers/✅-alshanex-familiars'
        / 'EXACT-5.1-SUMMON-SHADOWS.json')
ID = 'alshanex_familiars:summon_shadows'
LANGUAGE = 'assets/alshanex_familiars/lang/en_us.json'
STATION_TAG = 'data/alshanex_familiars/tags/irons_spellbooks/spells/station_only_roll.json'
IRON_RESOURCES = (
    'data/irons_spellbooks/damage_type/blood_magic.json',
    'data/irons_spellbooks/tags/damage_type/blood_magic.json',
    'data/neoforge/tags/damage_type/is_magic.json',
)
SPELL = 'spells/ShadowSummonSpell'
SHADOW = 'entity/ShadowEntity'
SUMMONER = 'entity/SummonerPetEntity'
REGISTRY = 'registry/EntityRegistry'
TYPE = 'Lnet/minecraft/world/entity/EntityType;'
ENTITY = 'Lnet/minecraft/world/entity/Entity;'
LIVING = 'Lnet/minecraft/world/entity/LivingEntity;'
LEVEL = 'Lnet/minecraft/world/level/Level;'
TYPE_CTOR = f'({TYPE}{LEVEL})V'

PROVIDER_METHODS = {
    SPELL: {
        '<init>': [
            (9, 'String alshanex_familiars'), (11, 'String summon_shadows'),
            (27, 'SpellRarity.UNCOMMON:'), (33, 'SchoolRegistry.BLOOD_RESOURCE:'),
            (39, 'bipush 6'), (41, 'DefaultConfig.setMaxLevel:'),
            (44, 'double 150.0d'), (47, 'DefaultConfig.setCooldownSeconds:'),
            (57, 'bipush 10'), (59, 'Field manaCostPerLevel:I'),
            (63, 'bipush 10'), (65, 'Field baseSpellPower:I'),
            (69, 'iconst_3'), (70, 'Field spellPowerPerLevel:I'),
            (74, 'bipush 30'), (76, 'Field castTime:I'),
            (80, 'bipush 50'), (82, 'Field baseManaCost:I'),
        ],
        'getUniqueInfo': [(0, 'String ui.irons_spellbooks.summon_count'), (8, 'iload_1')],
        'getDefaultConfig': [(1, 'Field defaultConfig:')],
        'getSpellResource': [(1, 'Field spellId:')],
        'getCastType': [(0, 'CastType.LONG:')],
        'allowCrafting': [(0, 'iconst_0')],
        'allowLooting': [(0, 'iconst_0')],
        'getCastStartSound': [(0, 'SoundRegistry.RAISE_DEAD_START:')],
        'getCastFinishSound': [(0, 'SoundRegistry.RAISE_DEAD_FINISH:')],
        'getRecastCount': [(0, 'iconst_2')],
        'getEmptyCastData': [(0, 'class io/redspace/ironsspellbooks/capabilities/magic/SummonedEntitiesCastData')],
        'onRecastFinished': [
            (5, 'SummonManager.recastFinishedHelper:'), (8, 'ifeq 20'), (17, 'AbstractSpell.onRecastFinished:'),
        ],
        'onCast': [
            (2, 'MagicData.getPlayerRecasts:'), (10, 'PlayerRecasts.hasRecastForSpell:'), (13, 'ifne 213'),
            (25, 'sipush 400'), (28, 'istore 8'),
            (30, 'float 1.5f'), (32, 'float 0.185f'), (34, 'iload_2'), (35, 'i2f'), (36, 'fmul'), (37, 'fadd'),
            (40, 'iconst_0'), (43, 'iload 10'), (45, 'iload_2'), (46, 'if_icmpge 177'),
            (55, 'ShadowEntity."<init>":'), (63, 'iload 8'), (67, 'SummonManager.initSummon:'),
            (70, 'float 6.281f'), (72, 'iload_2'), (74, 'fdiv'), (75, 'iload 10'), (78, 'fmul'),
            (80, 'LivingEntity.getYRot:'), (83, 'float 0.017453292f'), (85, 'fmul'), (86, 'fadd'),
            (91, 'LivingEntity.getEyePosition:'), (102, 'Mth.cos:'), (107, 'dconst_0'), (112, 'Mth.sin:'),
            (120, 'Vec3.add:'), (123, 'bipush 10'), (125, 'Utils.moveToRelativeGroundLevel:'),
            (147, 'ShadowEntity.setPos:'), (156, 'ShadowEntity.setYRot:'), (161, 'ShadowEntity.setOldPosAndRot:'),
            (167, 'Level.addFreshEntity:'), (170, 'pop'), (171, 'iinc 10, 1'), (174, 'goto 43'),
            (189, 'getRecastCount:'), (192, 'iload 8'), (198, 'RecastInstance."<init>":'),
            (209, 'PlayerRecasts.addRecast:'), (212, 'pop'), (221, 'AbstractSpell.onCast:'),
        ],
    },
    'registry/PetSpellRegistry': {
        '<clinit>': [(11, f'class {BASE}{SPELL}'), (18, 'registerSpell:'), (21, 'Field SUMMON_SHADOW:')],
    },
    REGISTRY: {
        '<clinit>': [
            (235, 'String summoned_shadow'), (237, 'InvokeDynamic #39:get:'),
            (242, 'DeferredRegister.register:'), (245, 'Field SHADOW_SUMMON:'),
        ],
        'lambda$static$13': [
            (0, 'InvokeDynamic #12:create:'), (5, 'MobCategory.CREATURE:'),
            (8, 'EntityType$Builder.of:'), (11, 'float 0.6f'), (13, 'fconst_1'), (14, 'EntityType$Builder.sized:'),
            (17, 'bipush 64'), (19, 'EntityType$Builder.clientTrackingRange:'),
            (26, 'String alshanex_familiars'), (28, 'String summoned_shadow'), (36, 'EntityType$Builder.build:'),
        ],
    },
    'setup/CommonSetup': {
        'onAttributeCreate': [
            (254, 'EntityRegistry.SHADOW_SUMMON:'), (263, 'ShadowEntity.createAttributes:'),
            (266, 'AttributeSupplier$Builder.build:'), (269, 'EntityAttributeCreationEvent.put:'),
        ],
    },
    SHADOW: {
        '<init>': [],
        'defineSynchedData': [(2, 'PathfinderMob.defineSynchedData:')],
        'registerGoals': [
            (4, 'iconst_0'), (5, 'class net/minecraft/world/entity/ai/goal/FloatGoal'),
            (20, 'iconst_1'), (21, 'class net/minecraft/world/entity/ai/goal/MeleeAttackGoal'),
            (26, 'double 1.2000000476837158d'), (29, 'iconst_1'),
            (40, 'bipush 7'), (42, 'GenericFollowOwnerGoal'), (48, 'InvokeDynamic #0:get:'),
            (53, 'double 0.8999999761581421d'), (56, 'float 15.0f'), (58, 'float 5.0f'),
            (60, 'iconst_0'), (61, 'float 25.0f'), (63, 'GenericFollowOwnerGoal."<init>":'),
            (136, 'iconst_1'), (137, 'GenericOwnerHurtByTargetGoal'), (143, 'InvokeDynamic #0:get:'),
            (158, 'iconst_2'), (159, 'GenericOwnerHurtTargetGoal'), (165, 'InvokeDynamic #0:get:'),
            (180, 'iconst_3'), (181, 'GenericCopyOwnerTargetGoal'), (187, 'InvokeDynamic #0:get:'),
            (202, 'iconst_4'), (203, 'GenericHurtByTargetGoal'), (209, 'InvokeDynamic #1:test:'),
            (221, 'GenericHurtByTargetGoal.setAlertOthers:'),
        ],
        'lambda$registerGoals$0': [(2, 'getSummoner:'), (5, 'if_acmpne 12'), (8, 'iconst_1'), (12, 'iconst_0')],
        'isAlliedTo': [(2, 'PathfinderMob.isAlliedTo:'), (10, 'isAlliedHelper:')],
        'onRemovedFromLevel': [(2, 'onRemovedHelper:'), (6, 'PathfinderMob.onRemovedFromLevel:')],
        'hurt': [
            (2, 'getMaxHealth:'), (6, 'ifge 16'), (11, 'fconst_0'), (12, 'PathfinderMob.hurt:'),
            (17, 'DamageTypeTags.BYPASSES_INVULNERABILITY:'), (23, 'ifne 36'), (28, 'shouldIgnoreDamage:'),
            (31, 'ifeq 36'), (34, 'iconst_0'), (38, 'fload_2'), (39, 'PathfinderMob.hurt:'),
        ],
        'shouldDespawnInPeaceful': [(0, 'iconst_0')],
        'onUnSummon': [
            (4, 'Level.isClientSide:Z'), (7, 'ifne 51'), (14, 'ParticleTypes.POOF:'),
            (29, 'bipush 25'), (44, 'MagicManager.spawnParticles:'), (48, 'discard:'),
        ],
        'doHurtTarget': [
            (2, 'PetSpellRegistry.SUMMON_SHADOW:'), (13, 'aload_0'), (15, 'getSummoner:'),
            (18, 'AbstractSpell.getDamageSource:'), (21, 'Utils.doMeleeAttack:'),
        ],
        'readAdditionalSaveData': [(2, 'PathfinderMob.readAdditionalSaveData:')],
        'addAdditionalSaveData': [(2, 'PathfinderMob.addAdditionalSaveData:')],
        'createAttributes': [
            (0, 'Monster.createMonsterAttributes:'), (3, 'Attributes.FOLLOW_RANGE:'), (6, 'double 64.0d'),
            (12, 'Attributes.MOVEMENT_SPEED:'), (15, 'double 0.30000001192092896d'),
            (21, 'Attributes.ATTACK_DAMAGE:'), (24, 'double 6.0d'),
            (30, 'Attributes.ATTACK_SPEED:'), (33, 'double 3.8d'),
            (39, 'Attributes.ARMOR:'), (42, 'double 2.0d'), (48, 'Attributes.MAX_HEALTH:'), (51, 'double 20.0d'),
        ],
        'getCurrentSwingDuration': [(0, 'bipush 11')],
        'aiStep': [(5, 'updateSwingTime:')],
    },
    SUMMONER: {
        'registerGoals': [(6, 'initializeAttackGoal:')],
        'createAttackGoal': [
            (0, 'AlshanexFamiliarsTags.SUMMONER_ATTACK_SPELLS:'), (3, 'HelperMethods.getSpellsFromTag:'),
            (31, 'class net/alshanex/familiarslib/util/familiars/FamiliarGoals$FlyingWizardAttackGoal'),
            (36, 'dconst_1'), (37, 'bipush 80'), (39, 'bipush 120'),
            (44, 'float 4.0f'), (46, 'setPreferredHeight:'),
            (49, 'float 6.0f'), (51, 'float 8.0f'), (53, 'float 12.0f'), (55, 'setCombatRanges:'),
            (58, 'float 10.0f'), (60, 'setThreatAwarenessRadius:'), (70, 'setSpells:'),
            (73, 'PetSpellRegistry.SUMMON_SHADOW:'), (84, 'sipush 200'), (87, 'sipush 400'),
            (90, 'iconst_1'), (91, 'iconst_4'), (92, 'WizardAttackGoal.setSingleUseSpell:'),
            (95, 'WizardAttackGoal.setIsFlying:'), (99, 'WizardAttackGoal.setAllowFleeing:'), (104, 'WizardAttackGoal.setSpellQuality:'),
        ],
        'getCompendiumSpells': [(77, 'PetSpellRegistry.SUMMON_SHADOW:')],
    },
}

PROVIDER_OVERLOADS = {
    SHADOW: {
        ('<init>', TYPE_CTOR): [(15, 'iconst_0'), (16, 'Field xpReward:I')],
        ('<init>', f'({LEVEL}{LIVING})V'): [
            (1, 'EntityRegistry.SHADOW_SUMMON:'), (10, 'aload_1'), (11, f'"<init>":{TYPE_CTOR}'), (14, 'return'),
        ],
    },
}
PROVIDER_BINDINGS = {
    SHADOW: (
        ('registerGoals', '()V', 209, 5, BASE + SHADOW, 'lambda$registerGoals$0', f'({LIVING})Z'),
    ),
    REGISTRY: (
        ('<clinit>', '()V', 237, 6, BASE + REGISTRY, 'lambda$static$13', f'(){TYPE}'),
        ('lambda$static$13', f'(){TYPE}', 0, 8, BASE + SHADOW, '<init>', TYPE_CTOR),
    ),
}

HOST_LIFECYCLE = {
    'capabilities/magic/SummonManager': {
        'getOwner': [(6, 'ServerLevel'), (20, 'summonToOwner:'), (27, 'HashMap.containsKey:'),
                     (50, 'ServerLevel.getEntity:')],
        'setOwner': [(1, 'removeSummon:'), (18, 'HashMap.put:'), (24, 'startTrackingSummon:'),
                     (30, 'IronsDataStorage.setDirty:'), (46, 'SetSummonOwnerEvent'),
                     (52, 'SetSummonOwnerEvent."<init>"'), (55, 'IEventBus.post:'), (60, 'pop')],
        'initSummon': [(2, 'setOwner:'), (7, 'setDuration:'), (12, 'SummonedEntitiesCastData.add:')],
        'setDuration': [(24, 'summonExpirations:'), (39, 'MinecraftServer.getTickCount:'),
                        (46, 'MinecraftServer.getTickCount:'), (50, 'iadd'),
                        (51, 'ExpirationInstance."<init>"'), (54, 'PriorityQueue.add:')],
        'levelTick': [(1, 'ServerTickEvent$Post.getServer:'), (6, 'MinecraftServer.getTickCount:'),
                      (23, 'bipush 20'), (25, 'irem'), (26, 'ifne 175'),
                      (43, 'expirationServerTick:I'), (47, 'if_icmpge 175'),
                      (56, 'PriorityQueue.remove:'), (67, 'MinecraftServer.getAllLevels:'),
                      (75, '#7:apply:'), (85, '#8:test:'), (95, 'Stream.findFirst:'),
                      (126, 'IMagicSummon.onUnSummon:'), (141, 'Entity.discard:')],
        'lambda$levelTick$4': [(2, 'ServerLevel.getEntity:')],
        'removeSummon': [(10, 'HashMap.remove:'), (54, 'Set.remove:'),
                         (111, 'removeFromRecastData:')],
        'removeFromRecastData': [(2, 'ServerLevel.getEntity:'), (9, 'world/entity/player/Player'),
                                 (40, 'PlayerRecasts.getActiveRecasts:'), (74, 'getCastData:'),
                                 (81, 'SummonedEntitiesCastData'), (100, 'Set.contains:'),
                                 (115, 'SummonedEntitiesCastData.handleRemove:')],
        'recastFinishedHelper': [(1, 'RecastResult.COUNTERSPELL:'), (15, 'forceAddRecast:'),
                                 (19, 'ireturn'), (21, 'RecastResult.TIMEOUT:'),
                                 (24, 'if_acmpeq 66'), (41, 'ServerPlayer.serverLevel:'),
                                 (48, 'getSummons:'), (53, '#1:accept:'), (58, 'Set.forEach:'),
                                 (66, 'GREATER_CONJURERS_TALISMAN'), (78, 'CurioBaseItem.isEquippedBy:'),
                                 (84, 'iconst_0'), (86, 'iconst_1')],
        'lambda$recastFinishedHelper$0': [(2, 'ServerLevel.getEntity:'), (19, 'IMagicSummon.onUnSummon:'),
                                         (32, 'Entity.discard:')],
    },
    'capabilities/magic/PlayerRecasts': {
        'addRecast': [(19, 'isRecastActive:'), (22, 'ifne 59'), (33, 'PlayerCooldowns.removeCooldown:'),
                      (46, 'Map.put:'), (54, 'syncToPlayer:')],
        'forceAddRecast': [(9, 'Map.put:')],
        'isRecastActive': [(5, 'RecastInstance.remainingRecasts:I'), (8, 'ifle 22'),
                           (12, 'RecastInstance.remainingTicks:I'), (15, 'ifle 22')],
        'syncToPlayer': [(1, 'serverPlayer:'), (4, 'ifnull 26'), (23, 'PacketDistributor.sendToPlayer:')],
        'tick': [(1, 'serverPlayer:'), (4, 'ifnull 66'), (14, 'Level.getGameTime:'),
                 (19, 'lrem'), (40, '#5:test:'), (56, '#6:accept:')],
        'lambda$tick$4': [(2, 'RecastInstance.remainingTicks:I'), (6, 'isub'),
                          (7, 'RecastInstance.remainingTicks:I'), (14, 'ifgt 21')],
        'lambda$tick$5': [(2, 'RecastResult.TIMEOUT:'), (5, 'removeRecast:')],
        'triggerRecastComplete': [(4, 'SpellRegistry.getSpell:'), (8, 'serverPlayer:'),
                                  (14, 'RecastInstance.castData:'), (17, 'AbstractSpell.onRecastFinished:')],
        'removeRecast': [],
        'decrementRecastCount': [],
    },
    'capabilities/magic/SummonedEntitiesCastData': {
        'add': [(5, 'Entity.getUUID:'), (8, 'Set.add:'), (32, 'LivingEntity.getMaxHealth:'), (35, 'fadd'),
                (36, 'maxHealthPool:F')],
        'handleRemove': [(5, 'Set.remove:'), (15, 'Set.isEmpty:'), (28, 'RecastResult.USED_ALL_RECASTS:'),
                         (31, 'PlayerRecasts.removeRecast:')],
    },
    'capabilities/magic/RecastInstance': {'<init>': []},
    'entity/mobs/IMagicSummon': {
        'getSummoner': [(4, 'SummonManager.getOwner:')],
        'onAntiMagic': [(1, 'onUnSummon:')],
        'shouldIgnoreDamage': [(10, 'CAN_ATTACK_OWN_SUMMONS'), (26, 'DamageSource.getEntity:'),
                               (40, 'DamageSources.isFriendlyFireBetween:')],
        'isAlliedHelper': [(1, 'getSummoner:'), (26, 'getSummoner:'), (47, 'Entity.isAlliedTo:'),
                           (74, 'OwnableEntity.getOwner:'), (95, 'Entity.isAlliedTo:')],
        'onRemovedHelper': [],
    },
    'api/util/Utils': {
        'moveToRelativeGroundLevel': [],
        'doMeleeAttack': [(4, 'Level.isClientSide'), (13, 'Attributes.ATTACK_DAMAGE:'),
                          (22, 'Attributes.ATTACK_KNOCKBACK:'), (55, 'EnchantmentHelper.modifyDamage:'),
                          (77, 'EnchantmentHelper.modifyKnockback:'), (85, 'DamageSources.applyDamage:'),
                          (92, 'ifeq 195'), (151, 'LivingEntity.knockback:')],
    },
    'entity/mobs/abstract_spell_casting_mob/AbstractSpellCastingMob': {
        '<init>': [(12, 'MagicData."<init>":(Z)V'), (15, 'playerMagicData:')],
        'customServerAiStep': [(249, 'CastSource.MOB:'), (256, 'AbstractSpell.onCast:'),
                               (316, 'CastSource.MOB:'), (323, 'AbstractSpell.onCast:')],
        'castComplete': [(41, 'AbstractSpell.onServerCastComplete:')],
    },
}

RECAST = 'Lio/redspace/ironsspellbooks/capabilities/magic/RecastInstance;'
RESULT = 'Lio/redspace/ironsspellbooks/capabilities/magic/RecastResult;'
VECTOR = 'Lnet/minecraft/world/phys/Vec3;'

HOST_LIFECYCLE_OVERLOADS = {
    'capabilities/magic/PlayerRecasts': {
        ('decrementRecastCount', '(Ljava/lang/String;)V'): [
            (16, 'isRecastActive:'), (29, 'remainingRecasts:I'), (36, 'ifle 55'),
            (41, 'ticksToLive:I'), (44, 'remainingTicks:I'), (57, 'RecastResult.USED_ALL_RECASTS:'),
            (60, 'removeRecast:'), (72, 'RecastResult.TIMEOUT:'), (75, 'removeRecast:'),
        ],
        ('removeRecast', f'({RECAST}{RESULT})V'): [(3, 'iconst_1'), (4, 'removeRecast:')],
        ('removeRecast', f'({RECAST}{RESULT}Z)V'): [
            (8, 'Map.remove:'), (23, 'syncRemoveToPlayer:'), (29, 'triggerRecastComplete:'),
        ],
    },
    'capabilities/magic/RecastInstance': {
        ('<init>', '(Ljava/lang/String;IIILio/redspace/ironsspellbooks/api/spells/CastSource;'
                   'Lio/redspace/ironsspellbooks/api/spells/ICastDataSerializable;)V'): [
            (11, 'spellLevel:I'), (16, 'iconst_1'), (17, 'isub'), (18, 'remainingRecasts:I'),
            (23, 'totalRecasts:I'), (29, 'ticksToLive:I'), (35, 'remainingTicks:I'),
            (41, 'castSource:'), (47, 'castData:'),
        ],
    },
    'entity/mobs/IMagicSummon': {
        ('onRemovedHelper', '(Lnet/minecraft/world/entity/Entity;)V'): [
            (4, 'Level.isClientSide'), (12, 'Entity.getRemovalReason:'), (84, 'RemovalReason.shouldDestroy:'),
            (91, 'SummonManager.removeSummon:'), (95, 'SummonManager.stopTrackingExpiration:'),
        ],
    },
    'api/util/Utils': {
        ('moveToRelativeGroundLevel', f'({LEVEL}{VECTOR}I){VECTOR}'): [
            (2, 'iload_2'), (3, 'iload_2'), (4, f'moveToRelativeGroundLevel:({LEVEL}{VECTOR}II){VECTOR}'),
        ],
        ('moveToRelativeGroundLevel', f'({LEVEL}{VECTOR}II){VECTOR}'): [
            (0, 'net/minecraft/world/level/BlockCollisions'), (13, 'double 0.5d'),
            (42, 'BlockCollisions.hasNext:'), (54, 'if_icmpge 132'), (107, 'BlockCollisions.hasNext:'),
            (119, 'Vec3.add:'), (141, 'ineg'), (147, 'ClipContext$Block.COLLIDER:'),
            (150, 'ClipContext$Fluid.NONE:'), (159, 'Level.clip:'), (162, 'BlockHitResult.getLocation:'),
        ],
    },
}

HOST_LIFECYCLE_CONTEXT = {
    'capabilities/magic/MagicManager': {
        'tick': [(20, 'Level.players:'), (35, '#0:accept:'), (40, 'List.forEach:')],
        'lambda$tick$0': [(1, 'net/minecraft/server/level/ServerPlayer'), (4, 'ifeq 352'),
                          (29, 'MagicData.getPlayerRecasts:'), (32, 'iconst_2'), (33, 'PlayerRecasts.tick:')],
        'addCooldown': [(3, 'getEffectiveSpellCooldown:'), (11, 'SpellCooldownAddedEvent$Pre'),
                        (23, 'IEventBus.post:'), (34, 'CastSource.SCROLL:'),
                        (42, 'SpellCooldownAddedEvent$Pre.isCanceled:'), (48, 'return'),
                        (51, 'SpellCooldownAddedEvent$Pre.getEffectiveCooldown:'),
                        (66, 'PlayerCooldowns.addCooldown:'), (93, 'SpellCooldownAddedEvent$Post'),
                        (105, 'IEventBus.post:')],
    },
    'api/spells/AbstractSpell': {
        'castSpell': [(19, 'PlayerRecasts.hasRecastForSpell:'), (24, 'SpellOnCastEvent'),
                      (55, 'IEventBus.post:'), (60, 'pop'), (63, 'CastSource.consumesMana:'),
                      (71, 'ifne 138'), (81, 'CREATIVE_MANA_COST'), (103, 'SpellOnCastEvent.getManaCost:'),
                      (118, 'MagicData.setMana:'), (142, 'SpellOnCastEvent.getSpellLevel:'),
                      (150, 'onCast:'), (159, 'PlayerRecasts.hasRecastForSpell:'),
                      (166, 'ifeq 186'), (171, 'ifeq 186'), (180, 'PlayerRecasts.decrementRecastCount:'),
                      (225, 'IMagicManager.addCooldown:')],
        'onCast': [(2, 'getCastFinishSound:'), (6, 'playSound:')],
        'onRecastFinished': [(6, 'RecastInstance.getCastSource:'), (9, 'IMagicManager.addCooldown:')],
    },
    'api/magic/MagicData': {'<init>': []},
    'api/events/SetSummonOwnerEvent': {
        '<init>': [(1, 'Event."<init>":'), (6, 'owner:'), (11, 'summon:')],
        'getOwner': [(1, 'owner:')],
        'getSummon': [(1, 'summon:')],
    },
    'api/events/SpellOnCastEvent': {
        'getSpellLevel': [(1, 'newSpellLevel:I')],
        'setSpellLevel': [(2, 'newSpellLevel:I')],
        'getManaCost': [(1, 'newManaCost:I')],
        'setManaCost': [(2, 'newManaCost:I')],
    },
}

HOST_LIFECYCLE_CONTEXT_OVERLOADS = {
    'api/magic/MagicData': {
        ('<init>', '(Z)V'): [(10, 'aconst_null'), (11, 'serverPlayer:'),
                             (52, 'PlayerRecasts."<init>":()V'), (55, 'playerRecasts:')],
    },
}

SUMMON_MANAGER = 'io/redspace/ironsspellbooks/capabilities/magic/SummonManager'
PLAYER_RECASTS = 'io/redspace/ironsspellbooks/capabilities/magic/PlayerRecasts'
MAGIC_MANAGER = 'io/redspace/ironsspellbooks/capabilities/magic/MagicManager'
SERVER_LEVEL = 'Lnet/minecraft/server/level/ServerLevel;'
UUID = 'Ljava/util/UUID;'

HOST_LIFECYCLE_BOOTSTRAPS = {
    'capabilities/magic/SummonManager': [
        ('recastFinishedHelper', f'(Lnet/minecraft/server/level/ServerPlayer;{RECAST}{RESULT}'
                                 'Lio/redspace/ironsspellbooks/api/spells/ICastDataSerializable;)Z',
         53, 6, SUMMON_MANAGER, 'lambda$recastFinishedHelper$0', f'({SERVER_LEVEL}{UUID})V'),
        ('levelTick', '(Lnet/neoforged/neoforge/event/tick/ServerTickEvent$Post;)V', 75, 6,
         SUMMON_MANAGER, 'lambda$levelTick$4', f'({UUID}{SERVER_LEVEL})Lnet/minecraft/world/entity/Entity;'),
    ],
    'capabilities/magic/PlayerRecasts': [
        ('tick', '(I)V', 40, 6, PLAYER_RECASTS, 'lambda$tick$4', f'(I{RECAST})Z'),
        ('tick', '(I)V', 56, 5, PLAYER_RECASTS, 'lambda$tick$5', f'({RECAST})V'),
    ],
    'capabilities/magic/MagicManager': [
        ('tick', f'({LEVEL})V', 35, 5, MAGIC_MANAGER, 'lambda$tick$0',
         '(ZLnet/minecraft/world/entity/player/Player;)V'),
    ],
}

HOST_LIFECYCLE['capabilities/magic/SummonManager'].update({
    'handlePlayerDisconnect': [(2, 'ServerPlayer.serverLevel:'), (6, 'saveSummonerData:')],
    'saveSummonerData': [(71, 'ServerLevel.getEntity:'), (83, 'Entity.isRemoved:'),
                         (91, 'Entity.isAddedToLevel:'), (110, 'Entity.save:'), (113, 'pop'),
                         (122, 'getExpirationTick:'), (129, 'MinecraftServer.getTickCount:'),
                         (132, 'isub'), (137, 'String summon_duration_remaining'),
                         (142, 'CompoundTag.putInt:'), (199, 'RemovalReason.UNLOADED_WITH_PLAYER:'),
                         (202, 'Entity.setRemoved:'), (217, 'offlineSummonersToSavedEntities:'),
                         (234, 'stopTrackingSummonerAndSummons:')],
    'onSummonerLogin': [(14, 'EntityJoinLevelEvent.getEntity:'), (24, 'server/level/ServerLevel'),
                        (44, 'offlineSummonersToSavedEntities:'), (51, 'HashMap.remove:'),
                        (116, 'EntityType.create:'), (136, 'ServerLevel.addFreshEntityWithPassengers:'),
                        (159, 'summonToOwner:'), (166, 'HashMap.put:'), (189, 'MinecraftServer.getTickCount:'),
                        (194, 'String summon_duration_remaining'), (197, 'CompoundTag.getInt:'),
                        (200, 'iadd'), (204, 'PriorityQueue.add:'), (211, 'ownerToSummons:')],
})
HOST_LIFECYCLE['capabilities/magic/SummonedEntitiesCastData'].update({
    'serializeNBT': [],
    'deserializeNBT': [],
})
HOLDER = 'Lnet/minecraft/core/HolderLookup$Provider;'
COMPOUND = 'Lnet/minecraft/nbt/CompoundTag;'
HOST_LIFECYCLE_OVERLOADS['capabilities/magic/SummonedEntitiesCastData'] = {
    ('serializeNBT', f'({HOLDER}){COMPOUND}'): [
        (17, 'summons:'), (26, 'Set.forEach:'), (32, 'String summons'), (35, 'CompoundTag.put:'),
        (40, 'String maxHealthPool'), (46, 'CompoundTag.putFloat:'),
    ],
    ('deserializeNBT', f'({HOLDER}{COMPOUND})V'): [
        (1, 'String summons'), (5, 'CompoundTag.getList:'), (16, 'ListTag.forEach:'),
        (21, 'String maxHealthPool'), (23, 'CompoundTag.getFloat:'), (26, 'maxHealthPool:F'),
    ],
}

HOST_LIFECYCLE |= HOST_LIFECYCLE_CONTEXT | {
    'api/registry/SchoolRegistry': {'<clinit>': [(367, 'ISSDamageTypes.BLOOD_MAGIC:')]},
    'damage/SpellDamageSource': {'source': [], '<init>': [
        (4, 'AbstractSpell.getSchoolType:'), (7, 'SchoolType.getDamageType:'),
        (10, 'getHolderFromResource:'), (16, 'DamageSource."<init>":'),
    ]},
    'entity/mobs/goals/WizardAttackGoal': {
        'setSingleUseSpell': [(11, 'RandomSource.nextIntBetweenInclusive:'), (16, 'singleUseDelay:'),
                              (27, 'RandomSource.nextIntBetweenInclusive:'), (32, 'singleUseLevel:')],
        'doSpellAction': [(23, 'singleUseDelay:'), (34, 'IMagicEntity.setHasUsedSingleAttack:'),
                          (48, 'singleUseLevel:'), (51, 'IMagicEntity.initiateCastSpell:')],
    },
    'entity/mobs/goals/GenericFollowOwnerGoal': {
        '<init>': [(16, 'speedModifier:'), (30, 'startDistance:'), (36, 'stopDistance:'),
                   (42, 'teleportDistance:'), (61, 'canFly:')],
        'canUse': [(24, 'PathfinderMob.distanceToSqr:'), (28, 'startDistance:')],
        'canContinueToUse': [(4, 'PathNavigation.isDone:'), (24, 'stopDistance:')],
    },
    'entity/mobs/goals/GenericOwnerHurtByTargetGoal': {
        'canUse': [(29, 'LivingEntity.getLastHurtByMob:')],
    },
    'entity/mobs/goals/GenericOwnerHurtTargetGoal': {
        'canUse': [(29, 'LivingEntity.getLastHurtMob:')],
    },
    'entity/mobs/goals/GenericCopyOwnerTargetGoal': {
        'canUse': [(28, 'Mob.getTarget:')],
    },
    'entity/mobs/goals/GenericHurtByTargetGoal': {'canUse': [
        (12, 'Mob.getLastHurtByMob:'), (25, 'LivingEntity.isAlliedTo:'),
        (77, 'Predicate.test:'),
    ]},
}
HOST_LIFECYCLE['api/spells/AbstractSpell'].update({
    'getManaCost': [(1, 'baseManaCost:'), (5, 'manaCostPerLevel:'), (10, 'isub'),
                    (11, 'imul'), (12, 'iadd'), (15, 'MANA_MULTIPLIER:'), (27, 'dmul'), (28, 'd2i')],
    'getEffectiveCastTime': [(16, 'double 2.0d'), (20, 'CAST_TIME_REDUCTION:'),
                             (26, 'Utils.softCapFormula:'), (29, 'dsub'), (44, 'getCastTime:'),
                             (50, 'fmul'), (51, 'Math.round:')],
    'getSpellCooldown': [(1, 'COOLDOWN_IN_SECONDS:'), (13, 'double 20.0d')],
    'getDamageSource': [],
})
DAMAGE_SOURCE = 'Lio/redspace/ironsspellbooks/damage/SpellDamageSource;'
HOST_LIFECYCLE_OVERLOADS |= HOST_LIFECYCLE_CONTEXT_OVERLOADS | {
    'api/spells/AbstractSpell': {
        ('getDamageSource', f'({ENTITY}{ENTITY}){DAMAGE_SOURCE}'): [
            (0, 'aload_1'), (1, 'aload_2'), (3, 'SpellDamageSource.source:'),
        ],
    },
    'damage/SpellDamageSource': {
        ('source', f'({ENTITY}{ENTITY}Lio/redspace/ironsspellbooks/api/spells/AbstractSpell;){DAMAGE_SOURCE}'): [
            (4, 'aload_0'), (5, 'aload_1'), (8, '"<init>":'),
        ],
    },
}


LIB_METHODS = {
    'entity/AbstractSpellCastingPet': {'initializeAttackGoal': [], 'updateGoalSafely': []},
    'compendium/FamiliarCompendium': {
        'spellsOf': [(9, 'AbstractSpellCastingPet.getCompendiumSpells:'), (50, 'AbstractSpell.getSpellResource:')],
    },
}


def station_evidence(archives, current):
    source = 'EXACT-5.1-ICE-CHAMBER.json'
    report = json.loads(SEAL.with_name(source).read_bytes(), object_pairs_hook=unique_pairs)
    classes = {}
    for group, owners in {
        'alshanex': (BASE + 'util/reroll/ArchmageRerollHelper', BASE + 'block/entity/ScrollRerollStationBlockEntity'),
        'familiarslib': (LIB_PREFIX + 'util/HelperMethods',),
    }.items():
        prior = report[group]
        require(prior['publisher_artifact'] == current[group]['publisher_artifact'],
                'prior station publisher differs: ' + group)
        with zipfile.ZipFile(archives[group]) as archive:
            for owner in owners:
                checksum = prior['classes'][owner]['class_sha256']
                require(digest(archive.read(owner + '.class')) == checksum, 'prior station class differs: ' + owner)
                classes[owner] = checksum
    with zipfile.ZipFile(archives['alshanex']) as archive:
        raw = archive.read(STATION_TAG)
        sha256 = digest(raw)
        require(sha256 == report['alshanex']['resource_sha256'][STATION_TAG], 'prior station resource differs')
        tag = json.loads(raw, object_pairs_hook=unique_pairs)
        language = json.loads(archive.read(LANGUAGE), object_pairs_hook=unique_pairs)
        require(tag['values'].count(ID) == 1, 'Summon Shadows missing from station tag')
        require(language['spell.alshanex_familiars.summon_shadows'] == 'Call the Shadows',
                'Summon Shadows name changed')
    return {'source': source, 'class_sha256': classes, 'station_tag_sha256': sha256,
            'station_tag_contains': ID}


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
                             (STATION_TAG, LANGUAGE)),
        'irons': audit_jar(args.irons, IRONS, args.javap, IRON_PREFIX, HOST_LIFECYCLE, IRON_RESOURCES),
        'familiarslib': audit_jar(args.familiarslib, LIBRARY, args.javap, LIB_PREFIX, LIB_METHODS),
    }
    result = canonical({
        'schema_version': 1, 'spell_id': ID, 'alshanex_version': '5.1', 'irons_version': '3.16.4',
        'familiarslib_version': '2.1', 'artifact_identity': 'EXACT_PUBLISHER_ONLY',
        'installed_artifact_identity': 'NOT_VERIFIED', 'claim_scope': 'STATIC_TECHNICAL_CATALOG_ONLY',
        'mutating_hook': 'NOT_VERIFIED', 'physical_qa': 'NOT_TESTED', 'perk_certification': 'NOT_CERTIFIED',
        'mutation': 'NO_MUTATION', 'provider_universe_closed': False, **current,
        'provider_bytecode': scoped_bytecode(args.alshanex, args.javap, BASE,
                                             PROVIDER_OVERLOADS, PROVIDER_BINDINGS),
        'host_bytecode': scoped_bytecode(args.irons, args.javap, IRON_PREFIX,
                                         HOST_LIFECYCLE_OVERLOADS, HOST_LIFECYCLE_BOOTSTRAPS),
        'station_evidence': station_evidence(archives, current),
    })
    if args.verify:
        require(result == SEAL.read_text(encoding='utf-8'), 'Summon Shadows 5.1 seal drift')
    else:
        args.output.write_text(result, encoding='utf-8')
    print('PASS: Summon Shadows publisher 5.1 spawn, recasts, expiry and native owner attribution')


if __name__ == '__main__':
    main()
