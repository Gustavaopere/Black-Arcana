"""Exact publisher evidence for the Necromancer, Scorcher and Summoner typed eggs."""

from __future__ import annotations

import json
import zipfile

from alexscaves_1010_armor_material_audit import digest, require, unique_pairs
from alshanex_403_archmage_ritual_contract import BASE
from alshanex_403_end_mayhem import IRON_PREFIX, audit_jar
from alshanex_51_fire_fist import IRONS, PREFIX, PUBLISHER, SEAL as INVENTORY_SEAL
from alshanex_51_megido import scoped_bytecode

REGISTRY = 'registry/EntityRegistry'
NECROMANCER = 'entity/NecromancerPetEntity'
SCORCHER = 'entity/ScorcherPetEntity'
SUMMONER = 'entity/SummonerPetEntity'
ENTITY_TYPE = 'Lnet/minecraft/world/entity/EntityType;'
LEVEL = 'Lnet/minecraft/world/level/Level;'
CONSTRUCTOR = f'({ENTITY_TYPE}{LEVEL})V'
EGG_ITEM = 'familiarslib:familiar_egg'
LOCALE = 'assets/alshanex_familiars/lang/en_us.json'

# Registry instruction positions and factory lambdas in the fixed publisher.
EGG_REGISTRATIONS = {
    'summoner': (46, 2, SUMMONER),
    'necromancer': (62, 3, NECROMANCER),
    'scorcher': (126, 7, SCORCHER),
}

LAST_EGG_RECIPES = {
    'necromancer_shard': {
        'sha256': '17bdf224069c34b2715f98dbe28b829575da8938621ce40b76e3dae643809595',
        'type': 'alshanex_familiars:necromancer_pet',
        'inputs': ('irons_spellbooks:blood_vial', 'alshanex_familiars:pet_soul',
                   'irons_spellbooks:blood_rune', 'minecraft:wither_skeleton_skull'),
        'particle': 'irons_spellbooks:blood',
    },
    'scorcher_shard': {
        'sha256': '1815c39336455e05f4ce85c055bcee8d058a4263cd2a4e163cc3cbf2533cd78d',
        'type': 'alshanex_familiars:scorcher_pet',
        'inputs': ('irons_spellbooks:cinder_essence', 'alshanex_familiars:pet_soul',
                   'irons_spellbooks:fire_rune', 'minecraft:blaze_powder'),
        'particle': 'irons_spellbooks:embers',
    },
    'summoner_shard': {
        'sha256': '09b2f0fdcfabd4e41f0c8e564d78622b3c949d7036db7a85f16aee82b87dcb5b',
        'type': 'alshanex_familiars:summoner_pet',
        'inputs': ('irons_spellbooks:ruined_book', 'alshanex_familiars:pet_soul',
                   'irons_spellbooks:eldritch_manuscript', 'minecraft:sculk_catalyst'),
        'particle': 'minecraft:sculk_charge_pop',
    },
}

ADDITIONAL_TYPED_EGGS = {name: facts['type'] for name, facts in LAST_EGG_RECIPES.items()}

LAST_EGG_TAGS = tuple(
    f'data/alshanex_familiars/tags/irons_spellbooks/spells/{name}/{role}.json'
    for name in EGG_REGISTRATIONS for role in ('attack', 'defense', 'movement', 'support')
)

LAST_EGG_IRONS_RESOURCES = (
    'assets/irons_spellbooks/particles/embers.json',
    'assets/irons_spellbooks/particles/blood.json',
)

