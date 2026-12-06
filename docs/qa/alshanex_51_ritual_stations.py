"""Exact publisher evidence for Alshanex 5.1 ritual station recipes and consumers."""

from __future__ import annotations

import json
import zipfile

from alexscaves_1010_armor_material_audit import digest, require, unique_pairs
from alshanex_403_archmage_ritual_contract import BASE
from alshanex_403_end_mayhem import IRON_PREFIX, LIB_PREFIX, audit_jar
from alshanex_51_fire_fist import LIBRARY, PREFIX, PUBLISHER, SEAL as INVENTORY_SEAL
from alshanex_51_megido import scoped_bytecode

ITEMS = 'registry/ItemRegistry'
BLOCKS = 'registry/BlockRegistry'
ENTITIES = 'registry/BlockEntityRegistry'
COMPONENTS = 'registry/DataComponentRegistry'
STATION = 'block/entity/SculptureStationBlockEntity'
REROLL_STATION = 'block/entity/ScrollRerollStationBlockEntity'
ROLE = STATION + '$Role'
SCULPTURE = 'block/entity/SculptureBlockEntity'
ITEM = 'item/sculpture/FamiliarSculptureItem'
DATA = 'item/sculpture/SculptureData'
ACTIONS = 'util/sculpture/SculptureStationActions'
PLACEMENT = 'util/sculpture/SculpturePlacement'
SIZING = 'util/sculpture/SculptureSizing'
ZONE = 'util/sculpture/SculptureZone'

STATION_OUTPUTS = {
    'scroll_reroll_station': {
        'center': 'irons_spellbooks:pedestal',
        'inputs': (('irons_spellbooks:netherite_spell_book', False),
                   ('irons_spellbooks:eldritch_manuscript', True),
                   ('irons_spellbooks:arcane_rune', True),
                   ('irons_spellbooks:evocation_rune', True)),
        'id': 'alshanex_familiars:scroll_reroll_station',
        'sha256': 'd80a84950b17008136f14a2c164cdb3f38aa34a85f1aeb61a6eb4b13f2a50078',
    },
    'sculpture_workstation': {
        'center': 'minecraft:lectern',
        'inputs': (('irons_spellbooks:druidic_spell_book', False),
                   ('irons_spellbooks:nature_rune', True),
                   ('irons_spellbooks:arcane_rune', True),
                   ('irons_spellbooks:evocation_rune', True)),
        'id': 'alshanex_familiars:sculpture_station',
        'sha256': 'c66936d01be79b4ace091de61e2864064b4f619284477c50e58be75fb218721e',
    },
}
STATION_RESOURCES = tuple(f'{PREFIX}{name}.json' for name in STATION_OUTPUTS) + tuple(
    f'assets/alshanex_familiars/guide/entries/workstations/{name}.json'
    for name in ('scroll_reroll_station', 'sculpture_station', 'sculptures')
) + ('assets/alshanex_familiars/lang/en_us.json',)

