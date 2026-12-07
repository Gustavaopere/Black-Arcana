#!/usr/bin/env python3
"""Replay Switcheroo targeting, independent teleports and spellbook paths on publisher 5.1."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import zipfile

from alexscaves_1010_armor_material_audit import canonical, require, unique_pairs
from alshanex_403_archmage_ritual_contract import BASE
from alshanex_403_end_mayhem import IRON_PREFIX, LIB_PREFIX, audit_jar
from alshanex_51_fire_fist import IRONS, LIBRARY, PUBLISHER
from alshanex_51_megido import HOST_BINDINGS, IRON_TARGET, IRON_TARGET_OVERLOADS, scoped_bytecode

SEAL = (Path(__file__).resolve().parents[2] / 'wiki/modpack-catalog/providers/✅-alshanex-familiars'
        / 'EXACT-5.1-SWITCHEROO.json')
ID = 'alshanex_familiars:switcheroo'
BOOK_ID = 'alshanex_familiars:familiar_spellbook'
SPELL = 'spells/SwitcherooSpell'
BOOK = 'item/curios/FamiliarSpellbook'
STATION_TAG = 'data/alshanex_familiars/tags/irons_spellbooks/spells/station_only_roll.json'
BOOK_RECIPE = 'data/alshanex_familiars/recipe/familiar_spellbook.json'
BOOK_TAG = 'data/curios/tags/item/spellbook.json'
TRINKET_TAG = 'data/alshanex_familiars/tags/item/familiar_trinkets.json'
LANGUAGE = 'assets/alshanex_familiars/lang/en_us.json'

PROVIDER_METHODS = {
    'registry/PetSpellRegistry': {
        '<clinit>': [(89, 'class ' + BASE + SPELL), (96, 'registerSpell:'), (99, 'Field FAMILIAR_SWAP:')],
    },
    SPELL: {
        '<init>': [(7, 'String switcheroo'), (23, 'SpellRarity.UNCOMMON:'), (29, 'SchoolRegistry.ENDER_RESOURCE:'),
                   (35, 'iconst_5'), (36, 'setMaxLevel:'), (39, 'double 5.0d'), (42, 'setCooldownSeconds:'),
                   (52, 'bipush 10'), (54, 'Field baseSpellPower:I'), (58, 'bipush 10'),
                   (60, 'Field spellPowerPerLevel:I'), (64, 'bipush 20'), (66, 'Field baseManaCost:I'),
                   (70, 'iconst_5'), (71, 'Field manaCostPerLevel:I'), (75, 'iconst_0'), (76, 'Field castTime:I')],
        'getCastType': [(0, 'CastType.INSTANT:')], 'allowCrafting': [(0, 'iconst_0')],
        'allowLooting': [(0, 'iconst_0')], 'getSpellResource': [(1, 'Field spellId:')],
        'getCastStartSound': [(0, 'Optional.empty:')], 'getCastFinishSound': [(0, 'SoundEvents.ENDERMAN_TELEPORT:')],
        'getCastStartAnimation': [(0, 'AnimationHolder.none:')],
        'getUniqueInfo': [(0, 'String ui.irons_spellbooks.distance'), (11, 'getDistance:'), (15, 'iconst_1'),
                          (16, 'Utils.stringTruncation:')],
        'getDistance': [(2, 'getEntityPowerMultiplier:'), (6, 'Utils.softCapFormula:'), (11, 'aconst_null'),
                        (12, 'getSpellPower:'), (16, 'dmul'), (17, 'd2f')],
        'checkPreCastConditions': [(8, 'getDistance:'), (11, 'f2i'), (12, 'float 0.35f'),
                                   (14, 'Utils.preCastTargetHelper:'), (21, 'ifeq 181'),
                                   (26, 'MagicData.getAdditionalCastData:'), (49, 'class net/minecraft/server/level/ServerLevel'),
                                   (52, 'TargetEntityCastData.getTarget:'), (59, 'class ' + LIB_PREFIX + 'entity/AbstractSpellCastingPet'),
                                   (74, 'AbstractSpellCastingPet.getSummoner:'), (77, 'ifnull 142'),
                                   (82, 'AbstractSpellCastingPet.getSummoner:'), (85, 'LivingEntity.getUUID:'),
                                   (89, 'LivingEntity.getUUID:'), (92, 'UUID.equals:'), (98, 'iconst_1'),
                                   (122, 'String message.alshanex_familiars.not_your_familiar'),
                                   (164, 'String message.alshanex_familiars.not_your_familiar'), (181, 'iconst_0')],
        'onCast': [(1, 'LivingEntity.position:'), (14, 'MagicData.getAdditionalCastData:'), (24, 'ifeq 65'),
                   (35, 'class net/minecraft/server/level/ServerLevel'), (38, 'ifeq 65'),
                   (51, 'TargetEntityCastData.getTargetPosition:'), (60, 'TargetEntityCastData.getTarget:'),
                   (67, 'ifnull 155'), (72, 'ifnull 155'), (80, 'aload 6'), (82, 'aload 7'),
                   (84, 'TeleportParticlesPacket."<init>":'), (91, 'PacketDistributor.sendToPlayersTrackingEntityAndSelf:'),
                   (99, 'aload 7'), (101, 'aload 6'), (103, 'TeleportParticlesPacket."<init>":'),
                   (110, 'PacketDistributor.sendToPlayersTrackingEntityAndSelf:'),
                   (114, 'LivingEntity.isPassenger:'), (121, 'LivingEntity.stopRiding:'),
                   (125, 'aload_3'), (126, 'aload 7'), (128, 'Utils.handleSpellTeleport:'), (131, 'pop'),
                   (133, 'aload 8'), (135, 'aload 6'), (137, 'Utils.handleSpellTeleport:'), (140, 'pop'),
                   (142, 'LivingEntity.resetFallDistance:'), (147, 'LivingEntity.resetFallDistance:'),
                   (152, 'MagicData.resetAdditionalCastData:'), (163, 'AbstractSpell.onCast:')],
    },
    'registry/ItemRegistry': {'<clinit>': [(368, 'String familiar_spellbook'), (371, 'InvokeDynamic #20:get:'),
                                        (376, 'DeferredRegister.register:'), (379, 'Field FAMILIAR_SPELLBOOK:')]},
    BOOK: {'<init>': [(1, 'iconst_1'), (11, 'PetSpellRegistry.FAMILIAR_SWAP:'), (14, 'iconst_5'),
                      (15, 'SpellDataRegistryHolder."<init>":'), (19, 'SpellDataRegistryHolder.of:'),
                      (22, 'bipush 9'), (24, 'AbstractFamiliarSpellbookItem."<init>":')]},
}
PROVIDER_BINDINGS = {
    'registry/ItemRegistry': (('<clinit>', '()V', 371, 8, BASE + BOOK, '<init>', '()V'),),
}
LIB_METHODS = {
    'entity/AbstractSpellCastingPet': {
        'getSummoner': [(1, 'level:'), (5, 'cachedSummoner:'), (9, 'getOwnerUUID:'), (12, 'OwnerHelper.getAndCacheOwner:')],
        'getOwnerUUID': [(4, 'DATA_ID_OWNER_UUID:'), (7, 'SynchedEntityData.get:'), (19, 'Optional.orElseGet:')],
    },
    'item/AbstractFamiliarSpellbookItem': {
        '<init>': [(3, 'UniqueSpellBook."<init>":'), (8, 'getSpellbookAttributes:'), (11, 'withSpellbookAttributes:')],
        'initializeSpellContainer': [(7, 'UniqueSpellBook.initializeSpellContainer:')],
        'getSpellbookAttributes': [(10, 'AttributeRegistry.MAX_MANA:'), (13, 'double 200.0d'),
                                  (16, 'AttributeModifier$Operation.ADD_VALUE:'),
                                  (29, 'AttributeRegistry.CAST_TIME_REDUCTION:'), (32, 'double 0.12d'),
                                  (35, 'ADD_MULTIPLIED_BASE:'), (48, 'AttributeRegistry.SPELL_POWER:'),
                                  (51, 'double 0.08d'), (54, 'ADD_MULTIPLIED_BASE:')],
    },
}
IRON_SWITCHEROO = {owner: IRON_TARGET[owner] for owner in (
    'api/util/Utils', 'api/util/RaycastBuilder', 'capabilities/magic/TargetEntityCastData', 'api/magic/MagicData',
)}
IRON_SWITCHEROO['api/util/Utils'] = IRON_SWITCHEROO['api/util/Utils'] | {
    'handleSpellTeleport': [(0, 'class ' + IRON_PREFIX + 'api/events/SpellTeleportEvent'),
                            (18, 'SpellTeleportEvent."<init>":'), (26, 'IEventBus.post:'),
                            (33, 'SpellTeleportEvent.isCanceled:'), (40, 'ifne 59'),
                            (45, 'SpellTeleportEvent.getTargetX:'), (49, 'SpellTeleportEvent.getTargetY:'),
                            (53, 'SpellTeleportEvent.getTargetZ:'), (56, 'Entity.teleportTo:'), (59, 'iload 4')],
    'softCapFormula': [(1, 'double 1.5d'), (5, 'ifgt 12'), (12, 'double -0.25d'), (18, 'dsub'),
                       (19, 'ddiv'), (20, 'dmul'), (21, 'double 2.0d'), (24, 'dadd')],
}
IRON_SWITCHEROO |= {
    'api/spells/AbstractSpell': {
        'getManaCost': [(1, 'baseManaCost:'), (5, 'manaCostPerLevel:'), (10, 'isub'), (11, 'imul'),
                        (12, 'iadd'), (15, 'MANA_MULTIPLIER:'), (27, 'dmul'), (28, 'd2i')],
        'getSpellCooldown': [(1, 'COOLDOWN_IN_SECONDS:'), (13, 'double 20.0d'), (16, 'dmul'), (17, 'd2i')],
        'getSpellPower': [(0, 'dconst_1'), (2, 'dconst_1'), (6, 'POWER_MULTIPLIER:'), (24, 'ifeq 55'),
                          (56, 'baseSpellPower:'), (60, 'spellPowerPerLevel:'), (65, 'isub'), (66, 'imul'),
                          (67, 'iadd'), (70, 'dmul'), (73, 'dmul'), (77, 'dmul'), (78, 'd2f')],
        'getEntityPowerMultiplier': [(1, 'POWER_MULTIPLIER:'), (15, 'ifnonnull 20'),
                                     (21, 'AttributeRegistry.SPELL_POWER:'), (34, 'SchoolType.getPowerFor:'),
                                     (41, 'fmul'), (45, 'dmul'), (46, 'd2f')],
        'getRecastCount': [(0, 'iconst_0')],
        'attemptInitiateCast': [(87, 'checkPreCastConditions:'), (90, 'ifeq 130'),
                                (96, 'SpellPreCastEvent'), (124, 'SpellPreCastEvent.isCanceled:'),
                                (149, 'getEffectiveCastTime:'), (164, 'MagicData.initiateCast:')],
        'castSpell': [(55, 'IEventBus.post:'), (63, 'CastSource.consumesMana:'), (103, 'SpellOnCastEvent.getManaCost:'),
                      (118, 'MagicData.setMana:'), (142, 'SpellOnCastEvent.getSpellLevel:'),
                      (150, 'onCast:'), (193, 'ifeq 230'), (225, 'IMagicManager.addCooldown:')],
        'onCast': [(2, 'getCastFinishSound:'), (6, 'playSound:')],
    },
    'api/registry/SchoolRegistry': {'<clinit>': [(297, 'Field ENDER_RESOURCE:'), (315, 'AttributeRegistry.ENDER_SPELL_POWER:'),
                                               (333, 'Field ENDER:')]},
    'api/spells/SchoolType': {'getPowerFor': [(5, 'powerAttribute:'), (8, 'AttributeMap.hasAttribute:'),
                                             (19, 'LivingEntity.getAttributeValue:'), (25, 'dconst_1')]},
    'util/OwnerHelper': {'getAndCacheOwner': [(1, 'ifnull 13'), (5, 'LivingEntity.isAlive:'), (8, 'ifeq 13'),
                                             (18, 'class net/minecraft/server/level/ServerLevel'),
                                             (31, 'ServerLevel.getEntity:'), (38, 'class net/minecraft/world/entity/LivingEntity'),
                                             (56, 'aconst_null')]},
    'api/events/SpellTeleportEvent': {'<init>': [(7, 'EntityTeleportEvent."<init>":'), (12, 'Field spell:')],
                                     'getSpell': [(1, 'Field spell:')]},
    'item/UniqueSpellBook': {
        '<init>': [],
        'getSpells': [(9, 'spellDataRegistryHolders:'), (15, 'InvokeDynamic #0:apply:'), (20, 'Stream.map:')],
        'initializeSpellContainer': [(6, 'ISpellContainer.isSpellContainer:'), (9, 'ifne 52'),
                                     (13, 'getMaxSpellSlots:'), (18, 'ISpellContainer.create:'),
                                     (32, 'InvokeDynamic #1:accept:'), (49, 'ISpellContainer.set:')],
        'lambda$initializeSpellContainer$0': [(2, 'SpellData.getSpell:'), (6, 'SpellData.getLevel:'),
                                            (9, 'iconst_1'), (10, 'ISpellContainerMutable.addSpell:')],
    },
    'item/SpellBook': {'<init>': [], 'getMaxSpellSlots': [(1, 'maxSpellSlots:')]},
    'api/registry/SpellDataRegistryHolder': {
        '<init>': [(6, 'registrySpell:'), (11, 'spellLevel:I')],
        'getSpellData': [(8, 'Supplier.get:'), (17, 'spellLevel:I'), (20, 'SpellData."<init>":')],
    },
    'network/particles/TeleportParticlesPacket': {
        'handle': [(7, 'IPayloadContext.enqueueWork:')],
        'lambda$handle$0': [(8, 'ClientSpellCastHelper.handleClientboundTeleport:')],
    },
}
HOLDERS = '[Lio/redspace/ironsspellbooks/api/registry/SpellDataRegistryHolder;'
PROPERTIES = 'Lnet/minecraft/world/item/Item$Properties;'
IRON_SWITCHEROO_OVERLOADS = {'api/util/Utils': IRON_TARGET_OVERLOADS['api/util/Utils']} | {
    'item/UniqueSpellBook': {
        ('<init>', f'({HOLDERS}I)V'): [(16, '"<init>":' + f'({HOLDERS}I{PROPERTIES})V')],
        ('<init>', f'({HOLDERS}I{PROPERTIES})V'): [(2, 'arraylength'), (4, 'iadd'), (6, 'SpellBook."<init>":')],
    },
    'item/SpellBook': {('<init>', f'(I{PROPERTIES})V'): [(7, 'Field maxSpellSlots:I')]},
}
IRON_SWITCHEROO_BINDINGS = {owner: HOST_BINDINGS[owner] for owner in ('api/util/Utils', 'api/util/RaycastBuilder')}
STACK = 'Lnet/minecraft/world/item/ItemStack;'
SPELL_DATA = f'L{IRON_PREFIX}api/spells/SpellData;'
PACKAGE = 'network/particles/TeleportParticlesPacket'
PACKET = f'L{IRON_PREFIX}{PACKAGE};'
PAYLOAD_CONTEXT = 'Lnet/neoforged/neoforge/network/handling/IPayloadContext;'
IRON_SWITCHEROO_BINDINGS |= {
    'item/UniqueSpellBook': (
        ('getSpells', '()Ljava/util/List;', 15, 5, IRON_PREFIX + 'api/registry/SpellDataRegistryHolder',
         'getSpellData', f'(){SPELL_DATA}'),
        ('initializeSpellContainer', f'({STACK})V', 32, 6, IRON_PREFIX + 'item/UniqueSpellBook',
         'lambda$initializeSpellContainer$0', f'(L{IRON_PREFIX}api/spells/ISpellContainerMutable;{SPELL_DATA})V'),
    ),
    PACKAGE: (('handle', f'({PACKET}{PAYLOAD_CONTEXT})V', 2, 6, IRON_PREFIX + PACKAGE,
               'lambda$handle$0', f'({PACKET})V'),),
}
LIB_BINDINGS = {
    'entity/AbstractSpellCastingPet': (
        ('getOwnerUUID', '()Ljava/util/UUID;', 14, 5, LIB_PREFIX + 'entity/AbstractSpellCastingPet',
         'lambda$getOwnerUUID$1', '()Ljava/util/UUID;'),
    ),
}

def acquisition(jar, current):
    with zipfile.ZipFile(jar) as archive:
        station = json.loads(archive.read(STATION_TAG), object_pairs_hook=unique_pairs)
        recipe = json.loads(archive.read(BOOK_RECIPE), object_pairs_hook=unique_pairs)
        curios = json.loads(archive.read(BOOK_TAG), object_pairs_hook=unique_pairs)
        language = json.loads(archive.read(LANGUAGE), object_pairs_hook=unique_pairs)

    require(station['values'].count(ID) == 1, 'Switcheroo missing from the station tag')
    require(recipe['type'] == 'minecraft:crafting_shaped' and recipe['pattern'] == ['FMF', 'ISC', 'FMF']
            and recipe['result'] == {'count': 1, 'id': BOOK_ID}, 'familiar spellbook recipe drift')
    require(curios['values'].count(BOOK_ID) == 1, 'familiar spellbook slot missing')
    require(language['spell.alshanex_familiars.switcheroo'] == 'Switcheroo', 'Switcheroo name changed')

    station_source = 'EXACT-5.1-ICE-CHAMBER.json'
    report = json.loads(SEAL.with_name(station_source).read_bytes(), object_pairs_hook=unique_pairs)
    for owner in ('alshanex', 'irons', 'familiarslib'):
        require(report[owner]['publisher_artifact'] == current[owner]['publisher_artifact'],
                'station proof uses a different publisher: ' + owner)
    require(current['alshanex']['resource_sha256'][STATION_TAG] == report['alshanex']['resource_sha256'][STATION_TAG],
            'station tag differs from verified prior contract')
    return {'station_proof': station_source, 'station_tag_contains': ID,
            'spellbook_recipe': recipe, 'spellbook_slot_tag_contains': BOOK_ID}


def equipment_discovery(args):
    """Bounded symbolic anchors for remaining equipment contracts, after pinned replay."""
    import hashlib
    import re
    from alexscaves_1010_armor_material_audit import ClassReader
    from alshanex_51_end_mayhem import disassemble, CP_OPERAND
    tokens = (b'FAMILIAR_SPELLBOOK', b'AbstractFamiliarSpellbookItem', b'CRACKED_HOURGLASS', b'FamiliarAttributesHelper', b'FAMILIAR_RESIST')
    direct_classes = {BASE + suffix for suffix in (
        'item/curios/CrackedHourglassItem', 'item/curios/FamiliarSpellbook',
        'event/FamiliarArmorBonusHandler', 'item/armor/FamiliarArmorItem',
        'item/armor/FamiliarLinkedArmorItem')}
    for label, jar, prefix in (('provider', args.alshanex, BASE), ('library', args.familiarslib, LIB_PREFIX)):
        with zipfile.ZipFile(jar) as archive:
            for path in sorted(archive.namelist()):
                if not path.startswith(prefix) or not path.endswith('.class'):
                    continue
                owner = path[:-6]
                if re.search(r'(?i)(/client/|/screen/|renderer|model)', owner):
                    continue
                raw = archive.read(path)
                direct = (owner in direct_classes or owner.endswith(('/AbstractFamiliarSpellbookItem',
                          '/FamiliarAttributesHelper', '/FamiliarAttributesEventHandler', '/CurioUtils',
                          '/AFArmorSets', '/RitualAutomatorBlockEntity', '/RitualAutomatorQueue'))
                          or owner.endswith('/FamiliarAttributesHelper$1'))
                if not direct and not any(token in raw for token in tokens):
                    continue
                reader = ClassReader(raw)
                require(reader.name == owner, 'discovery owner mismatch')
                bodies = disassemble(args.javap, jar, owner)
                for m in reader.methods:
                    body = bodies.get((m['name'], m['descriptor']))
                    if not body:
                        continue
                    matches = [off for off, (_, _, sym) in body.items()
                               if any(t.decode() in sym for t in tokens)]
                    if not direct and not matches and not (owner.endswith('/ItemRegistry') and m['name'] == 'lambda$static$19'):
                        continue
                    anchors, bindings = [], []
                    for off, (op, arg, sym) in body.items():
                        if owner.endswith('/ItemRegistry') and m['name'] == '<clinit>' and not any(
                                abs(off-hit) <= 18 for hit in matches):
                            continue
                        if op.startswith(('invoke', 'getfield', 'putfield', 'getstatic', 'putstatic')):
                            anchors.append([off, op, sym])
                            if op == 'invokedynamic':
                                cp = CP_OPERAND.fullmatch(arg)
                                if cp and reader.pool[int(cp[1])][0] == 18:
                                    _, bi, _ = reader.resolve(int(cp[1]))
                                    bindings.append([off, reader.attributes['bootstrap_methods'][bi]])
                        elif (op.startswith(('iconst_', 'lconst_', 'fconst_', 'dconst_', 'if', 'fload', 'iload'))
                              or op in {'bipush','sipush','iadd','isub','imul','idiv','fadd','fsub','fmul','fdiv',
                                        'dadd','dsub','dmul','ddiv','i2d','i2f','d2i','f2i','f2d','d2f',
                                        'goto','checkcast','instanceof','irem','frem','drem','iinc','dneg','ineg'}
                              or (op.startswith('ldc') and re.match(r'(int|float|double|long|String) ', sym))):
                            anchors.append([off, op, sym if sym else arg])
                    print('ALSHANEX_51_EQUIPMENT ' + json.dumps({
                        'owner': owner, 'superclass': reader.parent,
                        'class_sha256': hashlib.sha256(raw).hexdigest(), 'method': m['name'],
                        'descriptor': m['descriptor'], 'code_sha256': m.get('code_sha256'),
                        'anchors': anchors, 'bindings': bindings}, ensure_ascii=True, separators=(',', ':')))
            if label == 'provider':
                recipe = 'data/alshanex_familiars/recipe/alchemist_cauldron/cracked_hourglass.json'
                raw = archive.read(recipe)
                print('ALSHANEX_51_RECIPE ' + json.dumps({
                    'path': recipe, 'sha256': hashlib.sha256(raw).hexdigest(),
                    'data': json.loads(raw, object_pairs_hook=unique_pairs)}, separators=(',', ':')))


def next_contract_discovery(args):
    """Scoped metadata for unresolved item, pet and automation contracts after the pinned replay."""
    import hashlib
    import re
    from alexscaves_1010_armor_material_audit import ClassReader
    from alshanex_51_end_mayhem import disassemble, CP_OPERAND
    from alexscaves_1010_action_contract_audit import class_metadata

    # Avoid broad decompilation: resolve only identified producer/consumer classes,
    # registry factories and the exact remaining host attribute reference.
    provider_names = {
        'registry/ItemRegistry', 'registry/EntityRegistry', 'registry/ArmorMaterialRegistry',
        'item/consumables/PoisonVial', 'util/rituals/FlyingItem',
        'block/RitualAutomatorBlock', 'network/ServerboundSetAutomatorRecipePacket',
        'network/ServerboundAssignAutomatorFamiliarPacket', 'setup/PayloadHandler',
        'util/familiars/AlshanexFamiliarManager', 'util/TunesCompat', 'AlshanexFamiliarsMod',
        'block/ScrollRerollStationBlock', 'block/entity/ScrollRerollStationBlockEntity',
        'util/reroll/ArchmageRerollHelper', 'util/reroll/RerollStationActions', 'util/reroll/SpellFilter',
        'network/ServerboundRerollAssignPacket', 'network/ServerboundRerollFilterPacket',
        'item/armor/FamiliarArmorItem', 'item/armor/FamiliarLinkedArmorItem',
        'item/consumables/BrokenShield', 'item/consumables/LifeGem', 'item/consumables/RustyHelmet',
        'item/consumables/StrangeMushroom', 'item/TinyTotem', 'item/PandoraBox', 'item/MonocleItem',
        'item/familiar_idol/FamiliarIdolStaff', 'item/BottledSoul', 'item/MemoryFragment',
        'item/MysteriousOrb', 'datagen/loot/ConditionalAddModifier', 'datagen/loot/ModLootCodec',
        'util/familiars/AlshanexFamiliarGoals',
        'util/FamiliarsStaffTier', 'screen/MonocleOverlay', 'entity/misc/SoulEntity',
        'event/ModEvents', 'event/ServerEvents', 'event/FamiliarsStunHandler', 'event/TunesCompatEvents',
        'event/PlayerJoinHandler', 'util/familiars/AlshanexFamiliarGoals$ApplyBonemealGoal',
        'util/familiars/AlshanexFamiliarGoals$CustomBreedGoal', 'util/familiars/AlshanexFamiliarGoals$DecoyGoal',
        'util/familiars/AlshanexFamiliarGoals$ProtectiveSwapGoal', 'util/familiars/AlshanexFamiliarGoals$UndeadChaosGoal',
        'entity/misc/MemoryFragmentEntity', 'entity/misc/IllusionistDecoy', 'util/AFStructureTags', 'util/HelperMethods', 'util/AlshanexFamiliarsTags',
    }
    lib_names = {'event/FDamageSources', 'registry/AttributeRegistry',
                 'entity/AbstractSpellCastingPet', 'entity/AbstractTerrestrianSpellCastingPet',
                 'entity/AbstractFlyingSpellCastingPet', 'entity/AbstractFlyingMeleeSpellCastingPet',
                 'item/AbstractFamiliarTotem', 'item/AbstractMultiSelectionCurio',
                 'event/FamiliarDeathEventHandler', 'util/CurioUtils', 'util/SelectedFamiliarsComponent', 'registry/FoodRegistry',
                 'util/familiars/FamiliarGoals$ApplyRandomEffectGoal', 'util/familiars/FamiliarGoals$ThunderstrikeGoal',
                 'util/familiars/FamiliarGoals$StealItemsWhenNotWatchedGoal', 'util/familiars/FamiliarGoals$WitherifyGoal',
                 'util/familiars/FamiliarGoals$DisableSculkShriekerGoal', 'util/familiars/FamiliarGoals$TargetAttackerOfPlayersGoal',
                 'util/familiars/FamiliarManager', 'block/entity/ShrinkingStationBlockEntity', 'recipe/FixedShrinkingRecipe',
                 'util/familiars/FamiliarAdvancementsHelper', 'util/ModTags', 'util/HelperMethods',
                 'network/UpdateMultiSelectionCurioPacket',
                 'util/familiars/FamiliarGoals$FlyingWizardAttackGoal',
                 'util/familiars/FamiliarGoals$FlyingSkirmisherAttackGoal',
                 'util/consumables/FamiliarConsumableSystem',
                 'util/consumables/FamiliarConsumableIntegration',
                 'util/consumables/FamiliarConsumableSystem$ConsumableType',
                 'util/consumables/FamiliarConsumableSystem$ConsumableData',
                 'util/consumables/FamiliarConsumableComponent'}
    host_names = {'item/curios/CurioBaseItem', 'api/spells/AbstractSpell',
                  'capabilities/magic/MagicManager', 'api/magic/MagicData', 'effect/MagicMobEffect', 'effect/EchoingStrikesData',
                  'entity/spells/echoing_strikes/EchoingSword', 'entity/spells/echoing_strikes/EchoingArrowProjectile',
                  'api/util/Utils', 'registries/MobEffectRegistry', 'util/ModTags',
                  'capabilities/magic/SyncedSpellData', 'entity/mobs/goals/WizardAttackGoal', 'api/spells/SchoolType',
                  'entity/mobs/goals/WarlockAttackGoal', 'entity/mobs/wizards/GenericAnimatedWarlockAttackGoal', 'entity/mobs/goals/WizardSupportGoal', 'entity/mobs/goals/FindSupportableTargetGoal', 'item/weapons/StaffItem', 'api/item/weapons/ExtendedSwordItem'}
    host_tokens = (b'COOLDOWN_REDUCTION', b'EVASION', b'TRUE_INVISIBILITY', b'OAKSKIN', b'MANA_REGEN', b'regenPlayerMana', b'HEARTSTOP', b'ECHOING_STRIKES', b'SPIDER_ASPECT', b'CHARGED')
    lib_tokens = (b'getFamiliarsResist', b'getTrinket', b'getFamiliarTrinket', b'createAttackGoal', b'getOriginalQualityValues', b'canFamiliarBlock', b'getIsBlocking', b'AbstractFamiliarTotem', b'ShrinkingRecipe', b'getEnragedStacks', b'HEARTSTOP', b'SOUL_LINK', b'SELECTED_FAMILIARS', b'BLUEBERRY', b'crystal_berry', b'memory_fragment', b'MEMORY_FRAGMENT', b'MYSTERIOUS_ORB', b'mysterious_orb', b'updateMultiSelectionCurio', b'findAndClearAllMultiSelectionCurio', b'BERRY', b'FRAGMENTS', b'tickCooldown', b'handleFamiliarSummonPackage')
    consumer_re = re.compile(r'(?i)(trinket|quality|createattackgoal|spellpower|spellresist|castspell|manaregen|mana_regen|evasion|oakskin|true_invisibility|trueinvisibility|regenplayermana|entitypowermultiplier|canfamiliarblock|getisblocking|abstractfamiliartotem|shrinkingrecipe)')
    for label, jar, prefix in (('provider', args.alshanex, BASE),
                               ('library', args.familiarslib, LIB_PREFIX),
                               ('host', args.irons, IRON_PREFIX)):
        with zipfile.ZipFile(jar) as archive:
            paths = sorted(archive.namelist())
            for path in paths:
                if not path.startswith(prefix) or not path.endswith('.class'):
                    continue
                owner = path[:-6]
                rel = owner[len(prefix):]
                if rel != 'screen/MonocleOverlay' and re.search(r'(?i)(/client/|/screen/|renderer|model|/renderers/)', owner) and not (label == 'host' and b'TRUE_INVISIBILITY' in archive.read(path)):
                    continue
                raw = archive.read(path)
                is_pet = label == 'provider' and re.fullmatch(r'entity/[^/$]+PetEntity', rel)
                is_curio = label == 'provider' and re.fullmatch(r'item/curios/[^/$]+', rel)
                is_trinket_base = label == 'library' and 'trinket' in rel.lower() and rel.startswith('item/')
                is_host_effect = label == 'host' and bool(re.search(r'(?i)(evasion|oakskin|trueinvisibility|heartstop|echoingstrikes|spideraspect|charged)', rel))
                is_host_cooldown = (label == 'host' and not rel.startswith(('item/', 'datagen/'))
                                    and (is_host_effect or any(t in raw for t in host_tokens)))
                is_lib_consumer = label == 'library' and any(t in raw for t in lib_tokens)
                is_item_origin = label == 'provider' and not rel.startswith('datagen/') and any(t in raw for t in (b'MEMORY_FRAGMENT', b'MYSTERIOUS_ORB', b'BLUEBERRY', b'memory_fragment', b'mysterious_orb', b'crystal_berry', b'tickCooldown'))
                named = (label == 'provider' and rel in provider_names
                         or label == 'library' and rel in lib_names
                         or label == 'host' and rel in host_names)
                if not (named or is_pet or is_curio or is_trinket_base or is_host_cooldown or is_lib_consumer or is_item_origin):
                    continue
                reader = ClassReader(raw)
                require(reader.name == owner, 'contract discovery owner mismatch')
                bodies = disassemble(args.javap, jar, owner)
                if (label == 'provider' and rel in {'event/ServerEvents', 'event/TunesCompatEvents', 'AlshanexFamiliarsMod'}) or (label == 'host' and (is_host_effect or rel in {'player/ServerPlayerEvents', 'effect/MagicMobEffect'})):
                    metadata = class_metadata(raw)
                    print('ALSHANEX_51_EVENT_METADATA ' + json.dumps({
                        'owner': owner, 'class_sha256': hashlib.sha256(raw).hexdigest(),
                        'annotations': metadata['annotations'],
                        'methods': [{k: m[k] for k in ('name', 'descriptor', 'annotations')} for m in metadata['methods'] if m['annotations']]},
                        ensure_ascii=True, separators=(',', ':')))
                for m in reader.methods:
                    name = m['name']
                    body = bodies.get((name, m['descriptor']))
                    if not body:
                        continue
                    symbols = ' '.join(v[2] for v in body.values())
                    if is_pet and name not in {'getPreferredPowerAttribute', 'registerGoals', 'prepareAttributes', 'mobInteract', 'tick', 'aiStep', 'hurt', 'die', 'customServerAiStep', 'applyFrostWalkerEffect', 'playMusic', 'addAdditionalSaveData', 'readAdditionalSaveData'} and not name.startswith(('lambda$tick
                        continue
                    if is_curio or is_trinket_base:
                        if re.search(r'(?i)(hover|tooltip|render|texture|animation|model)', name):
                            continue
                    if label == 'library' and rel == 'entity/AbstractSpellCastingPet' and not re.match(
                            r'^(get|set)(ArmorStacks|HealthStacks|EnragedStacks|IsBlocking|PreferredPowerAttribute)$', name) and not consumer_re.search(name + ' ' + symbols) and not any(t.decode() in symbols for t in lib_tokens) and name not in {'mobInteract', 'interactAt'} and not name.startswith('lambda$mobInteract
                        continue
                    if label == 'library' and rel.startswith('util/consumables/') and not re.match(
                            r'^(get|set|apply|load|save|handle|can|update|<clinit>|<init>)', name):
                        continue
                    if label == 'host':
                        if not (is_host_effect or rel in {'entity/mobs/goals/WizardAttackGoal','entity/mobs/goals/WarlockAttackGoal','entity/mobs/wizards/GenericAnimatedWarlockAttackGoal','entity/mobs/goals/WizardSupportGoal','entity/mobs/goals/FindSupportableTargetGoal','api/spells/SchoolType','item/weapons/StaffItem','api/item/weapons/ExtendedSwordItem'} or rel in {'effect/MagicMobEffect', 'effect/EchoingStrikesData', 'entity/spells/echoing_strikes/EchoingSword', 'entity/spells/echoing_strikes/EchoingArrowProjectile'} or (rel == 'api/util/Utils' and name == 'shouldHealEntity') or (rel == 'registries/MobEffectRegistry' and name.startswith('lambda or re.search(r'(?i)(cooldown|attribute|mana|evasion)', name)
                                or consumer_re.search(name + ' ' + symbols)
                                or any(t.decode() in symbols for t in host_tokens)):
                            continue
                    if is_lib_consumer and not named and not (any(t.decode() in symbols for t in lib_tokens) or consumer_re.search(name + ' ' + symbols)):
                        continue
                    if label == 'provider' and rel in {'registry/EntityRegistry','registry/ArmorMaterialRegistry'} and name != '<clinit>' and not name.startswith('lambda$'):
                        continue
                    if label == 'provider' and rel == 'registry/ItemRegistry' and name != '<clinit>' and not name.startswith('lambda$static$'):
                        continue
                    if label == 'provider' and rel == 'util/familiars/AlshanexFamiliarManager' and not re.search(r'(?i)(automator|automation|lambda)', name):
                        continue
                    if label == 'provider' and rel == 'AlshanexFamiliarsMod' and name != 'isTunesNTomesInstalled':
                        continue
                    anchors, bindings = [], []
                    for off, (op, arg, sym) in body.items():
                        if op.startswith(('invoke', 'getfield', 'putfield', 'getstatic', 'putstatic')):
                            anchors.append([off, op, sym])
                            if op == 'invokedynamic':
                                cp = CP_OPERAND.fullmatch(arg)
                                if cp and reader.pool[int(cp[1])][0] == 18:
                                    _, bi, _ = reader.resolve(int(cp[1]))
                                    bindings.append([off, reader.attributes['bootstrap_methods'][bi]])
                        elif op in {'ldc', 'ldc_w'} and (cp := CP_OPERAND.fullmatch(arg)) and reader.pool[int(cp[1])][0] == 7:
                            anchors.append([off, op, 'class ' + reader.resolve(int(cp[1]))])
                        elif (op.startswith(('iconst_', 'lconst_', 'fconst_', 'dconst_', 'if', 'fload', 'iload', 'aload', 'astore'))
                              or op in {'bipush','sipush','iadd','isub','imul','idiv','fadd','fsub',
                                        'fmul','fdiv','dadd','dsub','dmul','ddiv','i2d','i2f','d2i',
                                        'f2i','f2d','d2f','goto','checkcast','instanceof','irem',
                                        'lrem','frem','drem','iinc','dneg','ineg','pop','iastore','fastore','iaload','faload','newarray','anewarray','arraylength','tableswitch','lookupswitch','aconst_null'}
                              or (op.startswith('ldc') and re.match(r'(int|float|double|long|String|class) ', sym))):
                            anchors.append([off, op, sym if sym else arg])
                    print('ALSHANEX_51_NEXT ' + json.dumps({
                        'owner': owner, 'superclass': reader.parent, 'class_sha256': hashlib.sha256(raw).hexdigest(),
                        'method': name, 'descriptor': m['descriptor'], 'code_sha256': m.get('code_sha256'),
                        'anchors': anchors, 'bindings': bindings}, ensure_ascii=True, separators=(',', ':')))
            # Search exact symbols throughout each pinned archive, including classes
            # outside the selected disassembly scope. Presence is not proof of a call.
            for path in paths:
                if path.endswith('.class'):
                    raw = archive.read(path)
                    matches = [token.decode() for token in (b'tickCooldown', b'MYSTERIOUS_ORB', b'mysterious_orb') if token in raw]
                    if matches:
                        print('ALSHANEX_51_REFERENCE ' + json.dumps({'archive': label, 'path': path, 'sha256': hashlib.sha256(raw).hexdigest(), 'tokens': matches}, separators=(',', ':')))
                elif path.startswith('data/') and path.endswith('.json'):
                    raw = archive.read(path)
                    if path.rsplit('/', 1)[-1] in {'crystal_berry.json', 'fragments.json', 'illusionist_steals.json', 'affected_by_spider_aspect.json', 'bypass_evasion.json', 'heartstop.json', 'pandora_box.json'} or b'mysterious_orb' in raw:
                        print('ALSHANEX_51_RESOURCE ' + json.dumps({'archive': label, 'path': path, 'sha256': hashlib.sha256(raw).hexdigest(), 'data': json.loads(raw, object_pairs_hook=unique_pairs)}, separators=(',', ':')))
            if label == 'provider':
                for path in paths:
                    if not path.startswith('data/alshanex_familiars/recipe/') or not path.endswith('.json'):
                        continue
                    if '/ritual_recipes/' in path:
                        continue
                    raw = archive.read(path)
                    print('ALSHANEX_51_NEXT_RECIPE ' + json.dumps({
                        'path': path, 'sha256': hashlib.sha256(raw).hexdigest(),
                        'data': json.loads(raw, object_pairs_hook=unique_pairs)}, separators=(',', ':')))
                for path in paths:
                    if not path.endswith('.json'):
                        continue
                    if path.startswith('data/alshanex_familiars/loot_modifiers/') or path == 'data/neoforge/loot_modifiers/global_loot_modifiers.json' or (path.startswith('data/alshanex_familiars/tags/') and ('structure' in path or 'spell' in path or any(t in path for t in ('druid_growables', 'druid_cannot_breed', 'necromancer_ability_blacklist')))) or (path.startswith('data/alshanex_familiars/advancement/') and any(t in path for t in ('anthropologist', 'revival', 'memory_fragment', 'crystal_berry', 'tame/'))):
                        raw = archive.read(path)
                        print('ALSHANEX_51_RESOURCE ' + json.dumps({'path': path, 'sha256': hashlib.sha256(raw).hexdigest(), 'data': json.loads(raw, object_pairs_hook=unique_pairs)}, separators=(',', ':')))
                        continue
                    if not path.startswith('data/alshanex_familiars/loot_table/'):
                        continue
                    raw = archive.read(path)
                    if not re.search(rb'(?:trinket|healing_curio|statue_curio|invisibility_curio|evasion_curio|cracked_hourglass|poison_vial|broken_shield|life_gem|rusty_helmet|strange_mushroom|tiny_totem|pandora_box|monocle|familiar_idol|magic_power_tier_1|magic_resist_tier_1|armor_plate|life_fruit|memory_fragment|crystal_berry|mysterious_orb)', raw):
                        continue
                    print('ALSHANEX_51_LOOT ' + json.dumps({'path': path, 'sha256': hashlib.sha256(raw).hexdigest(),
                        'data': json.loads(raw, object_pairs_hook=unique_pairs)}, separators=(',', ':')))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('alshanex', 'irons', 'familiarslib'):
        parser.add_argument('--' + name, type=Path, required=True)
    parser.add_argument('--javap', default='javap')
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--verify', action='store_true')
    mode.add_argument('--output', type=Path)
    args = parser.parse_args()
    current = {
        'alshanex': audit_jar(args.alshanex, PUBLISHER, args.javap, BASE, PROVIDER_METHODS,
                             (STATION_TAG, BOOK_RECIPE, BOOK_TAG, TRINKET_TAG, LANGUAGE)),
        'irons': audit_jar(args.irons, IRONS, args.javap, IRON_PREFIX, IRON_SWITCHEROO, ()),
        'familiarslib': audit_jar(args.familiarslib, LIBRARY, args.javap, LIB_PREFIX, LIB_METHODS, ()),
    }
    result = canonical({
        'schema_version': 1, 'spell_id': ID, 'alshanex_version': '5.1', 'irons_version': '3.16.4',
        'familiarslib_version': '2.1', 'artifact_identity': 'EXACT_PUBLISHER_ONLY',
        'installed_artifact_identity': 'NOT_VERIFIED', 'claim_scope': 'STATIC_TECHNICAL_CATALOG_ONLY',
        'mutating_hook': 'NOT_VERIFIED', 'physical_qa': 'NOT_TESTED', 'perk_certification': 'NOT_CERTIFIED',
        'mutation': 'NO_MUTATION', 'provider_universe_closed': False, **current,
        'provider_bytecode': scoped_bytecode(args.alshanex, args.javap, BASE, {}, PROVIDER_BINDINGS),
        'host_bytecode': scoped_bytecode(args.irons, args.javap, IRON_PREFIX,
                                         IRON_SWITCHEROO_OVERLOADS, IRON_SWITCHEROO_BINDINGS),
        'library_bytecode': scoped_bytecode(args.familiarslib, args.javap, LIB_PREFIX, {}, LIB_BINDINGS),
        'acquisition': acquisition(args.alshanex, current),
    })
    if args.verify:
        require(result == SEAL.read_text(encoding='utf-8'), 'Switcheroo 5.1 seal drift')
    else:
        args.output.write_text(result, encoding='utf-8')
    print('PASS: Switcheroo publisher 5.1 aim, owner resolution, teleport lifecycle and familiar spellbook')
    if args.verify:
        # Reuse the verified publisher download; metadata only, no class bodies or assets.
        # This inventory does not confer any certificate or alter the existing seal.
        with zipfile.ZipFile(args.alshanex) as archive:
            names = sorted(archive.namelist())
        print('ALSHANEX_51_DISCOVERY_BEGIN')
        for name in names:
            if (name.startswith(BASE) and name.endswith('.class')
                    and not any(part in name.lower().split('/') for part in ('client', 'renderer', 'render', 'model', 'models'))):
                print('class ' + name)
            elif name.startswith('data/alshanex_familiars/') and name.endswith('.json'):
                print('resource ' + name)
        print('ALSHANEX_51_DISCOVERY_END')
        equipment_discovery(args)
        next_contract_discovery(args)


if __name__ == '__main__':
    main()
, 'lambda$registerGoals
                        continue
                    if is_curio or is_trinket_base:
                        if re.search(r'(?i)(hover|tooltip|render|texture|animation|model)', name):
                            continue
                    if label == 'library' and rel == 'entity/AbstractSpellCastingPet' and not re.match(
                            r'^(get|set)(ArmorStacks|HealthStacks|EnragedStacks|IsBlocking|PreferredPowerAttribute)$', name) and not consumer_re.search(name + ' ' + symbols) and not any(t.decode() in symbols for t in lib_tokens) and name not in {'mobInteract', 'interactAt'}:
                        continue
                    if label == 'library' and rel.startswith('util/consumables/') and not re.match(
                            r'^(get|set|apply|load|save|handle|can|update|<clinit>|<init>)', name):
                        continue
                    if label == 'host':
                        if not (is_host_effect or rel in {'entity/mobs/goals/WizardAttackGoal','entity/mobs/goals/WarlockAttackGoal','entity/mobs/wizards/GenericAnimatedWarlockAttackGoal','entity/mobs/goals/WizardSupportGoal','entity/mobs/goals/FindSupportableTargetGoal','api/spells/SchoolType','item/weapons/StaffItem','api/item/weapons/ExtendedSwordItem'} or (rel == 'capabilities/magic/MagicManager' and name == 'tick') or re.search(r'(?i)(cooldown|attribute|mana|evasion)', name)
                                or consumer_re.search(name + ' ' + symbols)
                                or any(t.decode() in symbols for t in host_tokens)):
                            continue
                    if is_lib_consumer and not named and not (any(t.decode() in symbols for t in lib_tokens) or consumer_re.search(name + ' ' + symbols)):
                        continue
                    if label == 'provider' and rel in {'registry/EntityRegistry','registry/ArmorMaterialRegistry'} and name != '<clinit>' and not name.startswith('lambda$'):
                        continue
                    if label == 'provider' and rel == 'registry/ItemRegistry' and name != '<clinit>' and not name.startswith('lambda$static$'):
                        continue
                    if label == 'provider' and rel == 'util/familiars/AlshanexFamiliarManager' and not re.search(r'(?i)(automator|automation|lambda)', name):
                        continue
                    if label == 'provider' and rel == 'AlshanexFamiliarsMod' and name != 'isTunesNTomesInstalled':
                        continue
                    anchors, bindings = [], []
                    for off, (op, arg, sym) in body.items():
                        if op.startswith(('invoke', 'getfield', 'putfield', 'getstatic', 'putstatic')):
                            anchors.append([off, op, sym])
                            if op == 'invokedynamic':
                                cp = CP_OPERAND.fullmatch(arg)
                                if cp and reader.pool[int(cp[1])][0] == 18:
                                    _, bi, _ = reader.resolve(int(cp[1]))
                                    bindings.append([off, reader.attributes['bootstrap_methods'][bi]])
                        elif op in {'ldc', 'ldc_w'} and (cp := CP_OPERAND.fullmatch(arg)) and reader.pool[int(cp[1])][0] == 7:
                            anchors.append([off, op, 'class ' + reader.resolve(int(cp[1]))])
                        elif (op.startswith(('iconst_', 'lconst_', 'fconst_', 'dconst_', 'if', 'fload', 'iload', 'aload', 'astore'))
                              or op in {'bipush','sipush','iadd','isub','imul','idiv','fadd','fsub',
                                        'fmul','fdiv','dadd','dsub','dmul','ddiv','i2d','i2f','d2i',
                                        'f2i','f2d','d2f','goto','checkcast','instanceof','irem',
                                        'lrem','frem','drem','iinc','dneg','ineg','pop','iastore','fastore','iaload','faload','newarray','anewarray','arraylength','tableswitch','lookupswitch','aconst_null'}
                              or (op.startswith('ldc') and re.match(r'(int|float|double|long|String|class) ', sym))):
                            anchors.append([off, op, sym if sym else arg])
                    print('ALSHANEX_51_NEXT ' + json.dumps({
                        'owner': owner, 'superclass': reader.parent, 'class_sha256': hashlib.sha256(raw).hexdigest(),
                        'method': name, 'descriptor': m['descriptor'], 'code_sha256': m.get('code_sha256'),
                        'anchors': anchors, 'bindings': bindings}, ensure_ascii=True, separators=(',', ':')))
            if label == 'provider':
                for path in paths:
                    if not path.startswith('data/alshanex_familiars/recipe/') or not path.endswith('.json'):
                        continue
                    if '/ritual_recipes/' in path:
                        continue
                    raw = archive.read(path)
                    print('ALSHANEX_51_NEXT_RECIPE ' + json.dumps({
                        'path': path, 'sha256': hashlib.sha256(raw).hexdigest(),
                        'data': json.loads(raw, object_pairs_hook=unique_pairs)}, separators=(',', ':')))
                for path in paths:
                    if not path.endswith('.json'):
                        continue
                    if path.startswith('data/alshanex_familiars/loot_modifiers/') or path == 'data/neoforge/loot_modifiers/global_loot_modifiers.json' or (path.startswith('data/alshanex_familiars/tags/') and ('structure' in path or 'spell' in path or any(t in path for t in ('druid_growables', 'druid_cannot_breed', 'necromancer_ability_blacklist')))) or (path.startswith('data/alshanex_familiars/advancement/') and any(t in path for t in ('anthropologist', 'revival', 'memory_fragment', 'crystal_berry', 'tame/'))):
                        raw = archive.read(path)
                        print('ALSHANEX_51_RESOURCE ' + json.dumps({'path': path, 'sha256': hashlib.sha256(raw).hexdigest(), 'data': json.loads(raw, object_pairs_hook=unique_pairs)}, separators=(',', ':')))
                        continue
                    if not path.startswith('data/alshanex_familiars/loot_table/'):
                        continue
                    raw = archive.read(path)
                    if not re.search(rb'(?:trinket|healing_curio|statue_curio|invisibility_curio|evasion_curio|cracked_hourglass|poison_vial|broken_shield|life_gem|rusty_helmet|strange_mushroom|tiny_totem|pandora_box|monocle|familiar_idol|magic_power_tier_1|magic_resist_tier_1|armor_plate|life_fruit|memory_fragment|crystal_berry|mysterious_orb)', raw):
                        continue
                    print('ALSHANEX_51_LOOT ' + json.dumps({'path': path, 'sha256': hashlib.sha256(raw).hexdigest(),
                        'data': json.loads(raw, object_pairs_hook=unique_pairs)}, separators=(',', ':')))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('alshanex', 'irons', 'familiarslib'):
        parser.add_argument('--' + name, type=Path, required=True)
    parser.add_argument('--javap', default='javap')
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--verify', action='store_true')
    mode.add_argument('--output', type=Path)
    args = parser.parse_args()
    current = {
        'alshanex': audit_jar(args.alshanex, PUBLISHER, args.javap, BASE, PROVIDER_METHODS,
                             (STATION_TAG, BOOK_RECIPE, BOOK_TAG, TRINKET_TAG, LANGUAGE)),
        'irons': audit_jar(args.irons, IRONS, args.javap, IRON_PREFIX, IRON_SWITCHEROO, ()),
        'familiarslib': audit_jar(args.familiarslib, LIBRARY, args.javap, LIB_PREFIX, LIB_METHODS, ()),
    }
    result = canonical({
        'schema_version': 1, 'spell_id': ID, 'alshanex_version': '5.1', 'irons_version': '3.16.4',
        'familiarslib_version': '2.1', 'artifact_identity': 'EXACT_PUBLISHER_ONLY',
        'installed_artifact_identity': 'NOT_VERIFIED', 'claim_scope': 'STATIC_TECHNICAL_CATALOG_ONLY',
        'mutating_hook': 'NOT_VERIFIED', 'physical_qa': 'NOT_TESTED', 'perk_certification': 'NOT_CERTIFIED',
        'mutation': 'NO_MUTATION', 'provider_universe_closed': False, **current,
        'provider_bytecode': scoped_bytecode(args.alshanex, args.javap, BASE, {}, PROVIDER_BINDINGS),
        'host_bytecode': scoped_bytecode(args.irons, args.javap, IRON_PREFIX,
                                         IRON_SWITCHEROO_OVERLOADS, IRON_SWITCHEROO_BINDINGS),
        'library_bytecode': scoped_bytecode(args.familiarslib, args.javap, LIB_PREFIX, {}, LIB_BINDINGS),
        'acquisition': acquisition(args.alshanex, current),
    })
    if args.verify:
        require(result == SEAL.read_text(encoding='utf-8'), 'Switcheroo 5.1 seal drift')
    else:
        args.output.write_text(result, encoding='utf-8')
    print('PASS: Switcheroo publisher 5.1 aim, owner resolution, teleport lifecycle and familiar spellbook')
    if args.verify:
        # Reuse the verified publisher download; metadata only, no class bodies or assets.
        # This inventory does not confer any certificate or alter the existing seal.
        with zipfile.ZipFile(args.alshanex) as archive:
            names = sorted(archive.namelist())
        print('ALSHANEX_51_DISCOVERY_BEGIN')
        for name in names:
            if (name.startswith(BASE) and name.endswith('.class')
                    and not any(part in name.lower().split('/') for part in ('client', 'renderer', 'render', 'model', 'models'))):
                print('class ' + name)
            elif name.startswith('data/alshanex_familiars/') and name.endswith('.json'):
                print('resource ' + name)
        print('ALSHANEX_51_DISCOVERY_END')
        equipment_discovery(args)
        next_contract_discovery(args)


if __name__ == '__main__':
    main()
)) and rel != 'entity/ClericPetEntity' and 'tickCooldown' not in symbols and not consumer_re.search(name + ' ' + symbols):
                        continue
                    if is_curio or is_trinket_base:
                        if re.search(r'(?i)(hover|tooltip|render|texture|animation|model)', name):
                            continue
                    if label == 'library' and rel == 'entity/AbstractSpellCastingPet' and not re.match(
                            r'^(get|set)(ArmorStacks|HealthStacks|EnragedStacks|IsBlocking|PreferredPowerAttribute)$', name) and not consumer_re.search(name + ' ' + symbols) and not any(t.decode() in symbols for t in lib_tokens) and name not in {'mobInteract', 'interactAt'}:
                        continue
                    if label == 'library' and rel.startswith('util/consumables/') and not re.match(
                            r'^(get|set|apply|load|save|handle|can|update|<clinit>|<init>)', name):
                        continue
                    if label == 'host':
                        if not (is_host_effect or rel in {'entity/mobs/goals/WizardAttackGoal','entity/mobs/goals/WarlockAttackGoal','entity/mobs/wizards/GenericAnimatedWarlockAttackGoal','entity/mobs/goals/WizardSupportGoal','entity/mobs/goals/FindSupportableTargetGoal','api/spells/SchoolType','item/weapons/StaffItem','api/item/weapons/ExtendedSwordItem'} or (rel == 'capabilities/magic/MagicManager' and name == 'tick') or re.search(r'(?i)(cooldown|attribute|mana|evasion)', name)
                                or consumer_re.search(name + ' ' + symbols)
                                or any(t.decode() in symbols for t in host_tokens)):
                            continue
                    if is_lib_consumer and not named and not (any(t.decode() in symbols for t in lib_tokens) or consumer_re.search(name + ' ' + symbols)):
                        continue
                    if label == 'provider' and rel in {'registry/EntityRegistry','registry/ArmorMaterialRegistry'} and name != '<clinit>' and not name.startswith('lambda$'):
                        continue
                    if label == 'provider' and rel == 'registry/ItemRegistry' and name != '<clinit>' and not name.startswith('lambda$static$'):
                        continue
                    if label == 'provider' and rel == 'util/familiars/AlshanexFamiliarManager' and not re.search(r'(?i)(automator|automation|lambda)', name):
                        continue
                    if label == 'provider' and rel == 'AlshanexFamiliarsMod' and name != 'isTunesNTomesInstalled':
                        continue
                    anchors, bindings = [], []
                    for off, (op, arg, sym) in body.items():
                        if op.startswith(('invoke', 'getfield', 'putfield', 'getstatic', 'putstatic')):
                            anchors.append([off, op, sym])
                            if op == 'invokedynamic':
                                cp = CP_OPERAND.fullmatch(arg)
                                if cp and reader.pool[int(cp[1])][0] == 18:
                                    _, bi, _ = reader.resolve(int(cp[1]))
                                    bindings.append([off, reader.attributes['bootstrap_methods'][bi]])
                        elif op in {'ldc', 'ldc_w'} and (cp := CP_OPERAND.fullmatch(arg)) and reader.pool[int(cp[1])][0] == 7:
                            anchors.append([off, op, 'class ' + reader.resolve(int(cp[1]))])
                        elif (op.startswith(('iconst_', 'lconst_', 'fconst_', 'dconst_', 'if', 'fload', 'iload', 'aload', 'astore'))
                              or op in {'bipush','sipush','iadd','isub','imul','idiv','fadd','fsub',
                                        'fmul','fdiv','dadd','dsub','dmul','ddiv','i2d','i2f','d2i',
                                        'f2i','f2d','d2f','goto','checkcast','instanceof','irem',
                                        'lrem','frem','drem','iinc','dneg','ineg','pop','iastore','fastore','iaload','faload','newarray','anewarray','arraylength','tableswitch','lookupswitch','aconst_null'}
                              or (op.startswith('ldc') and re.match(r'(int|float|double|long|String|class) ', sym))):
                            anchors.append([off, op, sym if sym else arg])
                    print('ALSHANEX_51_NEXT ' + json.dumps({
                        'owner': owner, 'superclass': reader.parent, 'class_sha256': hashlib.sha256(raw).hexdigest(),
                        'method': name, 'descriptor': m['descriptor'], 'code_sha256': m.get('code_sha256'),
                        'anchors': anchors, 'bindings': bindings}, ensure_ascii=True, separators=(',', ':')))
            if label == 'provider':
                for path in paths:
                    if not path.startswith('data/alshanex_familiars/recipe/') or not path.endswith('.json'):
                        continue
                    if '/ritual_recipes/' in path:
                        continue
                    raw = archive.read(path)
                    print('ALSHANEX_51_NEXT_RECIPE ' + json.dumps({
                        'path': path, 'sha256': hashlib.sha256(raw).hexdigest(),
                        'data': json.loads(raw, object_pairs_hook=unique_pairs)}, separators=(',', ':')))
                for path in paths:
                    if not path.endswith('.json'):
                        continue
                    if path.startswith('data/alshanex_familiars/loot_modifiers/') or path == 'data/neoforge/loot_modifiers/global_loot_modifiers.json' or (path.startswith('data/alshanex_familiars/tags/') and ('structure' in path or 'spell' in path or any(t in path for t in ('druid_growables', 'druid_cannot_breed', 'necromancer_ability_blacklist')))) or (path.startswith('data/alshanex_familiars/advancement/') and any(t in path for t in ('anthropologist', 'revival', 'memory_fragment', 'crystal_berry', 'tame/'))):
                        raw = archive.read(path)
                        print('ALSHANEX_51_RESOURCE ' + json.dumps({'path': path, 'sha256': hashlib.sha256(raw).hexdigest(), 'data': json.loads(raw, object_pairs_hook=unique_pairs)}, separators=(',', ':')))
                        continue
                    if not path.startswith('data/alshanex_familiars/loot_table/'):
                        continue
                    raw = archive.read(path)
                    if not re.search(rb'(?:trinket|healing_curio|statue_curio|invisibility_curio|evasion_curio|cracked_hourglass|poison_vial|broken_shield|life_gem|rusty_helmet|strange_mushroom|tiny_totem|pandora_box|monocle|familiar_idol|magic_power_tier_1|magic_resist_tier_1|armor_plate|life_fruit|memory_fragment|crystal_berry|mysterious_orb)', raw):
                        continue
                    print('ALSHANEX_51_LOOT ' + json.dumps({'path': path, 'sha256': hashlib.sha256(raw).hexdigest(),
                        'data': json.loads(raw, object_pairs_hook=unique_pairs)}, separators=(',', ':')))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('alshanex', 'irons', 'familiarslib'):
        parser.add_argument('--' + name, type=Path, required=True)
    parser.add_argument('--javap', default='javap')
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--verify', action='store_true')
    mode.add_argument('--output', type=Path)
    args = parser.parse_args()
    current = {
        'alshanex': audit_jar(args.alshanex, PUBLISHER, args.javap, BASE, PROVIDER_METHODS,
                             (STATION_TAG, BOOK_RECIPE, BOOK_TAG, TRINKET_TAG, LANGUAGE)),
        'irons': audit_jar(args.irons, IRONS, args.javap, IRON_PREFIX, IRON_SWITCHEROO, ()),
        'familiarslib': audit_jar(args.familiarslib, LIBRARY, args.javap, LIB_PREFIX, LIB_METHODS, ()),
    }
    result = canonical({
        'schema_version': 1, 'spell_id': ID, 'alshanex_version': '5.1', 'irons_version': '3.16.4',
        'familiarslib_version': '2.1', 'artifact_identity': 'EXACT_PUBLISHER_ONLY',
        'installed_artifact_identity': 'NOT_VERIFIED', 'claim_scope': 'STATIC_TECHNICAL_CATALOG_ONLY',
        'mutating_hook': 'NOT_VERIFIED', 'physical_qa': 'NOT_TESTED', 'perk_certification': 'NOT_CERTIFIED',
        'mutation': 'NO_MUTATION', 'provider_universe_closed': False, **current,
        'provider_bytecode': scoped_bytecode(args.alshanex, args.javap, BASE, {}, PROVIDER_BINDINGS),
        'host_bytecode': scoped_bytecode(args.irons, args.javap, IRON_PREFIX,
                                         IRON_SWITCHEROO_OVERLOADS, IRON_SWITCHEROO_BINDINGS),
        'library_bytecode': scoped_bytecode(args.familiarslib, args.javap, LIB_PREFIX, {}, LIB_BINDINGS),
        'acquisition': acquisition(args.alshanex, current),
    })
    if args.verify:
        require(result == SEAL.read_text(encoding='utf-8'), 'Switcheroo 5.1 seal drift')
    else:
        args.output.write_text(result, encoding='utf-8')
    print('PASS: Switcheroo publisher 5.1 aim, owner resolution, teleport lifecycle and familiar spellbook')
    if args.verify:
        # Reuse the verified publisher download; metadata only, no class bodies or assets.
        # This inventory does not confer any certificate or alter the existing seal.
        with zipfile.ZipFile(args.alshanex) as archive:
            names = sorted(archive.namelist())
        print('ALSHANEX_51_DISCOVERY_BEGIN')
        for name in names:
            if (name.startswith(BASE) and name.endswith('.class')
                    and not any(part in name.lower().split('/') for part in ('client', 'renderer', 'render', 'model', 'models'))):
                print('class ' + name)
            elif name.startswith('data/alshanex_familiars/') and name.endswith('.json'):
                print('resource ' + name)
        print('ALSHANEX_51_DISCOVERY_END')
        equipment_discovery(args)
        next_contract_discovery(args)


if __name__ == '__main__':
    main()
):
                        continue
                    if label == 'library' and rel.startswith('util/consumables/') and not re.match(
                            r'^(get|set|apply|load|save|handle|can|update|<clinit>|<init>)', name):
                        continue
                    if label == 'host':
                        if not (is_host_effect or rel in {'entity/mobs/goals/WizardAttackGoal','entity/mobs/goals/WarlockAttackGoal','entity/mobs/wizards/GenericAnimatedWarlockAttackGoal','entity/mobs/goals/WizardSupportGoal','entity/mobs/goals/FindSupportableTargetGoal','api/spells/SchoolType','item/weapons/StaffItem','api/item/weapons/ExtendedSwordItem'} or (rel == 'capabilities/magic/MagicManager' and name == 'tick') or re.search(r'(?i)(cooldown|attribute|mana|evasion)', name)
                                or consumer_re.search(name + ' ' + symbols)
                                or any(t.decode() in symbols for t in host_tokens)):
                            continue
                    if is_lib_consumer and not named and not (any(t.decode() in symbols for t in lib_tokens) or consumer_re.search(name + ' ' + symbols)):
                        continue
                    if label == 'provider' and rel in {'registry/EntityRegistry','registry/ArmorMaterialRegistry'} and name != '<clinit>' and not name.startswith('lambda$'):
                        continue
                    if label == 'provider' and rel == 'registry/ItemRegistry' and name != '<clinit>' and not name.startswith('lambda$static$'):
                        continue
                    if label == 'provider' and rel == 'util/familiars/AlshanexFamiliarManager' and not re.search(r'(?i)(automator|automation|lambda)', name):
                        continue
                    if label == 'provider' and rel == 'AlshanexFamiliarsMod' and name != 'isTunesNTomesInstalled':
                        continue
                    anchors, bindings = [], []
                    for off, (op, arg, sym) in body.items():
                        if op.startswith(('invoke', 'getfield', 'putfield', 'getstatic', 'putstatic')):
                            anchors.append([off, op, sym])
                            if op == 'invokedynamic':
                                cp = CP_OPERAND.fullmatch(arg)
                                if cp and reader.pool[int(cp[1])][0] == 18:
                                    _, bi, _ = reader.resolve(int(cp[1]))
                                    bindings.append([off, reader.attributes['bootstrap_methods'][bi]])
                        elif op in {'ldc', 'ldc_w'} and (cp := CP_OPERAND.fullmatch(arg)) and reader.pool[int(cp[1])][0] == 7:
                            anchors.append([off, op, 'class ' + reader.resolve(int(cp[1]))])
                        elif (op.startswith(('iconst_', 'lconst_', 'fconst_', 'dconst_', 'if', 'fload', 'iload', 'aload', 'astore'))
                              or op in {'bipush','sipush','iadd','isub','imul','idiv','fadd','fsub',
                                        'fmul','fdiv','dadd','dsub','dmul','ddiv','i2d','i2f','d2i',
                                        'f2i','f2d','d2f','goto','checkcast','instanceof','irem',
                                        'lrem','frem','drem','iinc','dneg','ineg','pop','iastore','fastore','iaload','faload','newarray','anewarray','arraylength','tableswitch','lookupswitch','aconst_null'}
                              or (op.startswith('ldc') and re.match(r'(int|float|double|long|String|class) ', sym))):
                            anchors.append([off, op, sym if sym else arg])
                    print('ALSHANEX_51_NEXT ' + json.dumps({
                        'owner': owner, 'superclass': reader.parent, 'class_sha256': hashlib.sha256(raw).hexdigest(),
                        'method': name, 'descriptor': m['descriptor'], 'code_sha256': m.get('code_sha256'),
                        'anchors': anchors, 'bindings': bindings}, ensure_ascii=True, separators=(',', ':')))
            if label == 'provider':
                for path in paths:
                    if not path.startswith('data/alshanex_familiars/recipe/') or not path.endswith('.json'):
                        continue
                    if '/ritual_recipes/' in path:
                        continue
                    raw = archive.read(path)
                    print('ALSHANEX_51_NEXT_RECIPE ' + json.dumps({
                        'path': path, 'sha256': hashlib.sha256(raw).hexdigest(),
                        'data': json.loads(raw, object_pairs_hook=unique_pairs)}, separators=(',', ':')))
                for path in paths:
                    if not path.endswith('.json'):
                        continue
                    if path.startswith('data/alshanex_familiars/loot_modifiers/') or path == 'data/neoforge/loot_modifiers/global_loot_modifiers.json' or (path.startswith('data/alshanex_familiars/tags/') and ('structure' in path or 'spell' in path or any(t in path for t in ('druid_growables', 'druid_cannot_breed', 'necromancer_ability_blacklist')))) or (path.startswith('data/alshanex_familiars/advancement/') and any(t in path for t in ('anthropologist', 'revival', 'memory_fragment', 'crystal_berry', 'tame/'))):
                        raw = archive.read(path)
                        print('ALSHANEX_51_RESOURCE ' + json.dumps({'path': path, 'sha256': hashlib.sha256(raw).hexdigest(), 'data': json.loads(raw, object_pairs_hook=unique_pairs)}, separators=(',', ':')))
                        continue
                    if not path.startswith('data/alshanex_familiars/loot_table/'):
                        continue
                    raw = archive.read(path)
                    if not re.search(rb'(?:trinket|healing_curio|statue_curio|invisibility_curio|evasion_curio|cracked_hourglass|poison_vial|broken_shield|life_gem|rusty_helmet|strange_mushroom|tiny_totem|pandora_box|monocle|familiar_idol|magic_power_tier_1|magic_resist_tier_1|armor_plate|life_fruit|memory_fragment|crystal_berry|mysterious_orb)', raw):
                        continue
                    print('ALSHANEX_51_LOOT ' + json.dumps({'path': path, 'sha256': hashlib.sha256(raw).hexdigest(),
                        'data': json.loads(raw, object_pairs_hook=unique_pairs)}, separators=(',', ':')))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('alshanex', 'irons', 'familiarslib'):
        parser.add_argument('--' + name, type=Path, required=True)
    parser.add_argument('--javap', default='javap')
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--verify', action='store_true')
    mode.add_argument('--output', type=Path)
    args = parser.parse_args()
    current = {
        'alshanex': audit_jar(args.alshanex, PUBLISHER, args.javap, BASE, PROVIDER_METHODS,
                             (STATION_TAG, BOOK_RECIPE, BOOK_TAG, TRINKET_TAG, LANGUAGE)),
        'irons': audit_jar(args.irons, IRONS, args.javap, IRON_PREFIX, IRON_SWITCHEROO, ()),
        'familiarslib': audit_jar(args.familiarslib, LIBRARY, args.javap, LIB_PREFIX, LIB_METHODS, ()),
    }
    result = canonical({
        'schema_version': 1, 'spell_id': ID, 'alshanex_version': '5.1', 'irons_version': '3.16.4',
        'familiarslib_version': '2.1', 'artifact_identity': 'EXACT_PUBLISHER_ONLY',
        'installed_artifact_identity': 'NOT_VERIFIED', 'claim_scope': 'STATIC_TECHNICAL_CATALOG_ONLY',
        'mutating_hook': 'NOT_VERIFIED', 'physical_qa': 'NOT_TESTED', 'perk_certification': 'NOT_CERTIFIED',
        'mutation': 'NO_MUTATION', 'provider_universe_closed': False, **current,
        'provider_bytecode': scoped_bytecode(args.alshanex, args.javap, BASE, {}, PROVIDER_BINDINGS),
        'host_bytecode': scoped_bytecode(args.irons, args.javap, IRON_PREFIX,
                                         IRON_SWITCHEROO_OVERLOADS, IRON_SWITCHEROO_BINDINGS),
        'library_bytecode': scoped_bytecode(args.familiarslib, args.javap, LIB_PREFIX, {}, LIB_BINDINGS),
        'acquisition': acquisition(args.alshanex, current),
    })
    if args.verify:
        require(result == SEAL.read_text(encoding='utf-8'), 'Switcheroo 5.1 seal drift')
    else:
        args.output.write_text(result, encoding='utf-8')
    print('PASS: Switcheroo publisher 5.1 aim, owner resolution, teleport lifecycle and familiar spellbook')
    if args.verify:
        # Reuse the verified publisher download; metadata only, no class bodies or assets.
        # This inventory does not confer any certificate or alter the existing seal.
        with zipfile.ZipFile(args.alshanex) as archive:
            names = sorted(archive.namelist())
        print('ALSHANEX_51_DISCOVERY_BEGIN')
        for name in names:
            if (name.startswith(BASE) and name.endswith('.class')
                    and not any(part in name.lower().split('/') for part in ('client', 'renderer', 'render', 'model', 'models'))):
                print('class ' + name)
            elif name.startswith('data/alshanex_familiars/') and name.endswith('.json'):
                print('resource ' + name)
        print('ALSHANEX_51_DISCOVERY_END')
        equipment_discovery(args)
        next_contract_discovery(args)


if __name__ == '__main__':
    main()
, 'lambda$registerGoals
                        continue
                    if is_curio or is_trinket_base:
                        if re.search(r'(?i)(hover|tooltip|render|texture|animation|model)', name):
                            continue
                    if label == 'library' and rel == 'entity/AbstractSpellCastingPet' and not re.match(
                            r'^(get|set)(ArmorStacks|HealthStacks|EnragedStacks|IsBlocking|PreferredPowerAttribute)$', name) and not consumer_re.search(name + ' ' + symbols) and not any(t.decode() in symbols for t in lib_tokens) and name not in {'mobInteract', 'interactAt'}:
                        continue
                    if label == 'library' and rel.startswith('util/consumables/') and not re.match(
                            r'^(get|set|apply|load|save|handle|can|update|<clinit>|<init>)', name):
                        continue
                    if label == 'host':
                        if not (is_host_effect or rel in {'entity/mobs/goals/WizardAttackGoal','entity/mobs/goals/WarlockAttackGoal','entity/mobs/wizards/GenericAnimatedWarlockAttackGoal','entity/mobs/goals/WizardSupportGoal','entity/mobs/goals/FindSupportableTargetGoal','api/spells/SchoolType','item/weapons/StaffItem','api/item/weapons/ExtendedSwordItem'} or (rel == 'capabilities/magic/MagicManager' and name == 'tick') or re.search(r'(?i)(cooldown|attribute|mana|evasion)', name)
                                or consumer_re.search(name + ' ' + symbols)
                                or any(t.decode() in symbols for t in host_tokens)):
                            continue
                    if is_lib_consumer and not named and not (any(t.decode() in symbols for t in lib_tokens) or consumer_re.search(name + ' ' + symbols)):
                        continue
                    if label == 'provider' and rel in {'registry/EntityRegistry','registry/ArmorMaterialRegistry'} and name != '<clinit>' and not name.startswith('lambda$'):
                        continue
                    if label == 'provider' and rel == 'registry/ItemRegistry' and name != '<clinit>' and not name.startswith('lambda$static$'):
                        continue
                    if label == 'provider' and rel == 'util/familiars/AlshanexFamiliarManager' and not re.search(r'(?i)(automator|automation|lambda)', name):
                        continue
                    if label == 'provider' and rel == 'AlshanexFamiliarsMod' and name != 'isTunesNTomesInstalled':
                        continue
                    anchors, bindings = [], []
                    for off, (op, arg, sym) in body.items():
                        if op.startswith(('invoke', 'getfield', 'putfield', 'getstatic', 'putstatic')):
                            anchors.append([off, op, sym])
                            if op == 'invokedynamic':
                                cp = CP_OPERAND.fullmatch(arg)
                                if cp and reader.pool[int(cp[1])][0] == 18:
                                    _, bi, _ = reader.resolve(int(cp[1]))
                                    bindings.append([off, reader.attributes['bootstrap_methods'][bi]])
                        elif op in {'ldc', 'ldc_w'} and (cp := CP_OPERAND.fullmatch(arg)) and reader.pool[int(cp[1])][0] == 7:
                            anchors.append([off, op, 'class ' + reader.resolve(int(cp[1]))])
                        elif (op.startswith(('iconst_', 'lconst_', 'fconst_', 'dconst_', 'if', 'fload', 'iload', 'aload', 'astore'))
                              or op in {'bipush','sipush','iadd','isub','imul','idiv','fadd','fsub',
                                        'fmul','fdiv','dadd','dsub','dmul','ddiv','i2d','i2f','d2i',
                                        'f2i','f2d','d2f','goto','checkcast','instanceof','irem',
                                        'lrem','frem','drem','iinc','dneg','ineg','pop','iastore','fastore','iaload','faload','newarray','anewarray','arraylength','tableswitch','lookupswitch','aconst_null'}
                              or (op.startswith('ldc') and re.match(r'(int|float|double|long|String|class) ', sym))):
                            anchors.append([off, op, sym if sym else arg])
                    print('ALSHANEX_51_NEXT ' + json.dumps({
                        'owner': owner, 'superclass': reader.parent, 'class_sha256': hashlib.sha256(raw).hexdigest(),
                        'method': name, 'descriptor': m['descriptor'], 'code_sha256': m.get('code_sha256'),
                        'anchors': anchors, 'bindings': bindings}, ensure_ascii=True, separators=(',', ':')))
            if label == 'provider':
                for path in paths:
                    if not path.startswith('data/alshanex_familiars/recipe/') or not path.endswith('.json'):
                        continue
                    if '/ritual_recipes/' in path:
                        continue
                    raw = archive.read(path)
                    print('ALSHANEX_51_NEXT_RECIPE ' + json.dumps({
                        'path': path, 'sha256': hashlib.sha256(raw).hexdigest(),
                        'data': json.loads(raw, object_pairs_hook=unique_pairs)}, separators=(',', ':')))
                for path in paths:
                    if not path.endswith('.json'):
                        continue
                    if path.startswith('data/alshanex_familiars/loot_modifiers/') or path == 'data/neoforge/loot_modifiers/global_loot_modifiers.json' or (path.startswith('data/alshanex_familiars/tags/') and ('structure' in path or 'spell' in path or any(t in path for t in ('druid_growables', 'druid_cannot_breed', 'necromancer_ability_blacklist')))) or (path.startswith('data/alshanex_familiars/advancement/') and any(t in path for t in ('anthropologist', 'revival', 'memory_fragment', 'crystal_berry', 'tame/'))):
                        raw = archive.read(path)
                        print('ALSHANEX_51_RESOURCE ' + json.dumps({'path': path, 'sha256': hashlib.sha256(raw).hexdigest(), 'data': json.loads(raw, object_pairs_hook=unique_pairs)}, separators=(',', ':')))
                        continue
                    if not path.startswith('data/alshanex_familiars/loot_table/'):
                        continue
                    raw = archive.read(path)
                    if not re.search(rb'(?:trinket|healing_curio|statue_curio|invisibility_curio|evasion_curio|cracked_hourglass|poison_vial|broken_shield|life_gem|rusty_helmet|strange_mushroom|tiny_totem|pandora_box|monocle|familiar_idol|magic_power_tier_1|magic_resist_tier_1|armor_plate|life_fruit|memory_fragment|crystal_berry|mysterious_orb)', raw):
                        continue
                    print('ALSHANEX_51_LOOT ' + json.dumps({'path': path, 'sha256': hashlib.sha256(raw).hexdigest(),
                        'data': json.loads(raw, object_pairs_hook=unique_pairs)}, separators=(',', ':')))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('alshanex', 'irons', 'familiarslib'):
        parser.add_argument('--' + name, type=Path, required=True)
    parser.add_argument('--javap', default='javap')
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--verify', action='store_true')
    mode.add_argument('--output', type=Path)
    args = parser.parse_args()
    current = {
        'alshanex': audit_jar(args.alshanex, PUBLISHER, args.javap, BASE, PROVIDER_METHODS,
                             (STATION_TAG, BOOK_RECIPE, BOOK_TAG, TRINKET_TAG, LANGUAGE)),
        'irons': audit_jar(args.irons, IRONS, args.javap, IRON_PREFIX, IRON_SWITCHEROO, ()),
        'familiarslib': audit_jar(args.familiarslib, LIBRARY, args.javap, LIB_PREFIX, LIB_METHODS, ()),
    }
    result = canonical({
        'schema_version': 1, 'spell_id': ID, 'alshanex_version': '5.1', 'irons_version': '3.16.4',
        'familiarslib_version': '2.1', 'artifact_identity': 'EXACT_PUBLISHER_ONLY',
        'installed_artifact_identity': 'NOT_VERIFIED', 'claim_scope': 'STATIC_TECHNICAL_CATALOG_ONLY',
        'mutating_hook': 'NOT_VERIFIED', 'physical_qa': 'NOT_TESTED', 'perk_certification': 'NOT_CERTIFIED',
        'mutation': 'NO_MUTATION', 'provider_universe_closed': False, **current,
        'provider_bytecode': scoped_bytecode(args.alshanex, args.javap, BASE, {}, PROVIDER_BINDINGS),
        'host_bytecode': scoped_bytecode(args.irons, args.javap, IRON_PREFIX,
                                         IRON_SWITCHEROO_OVERLOADS, IRON_SWITCHEROO_BINDINGS),
        'library_bytecode': scoped_bytecode(args.familiarslib, args.javap, LIB_PREFIX, {}, LIB_BINDINGS),
        'acquisition': acquisition(args.alshanex, current),
    })
    if args.verify:
        require(result == SEAL.read_text(encoding='utf-8'), 'Switcheroo 5.1 seal drift')
    else:
        args.output.write_text(result, encoding='utf-8')
    print('PASS: Switcheroo publisher 5.1 aim, owner resolution, teleport lifecycle and familiar spellbook')
    if args.verify:
        # Reuse the verified publisher download; metadata only, no class bodies or assets.
        # This inventory does not confer any certificate or alter the existing seal.
        with zipfile.ZipFile(args.alshanex) as archive:
            names = sorted(archive.namelist())
        print('ALSHANEX_51_DISCOVERY_BEGIN')
        for name in names:
            if (name.startswith(BASE) and name.endswith('.class')
                    and not any(part in name.lower().split('/') for part in ('client', 'renderer', 'render', 'model', 'models'))):
                print('class ' + name)
            elif name.startswith('data/alshanex_familiars/') and name.endswith('.json'):
                print('resource ' + name)
        print('ALSHANEX_51_DISCOVERY_END')
        equipment_discovery(args)
        next_contract_discovery(args)


if __name__ == '__main__':
    main()
)) and rel != 'entity/ClericPetEntity' and 'tickCooldown' not in symbols and not consumer_re.search(name + ' ' + symbols):
                        continue
                    if is_curio or is_trinket_base:
                        if re.search(r'(?i)(hover|tooltip|render|texture|animation|model)', name):
                            continue
                    if label == 'library' and rel == 'entity/AbstractSpellCastingPet' and not re.match(
                            r'^(get|set)(ArmorStacks|HealthStacks|EnragedStacks|IsBlocking|PreferredPowerAttribute)$', name) and not consumer_re.search(name + ' ' + symbols) and not any(t.decode() in symbols for t in lib_tokens) and name not in {'mobInteract', 'interactAt'}:
                        continue
                    if label == 'library' and rel.startswith('util/consumables/') and not re.match(
                            r'^(get|set|apply|load|save|handle|can|update|<clinit>|<init>)', name):
                        continue
                    if label == 'host':
                        if not (is_host_effect or rel in {'entity/mobs/goals/WizardAttackGoal','entity/mobs/goals/WarlockAttackGoal','entity/mobs/wizards/GenericAnimatedWarlockAttackGoal','entity/mobs/goals/WizardSupportGoal','entity/mobs/goals/FindSupportableTargetGoal','api/spells/SchoolType','item/weapons/StaffItem','api/item/weapons/ExtendedSwordItem'} or (rel == 'capabilities/magic/MagicManager' and name == 'tick') or re.search(r'(?i)(cooldown|attribute|mana|evasion)', name)
                                or consumer_re.search(name + ' ' + symbols)
                                or any(t.decode() in symbols for t in host_tokens)):
                            continue
                    if is_lib_consumer and not named and not (any(t.decode() in symbols for t in lib_tokens) or consumer_re.search(name + ' ' + symbols)):
                        continue
                    if label == 'provider' and rel in {'registry/EntityRegistry','registry/ArmorMaterialRegistry'} and name != '<clinit>' and not name.startswith('lambda$'):
                        continue
                    if label == 'provider' and rel == 'registry/ItemRegistry' and name != '<clinit>' and not name.startswith('lambda$static$'):
                        continue
                    if label == 'provider' and rel == 'util/familiars/AlshanexFamiliarManager' and not re.search(r'(?i)(automator|automation|lambda)', name):
                        continue
                    if label == 'provider' and rel == 'AlshanexFamiliarsMod' and name != 'isTunesNTomesInstalled':
                        continue
                    anchors, bindings = [], []
                    for off, (op, arg, sym) in body.items():
                        if op.startswith(('invoke', 'getfield', 'putfield', 'getstatic', 'putstatic')):
                            anchors.append([off, op, sym])
                            if op == 'invokedynamic':
                                cp = CP_OPERAND.fullmatch(arg)
                                if cp and reader.pool[int(cp[1])][0] == 18:
                                    _, bi, _ = reader.resolve(int(cp[1]))
                                    bindings.append([off, reader.attributes['bootstrap_methods'][bi]])
                        elif op in {'ldc', 'ldc_w'} and (cp := CP_OPERAND.fullmatch(arg)) and reader.pool[int(cp[1])][0] == 7:
                            anchors.append([off, op, 'class ' + reader.resolve(int(cp[1]))])
                        elif (op.startswith(('iconst_', 'lconst_', 'fconst_', 'dconst_', 'if', 'fload', 'iload', 'aload', 'astore'))
                              or op in {'bipush','sipush','iadd','isub','imul','idiv','fadd','fsub',
                                        'fmul','fdiv','dadd','dsub','dmul','ddiv','i2d','i2f','d2i',
                                        'f2i','f2d','d2f','goto','checkcast','instanceof','irem',
                                        'lrem','frem','drem','iinc','dneg','ineg','pop','iastore','fastore','iaload','faload','newarray','anewarray','arraylength','tableswitch','lookupswitch','aconst_null'}
                              or (op.startswith('ldc') and re.match(r'(int|float|double|long|String|class) ', sym))):
                            anchors.append([off, op, sym if sym else arg])
                    print('ALSHANEX_51_NEXT ' + json.dumps({
                        'owner': owner, 'superclass': reader.parent, 'class_sha256': hashlib.sha256(raw).hexdigest(),
                        'method': name, 'descriptor': m['descriptor'], 'code_sha256': m.get('code_sha256'),
                        'anchors': anchors, 'bindings': bindings}, ensure_ascii=True, separators=(',', ':')))
            if label == 'provider':
                for path in paths:
                    if not path.startswith('data/alshanex_familiars/recipe/') or not path.endswith('.json'):
                        continue
                    if '/ritual_recipes/' in path:
                        continue
                    raw = archive.read(path)
                    print('ALSHANEX_51_NEXT_RECIPE ' + json.dumps({
                        'path': path, 'sha256': hashlib.sha256(raw).hexdigest(),
                        'data': json.loads(raw, object_pairs_hook=unique_pairs)}, separators=(',', ':')))
                for path in paths:
                    if not path.endswith('.json'):
                        continue
                    if path.startswith('data/alshanex_familiars/loot_modifiers/') or path == 'data/neoforge/loot_modifiers/global_loot_modifiers.json' or (path.startswith('data/alshanex_familiars/tags/') and ('structure' in path or 'spell' in path or any(t in path for t in ('druid_growables', 'druid_cannot_breed', 'necromancer_ability_blacklist')))) or (path.startswith('data/alshanex_familiars/advancement/') and any(t in path for t in ('anthropologist', 'revival', 'memory_fragment', 'crystal_berry', 'tame/'))):
                        raw = archive.read(path)
                        print('ALSHANEX_51_RESOURCE ' + json.dumps({'path': path, 'sha256': hashlib.sha256(raw).hexdigest(), 'data': json.loads(raw, object_pairs_hook=unique_pairs)}, separators=(',', ':')))
                        continue
                    if not path.startswith('data/alshanex_familiars/loot_table/'):
                        continue
                    raw = archive.read(path)
                    if not re.search(rb'(?:trinket|healing_curio|statue_curio|invisibility_curio|evasion_curio|cracked_hourglass|poison_vial|broken_shield|life_gem|rusty_helmet|strange_mushroom|tiny_totem|pandora_box|monocle|familiar_idol|magic_power_tier_1|magic_resist_tier_1|armor_plate|life_fruit|memory_fragment|crystal_berry|mysterious_orb)', raw):
                        continue
                    print('ALSHANEX_51_LOOT ' + json.dumps({'path': path, 'sha256': hashlib.sha256(raw).hexdigest(),
                        'data': json.loads(raw, object_pairs_hook=unique_pairs)}, separators=(',', ':')))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('alshanex', 'irons', 'familiarslib'):
        parser.add_argument('--' + name, type=Path, required=True)
    parser.add_argument('--javap', default='javap')
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--verify', action='store_true')
    mode.add_argument('--output', type=Path)
    args = parser.parse_args()
    current = {
        'alshanex': audit_jar(args.alshanex, PUBLISHER, args.javap, BASE, PROVIDER_METHODS,
                             (STATION_TAG, BOOK_RECIPE, BOOK_TAG, TRINKET_TAG, LANGUAGE)),
        'irons': audit_jar(args.irons, IRONS, args.javap, IRON_PREFIX, IRON_SWITCHEROO, ()),
        'familiarslib': audit_jar(args.familiarslib, LIBRARY, args.javap, LIB_PREFIX, LIB_METHODS, ()),
    }
    result = canonical({
        'schema_version': 1, 'spell_id': ID, 'alshanex_version': '5.1', 'irons_version': '3.16.4',
        'familiarslib_version': '2.1', 'artifact_identity': 'EXACT_PUBLISHER_ONLY',
        'installed_artifact_identity': 'NOT_VERIFIED', 'claim_scope': 'STATIC_TECHNICAL_CATALOG_ONLY',
        'mutating_hook': 'NOT_VERIFIED', 'physical_qa': 'NOT_TESTED', 'perk_certification': 'NOT_CERTIFIED',
        'mutation': 'NO_MUTATION', 'provider_universe_closed': False, **current,
        'provider_bytecode': scoped_bytecode(args.alshanex, args.javap, BASE, {}, PROVIDER_BINDINGS),
        'host_bytecode': scoped_bytecode(args.irons, args.javap, IRON_PREFIX,
                                         IRON_SWITCHEROO_OVERLOADS, IRON_SWITCHEROO_BINDINGS),
        'library_bytecode': scoped_bytecode(args.familiarslib, args.javap, LIB_PREFIX, {}, LIB_BINDINGS),
        'acquisition': acquisition(args.alshanex, current),
    })
    if args.verify:
        require(result == SEAL.read_text(encoding='utf-8'), 'Switcheroo 5.1 seal drift')
    else:
        args.output.write_text(result, encoding='utf-8')
    print('PASS: Switcheroo publisher 5.1 aim, owner resolution, teleport lifecycle and familiar spellbook')
    if args.verify:
        # Reuse the verified publisher download; metadata only, no class bodies or assets.
        # This inventory does not confer any certificate or alter the existing seal.
        with zipfile.ZipFile(args.alshanex) as archive:
            names = sorted(archive.namelist())
        print('ALSHANEX_51_DISCOVERY_BEGIN')
        for name in names:
            if (name.startswith(BASE) and name.endswith('.class')
                    and not any(part in name.lower().split('/') for part in ('client', 'renderer', 'render', 'model', 'models'))):
                print('class ' + name)
            elif name.startswith('data/alshanex_familiars/') and name.endswith('.json'):
                print('resource ' + name)
        print('ALSHANEX_51_DISCOVERY_END')
        equipment_discovery(args)
        next_contract_discovery(args)


if __name__ == '__main__':
    main()
)) or (rel == 'capabilities/magic/SyncedSpellData' and 'heartstop' in name.lower()) or (rel == 'capabilities/magic/MagicManager' and name == 'tick') or re.search(r'(?i)(cooldown|attribute|mana|evasion)', name)
                                or consumer_re.search(name + ' ' + symbols)
                                or any(t.decode() in symbols for t in host_tokens)):
                            continue
                    if is_lib_consumer and not named and not (any(t.decode() in symbols for t in lib_tokens) or consumer_re.search(name + ' ' + symbols)):
                        continue
                    if label == 'provider' and rel in {'registry/EntityRegistry','registry/ArmorMaterialRegistry'} and name != '<clinit>' and not name.startswith('lambda$'):
                        continue
                    if label == 'provider' and rel == 'registry/ItemRegistry' and name != '<clinit>' and not name.startswith('lambda$static$'):
                        continue
                    if label == 'provider' and rel == 'util/familiars/AlshanexFamiliarManager' and not re.search(r'(?i)(automator|automation|lambda)', name):
                        continue
                    if label == 'provider' and rel == 'AlshanexFamiliarsMod' and name != 'isTunesNTomesInstalled':
                        continue
                    anchors, bindings = [], []
                    for off, (op, arg, sym) in body.items():
                        if op.startswith(('invoke', 'getfield', 'putfield', 'getstatic', 'putstatic')):
                            anchors.append([off, op, sym])
                            if op == 'invokedynamic':
                                cp = CP_OPERAND.fullmatch(arg)
                                if cp and reader.pool[int(cp[1])][0] == 18:
                                    _, bi, _ = reader.resolve(int(cp[1]))
                                    bindings.append([off, reader.attributes['bootstrap_methods'][bi]])
                        elif op in {'ldc', 'ldc_w'} and (cp := CP_OPERAND.fullmatch(arg)) and reader.pool[int(cp[1])][0] == 7:
                            anchors.append([off, op, 'class ' + reader.resolve(int(cp[1]))])
                        elif (op.startswith(('iconst_', 'lconst_', 'fconst_', 'dconst_', 'if', 'fload', 'iload', 'aload', 'astore'))
                              or op in {'bipush','sipush','iadd','isub','imul','idiv','fadd','fsub',
                                        'fmul','fdiv','dadd','dsub','dmul','ddiv','i2d','i2f','d2i',
                                        'f2i','f2d','d2f','goto','checkcast','instanceof','irem',
                                        'lrem','frem','drem','iinc','dneg','ineg','pop','iastore','fastore','iaload','faload','newarray','anewarray','arraylength','tableswitch','lookupswitch','aconst_null'}
                              or (op.startswith('ldc') and re.match(r'(int|float|double|long|String|class) ', sym))):
                            anchors.append([off, op, sym if sym else arg])
                    print('ALSHANEX_51_NEXT ' + json.dumps({
                        'owner': owner, 'superclass': reader.parent, 'class_sha256': hashlib.sha256(raw).hexdigest(),
                        'method': name, 'descriptor': m['descriptor'], 'code_sha256': m.get('code_sha256'),
                        'anchors': anchors, 'bindings': bindings}, ensure_ascii=True, separators=(',', ':')))
            if label == 'provider':
                for path in paths:
                    if not path.startswith('data/alshanex_familiars/recipe/') or not path.endswith('.json'):
                        continue
                    if '/ritual_recipes/' in path:
                        continue
                    raw = archive.read(path)
                    print('ALSHANEX_51_NEXT_RECIPE ' + json.dumps({
                        'path': path, 'sha256': hashlib.sha256(raw).hexdigest(),
                        'data': json.loads(raw, object_pairs_hook=unique_pairs)}, separators=(',', ':')))
                for path in paths:
                    if not path.endswith('.json'):
                        continue
                    if path.startswith('data/alshanex_familiars/loot_modifiers/') or path == 'data/neoforge/loot_modifiers/global_loot_modifiers.json' or (path.startswith('data/alshanex_familiars/tags/') and ('structure' in path or 'spell' in path or any(t in path for t in ('druid_growables', 'druid_cannot_breed', 'necromancer_ability_blacklist')))) or (path.startswith('data/alshanex_familiars/advancement/') and any(t in path for t in ('anthropologist', 'revival', 'memory_fragment', 'crystal_berry', 'tame/'))):
                        raw = archive.read(path)
                        print('ALSHANEX_51_RESOURCE ' + json.dumps({'path': path, 'sha256': hashlib.sha256(raw).hexdigest(), 'data': json.loads(raw, object_pairs_hook=unique_pairs)}, separators=(',', ':')))
                        continue
                    if not path.startswith('data/alshanex_familiars/loot_table/'):
                        continue
                    raw = archive.read(path)
                    if not re.search(rb'(?:trinket|healing_curio|statue_curio|invisibility_curio|evasion_curio|cracked_hourglass|poison_vial|broken_shield|life_gem|rusty_helmet|strange_mushroom|tiny_totem|pandora_box|monocle|familiar_idol|magic_power_tier_1|magic_resist_tier_1|armor_plate|life_fruit|memory_fragment|crystal_berry|mysterious_orb)', raw):
                        continue
                    print('ALSHANEX_51_LOOT ' + json.dumps({'path': path, 'sha256': hashlib.sha256(raw).hexdigest(),
                        'data': json.loads(raw, object_pairs_hook=unique_pairs)}, separators=(',', ':')))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('alshanex', 'irons', 'familiarslib'):
        parser.add_argument('--' + name, type=Path, required=True)
    parser.add_argument('--javap', default='javap')
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--verify', action='store_true')
    mode.add_argument('--output', type=Path)
    args = parser.parse_args()
    current = {
        'alshanex': audit_jar(args.alshanex, PUBLISHER, args.javap, BASE, PROVIDER_METHODS,
                             (STATION_TAG, BOOK_RECIPE, BOOK_TAG, TRINKET_TAG, LANGUAGE)),
        'irons': audit_jar(args.irons, IRONS, args.javap, IRON_PREFIX, IRON_SWITCHEROO, ()),
        'familiarslib': audit_jar(args.familiarslib, LIBRARY, args.javap, LIB_PREFIX, LIB_METHODS, ()),
    }
    result = canonical({
        'schema_version': 1, 'spell_id': ID, 'alshanex_version': '5.1', 'irons_version': '3.16.4',
        'familiarslib_version': '2.1', 'artifact_identity': 'EXACT_PUBLISHER_ONLY',
        'installed_artifact_identity': 'NOT_VERIFIED', 'claim_scope': 'STATIC_TECHNICAL_CATALOG_ONLY',
        'mutating_hook': 'NOT_VERIFIED', 'physical_qa': 'NOT_TESTED', 'perk_certification': 'NOT_CERTIFIED',
        'mutation': 'NO_MUTATION', 'provider_universe_closed': False, **current,
        'provider_bytecode': scoped_bytecode(args.alshanex, args.javap, BASE, {}, PROVIDER_BINDINGS),
        'host_bytecode': scoped_bytecode(args.irons, args.javap, IRON_PREFIX,
                                         IRON_SWITCHEROO_OVERLOADS, IRON_SWITCHEROO_BINDINGS),
        'library_bytecode': scoped_bytecode(args.familiarslib, args.javap, LIB_PREFIX, {}, LIB_BINDINGS),
        'acquisition': acquisition(args.alshanex, current),
    })
    if args.verify:
        require(result == SEAL.read_text(encoding='utf-8'), 'Switcheroo 5.1 seal drift')
    else:
        args.output.write_text(result, encoding='utf-8')
    print('PASS: Switcheroo publisher 5.1 aim, owner resolution, teleport lifecycle and familiar spellbook')
    if args.verify:
        # Reuse the verified publisher download; metadata only, no class bodies or assets.
        # This inventory does not confer any certificate or alter the existing seal.
        with zipfile.ZipFile(args.alshanex) as archive:
            names = sorted(archive.namelist())
        print('ALSHANEX_51_DISCOVERY_BEGIN')
        for name in names:
            if (name.startswith(BASE) and name.endswith('.class')
                    and not any(part in name.lower().split('/') for part in ('client', 'renderer', 'render', 'model', 'models'))):
                print('class ' + name)
            elif name.startswith('data/alshanex_familiars/') and name.endswith('.json'):
                print('resource ' + name)
        print('ALSHANEX_51_DISCOVERY_END')
        equipment_discovery(args)
        next_contract_discovery(args)


if __name__ == '__main__':
    main()
, 'lambda$registerGoals
                        continue
                    if is_curio or is_trinket_base:
                        if re.search(r'(?i)(hover|tooltip|render|texture|animation|model)', name):
                            continue
                    if label == 'library' and rel == 'entity/AbstractSpellCastingPet' and not re.match(
                            r'^(get|set)(ArmorStacks|HealthStacks|EnragedStacks|IsBlocking|PreferredPowerAttribute)$', name) and not consumer_re.search(name + ' ' + symbols) and not any(t.decode() in symbols for t in lib_tokens) and name not in {'mobInteract', 'interactAt'}:
                        continue
                    if label == 'library' and rel.startswith('util/consumables/') and not re.match(
                            r'^(get|set|apply|load|save|handle|can|update|<clinit>|<init>)', name):
                        continue
                    if label == 'host':
                        if not (is_host_effect or rel in {'entity/mobs/goals/WizardAttackGoal','entity/mobs/goals/WarlockAttackGoal','entity/mobs/wizards/GenericAnimatedWarlockAttackGoal','entity/mobs/goals/WizardSupportGoal','entity/mobs/goals/FindSupportableTargetGoal','api/spells/SchoolType','item/weapons/StaffItem','api/item/weapons/ExtendedSwordItem'} or (rel == 'capabilities/magic/MagicManager' and name == 'tick') or re.search(r'(?i)(cooldown|attribute|mana|evasion)', name)
                                or consumer_re.search(name + ' ' + symbols)
                                or any(t.decode() in symbols for t in host_tokens)):
                            continue
                    if is_lib_consumer and not named and not (any(t.decode() in symbols for t in lib_tokens) or consumer_re.search(name + ' ' + symbols)):
                        continue
                    if label == 'provider' and rel in {'registry/EntityRegistry','registry/ArmorMaterialRegistry'} and name != '<clinit>' and not name.startswith('lambda$'):
                        continue
                    if label == 'provider' and rel == 'registry/ItemRegistry' and name != '<clinit>' and not name.startswith('lambda$static$'):
                        continue
                    if label == 'provider' and rel == 'util/familiars/AlshanexFamiliarManager' and not re.search(r'(?i)(automator|automation|lambda)', name):
                        continue
                    if label == 'provider' and rel == 'AlshanexFamiliarsMod' and name != 'isTunesNTomesInstalled':
                        continue
                    anchors, bindings = [], []
                    for off, (op, arg, sym) in body.items():
                        if op.startswith(('invoke', 'getfield', 'putfield', 'getstatic', 'putstatic')):
                            anchors.append([off, op, sym])
                            if op == 'invokedynamic':
                                cp = CP_OPERAND.fullmatch(arg)
                                if cp and reader.pool[int(cp[1])][0] == 18:
                                    _, bi, _ = reader.resolve(int(cp[1]))
                                    bindings.append([off, reader.attributes['bootstrap_methods'][bi]])
                        elif op in {'ldc', 'ldc_w'} and (cp := CP_OPERAND.fullmatch(arg)) and reader.pool[int(cp[1])][0] == 7:
                            anchors.append([off, op, 'class ' + reader.resolve(int(cp[1]))])
                        elif (op.startswith(('iconst_', 'lconst_', 'fconst_', 'dconst_', 'if', 'fload', 'iload', 'aload', 'astore'))
                              or op in {'bipush','sipush','iadd','isub','imul','idiv','fadd','fsub',
                                        'fmul','fdiv','dadd','dsub','dmul','ddiv','i2d','i2f','d2i',
                                        'f2i','f2d','d2f','goto','checkcast','instanceof','irem',
                                        'lrem','frem','drem','iinc','dneg','ineg','pop','iastore','fastore','iaload','faload','newarray','anewarray','arraylength','tableswitch','lookupswitch','aconst_null'}
                              or (op.startswith('ldc') and re.match(r'(int|float|double|long|String|class) ', sym))):
                            anchors.append([off, op, sym if sym else arg])
                    print('ALSHANEX_51_NEXT ' + json.dumps({
                        'owner': owner, 'superclass': reader.parent, 'class_sha256': hashlib.sha256(raw).hexdigest(),
                        'method': name, 'descriptor': m['descriptor'], 'code_sha256': m.get('code_sha256'),
                        'anchors': anchors, 'bindings': bindings}, ensure_ascii=True, separators=(',', ':')))
            if label == 'provider':
                for path in paths:
                    if not path.startswith('data/alshanex_familiars/recipe/') or not path.endswith('.json'):
                        continue
                    if '/ritual_recipes/' in path:
                        continue
                    raw = archive.read(path)
                    print('ALSHANEX_51_NEXT_RECIPE ' + json.dumps({
                        'path': path, 'sha256': hashlib.sha256(raw).hexdigest(),
                        'data': json.loads(raw, object_pairs_hook=unique_pairs)}, separators=(',', ':')))
                for path in paths:
                    if not path.endswith('.json'):
                        continue
                    if path.startswith('data/alshanex_familiars/loot_modifiers/') or path == 'data/neoforge/loot_modifiers/global_loot_modifiers.json' or (path.startswith('data/alshanex_familiars/tags/') and ('structure' in path or 'spell' in path or any(t in path for t in ('druid_growables', 'druid_cannot_breed', 'necromancer_ability_blacklist')))) or (path.startswith('data/alshanex_familiars/advancement/') and any(t in path for t in ('anthropologist', 'revival', 'memory_fragment', 'crystal_berry', 'tame/'))):
                        raw = archive.read(path)
                        print('ALSHANEX_51_RESOURCE ' + json.dumps({'path': path, 'sha256': hashlib.sha256(raw).hexdigest(), 'data': json.loads(raw, object_pairs_hook=unique_pairs)}, separators=(',', ':')))
                        continue
                    if not path.startswith('data/alshanex_familiars/loot_table/'):
                        continue
                    raw = archive.read(path)
                    if not re.search(rb'(?:trinket|healing_curio|statue_curio|invisibility_curio|evasion_curio|cracked_hourglass|poison_vial|broken_shield|life_gem|rusty_helmet|strange_mushroom|tiny_totem|pandora_box|monocle|familiar_idol|magic_power_tier_1|magic_resist_tier_1|armor_plate|life_fruit|memory_fragment|crystal_berry|mysterious_orb)', raw):
                        continue
                    print('ALSHANEX_51_LOOT ' + json.dumps({'path': path, 'sha256': hashlib.sha256(raw).hexdigest(),
                        'data': json.loads(raw, object_pairs_hook=unique_pairs)}, separators=(',', ':')))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('alshanex', 'irons', 'familiarslib'):
        parser.add_argument('--' + name, type=Path, required=True)
    parser.add_argument('--javap', default='javap')
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--verify', action='store_true')
    mode.add_argument('--output', type=Path)
    args = parser.parse_args()
    current = {
        'alshanex': audit_jar(args.alshanex, PUBLISHER, args.javap, BASE, PROVIDER_METHODS,
                             (STATION_TAG, BOOK_RECIPE, BOOK_TAG, TRINKET_TAG, LANGUAGE)),
        'irons': audit_jar(args.irons, IRONS, args.javap, IRON_PREFIX, IRON_SWITCHEROO, ()),
        'familiarslib': audit_jar(args.familiarslib, LIBRARY, args.javap, LIB_PREFIX, LIB_METHODS, ()),
    }
    result = canonical({
        'schema_version': 1, 'spell_id': ID, 'alshanex_version': '5.1', 'irons_version': '3.16.4',
        'familiarslib_version': '2.1', 'artifact_identity': 'EXACT_PUBLISHER_ONLY',
        'installed_artifact_identity': 'NOT_VERIFIED', 'claim_scope': 'STATIC_TECHNICAL_CATALOG_ONLY',
        'mutating_hook': 'NOT_VERIFIED', 'physical_qa': 'NOT_TESTED', 'perk_certification': 'NOT_CERTIFIED',
        'mutation': 'NO_MUTATION', 'provider_universe_closed': False, **current,
        'provider_bytecode': scoped_bytecode(args.alshanex, args.javap, BASE, {}, PROVIDER_BINDINGS),
        'host_bytecode': scoped_bytecode(args.irons, args.javap, IRON_PREFIX,
                                         IRON_SWITCHEROO_OVERLOADS, IRON_SWITCHEROO_BINDINGS),
        'library_bytecode': scoped_bytecode(args.familiarslib, args.javap, LIB_PREFIX, {}, LIB_BINDINGS),
        'acquisition': acquisition(args.alshanex, current),
    })
    if args.verify:
        require(result == SEAL.read_text(encoding='utf-8'), 'Switcheroo 5.1 seal drift')
    else:
        args.output.write_text(result, encoding='utf-8')
    print('PASS: Switcheroo publisher 5.1 aim, owner resolution, teleport lifecycle and familiar spellbook')
    if args.verify:
        # Reuse the verified publisher download; metadata only, no class bodies or assets.
        # This inventory does not confer any certificate or alter the existing seal.
        with zipfile.ZipFile(args.alshanex) as archive:
            names = sorted(archive.namelist())
        print('ALSHANEX_51_DISCOVERY_BEGIN')
        for name in names:
            if (name.startswith(BASE) and name.endswith('.class')
                    and not any(part in name.lower().split('/') for part in ('client', 'renderer', 'render', 'model', 'models'))):
                print('class ' + name)
            elif name.startswith('data/alshanex_familiars/') and name.endswith('.json'):
                print('resource ' + name)
        print('ALSHANEX_51_DISCOVERY_END')
        equipment_discovery(args)
        next_contract_discovery(args)


if __name__ == '__main__':
    main()
)) and rel != 'entity/ClericPetEntity' and 'tickCooldown' not in symbols and not consumer_re.search(name + ' ' + symbols):
                        continue
                    if is_curio or is_trinket_base:
                        if re.search(r'(?i)(hover|tooltip|render|texture|animation|model)', name):
                            continue
                    if label == 'library' and rel == 'entity/AbstractSpellCastingPet' and not re.match(
                            r'^(get|set)(ArmorStacks|HealthStacks|EnragedStacks|IsBlocking|PreferredPowerAttribute)$', name) and not consumer_re.search(name + ' ' + symbols) and not any(t.decode() in symbols for t in lib_tokens) and name not in {'mobInteract', 'interactAt'}:
                        continue
                    if label == 'library' and rel.startswith('util/consumables/') and not re.match(
                            r'^(get|set|apply|load|save|handle|can|update|<clinit>|<init>)', name):
                        continue
                    if label == 'host':
                        if not (is_host_effect or rel in {'entity/mobs/goals/WizardAttackGoal','entity/mobs/goals/WarlockAttackGoal','entity/mobs/wizards/GenericAnimatedWarlockAttackGoal','entity/mobs/goals/WizardSupportGoal','entity/mobs/goals/FindSupportableTargetGoal','api/spells/SchoolType','item/weapons/StaffItem','api/item/weapons/ExtendedSwordItem'} or (rel == 'capabilities/magic/MagicManager' and name == 'tick') or re.search(r'(?i)(cooldown|attribute|mana|evasion)', name)
                                or consumer_re.search(name + ' ' + symbols)
                                or any(t.decode() in symbols for t in host_tokens)):
                            continue
                    if is_lib_consumer and not named and not (any(t.decode() in symbols for t in lib_tokens) or consumer_re.search(name + ' ' + symbols)):
                        continue
                    if label == 'provider' and rel in {'registry/EntityRegistry','registry/ArmorMaterialRegistry'} and name != '<clinit>' and not name.startswith('lambda$'):
                        continue
                    if label == 'provider' and rel == 'registry/ItemRegistry' and name != '<clinit>' and not name.startswith('lambda$static$'):
                        continue
                    if label == 'provider' and rel == 'util/familiars/AlshanexFamiliarManager' and not re.search(r'(?i)(automator|automation|lambda)', name):
                        continue
                    if label == 'provider' and rel == 'AlshanexFamiliarsMod' and name != 'isTunesNTomesInstalled':
                        continue
                    anchors, bindings = [], []
                    for off, (op, arg, sym) in body.items():
                        if op.startswith(('invoke', 'getfield', 'putfield', 'getstatic', 'putstatic')):
                            anchors.append([off, op, sym])
                            if op == 'invokedynamic':
                                cp = CP_OPERAND.fullmatch(arg)
                                if cp and reader.pool[int(cp[1])][0] == 18:
                                    _, bi, _ = reader.resolve(int(cp[1]))
                                    bindings.append([off, reader.attributes['bootstrap_methods'][bi]])
                        elif op in {'ldc', 'ldc_w'} and (cp := CP_OPERAND.fullmatch(arg)) and reader.pool[int(cp[1])][0] == 7:
                            anchors.append([off, op, 'class ' + reader.resolve(int(cp[1]))])
                        elif (op.startswith(('iconst_', 'lconst_', 'fconst_', 'dconst_', 'if', 'fload', 'iload', 'aload', 'astore'))
                              or op in {'bipush','sipush','iadd','isub','imul','idiv','fadd','fsub',
                                        'fmul','fdiv','dadd','dsub','dmul','ddiv','i2d','i2f','d2i',
                                        'f2i','f2d','d2f','goto','checkcast','instanceof','irem',
                                        'lrem','frem','drem','iinc','dneg','ineg','pop','iastore','fastore','iaload','faload','newarray','anewarray','arraylength','tableswitch','lookupswitch','aconst_null'}
                              or (op.startswith('ldc') and re.match(r'(int|float|double|long|String|class) ', sym))):
                            anchors.append([off, op, sym if sym else arg])
                    print('ALSHANEX_51_NEXT ' + json.dumps({
                        'owner': owner, 'superclass': reader.parent, 'class_sha256': hashlib.sha256(raw).hexdigest(),
                        'method': name, 'descriptor': m['descriptor'], 'code_sha256': m.get('code_sha256'),
                        'anchors': anchors, 'bindings': bindings}, ensure_ascii=True, separators=(',', ':')))
            if label == 'provider':
                for path in paths:
                    if not path.startswith('data/alshanex_familiars/recipe/') or not path.endswith('.json'):
                        continue
                    if '/ritual_recipes/' in path:
                        continue
                    raw = archive.read(path)
                    print('ALSHANEX_51_NEXT_RECIPE ' + json.dumps({
                        'path': path, 'sha256': hashlib.sha256(raw).hexdigest(),
                        'data': json.loads(raw, object_pairs_hook=unique_pairs)}, separators=(',', ':')))
                for path in paths:
                    if not path.endswith('.json'):
                        continue
                    if path.startswith('data/alshanex_familiars/loot_modifiers/') or path == 'data/neoforge/loot_modifiers/global_loot_modifiers.json' or (path.startswith('data/alshanex_familiars/tags/') and ('structure' in path or 'spell' in path or any(t in path for t in ('druid_growables', 'druid_cannot_breed', 'necromancer_ability_blacklist')))) or (path.startswith('data/alshanex_familiars/advancement/') and any(t in path for t in ('anthropologist', 'revival', 'memory_fragment', 'crystal_berry', 'tame/'))):
                        raw = archive.read(path)
                        print('ALSHANEX_51_RESOURCE ' + json.dumps({'path': path, 'sha256': hashlib.sha256(raw).hexdigest(), 'data': json.loads(raw, object_pairs_hook=unique_pairs)}, separators=(',', ':')))
                        continue
                    if not path.startswith('data/alshanex_familiars/loot_table/'):
                        continue
                    raw = archive.read(path)
                    if not re.search(rb'(?:trinket|healing_curio|statue_curio|invisibility_curio|evasion_curio|cracked_hourglass|poison_vial|broken_shield|life_gem|rusty_helmet|strange_mushroom|tiny_totem|pandora_box|monocle|familiar_idol|magic_power_tier_1|magic_resist_tier_1|armor_plate|life_fruit|memory_fragment|crystal_berry|mysterious_orb)', raw):
                        continue
                    print('ALSHANEX_51_LOOT ' + json.dumps({'path': path, 'sha256': hashlib.sha256(raw).hexdigest(),
                        'data': json.loads(raw, object_pairs_hook=unique_pairs)}, separators=(',', ':')))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('alshanex', 'irons', 'familiarslib'):
        parser.add_argument('--' + name, type=Path, required=True)
    parser.add_argument('--javap', default='javap')
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--verify', action='store_true')
    mode.add_argument('--output', type=Path)
    args = parser.parse_args()
    current = {
        'alshanex': audit_jar(args.alshanex, PUBLISHER, args.javap, BASE, PROVIDER_METHODS,
                             (STATION_TAG, BOOK_RECIPE, BOOK_TAG, TRINKET_TAG, LANGUAGE)),
        'irons': audit_jar(args.irons, IRONS, args.javap, IRON_PREFIX, IRON_SWITCHEROO, ()),
        'familiarslib': audit_jar(args.familiarslib, LIBRARY, args.javap, LIB_PREFIX, LIB_METHODS, ()),
    }
    result = canonical({
        'schema_version': 1, 'spell_id': ID, 'alshanex_version': '5.1', 'irons_version': '3.16.4',
        'familiarslib_version': '2.1', 'artifact_identity': 'EXACT_PUBLISHER_ONLY',
        'installed_artifact_identity': 'NOT_VERIFIED', 'claim_scope': 'STATIC_TECHNICAL_CATALOG_ONLY',
        'mutating_hook': 'NOT_VERIFIED', 'physical_qa': 'NOT_TESTED', 'perk_certification': 'NOT_CERTIFIED',
        'mutation': 'NO_MUTATION', 'provider_universe_closed': False, **current,
        'provider_bytecode': scoped_bytecode(args.alshanex, args.javap, BASE, {}, PROVIDER_BINDINGS),
        'host_bytecode': scoped_bytecode(args.irons, args.javap, IRON_PREFIX,
                                         IRON_SWITCHEROO_OVERLOADS, IRON_SWITCHEROO_BINDINGS),
        'library_bytecode': scoped_bytecode(args.familiarslib, args.javap, LIB_PREFIX, {}, LIB_BINDINGS),
        'acquisition': acquisition(args.alshanex, current),
    })
    if args.verify:
        require(result == SEAL.read_text(encoding='utf-8'), 'Switcheroo 5.1 seal drift')
    else:
        args.output.write_text(result, encoding='utf-8')
    print('PASS: Switcheroo publisher 5.1 aim, owner resolution, teleport lifecycle and familiar spellbook')
    if args.verify:
        # Reuse the verified publisher download; metadata only, no class bodies or assets.
        # This inventory does not confer any certificate or alter the existing seal.
        with zipfile.ZipFile(args.alshanex) as archive:
            names = sorted(archive.namelist())
        print('ALSHANEX_51_DISCOVERY_BEGIN')
        for name in names:
            if (name.startswith(BASE) and name.endswith('.class')
                    and not any(part in name.lower().split('/') for part in ('client', 'renderer', 'render', 'model', 'models'))):
                print('class ' + name)
            elif name.startswith('data/alshanex_familiars/') and name.endswith('.json'):
                print('resource ' + name)
        print('ALSHANEX_51_DISCOVERY_END')
        equipment_discovery(args)
        next_contract_discovery(args)


if __name__ == '__main__':
    main()
):
                        continue
                    if label == 'library' and rel.startswith('util/consumables/') and not re.match(
                            r'^(get|set|apply|load|save|handle|can|update|<clinit>|<init>)', name):
                        continue
                    if label == 'host':
                        if not (is_host_effect or rel in {'entity/mobs/goals/WizardAttackGoal','entity/mobs/goals/WarlockAttackGoal','entity/mobs/wizards/GenericAnimatedWarlockAttackGoal','entity/mobs/goals/WizardSupportGoal','entity/mobs/goals/FindSupportableTargetGoal','api/spells/SchoolType','item/weapons/StaffItem','api/item/weapons/ExtendedSwordItem'} or (rel == 'capabilities/magic/MagicManager' and name == 'tick') or re.search(r'(?i)(cooldown|attribute|mana|evasion)', name)
                                or consumer_re.search(name + ' ' + symbols)
                                or any(t.decode() in symbols for t in host_tokens)):
                            continue
                    if is_lib_consumer and not named and not (any(t.decode() in symbols for t in lib_tokens) or consumer_re.search(name + ' ' + symbols)):
                        continue
                    if label == 'provider' and rel in {'registry/EntityRegistry','registry/ArmorMaterialRegistry'} and name != '<clinit>' and not name.startswith('lambda$'):
                        continue
                    if label == 'provider' and rel == 'registry/ItemRegistry' and name != '<clinit>' and not name.startswith('lambda$static$'):
                        continue
                    if label == 'provider' and rel == 'util/familiars/AlshanexFamiliarManager' and not re.search(r'(?i)(automator|automation|lambda)', name):
                        continue
                    if label == 'provider' and rel == 'AlshanexFamiliarsMod' and name != 'isTunesNTomesInstalled':
                        continue
                    anchors, bindings = [], []
                    for off, (op, arg, sym) in body.items():
                        if op.startswith(('invoke', 'getfield', 'putfield', 'getstatic', 'putstatic')):
                            anchors.append([off, op, sym])
                            if op == 'invokedynamic':
                                cp = CP_OPERAND.fullmatch(arg)
                                if cp and reader.pool[int(cp[1])][0] == 18:
                                    _, bi, _ = reader.resolve(int(cp[1]))
                                    bindings.append([off, reader.attributes['bootstrap_methods'][bi]])
                        elif op in {'ldc', 'ldc_w'} and (cp := CP_OPERAND.fullmatch(arg)) and reader.pool[int(cp[1])][0] == 7:
                            anchors.append([off, op, 'class ' + reader.resolve(int(cp[1]))])
                        elif (op.startswith(('iconst_', 'lconst_', 'fconst_', 'dconst_', 'if', 'fload', 'iload', 'aload', 'astore'))
                              or op in {'bipush','sipush','iadd','isub','imul','idiv','fadd','fsub',
                                        'fmul','fdiv','dadd','dsub','dmul','ddiv','i2d','i2f','d2i',
                                        'f2i','f2d','d2f','goto','checkcast','instanceof','irem',
                                        'lrem','frem','drem','iinc','dneg','ineg','pop','iastore','fastore','iaload','faload','newarray','anewarray','arraylength','tableswitch','lookupswitch','aconst_null'}
                              or (op.startswith('ldc') and re.match(r'(int|float|double|long|String|class) ', sym))):
                            anchors.append([off, op, sym if sym else arg])
                    print('ALSHANEX_51_NEXT ' + json.dumps({
                        'owner': owner, 'superclass': reader.parent, 'class_sha256': hashlib.sha256(raw).hexdigest(),
                        'method': name, 'descriptor': m['descriptor'], 'code_sha256': m.get('code_sha256'),
                        'anchors': anchors, 'bindings': bindings}, ensure_ascii=True, separators=(',', ':')))
            if label == 'provider':
                for path in paths:
                    if not path.startswith('data/alshanex_familiars/recipe/') or not path.endswith('.json'):
                        continue
                    if '/ritual_recipes/' in path:
                        continue
                    raw = archive.read(path)
                    print('ALSHANEX_51_NEXT_RECIPE ' + json.dumps({
                        'path': path, 'sha256': hashlib.sha256(raw).hexdigest(),
                        'data': json.loads(raw, object_pairs_hook=unique_pairs)}, separators=(',', ':')))
                for path in paths:
                    if not path.endswith('.json'):
                        continue
                    if path.startswith('data/alshanex_familiars/loot_modifiers/') or path == 'data/neoforge/loot_modifiers/global_loot_modifiers.json' or (path.startswith('data/alshanex_familiars/tags/') and ('structure' in path or 'spell' in path or any(t in path for t in ('druid_growables', 'druid_cannot_breed', 'necromancer_ability_blacklist')))) or (path.startswith('data/alshanex_familiars/advancement/') and any(t in path for t in ('anthropologist', 'revival', 'memory_fragment', 'crystal_berry', 'tame/'))):
                        raw = archive.read(path)
                        print('ALSHANEX_51_RESOURCE ' + json.dumps({'path': path, 'sha256': hashlib.sha256(raw).hexdigest(), 'data': json.loads(raw, object_pairs_hook=unique_pairs)}, separators=(',', ':')))
                        continue
                    if not path.startswith('data/alshanex_familiars/loot_table/'):
                        continue
                    raw = archive.read(path)
                    if not re.search(rb'(?:trinket|healing_curio|statue_curio|invisibility_curio|evasion_curio|cracked_hourglass|poison_vial|broken_shield|life_gem|rusty_helmet|strange_mushroom|tiny_totem|pandora_box|monocle|familiar_idol|magic_power_tier_1|magic_resist_tier_1|armor_plate|life_fruit|memory_fragment|crystal_berry|mysterious_orb)', raw):
                        continue
                    print('ALSHANEX_51_LOOT ' + json.dumps({'path': path, 'sha256': hashlib.sha256(raw).hexdigest(),
                        'data': json.loads(raw, object_pairs_hook=unique_pairs)}, separators=(',', ':')))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('alshanex', 'irons', 'familiarslib'):
        parser.add_argument('--' + name, type=Path, required=True)
    parser.add_argument('--javap', default='javap')
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--verify', action='store_true')
    mode.add_argument('--output', type=Path)
    args = parser.parse_args()
    current = {
        'alshanex': audit_jar(args.alshanex, PUBLISHER, args.javap, BASE, PROVIDER_METHODS,
                             (STATION_TAG, BOOK_RECIPE, BOOK_TAG, TRINKET_TAG, LANGUAGE)),
        'irons': audit_jar(args.irons, IRONS, args.javap, IRON_PREFIX, IRON_SWITCHEROO, ()),
        'familiarslib': audit_jar(args.familiarslib, LIBRARY, args.javap, LIB_PREFIX, LIB_METHODS, ()),
    }
    result = canonical({
        'schema_version': 1, 'spell_id': ID, 'alshanex_version': '5.1', 'irons_version': '3.16.4',
        'familiarslib_version': '2.1', 'artifact_identity': 'EXACT_PUBLISHER_ONLY',
        'installed_artifact_identity': 'NOT_VERIFIED', 'claim_scope': 'STATIC_TECHNICAL_CATALOG_ONLY',
        'mutating_hook': 'NOT_VERIFIED', 'physical_qa': 'NOT_TESTED', 'perk_certification': 'NOT_CERTIFIED',
        'mutation': 'NO_MUTATION', 'provider_universe_closed': False, **current,
        'provider_bytecode': scoped_bytecode(args.alshanex, args.javap, BASE, {}, PROVIDER_BINDINGS),
        'host_bytecode': scoped_bytecode(args.irons, args.javap, IRON_PREFIX,
                                         IRON_SWITCHEROO_OVERLOADS, IRON_SWITCHEROO_BINDINGS),
        'library_bytecode': scoped_bytecode(args.familiarslib, args.javap, LIB_PREFIX, {}, LIB_BINDINGS),
        'acquisition': acquisition(args.alshanex, current),
    })
    if args.verify:
        require(result == SEAL.read_text(encoding='utf-8'), 'Switcheroo 5.1 seal drift')
    else:
        args.output.write_text(result, encoding='utf-8')
    print('PASS: Switcheroo publisher 5.1 aim, owner resolution, teleport lifecycle and familiar spellbook')
    if args.verify:
        # Reuse the verified publisher download; metadata only, no class bodies or assets.
        # This inventory does not confer any certificate or alter the existing seal.
        with zipfile.ZipFile(args.alshanex) as archive:
            names = sorted(archive.namelist())
        print('ALSHANEX_51_DISCOVERY_BEGIN')
        for name in names:
            if (name.startswith(BASE) and name.endswith('.class')
                    and not any(part in name.lower().split('/') for part in ('client', 'renderer', 'render', 'model', 'models'))):
                print('class ' + name)
            elif name.startswith('data/alshanex_familiars/') and name.endswith('.json'):
                print('resource ' + name)
        print('ALSHANEX_51_DISCOVERY_END')
        equipment_discovery(args)
        next_contract_discovery(args)


if __name__ == '__main__':
    main()
, 'lambda$registerGoals
                        continue
                    if is_curio or is_trinket_base:
                        if re.search(r'(?i)(hover|tooltip|render|texture|animation|model)', name):
                            continue
                    if label == 'library' and rel == 'entity/AbstractSpellCastingPet' and not re.match(
                            r'^(get|set)(ArmorStacks|HealthStacks|EnragedStacks|IsBlocking|PreferredPowerAttribute)$', name) and not consumer_re.search(name + ' ' + symbols) and not any(t.decode() in symbols for t in lib_tokens) and name not in {'mobInteract', 'interactAt'}:
                        continue
                    if label == 'library' and rel.startswith('util/consumables/') and not re.match(
                            r'^(get|set|apply|load|save|handle|can|update|<clinit>|<init>)', name):
                        continue
                    if label == 'host':
                        if not (is_host_effect or rel in {'entity/mobs/goals/WizardAttackGoal','entity/mobs/goals/WarlockAttackGoal','entity/mobs/wizards/GenericAnimatedWarlockAttackGoal','entity/mobs/goals/WizardSupportGoal','entity/mobs/goals/FindSupportableTargetGoal','api/spells/SchoolType','item/weapons/StaffItem','api/item/weapons/ExtendedSwordItem'} or (rel == 'capabilities/magic/MagicManager' and name == 'tick') or re.search(r'(?i)(cooldown|attribute|mana|evasion)', name)
                                or consumer_re.search(name + ' ' + symbols)
                                or any(t.decode() in symbols for t in host_tokens)):
                            continue
                    if is_lib_consumer and not named and not (any(t.decode() in symbols for t in lib_tokens) or consumer_re.search(name + ' ' + symbols)):
                        continue
                    if label == 'provider' and rel in {'registry/EntityRegistry','registry/ArmorMaterialRegistry'} and name != '<clinit>' and not name.startswith('lambda$'):
                        continue
                    if label == 'provider' and rel == 'registry/ItemRegistry' and name != '<clinit>' and not name.startswith('lambda$static$'):
                        continue
                    if label == 'provider' and rel == 'util/familiars/AlshanexFamiliarManager' and not re.search(r'(?i)(automator|automation|lambda)', name):
                        continue
                    if label == 'provider' and rel == 'AlshanexFamiliarsMod' and name != 'isTunesNTomesInstalled':
                        continue
                    anchors, bindings = [], []
                    for off, (op, arg, sym) in body.items():
                        if op.startswith(('invoke', 'getfield', 'putfield', 'getstatic', 'putstatic')):
                            anchors.append([off, op, sym])
                            if op == 'invokedynamic':
                                cp = CP_OPERAND.fullmatch(arg)
                                if cp and reader.pool[int(cp[1])][0] == 18:
                                    _, bi, _ = reader.resolve(int(cp[1]))
                                    bindings.append([off, reader.attributes['bootstrap_methods'][bi]])
                        elif op in {'ldc', 'ldc_w'} and (cp := CP_OPERAND.fullmatch(arg)) and reader.pool[int(cp[1])][0] == 7:
                            anchors.append([off, op, 'class ' + reader.resolve(int(cp[1]))])
                        elif (op.startswith(('iconst_', 'lconst_', 'fconst_', 'dconst_', 'if', 'fload', 'iload', 'aload', 'astore'))
                              or op in {'bipush','sipush','iadd','isub','imul','idiv','fadd','fsub',
                                        'fmul','fdiv','dadd','dsub','dmul','ddiv','i2d','i2f','d2i',
                                        'f2i','f2d','d2f','goto','checkcast','instanceof','irem',
                                        'lrem','frem','drem','iinc','dneg','ineg','pop','iastore','fastore','iaload','faload','newarray','anewarray','arraylength','tableswitch','lookupswitch','aconst_null'}
                              or (op.startswith('ldc') and re.match(r'(int|float|double|long|String|class) ', sym))):
                            anchors.append([off, op, sym if sym else arg])
                    print('ALSHANEX_51_NEXT ' + json.dumps({
                        'owner': owner, 'superclass': reader.parent, 'class_sha256': hashlib.sha256(raw).hexdigest(),
                        'method': name, 'descriptor': m['descriptor'], 'code_sha256': m.get('code_sha256'),
                        'anchors': anchors, 'bindings': bindings}, ensure_ascii=True, separators=(',', ':')))
            if label == 'provider':
                for path in paths:
                    if not path.startswith('data/alshanex_familiars/recipe/') or not path.endswith('.json'):
                        continue
                    if '/ritual_recipes/' in path:
                        continue
                    raw = archive.read(path)
                    print('ALSHANEX_51_NEXT_RECIPE ' + json.dumps({
                        'path': path, 'sha256': hashlib.sha256(raw).hexdigest(),
                        'data': json.loads(raw, object_pairs_hook=unique_pairs)}, separators=(',', ':')))
                for path in paths:
                    if not path.endswith('.json'):
                        continue
                    if path.startswith('data/alshanex_familiars/loot_modifiers/') or path == 'data/neoforge/loot_modifiers/global_loot_modifiers.json' or (path.startswith('data/alshanex_familiars/tags/') and ('structure' in path or 'spell' in path or any(t in path for t in ('druid_growables', 'druid_cannot_breed', 'necromancer_ability_blacklist')))) or (path.startswith('data/alshanex_familiars/advancement/') and any(t in path for t in ('anthropologist', 'revival', 'memory_fragment', 'crystal_berry', 'tame/'))):
                        raw = archive.read(path)
                        print('ALSHANEX_51_RESOURCE ' + json.dumps({'path': path, 'sha256': hashlib.sha256(raw).hexdigest(), 'data': json.loads(raw, object_pairs_hook=unique_pairs)}, separators=(',', ':')))
                        continue
                    if not path.startswith('data/alshanex_familiars/loot_table/'):
                        continue
                    raw = archive.read(path)
                    if not re.search(rb'(?:trinket|healing_curio|statue_curio|invisibility_curio|evasion_curio|cracked_hourglass|poison_vial|broken_shield|life_gem|rusty_helmet|strange_mushroom|tiny_totem|pandora_box|monocle|familiar_idol|magic_power_tier_1|magic_resist_tier_1|armor_plate|life_fruit|memory_fragment|crystal_berry|mysterious_orb)', raw):
                        continue
                    print('ALSHANEX_51_LOOT ' + json.dumps({'path': path, 'sha256': hashlib.sha256(raw).hexdigest(),
                        'data': json.loads(raw, object_pairs_hook=unique_pairs)}, separators=(',', ':')))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('alshanex', 'irons', 'familiarslib'):
        parser.add_argument('--' + name, type=Path, required=True)
    parser.add_argument('--javap', default='javap')
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--verify', action='store_true')
    mode.add_argument('--output', type=Path)
    args = parser.parse_args()
    current = {
        'alshanex': audit_jar(args.alshanex, PUBLISHER, args.javap, BASE, PROVIDER_METHODS,
                             (STATION_TAG, BOOK_RECIPE, BOOK_TAG, TRINKET_TAG, LANGUAGE)),
        'irons': audit_jar(args.irons, IRONS, args.javap, IRON_PREFIX, IRON_SWITCHEROO, ()),
        'familiarslib': audit_jar(args.familiarslib, LIBRARY, args.javap, LIB_PREFIX, LIB_METHODS, ()),
    }
    result = canonical({
        'schema_version': 1, 'spell_id': ID, 'alshanex_version': '5.1', 'irons_version': '3.16.4',
        'familiarslib_version': '2.1', 'artifact_identity': 'EXACT_PUBLISHER_ONLY',
        'installed_artifact_identity': 'NOT_VERIFIED', 'claim_scope': 'STATIC_TECHNICAL_CATALOG_ONLY',
        'mutating_hook': 'NOT_VERIFIED', 'physical_qa': 'NOT_TESTED', 'perk_certification': 'NOT_CERTIFIED',
        'mutation': 'NO_MUTATION', 'provider_universe_closed': False, **current,
        'provider_bytecode': scoped_bytecode(args.alshanex, args.javap, BASE, {}, PROVIDER_BINDINGS),
        'host_bytecode': scoped_bytecode(args.irons, args.javap, IRON_PREFIX,
                                         IRON_SWITCHEROO_OVERLOADS, IRON_SWITCHEROO_BINDINGS),
        'library_bytecode': scoped_bytecode(args.familiarslib, args.javap, LIB_PREFIX, {}, LIB_BINDINGS),
        'acquisition': acquisition(args.alshanex, current),
    })
    if args.verify:
        require(result == SEAL.read_text(encoding='utf-8'), 'Switcheroo 5.1 seal drift')
    else:
        args.output.write_text(result, encoding='utf-8')
    print('PASS: Switcheroo publisher 5.1 aim, owner resolution, teleport lifecycle and familiar spellbook')
    if args.verify:
        # Reuse the verified publisher download; metadata only, no class bodies or assets.
        # This inventory does not confer any certificate or alter the existing seal.
        with zipfile.ZipFile(args.alshanex) as archive:
            names = sorted(archive.namelist())
        print('ALSHANEX_51_DISCOVERY_BEGIN')
        for name in names:
            if (name.startswith(BASE) and name.endswith('.class')
                    and not any(part in name.lower().split('/') for part in ('client', 'renderer', 'render', 'model', 'models'))):
                print('class ' + name)
            elif name.startswith('data/alshanex_familiars/') and name.endswith('.json'):
                print('resource ' + name)
        print('ALSHANEX_51_DISCOVERY_END')
        equipment_discovery(args)
        next_contract_discovery(args)


if __name__ == '__main__':
    main()
)) and rel != 'entity/ClericPetEntity' and 'tickCooldown' not in symbols and not consumer_re.search(name + ' ' + symbols):
                        continue
                    if is_curio or is_trinket_base:
                        if re.search(r'(?i)(hover|tooltip|render|texture|animation|model)', name):
                            continue
                    if label == 'library' and rel == 'entity/AbstractSpellCastingPet' and not re.match(
                            r'^(get|set)(ArmorStacks|HealthStacks|EnragedStacks|IsBlocking|PreferredPowerAttribute)$', name) and not consumer_re.search(name + ' ' + symbols) and not any(t.decode() in symbols for t in lib_tokens) and name not in {'mobInteract', 'interactAt'}:
                        continue
                    if label == 'library' and rel.startswith('util/consumables/') and not re.match(
                            r'^(get|set|apply|load|save|handle|can|update|<clinit>|<init>)', name):
                        continue
                    if label == 'host':
                        if not (is_host_effect or rel in {'entity/mobs/goals/WizardAttackGoal','entity/mobs/goals/WarlockAttackGoal','entity/mobs/wizards/GenericAnimatedWarlockAttackGoal','entity/mobs/goals/WizardSupportGoal','entity/mobs/goals/FindSupportableTargetGoal','api/spells/SchoolType','item/weapons/StaffItem','api/item/weapons/ExtendedSwordItem'} or (rel == 'capabilities/magic/MagicManager' and name == 'tick') or re.search(r'(?i)(cooldown|attribute|mana|evasion)', name)
                                or consumer_re.search(name + ' ' + symbols)
                                or any(t.decode() in symbols for t in host_tokens)):
                            continue
                    if is_lib_consumer and not named and not (any(t.decode() in symbols for t in lib_tokens) or consumer_re.search(name + ' ' + symbols)):
                        continue
                    if label == 'provider' and rel in {'registry/EntityRegistry','registry/ArmorMaterialRegistry'} and name != '<clinit>' and not name.startswith('lambda$'):
                        continue
                    if label == 'provider' and rel == 'registry/ItemRegistry' and name != '<clinit>' and not name.startswith('lambda$static$'):
                        continue
                    if label == 'provider' and rel == 'util/familiars/AlshanexFamiliarManager' and not re.search(r'(?i)(automator|automation|lambda)', name):
                        continue
                    if label == 'provider' and rel == 'AlshanexFamiliarsMod' and name != 'isTunesNTomesInstalled':
                        continue
                    anchors, bindings = [], []
                    for off, (op, arg, sym) in body.items():
                        if op.startswith(('invoke', 'getfield', 'putfield', 'getstatic', 'putstatic')):
                            anchors.append([off, op, sym])
                            if op == 'invokedynamic':
                                cp = CP_OPERAND.fullmatch(arg)
                                if cp and reader.pool[int(cp[1])][0] == 18:
                                    _, bi, _ = reader.resolve(int(cp[1]))
                                    bindings.append([off, reader.attributes['bootstrap_methods'][bi]])
                        elif op in {'ldc', 'ldc_w'} and (cp := CP_OPERAND.fullmatch(arg)) and reader.pool[int(cp[1])][0] == 7:
                            anchors.append([off, op, 'class ' + reader.resolve(int(cp[1]))])
                        elif (op.startswith(('iconst_', 'lconst_', 'fconst_', 'dconst_', 'if', 'fload', 'iload', 'aload', 'astore'))
                              or op in {'bipush','sipush','iadd','isub','imul','idiv','fadd','fsub',
                                        'fmul','fdiv','dadd','dsub','dmul','ddiv','i2d','i2f','d2i',
                                        'f2i','f2d','d2f','goto','checkcast','instanceof','irem',
                                        'lrem','frem','drem','iinc','dneg','ineg','pop','iastore','fastore','iaload','faload','newarray','anewarray','arraylength','tableswitch','lookupswitch','aconst_null'}
                              or (op.startswith('ldc') and re.match(r'(int|float|double|long|String|class) ', sym))):
                            anchors.append([off, op, sym if sym else arg])
                    print('ALSHANEX_51_NEXT ' + json.dumps({
                        'owner': owner, 'superclass': reader.parent, 'class_sha256': hashlib.sha256(raw).hexdigest(),
                        'method': name, 'descriptor': m['descriptor'], 'code_sha256': m.get('code_sha256'),
                        'anchors': anchors, 'bindings': bindings}, ensure_ascii=True, separators=(',', ':')))
            if label == 'provider':
                for path in paths:
                    if not path.startswith('data/alshanex_familiars/recipe/') or not path.endswith('.json'):
                        continue
                    if '/ritual_recipes/' in path:
                        continue
                    raw = archive.read(path)
                    print('ALSHANEX_51_NEXT_RECIPE ' + json.dumps({
                        'path': path, 'sha256': hashlib.sha256(raw).hexdigest(),
                        'data': json.loads(raw, object_pairs_hook=unique_pairs)}, separators=(',', ':')))
                for path in paths:
                    if not path.endswith('.json'):
                        continue
                    if path.startswith('data/alshanex_familiars/loot_modifiers/') or path == 'data/neoforge/loot_modifiers/global_loot_modifiers.json' or (path.startswith('data/alshanex_familiars/tags/') and ('structure' in path or 'spell' in path or any(t in path for t in ('druid_growables', 'druid_cannot_breed', 'necromancer_ability_blacklist')))) or (path.startswith('data/alshanex_familiars/advancement/') and any(t in path for t in ('anthropologist', 'revival', 'memory_fragment', 'crystal_berry', 'tame/'))):
                        raw = archive.read(path)
                        print('ALSHANEX_51_RESOURCE ' + json.dumps({'path': path, 'sha256': hashlib.sha256(raw).hexdigest(), 'data': json.loads(raw, object_pairs_hook=unique_pairs)}, separators=(',', ':')))
                        continue
                    if not path.startswith('data/alshanex_familiars/loot_table/'):
                        continue
                    raw = archive.read(path)
                    if not re.search(rb'(?:trinket|healing_curio|statue_curio|invisibility_curio|evasion_curio|cracked_hourglass|poison_vial|broken_shield|life_gem|rusty_helmet|strange_mushroom|tiny_totem|pandora_box|monocle|familiar_idol|magic_power_tier_1|magic_resist_tier_1|armor_plate|life_fruit|memory_fragment|crystal_berry|mysterious_orb)', raw):
                        continue
                    print('ALSHANEX_51_LOOT ' + json.dumps({'path': path, 'sha256': hashlib.sha256(raw).hexdigest(),
                        'data': json.loads(raw, object_pairs_hook=unique_pairs)}, separators=(',', ':')))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('alshanex', 'irons', 'familiarslib'):
        parser.add_argument('--' + name, type=Path, required=True)
    parser.add_argument('--javap', default='javap')
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--verify', action='store_true')
    mode.add_argument('--output', type=Path)
    args = parser.parse_args()
    current = {
        'alshanex': audit_jar(args.alshanex, PUBLISHER, args.javap, BASE, PROVIDER_METHODS,
                             (STATION_TAG, BOOK_RECIPE, BOOK_TAG, TRINKET_TAG, LANGUAGE)),
        'irons': audit_jar(args.irons, IRONS, args.javap, IRON_PREFIX, IRON_SWITCHEROO, ()),
        'familiarslib': audit_jar(args.familiarslib, LIBRARY, args.javap, LIB_PREFIX, LIB_METHODS, ()),
    }
    result = canonical({
        'schema_version': 1, 'spell_id': ID, 'alshanex_version': '5.1', 'irons_version': '3.16.4',
        'familiarslib_version': '2.1', 'artifact_identity': 'EXACT_PUBLISHER_ONLY',
        'installed_artifact_identity': 'NOT_VERIFIED', 'claim_scope': 'STATIC_TECHNICAL_CATALOG_ONLY',
        'mutating_hook': 'NOT_VERIFIED', 'physical_qa': 'NOT_TESTED', 'perk_certification': 'NOT_CERTIFIED',
        'mutation': 'NO_MUTATION', 'provider_universe_closed': False, **current,
        'provider_bytecode': scoped_bytecode(args.alshanex, args.javap, BASE, {}, PROVIDER_BINDINGS),
        'host_bytecode': scoped_bytecode(args.irons, args.javap, IRON_PREFIX,
                                         IRON_SWITCHEROO_OVERLOADS, IRON_SWITCHEROO_BINDINGS),
        'library_bytecode': scoped_bytecode(args.familiarslib, args.javap, LIB_PREFIX, {}, LIB_BINDINGS),
        'acquisition': acquisition(args.alshanex, current),
    })
    if args.verify:
        require(result == SEAL.read_text(encoding='utf-8'), 'Switcheroo 5.1 seal drift')
    else:
        args.output.write_text(result, encoding='utf-8')
    print('PASS: Switcheroo publisher 5.1 aim, owner resolution, teleport lifecycle and familiar spellbook')
    if args.verify:
        # Reuse the verified publisher download; metadata only, no class bodies or assets.
        # This inventory does not confer any certificate or alter the existing seal.
        with zipfile.ZipFile(args.alshanex) as archive:
            names = sorted(archive.namelist())
        print('ALSHANEX_51_DISCOVERY_BEGIN')
        for name in names:
            if (name.startswith(BASE) and name.endswith('.class')
                    and not any(part in name.lower().split('/') for part in ('client', 'renderer', 'render', 'model', 'models'))):
                print('class ' + name)
            elif name.startswith('data/alshanex_familiars/') and name.endswith('.json'):
                print('resource ' + name)
        print('ALSHANEX_51_DISCOVERY_END')
        equipment_discovery(args)
        next_contract_discovery(args)


if __name__ == '__main__':
    main()