EGG_REGISTRY_METHODS = {'<clinit>': []}
EGG_REGISTRY_BINDINGS = []
for entity, (site, lambda_index, java_class) in EGG_REGISTRATIONS.items():
    factory = f'lambda$static${lambda_index}'
    EGG_REGISTRY_METHODS['<clinit>'].extend((
        (site, f'String {entity}_pet'),
        (site + 7, 'DeferredRegister.register:'),
        (site + 10, f'Field {entity.upper()}_PET:'),
    ))
    EGG_REGISTRY_METHODS[factory] = [
        (5, 'MobCategory.MONSTER:'), (8, 'EntityType$Builder.of:'),
        (11, 'fconst_1'), (12, 'fconst_1'), (13, 'EntityType$Builder.sized:'),
        (16, 'bipush 64'), (18, 'EntityType$Builder.clientTrackingRange:'),
        (27, f'String {entity}_pet'), (35, 'EntityType$Builder.build:'),
    ]
    EGG_REGISTRY_BINDINGS.extend((
        ('<clinit>', '()V', site + 2, 6, BASE + REGISTRY, factory, f'(){ENTITY_TYPE}'),
        (factory, f'(){ENTITY_TYPE}', 0, 8, BASE + java_class, '<init>', CONSTRUCTOR),
    ))

BASE_ATTRIBUTE_ANCHORS = [
    (3, 'Attributes.ATTACK_DAMAGE:'), (6, 'double 3.0d'),
    (12, 'Attributes.ATTACK_KNOCKBACK:'), (15, 'dconst_0'),
    (19, 'Attributes.MAX_HEALTH:'), (28, 'Attributes.FOLLOW_RANGE:'),
    (31, 'double 24.0d'),
]

LAST_EGG_PROVIDER_METHODS = {
    REGISTRY: EGG_REGISTRY_METHODS,
    'setup/CommonSetup': {
        'onAttributeCreate': [
            (39, 'EntityRegistry.SUMMONER_PET:'), (48, 'SummonerPetEntity.prepareAttributes:'),
            (54, 'EntityAttributeCreationEvent.put:'),
            (58, 'EntityRegistry.NECROMANCER_PET:'), (67, 'NecromancerPetEntity.prepareAttributes:'),
            (73, 'EntityAttributeCreationEvent.put:'),
            (134, 'EntityRegistry.SCORCHER_PET:'), (143, 'ScorcherPetEntity.prepareAttributes:'),
            (149, 'EntityAttributeCreationEvent.put:'),
        ],
    },
    NECROMANCER: {
        '<init>': [(3, 'AbstractTerrestrianSpellCastingPet."<init>":')],
        'prepareAttributes': sorted(BASE_ATTRIBUTE_ANCHORS + [
            (22, 'double 30.0d'), (37, 'Attributes.MOVEMENT_SPEED:'), (40, 'double 0.2d'),
        ]),
        'getPreferredPowerAttribute': [(0, 'AttributeRegistry.BLOOD_SPELL_POWER:')],
        'createAttackGoal': [
            (0, 'NECROMANCER_ATTACK_SPELLS:'), (7, 'NECROMANCER_DEFENSE_SPELLS:'),
            (15, 'NECROMANCER_MOVEMENT_SPELLS:'), (23, 'NECROMANCER_SUPPORT_SPELLS:'),
            (51, 'WizardAttackGoal.setSpells:'), (54, 'SpellRegistry.RAISE_DEAD_SPELL:'),
            (65, 'sipush 2000'), (68, 'sipush 3000'), (71, 'iconst_1'), (72, 'iconst_4'),
            (73, 'WizardAttackGoal.setSingleUseSpell:'),
        ],
    },
    SCORCHER: {
        '<init>': [(3, 'AbstractTerrestrianSpellCastingPet."<init>":')],
        'prepareAttributes': sorted(BASE_ATTRIBUTE_ANCHORS + [
            (22, 'double 40.0d'), (37, 'Attributes.MOVEMENT_SPEED:'), (40, 'double 0.25d'),
        ]),
        'getPreferredPowerAttribute': [(0, 'AttributeRegistry.FIRE_SPELL_POWER:')],
        'createAttackGoal': [
            (0, 'SCORCHER_ATTACK_SPELLS:'), (7, 'SCORCHER_DEFENSE_SPELLS:'),
            (15, 'SCORCHER_MOVEMENT_SPELLS:'), (23, 'SCORCHER_SUPPORT_SPELLS:'),
            (53, 'WizardAttackGoal.setSpells:'), (56, 'PetSpellRegistry.HIKEN:'),
            (67, 'sipush 400'), (70, 'sipush 500'),
            (73, 'fload_1'), (74, 'f2i'), (75, 'fload_2'), (76, 'f2i'),
            (77, 'WizardAttackGoal.setSingleUseSpell:'),
        ],
    },
    SUMMONER: {
        '<init>': [(3, 'AbstractFlyingSpellCastingPet."<init>":')],
        'prepareAttributes': sorted(BASE_ATTRIBUTE_ANCHORS + [
            (22, 'double 20.0d'), (37, 'Attributes.FLYING_SPEED:'),
            (40, 'double 0.10000000149011612d'), (46, 'Attributes.MOVEMENT_SPEED:'), (49, 'double 0.25d'),
        ]),
        'getPreferredPowerAttribute': [(0, 'AttributeRegistry.ELDRITCH_SPELL_POWER:')],
        'createAttackGoal': [
            (0, 'SUMMONER_ATTACK_SPELLS:'), (7, 'SUMMONER_DEFENSE_SPELLS:'),
            (15, 'SUMMONER_MOVEMENT_SPELLS:'), (23, 'SUMMONER_SUPPORT_SPELLS:'),
            (70, 'WizardAttackGoal.setSpells:'), (73, 'PetSpellRegistry.SUMMON_SHADOW:'),
            (84, 'sipush 200'), (87, 'sipush 400'), (90, 'iconst_1'), (91, 'iconst_4'),
            (92, 'WizardAttackGoal.setSingleUseSpell:'),
        ],
    },
}