STATION_PROVIDER_METHODS = {
    ITEMS: {
        '<clinit>': [(1244, 'String sculpture_station'), (1255, 'Field SCULPTURE_STATION:'),
                     (1261, 'String familiar_sculpture'), (1272, 'Field FAMILIAR_SCULPTURE:'),
                     (1295, 'String scroll_reroll_station'), (1306, 'Field SCROLL_REROLL_STATION:')],
        'lambda$static$47': [(4, 'BlockRegistry.SCULPTURE_STATION:'), (22, 'BlockItem."<init>":')],
        'lambda$static$48': [(4, 'BlockRegistry.SCROLL_REROLL_STATION:'), (22, 'BlockItem."<init>":')],
    },
    BLOCKS: {
        '<clinit>': [(123, 'String sculpture_station'), (133, 'Field SCULPTURE_STATION:'),
                     (139, 'String sculpture'), (149, 'Field SCULPTURE:'),
                     (155, 'String sculpture_filler'), (165, 'Field SCULPTURE_FILLER:'),
                     (171, 'String scroll_reroll_station'), (181, 'Field SCROLL_REROLL_STATION:')],
        'lambda$static$2': [(0, f'class {BASE}block/SculptureStationBlock'), (7, 'Properties.ofFullCopy:')],
        'lambda$static$3': [(0, f'class {BASE}block/SculptureBlock'), (21, 'Properties.noLootTable:')],
        'lambda$static$4': [(0, f'class {BASE}block/SculptureFillerBlock'), (21, 'Properties.noLootTable:')],
        'lambda$static$6': [(0, f'class {BASE}block/ScrollRerollStationBlock')],
    },
    ENTITIES: {
        '<clinit>': [(110, 'String sculpture_station'), (120, 'Field SCULPTURE_STATION:'),
                     (126, 'String sculpture'), (136, 'Field SCULPTURE:'),
                     (142, 'String scroll_reroll_station'), (152, 'Field SCROLL_REROLL_STATION:')],
        'lambda$static$6': [(11, 'BlockRegistry.SCULPTURE_STATION:'), (23, 'BlockEntityType$Builder.of:')],
        'lambda$static$7': [(11, 'BlockRegistry.SCULPTURE:'), (23, 'BlockEntityType$Builder.of:')],
        'lambda$static$8': [(11, 'BlockRegistry.SCROLL_REROLL_STATION:'), (23, 'BlockEntityType$Builder.of:')],
    },
    COMPONENTS: {
        '<clinit>': [(14, 'String sculpture'), (24, 'Field SCULPTURE:')],
        'lambda$static$0': [(3, 'SculptureData.CODEC:'), (6, 'persistent:'),
                            (9, 'SculptureData.STREAM_CODEC:'), (12, 'networkSynchronized:')],
    },
    'block/SculptureStationBlock': {
        'getStateForPlacement': [(1, 'getHorizontalDirection:'), (14, 'SculptureZone.canPlaceStation:')],
        'newBlockEntity': [(6, 'SculptureStationBlockEntity."<init>":')],
        'useWithoutItem': [(33, 'SculptureStationBlockEntity.canUse:'), (72, 'openStationScreen:')],
        'onRemove': [(43, 'returnFamiliarsToOwner:'), (48, 'cancelJob:')],
        'lambda$getTicker$0': [(4, 'SculptureStationBlockEntity.tick:')],
    },
    STATION: {
        'getSculptureYaw': [(4, 'Direction.getOpposite:'), (7, 'Direction.toYRot:')],
        'getSculptureBasePos': [(5, 'getFront:'), (8, 'iconst_2'), (9, 'BlockPos.relative:')],
        'getWoodColor': [(13, 'String LayerColors'), (24, 'String LayerColors'), (46, 'int 16777215'), (50, 'int 10779212')],
        'canUse': [(1, 'Field ownerUUID:'), (12, 'Player.getUUID:'), (15, 'UUID.equals:')],
        'isInRange': [(8, 'Player.distanceToSqr:'), (11, 'double 64.0d'), (15, 'ifgt 22')],
        'isValidPhoto': [(1, 'ComponentRegistry.FAMILIAR_PHOTO:'), (35, 'FamiliarPhoto.entityType:'), (38, 'SculptureSizing.isSculptable:')],
        'assign': [(42, 'canUse:'), (56, 'isWorking:'), (79, 'FamiliarRoster.of:'),
                   (88, 'FamiliarRoster.getFamiliarData:'), (91, 'Role.matches:'),
                   (135, 'FamiliarManager.desummonSpecificFamiliar:'), (151, 'Level.dimension:'),
                   (158, 'FamiliarSavedData.moveToHouse:'), (169, 'FamiliarRoster.removeTamedFamiliar:'),
                   (188, 'FamiliarSavedData.moveToCarried:'), (197, 'Field ownerUUID:'),
                   (214, 'Field net/alshanex/alshanex_familiars/block/entity/SculptureStationBlockEntity$Worker.id:'),
                   (222, 'FamiliarSavedData.getHousedData:')],
        'showPhoto': [(18, 'isWorking:'), (29, 'Field ownerUUID:'), (58, 'Inventory.getItem:'),
                      (72, 'isValidPhoto:'), (115, 'Field shownPhoto:')],
        'startSculpt': [(20, 'canUse:'), (33, 'isWorking:'), (58, 'Worker.isAssigned:'),
                        (68, 'Worker.isAssigned:'), (90, 'ServerPlayer.getInventory:'),
                        (111, 'Inventory.getItem:'), (125, 'isValidPhoto:'),
                        (176, 'SculptureSizing.sanitize:'), (184, 'SculptureSizing.clamp:'),
                        (198, 'getWoodColor:'), (211, 'SculptureData."<init>":'),
                        (219, 'hasRoomFor:'), (249, 'Field job:'), (254, 'Field jobTicks:')],
        'hasRoomFor': [(12, 'getSculptureBasePos:'), (16, 'SculpturePlacement.requiredCells:'),
                       (19, 'SculpturePlacement.canPlace:')],
        'tick': [(1, 'Level.isClientSide:'), (13, 'Level.getGameTime:'), (16, 'long 100l'),
                 (26, 'validateAssignments:'), (58, 'cancelJob:'), (69, 'Field jobTicks:'),
                 (80, 'bipush 105'), (86, 'finishJob:')],
        'onLoad': [(19, 'SculptureStationIndex.add:'), (108, 'FamiliarSavedData.isHousedAt:'),
                   (122, 'FamiliarSavedData.getHousedData:'), (139, 'Worker.clear:')],
        'validateAssignments': [(76, 'FamiliarSavedData.isHousedAt:'), (84, 'Worker.clear:'),
                                (100, 'releaseClaimIfEmpty:')],
        'finishJob': [(17, 'Field shownPhoto:'), (21, 'getSculptureBasePos:'),
                      (31, 'SculpturePlacement.requiredCells:'), (34, 'SculpturePlacement.canPlace:'),
                      (47, 'getSculptureYaw:'), (50, 'SculpturePlacement.place:'),
                      (71, 'ItemRegistry.FAMILIAR_SCULPTURE:'), (85, 'DataComponentRegistry.SCULPTURE:'),
                      (97, 'ItemStack.set:'), (121, 'double 0.5d'), (131, 'Containers.dropItemStack:')],
        'saveAdditional': [(7, 'String Scale'), (24, 'SculptureData.CODEC:'),
                           (66, 'String JobTicks'), (83, 'FamiliarPhoto.CODEC:'),
                           (132, 'String Owner'), (150, 'String OwnerName'), (210, 'Worker.idTag:')],
        'loadAdditional': [(32, 'String Job'), (60, 'Codec.parse:'), (124, 'String JobTicks'),
                           (139, 'String ShownPhoto'), (167, 'Codec.parse:'), (199, 'String Owner'),
                           (307, 'CompoundTag.getUUID:')],
    },
    ROLE: {
        'entityType': [(7, 'EntityRegistry.DRUID_PET:'), (19, 'EntityRegistry.ILLUSIONIST_PET:')],
        'matches': [(5, 'String id'), (10, 'EntityType.byString:')],
        'lambda$matches$0': [(2, 'entityType:'), (5, 'if_acmpne 12')],
    },
    ACTIONS: {
        'stationFor': [(1, 'class net/minecraft/server/level/ServerPlayer'), (22, 'Level.isLoaded:'),
                       (35, 'Level.getBlockEntity:'), (61, 'SculptureStationBlockEntity.isInRange:'),
                       (71, 'SculptureStationBlockEntity.canUse:')],
    },
    ZONE: {
        'druidSide': [(1, 'Direction.getClockWise:')],
        'illusionistSide': [(1, 'Direction.getCounterClockWise:')],
        'reserved': [(4, 'bipush 31'), (21, 'if_icmpge 67'), (72, 'iconst_3'),
                     (81, 'iconst_1'), (90, 'iconst_3'), (99, 'BlockPos.relative:')],
        'canPlaceStation': [(3, 'findReservingStation:'), (13, 'reserved:'),
                            (54, 'BlockState.canBeReplaced:'), (75, 'findReservingStation:')],
        'onBlockPlaced': [(23, 'findReservingStation:'), (31, 'EntityPlaceEvent.setCanceled:')],
    },
    SIZING: {
        'isSculptable': [(10, 'Map.computeIfAbsent:')],
        'lambda$isSculptable$1': [(28, 'EntityType.create:'),
                                (33, f'class {LIB_PREFIX}entity/AbstractSpellCastingPet'), (43, 'Entity.discard:')],
        'sanitize': [(1, 'hitbox:'), (29, 'float 0.5f'), (36, 'float 4.0f'),
                     (43, 'clampFinite:'), (65, 'clampFinite:')],
        'minScale': [(0, 'float 0.5f'), (14, 'Math.max:')],
        'maxScale': [(0, 'float 3.0f'), (14, 'Math.min:'), (17, 'float 0.01f'), (19, 'Math.max:')],
        'clamp': [(1, 'maxScale:'), (6, 'minScale:'), (15, 'float 0.05f'),
                  (18, 'Math.round:'), (43, 'Mth.clamp:')],
    },
    PLACEMENT: {
        'requiredCells': [(6, 'SculptureData.width:'), (10, 'SculptureData.height:'),
                          (23, 'SculptureData.bodyWidth:'), (27, 'SculptureData.bodyHeight:'),
                          (33, 'Set.addAll:')],
        'canPlace': [(33, 'BlockState.canBeReplaced:')],
        'place': [(2, 'BlockRegistry.SCULPTURE:'), (17, 'Level.setBlock:'), (20, 'pop'),
                  (47, 'SculptureBlockEntity.setSculpture:'), (59, 'cells:'),
                  (106, 'SculptureFillerBlock.pointingTo:'), (110, 'Level.setBlock:'), (113, 'pop')],
    },
    DATA: {
        'width': [(1, 'Field baseWidth:'), (5, 'Field scale:'), (8, 'fmul')],
        'height': [(1, 'Field baseHeight:'), (5, 'Field scale:'), (8, 'fmul')],
        'bodyWidth': [(7, 'SculptureSizing.hitbox:'), (39, 'float 3.0f'), (41, 'Math.min:')],
        'bodyHeight': [(7, 'SculptureSizing.hitbox:'), (39, 'float 3.0f'), (41, 'Math.min:')],
        'lambda$static$0': [(4, 'String photo'), (22, 'String scale'), (40, 'String wood_color'),
                            (58, 'String base_width'), (80, 'String base_height')],
    },
    ITEM: {
        'useOn': [(219, 'SculpturePlacement.place:'), (249, 'Abilities.instabuild:'), (257, 'ItemStack.shrink:')],
    },
}
STATION_LIBRARY_METHODS = {
    'registry/ComponentRegistry': {
        '<clinit>': [(126, 'String familiar_photo')],
    },
    'item/camera/FamiliarPhoto': {
        'capture': [(22, 'AbstractSpellCastingPet.getLayerColor:'), (46, 'FamiliarCosmeticSlot.HAT:'),
                    (53, 'FamiliarCosmeticSlot.WEAPON:'), (98, 'ownerName:'),
                    (105, 'GameProfile.getName:'), (112, 'Level.getDayTime:'), (115, 'long 24000l')],
        'lambda$static$0': [(4, 'String entity'), (22, 'String appearance'), (40, 'String pose'), (61, 'String info')],
    },
    'item/camera/FamiliarPhoto$Info': {
        'lambda$static$0': [(4, 'String custom_name'), (22, 'String owner'),
                            (40, 'String photographer'), (58, 'String day')],
    },
    'item/camera/FamiliarPhoto$Appearance': {
        'lambda$static$0': [(9, 'String colors'), (27, 'String hat'), (48, 'String weapon')],
    },
}

BLOCK_ITEM = '()Lnet/minecraft/world/item/BlockItem;'
BLOCK = '()Lnet/minecraft/world/level/block/Block;'
BLOCK_ENTITY_TYPE = '()Lnet/minecraft/world/level/block/entity/BlockEntityType;'
BE_CTOR = '(Lnet/minecraft/core/BlockPos;Lnet/minecraft/world/level/block/state/BlockState;)V'
ITEM_TYPE = '()V'
STATION_PROVIDER_BINDINGS = {
    ITEMS: (
        ('<clinit>', '()V', 1247, 6, BASE + ITEMS, 'lambda$static$47', BLOCK_ITEM),
        ('<clinit>', '()V', 1264, 8, BASE + ITEM, '<init>', ITEM_TYPE),
        ('<clinit>', '()V', 1298, 6, BASE + ITEMS, 'lambda$static$48', BLOCK_ITEM),
    ),
    BLOCKS: tuple(('<clinit>', '()V', offset, 6, BASE + BLOCKS, factory, BLOCK)
                  for offset, factory in ((125, 'lambda$static$2'), (141, 'lambda$static$3'),
                                          (157, 'lambda$static$4'), (173, 'lambda$static$6'))),
    ENTITIES: tuple(('<clinit>', '()V', offset, 6, BASE + ENTITIES, factory, BLOCK_ENTITY_TYPE)
                    for offset, factory in ((112, 'lambda$static$6'), (128, 'lambda$static$7'),
                                            (144, 'lambda$static$8'))) + (
        ('lambda$static$6', BLOCK_ENTITY_TYPE, 0, 8, BASE + STATION, '<init>', BE_CTOR),
        ('lambda$static$7', BLOCK_ENTITY_TYPE, 0, 8, BASE + SCULPTURE, '<init>', BE_CTOR),
        ('lambda$static$8', BLOCK_ENTITY_TYPE, 0, 8, BASE + REROLL_STATION, '<init>', BE_CTOR),
    ),
    COMPONENTS: (
        ('<clinit>', '()V', 16, 6, BASE + COMPONENTS, 'lambda$static$0',
         '()Lnet/minecraft/core/component/DataComponentType;'),
    ),
}