LAST_EGG_PROVIDER_BINDINGS = {REGISTRY: tuple(EGG_REGISTRY_BINDINGS)}


def typed_egg_recipe_resources(jar):
    historical = INVENTORY_SEAL.with_name('EXACT-4.0.3-REMAINING-RITUALS.json')
    history = json.loads(historical.read_bytes(), object_pairs_hook=unique_pairs)['additional_ritual_recipes']
    hashes = {}
    with zipfile.ZipFile(jar) as archive:
        for name, facts in LAST_EGG_RECIPES.items():
            resource = f'{PREFIX}{name}.json'
            raw = archive.read(resource)
            expected = {
                'type': 'alshanex_familiars:ritual_recipe',
                'central_item': {'item': 'minecraft:sniffer_egg'},
                'inputs': [{'ingredient': {'item': item}, 'count': 1, 'consume': True} for item in facts['inputs']],
                'result': {'id': EGG_ITEM, 'components': {'familiarslib:familiar_type': facts['type']}},
                'particle_type': facts['particle'],
            }
            checksum = digest(raw)
            require(checksum == facts['sha256'] and json.loads(raw, object_pairs_hook=unique_pairs) == expected,
                    'typed egg recipe drift: ' + name)
            hashes[name] = checksum
    require(history['summoner_shard']['resource_sha256']
            == 'ca75dd95ebc2c96bf71ee9fcb99177816fd790c7ba6ae7e27d7bb54c6ca30445', 'historical Summoner recipe drift')
    return {'recipe_sha256': hashes, 'historical_seal': historical.name,
            'historical_summoner_recipe_sha256': history['summoner_shard']['resource_sha256']}


def audit_additional_eggs(alshanex, irons, javap):
    # The shared altar seal already covers the typed egg and FamiliarsLib hatching.
    return {
        'alshanex': audit_jar(alshanex, PUBLISHER, javap, BASE, LAST_EGG_PROVIDER_METHODS, (*LAST_EGG_TAGS, LOCALE)),
        'irons': audit_jar(irons, IRONS, javap, IRON_PREFIX, {}, LAST_EGG_IRONS_RESOURCES),
        'provider_bytecode': scoped_bytecode(alshanex, javap, BASE, {}, LAST_EGG_PROVIDER_BINDINGS),
        'recipe_resources': typed_egg_recipe_resources(alshanex),
    }