REROLL_PROVIDER_METHODS = {
    REROLL_STATION: {
        'canUse': [(1, 'Field ownerUUID:'), (12, 'Player.getUUID:'), (15, 'UUID.equals:')],
        'isInRange': [(5, 'Vec3.atCenterOf:'), (8, 'Player.distanceToSqr:'), (11, 'double 64.0d')],
        'assignFamiliar': [(34, 'canUse:'), (48, 'FamiliarRoster.of:'), (54, 'FamiliarRoster.getFamiliarData:'),
                           (57, 'isArchmageSnapshot:'), (95, 'FamiliarManager.desummonSpecificFamiliar:'),
                           (118, 'FamiliarSavedData.moveToHouse:'), (128, 'FamiliarRoster.removeTamedFamiliar:'),
                           (146, 'FamiliarSavedData.moveToCarried:'), (155, 'Field ownerUUID:')],
        'tick': [(15, 'Level.isClientSide:'), (57, 'completeFlight:'), (64, 'long 100l'),
                 (74, 'validateAssignment:'), (255, 'bipush 20'), (261, 'tryFetch:'),
                 (278, 'bipush 40'), (284, 'rerollHeld:'), (305, 'bipush 20'), (311, 'startDelivery:')],
        'findStorages': [(16, 'bipush -3'), (20, 'iconst_3'), (24, 'bipush -3'), (30, 'iconst_3'),
                         (34, 'bipush -3'), (40, 'iconst_3'), (80, 'Level.isLoaded:'),
                         (94, 'BlockState.hasBlockEntity:'), (113, 'Capabilities$ItemHandler.BLOCK:'),
                         (119, 'Level.getCapability:'), (178, 'List.sort:')],
        'isInputCandidate': [(1, 'ArchmageRerollHelper.spellData:'), (15, 'ArchmageRerollHelper.canReroll:'),
                             (24, 'Field inputFilter:'), (28, 'SpellFilter.matches:'),
                             (37, 'Field outputFilter:'), (41, 'SpellFilter.matches:'),
                             (51, 'SpellData.getRarity:'), (57, 'baload')],
        'tryFetch': [(4, 'SpellFilter.isEmpty:'), (19, 'reachability:'), (38, 'findStorages:'),
                     (98, 'isInputCandidate:'), (111, 'iconst_1'), (113, 'IItemHandler.extractItem:'),
                     (143, 'bipush 20'), (145, 'ScrollFlight."<init>":')],
        'rerollHeld': [(32, 'SpellFilter.matches:'), (44, 'SpellData.getRarity:'), (54, 'ArchmageRerollHelper.reroll:'),
                       (59, 'ItemStack.isEmpty:'), (72, 'Field heldScroll:'), (82, 'Field rerollCount:'),
                       (114, 'SpellFilter.matches:'), (121, 'reachability:'), (148, 'startDelivery:')],
        'reachability': [(4, 'Level.getGameTime:'), (21, 'long 200l'), (33, 'ArchmageRerollHelper.reachableRarities:')],
        'startDelivery': [(40, 'iconst_1'), (41, 'ItemHandlerHelper.insertItemStacked:'),
                          (64, 'bipush 20'), (66, 'ScrollFlight."<init>":'),
                          (116, 'Phase.WAITING_FOR_SPACE:')],
        'completeFlight': [(16, 'depositOrDrop:'), (27, 'bipush 10'), (40, 'Field heldScroll:'),
                           (44, 'Phase.REROLLING:'), (57, 'Field rerollCount:')],
        'depositOrDrop': [(24, 'Level.isLoaded:'), (53, 'ItemHandlerHelper.insertItemStacked:'),
                          (65, 'findStorages:'), (101, 'ItemHandlerHelper.insertItemStacked:'),
                          (164, 'Containers.dropItemStack:')],
        'saveAdditional': [(14, 'String Owner'), (50, 'String AssignedFamiliar'), (61, 'String InputFilter'),
                           (76, 'String OutputFilter'), (109, 'ItemStack.save:'), (132, 'ScrollFlight.save:'),
                           (140, 'String Phase'), (155, 'String PhaseTicks'), (166, 'String Rerolls')],
        'loadAdditional': [(18, 'String Owner'), (112, 'SpellFilter.load:'), (126, 'SpellFilter.load:'),
                           (158, 'ItemStack.parseOptional:'), (215, 'byOrdinal:')],
        'onLoad': [(48, 'FamiliarSavedData.isHousedAt:'), (59, 'FamiliarSavedData.getHousedData:'),
                   (72, 'clearAssignment:')],
    },
    'util/reroll/RerollStationActions': {
        'stationFor': [(1, 'class net/minecraft/server/level/ServerPlayer'), (22, 'Level.isLoaded:'),
                       (35, 'Level.getBlockEntity:'), (61, 'ScrollRerollStationBlockEntity.isInRange:'),
                       (71, 'ScrollRerollStationBlockEntity.canUse:')],
    },
    'util/reroll/ScrollFlight': {
        'save': [(26, 'ItemStack.save:'), (34, 'String Inventory'), (47, 'String ToInventory'),
                 (57, 'String Ticks'), (67, 'String Total')],
        'load': [(25, 'ItemStack.parseOptional:'), (39, 'String Inventory'), (52, 'String ToInventory')],
    },
    'util/reroll/SpellFilter': {
        'matches': [],
        'setMinLevel': [(3, 'bipush 100'), (5, 'Mth.clamp:')],
        'setMaxLevel': [(3, 'bipush 100'), (5, 'Mth.clamp:')],
    },
    'util/reroll/ArchmageRerollHelper': {
        'spellData': [(11, f'class {IRON_PREFIX}item/Scroll'), (20, 'ISpellContainer.get:'),
                      (31, 'iconst_0'), (32, 'ISpellContainer.getSpellAtIndex:')],
        'canReroll': [(10, 'Field net/alshanex/alshanex_familiars/util/AlshanexFamiliarsTags.ARCHMAGE_CANNOT_REROLL:'),
                      (13, 'HelperMethods.isSpellInTag:')],
        'creatableSpells': [(0, 'SpellRegistry.getEnabledSpells:'), (13, 'Stream.filter:'), (23, 'Stream.filter:')],
        'lambda$creatableSpells$0': [(1, 'SpellRegistry.none:')],
        'lambda$creatableSpells$1': [(1, 'AlshanexFamiliarsTags.STATION_ONLY_ROLL:'), (7, 'ifne 34'),
                                    (11, 'AbstractSpell.allowCrafting:'), (18, 'AbstractSpell.allowLooting:'),
                                    (25, 'AlshanexFamiliarsTags.ARCHMAGE_CANNOT_CREATE:')],
        'supports': [(1, 'AbstractSpell.getMinRarity:'), (12, 'AbstractSpell.getMaxRarity:')],
        'reroll': [(7, 'SpellRarity.LEGENDARY:'), (14, 'bipush 100'), (16, 'RandomSource.nextInt:'),
                   (21, 'iconst_5'), (22, 'if_icmpge 76'), (79, 'creatableSpells:'),
                   (116, 'ItemStack.EMPTY:'), (130, 'RandomSource.nextInt:'),
                   (168, 'AbstractSpell.getMinLevelForRarity:'), (173, 'ISpellContainer.createScrollContainer:')],
        'lambda$reroll$2': [(2, 'supports:')],
    },
}

REROLL_PROVIDER_OVERLOADS = {
    'util/reroll/SpellFilter': {
        ('matches', '(Lio/redspace/ironsspellbooks/api/spells/AbstractSpell;ILio/redspace/ironsspellbooks/api/spells/SpellRarity;)Z'):
            [(17, 'AbstractSpell.getSchoolType:'), (44, 'Field rarities:'),
             (57, 'Field minLevel:'), (74, 'Field maxLevel:'),
             (107, 'AbstractSpell.getSpellResource:'), (134, 'isInAnyTag:')],
    },
}

REROLL_HELPER = 'util/reroll/ArchmageRerollHelper'
SPELL = 'Lio/redspace/ironsspellbooks/api/spells/AbstractSpell;'
RARITY = 'Lio/redspace/ironsspellbooks/api/spells/SpellRarity;'
REROLL_SELECTION_RESOURCES = tuple(
    'data/alshanex_familiars/tags/irons_spellbooks/spells/' + name + '.json'
    for name in ('archmage_cannot_create', 'archmage_cannot_reroll', 'station_only_roll')
)
REROLL_SELECTION_BINDINGS = {
    REROLL_HELPER: (
        ('creatableSpells', '()Ljava/util/List;', 8, 6, BASE + REROLL_HELPER, 'lambda$creatableSpells$0', f'({SPELL})Z'),
        ('creatableSpells', '()Ljava/util/List;', 18, 6, BASE + REROLL_HELPER, 'lambda$creatableSpells$1', f'({SPELL})Z'),
        ('reroll', f'({RARITY}Lnet/minecraft/util/RandomSource;)Lnet/minecraft/world/item/ItemStack;', 89, 6,
         BASE + REROLL_HELPER, 'lambda$reroll$2', f'({RARITY}{SPELL})Z'),
    ),
}

def check_station_recipes(jar):
    with zipfile.ZipFile(jar) as archive:
        for name, facts in STATION_OUTPUTS.items():
            path = f'{PREFIX}{name}.json'
            raw = archive.read(path)
            expected_recipe = {
                'type': 'alshanex_familiars:ritual_recipe',
                'central_item': {'item': facts['center']},
                'inputs': [{'ingredient': {'item': item}, 'count': 1, 'consume': consume}
                           for item, consume in facts['inputs']],
                'result': {'id': facts['id']},
                'particle_type': 'minecraft:wax_on',
            }
            require(digest(raw) == facts['sha256'] and json.loads(raw, object_pairs_hook=unique_pairs) == expected_recipe,
                    'station recipe drift: ' + name)


def prior_reroll_evidence(alshanex, familiarslib, provider_identity, library_identity):
    source = INVENTORY_SEAL.with_name('EXACT-5.1-ICE-CHAMBER.json')
    raw = source.read_bytes()
    prior = json.loads(raw, object_pairs_hook=unique_pairs)
    checks = {
        'alshanex': (alshanex, provider_identity, (BASE + 'util/reroll/ArchmageRerollHelper', BASE + REROLL_STATION)),
        'familiarslib': (familiarslib, library_identity, (LIB_PREFIX + 'util/HelperMethods',)),
    }
    classes = {}
    for group, (jar, identity, owners) in checks.items():
        require(prior[group]['publisher_artifact'] == identity, 'prior station uses a different publisher: ' + group)
        with zipfile.ZipFile(jar) as archive:
            for owner in owners:
                checksum = digest(archive.read(owner + '.class'))
                require(checksum == prior[group]['classes'][owner]['class_sha256'], 'prior station class drift: ' + owner)
                classes[owner] = checksum
    return {'source': source.name, 'source_sha256': digest(raw), 'class_sha256': classes}


def audit_ritual_stations(alshanex, familiarslib, javap):
    provider = audit_jar(alshanex, PUBLISHER, javap, BASE,
                         STATION_PROVIDER_METHODS | REROLL_PROVIDER_METHODS,
                         STATION_RESOURCES + REROLL_SELECTION_RESOURCES)
    library = audit_jar(familiarslib, LIBRARY, javap, LIB_PREFIX, STATION_LIBRARY_METHODS)
    check_station_recipes(alshanex)
    return {
        'alshanex': provider,
        'familiarslib': library,
        'provider_bytecode': scoped_bytecode(alshanex, javap, BASE,
                                             REROLL_PROVIDER_OVERLOADS, STATION_PROVIDER_BINDINGS | REROLL_SELECTION_BINDINGS),
        'shared_reroll_evidence': prior_reroll_evidence(alshanex, familiarslib, provider['publisher_artifact'],
                                                        library['publisher_artifact']),
    }
