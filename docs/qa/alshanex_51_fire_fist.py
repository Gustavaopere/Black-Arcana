#!/usr/bin/env python3
"""Check Fire Fist and the bounded spell and ritual inventory in publisher 5.1."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import subprocess
import zipfile

from alexscaves_1010_action_contract_audit import parse_javap
from alexscaves_1010_armor_material_audit import ClassReader, canonical, digest, require, unique_pairs
from alshanex_403_archmage_ritual_contract import BASE, inspect_class, verify_artifact
from alshanex_403_exact_ritual_spell_abi import PREFIX, RITUALS as HISTORICAL_RITUALS, RITUAL_TYPE, SPELLS
from alshanex_403_end_mayhem import IRON_PREFIX, LIB_PREFIX, audit_jar

SEAL = (Path(__file__).resolve().parents[2] / 'wiki/modpack-catalog/providers/✅-alshanex-familiars'
        / 'EXACT-5.1-FIRE-FIST.json')
PUBLISHER = (27068800, '063a3422929d55ff2d96f5a3b4822ef3d933ac8e',
             '5044b0c905e73d3c986e395fa0e8c68eff509b4aba6e735c9639bb42d55d86d2')
IRONS = (13900016, '6a3758ab1861176cebe5fb0b3b536a0b3f678213',
         'c4db1ace9dc8b7440e53186c1f481d967af23a936abbcca372f6317cd354f9fd')
LIBRARY = (817995, '01bc16e87f101c609e00c62d232470eb6eea1443',
           '473ea6eafbdaa70b56c323667d055d6960cea3336deadf15df8d47e71d6ae10d')
NEW_RITUALS = (
    'dragon_warrior_shard', 'duplicate_identity_vessel', 'familiar_egg', 'identity_vessel',
    'necromancer_shard', 'scorcher_shard', 'scroll_reroll_station', 'sculpture_workstation',
)
SPELL = 'spells/HikenSpell'
PROJECTILE = 'entity/misc/HikenEntity'
REGISTRY = 'registry/PetSpellRegistry'
HISTORICAL_CLASS_DIGESTS = {
    SPELL: '9cf3d3dbc642cd4428858dfe931e012088b4bf93acdf3048ad967c6e52f8b168',
    PROJECTILE: '318c94629a5520cb48157065b0c5ab97e08ca2e9878cb6bde40652c32074d143',
}

PROVIDER_METHODS = {
    SPELL: {
        '<init>': [(11, 'String fire_fist'), (27, 'SpellRarity.RARE:'), (33, 'SchoolRegistry.FIRE_RESOURCE:'),
                   (39, 'iconst_5'), (43, 'double 20.0d'), (56, 'bipush 15'),
                   (62, 'iconst_1'), (67, 'iconst_1'), (72, 'bipush 10'), (78, 'bipush 60')],
        'getCastType': [(0, 'CastType.LONG:')],
        'getUniqueInfo': [(11, 'getDamage:'), (14, 'float 3.0f')],
        'allowCrafting': [(0, 'iconst_0')], 'allowLooting': [(0, 'iconst_0')],
        'getCastStartSound': [], 'getCastFinishSound': [], 'getCastStartAnimation': [], 'getCastFinishAnimation': [],
        'onCast': [(17, 'iconst_3'), (39, 'Vec3.normalize:'), (73, 'float 3.0f'),
                   (76, 'HikenEntity.setDamage:'), (88, 'HikenEntity.setExplosionRadius:'),
                   (142, 'HikenEntity.shoot:'), (147, 'HikenEntity.setInfinitePiercing:'),
                   (153, 'Level.addFreshEntity:'), (156, 'pop'), (171, 'AbstractSpell.onCast:')],
        'getDamage': [(0, 'float 5.0f'), (7, 'getSpellPower:')],
        'getRadius': [(0, 'iconst_2'), (4, 'getSpellPower:'), (7, 'f2i')],
    },
    PROJECTILE: {
        '<init>': [], 'getSpeed': [(0, 'float 1.15f')], 'getImpactSound': [],
        'impactParticles': [], 'trailParticles': [], 'createParticleSphere': [],
        'tick': [(1, 'AbstractMagicProjectile.tick:'), (5, 'createParticleSphere:')],
        'onHit': [(4, 'Level.isClientSide:'), (36, 'ServerConfigs.SPELL_GREIFING:'),
                  (76, 'AbstractSpell.getDamageSource:'), (97, 'fdiv'),
                  (99, 'Explosion$BlockInteraction.DESTROY:'), (138, 'ExplosionEvent$Start.isCanceled:'),
                  (145, 'Explosion.explode:'), (150, 'Explosion.finalizeExplosion:'),
                  (157, 'ifnull 357'), (173, 'AABB.inflate:'), (261, 'LivingEntity.hurt:'),
                  (264, 'pop'), (303, 'sipush 200'), (306, 'LivingEntity.setRemainingFireTicks:'),
                  (344, 'getExplosionRadius:'), (403, 'discard:'), (432, 'AABB.inflate:'),
                  (481, 'Entity.isAlliedTo:'), (520, 'LivingEntity.hurt:'), (523, 'pop'),
                  (562, 'sipush 200'), (565, 'LivingEntity.setRemainingFireTicks:')],
    },
    REGISTRY: {
        '<clinit>': [(63, 'class ' + BASE + SPELL), (70, 'registerSpell:'), (73, 'Field HIKEN:')],
        'registerSpell': [(4, 'AbstractSpell.getSpellName:'), (13, 'DeferredRegister.register:')],
    },
    'registry/EntityRegistry': {
        '<clinit>': [(411, 'String hiken'), (413, 'InvokeDynamic #50:get:'), (421, 'Field HIKEN_ENTITY:')],
        'lambda$static$24': [(11, 'fconst_2'), (12, 'fconst_2'), (13, 'EntityType$Builder.sized:'),
                             (16, 'iconst_4'), (17, 'EntityType$Builder.clientTrackingRange:')],
    },
    'entity/ScorcherPetEntity': {
        'registerGoals': [(6, 'initializeAttackGoal:')],
        'createAttackGoal': [(56, 'PetSpellRegistry.HIKEN:'), (67, 'sipush 400'), (70, 'sipush 500'),
                             (74, 'f2i'), (76, 'f2i'), (77, 'WizardAttackGoal.setSingleUseSpell:')],
        'getCompendiumSpells': [(77, 'PetSpellRegistry.HIKEN:')],
    },
}
IRON_METHODS = {
    'api/spells/AbstractSpell': {name: [] for name in (
        'getSpellPower', 'getManaCost', 'getSpellCooldown', 'getEffectiveCastTime',
        'attemptInitiateCast', 'canBeCastedBy', 'castSpell', 'getDamageSource', 'getSchoolType',
    )},
    'api/registry/SchoolRegistry': {'<clinit>': [(142, 'ISSDamageTypes.FIRE_MAGIC:')]},
    'damage/SpellDamageSource': {'<init>': [], 'source': []},
    'entity/spells/AbstractMagicProjectile': {
        'tick': [(24, 'sipush 300'), (31, 'discard:')],
        'shoot': [], 'canHitEntity': [], 'handleHitDetection': [], 'raycastForEntitiesAlongPath': [],
        'checkDespawn': [], 'collidesWithBlocks': [], 'getExplosionRadius': [], 'setExplosionRadius': [],
        'getDamage': [], 'setDamage': [], 'setInfinitePiercing': [], 'onAntiMagic': [], 'shouldBeSaved': [],
    },
    'entity/mobs/goals/WizardAttackGoal': {
        'setSingleUseSpell': [(11, 'RandomSource.nextIntBetweenInclusive:'), (16, 'singleUseDelay:'),
                              (27, 'RandomSource.nextIntBetweenInclusive:'), (32, 'singleUseLevel:')],
        'doSpellAction': [], 'tick': [], 'handleAttackLogic': [],
    },
    'entity/mobs/abstract_spell_casting_mob/AbstractSpellCastingMob': {'initiateCastSpell': []},
    'api/spells/SpellData': {'<init>': [], 'getLevel': []},
}
LIB_METHODS = {
    'entity/AbstractSpellCastingPet': {
        'getOriginalQualityValues': [(5, 'float 0.1f'), (11, 'float 0.3f')],
        'getTrinketQualityValues': [(5, 'float 0.4f'), (11, 'float 0.6f')],
        'initializeAttackGoal': [], 'updateGoalSafely': [],
    },
}


def read_recipe(archive, path):
    raw = archive.read(path)
    data = json.loads(raw, object_pairs_hook=unique_pairs)
    require(data['type'] == RITUAL_TYPE, 'unexpected ritual recipe type: ' + path)
    require(len(data['inputs']) == 4, 'unexpected ingredient count: ' + path)
    facts = []
    for item in data['inputs']:
        require(type(item['count']) is int and item['count'] > 0 and type(item['consume']) is bool,
                'ambiguous count or consumption: ' + path)
        facts.append({'ingredient': item['ingredient']['item'], 'count': item['count'], 'consume': item['consume']})
    result = data['result']
    return {
        'path': path, 'resource_sha256': digest(raw), 'type': data['type'],
        'central_item': data['central_item']['item'], 'peripheral_inputs': facts,
        'result_item': result['id'], 'result_count_declared': result.get('count'),
        'familiar_type_declared': result.get('components', {}).get('familiarslib:familiar_type'),
        'particle': data.get('particle_type'),
    }


def inventory(archive, jar, javap):
    paths = set(archive.namelist())
    rituals = sorted(p for p in paths if p.startswith(PREFIX) and p.endswith('.json'))
    names = [path[len(PREFIX):-5] for path in rituals]
    require(names == sorted((*HISTORICAL_RITUALS, *NEW_RITUALS)), 'publisher ritual roster drift')
    recipes = {name: read_recipe(archive, path) for name, path in zip(names, rituals, strict=True)}
    registry = BASE + REGISTRY
    result = subprocess.run([javap, '-p', '-c', '-s', '-classpath', str(jar), registry.replace('/', '.')],
                            capture_output=True, text=True, check=True, timeout=60)
    body = parse_javap(result.stdout, registry)[('<clinit>', '()V')]
    calls = [symbol for op, _, symbol in body.values() if op == 'invokestatic' and 'registerSpell:' in symbol]
    spell_owners = {symbol.removeprefix('class ') for op, _, symbol in body.values() if op == 'new'
                    and symbol.startswith('class ' + BASE + 'spells/')}
    require(len(calls) == len(SPELLS) and spell_owners == {BASE + 'spells/' + cls for cls in SPELLS.values()}
            and not any(op.startswith(('if', 'goto')) for op, _, _ in body.values()), 'spell registry roster drift')
    language = json.loads(archive.read('assets/alshanex_familiars/lang/en_us.json'), object_pairs_hook=unique_pairs)
    spells = {}
    for name, cls in SPELLS.items():
        owner = BASE + 'spells/' + cls
        raw = archive.read(owner + '.class')
        class_file = ClassReader(raw)
        has_id = any(entry and entry[0] == 8 and class_file.resolve(entry[1]) == name
                     for entry in class_file.pool)
        require(has_id and 'spell.alshanex_familiars.' + name in language,
                'spell resource ID drift: ' + name)
        spells['alshanex_familiars:' + name] = {'class': owner, 'class_sha256': digest(raw)}
    return {'own_spell_ids': spells, 'typed_ritual_recipes': recipes, 'new_ritual_paths': list(NEW_RITUALS)}


def audit(alshanex, irons, familiarslib, javap):
    publisher = verify_artifact(alshanex, PUBLISHER)
    with zipfile.ZipFile(alshanex) as archive:
        require(len(archive.namelist()) == len(set(archive.namelist())), 'duplicate publisher ZIP entry')
        roster = inventory(archive, alshanex, javap)
        classes = {
            owner: inspect_class(archive, alshanex, javap, BASE + owner, set(methods), methods)
            for owner, methods in PROVIDER_METHODS.items()
        }
    for owner, sha256 in HISTORICAL_CLASS_DIGESTS.items():
        require(classes[owner]['class_sha256'] == sha256, 'historical class parity drift: ' + owner)
    return {
        'schema_version': 1, 'artifact_version': '5.1', 'artifact_identity': 'EXACT_PUBLISHER_ONLY',
        'installed_artifact_identity': 'NOT_VERIFIED', 'claim_scope': 'STATIC_TECHNICAL_CATALOG_ONLY',
        'mutating_hook': 'NOT_VERIFIED', 'physical_qa': 'NOT_TESTED', 'perk_certification': 'NOT_CERTIFIED',
        'mutation': 'NO_MUTATION', 'provider_universe_closed': False,
        'publisher_artifact': publisher, 'publisher_roster': roster, 'provider_classes': classes,
        'matched_historical_4_0_3_classes': HISTORICAL_CLASS_DIGESTS,
        'irons_3_16_4': audit_jar(irons, IRONS, javap, IRON_PREFIX, IRON_METHODS, (
            'data/irons_spellbooks/damage_type/fire_magic.json',)),
        'familiarslib_2_1': audit_jar(familiarslib, LIBRARY, javap, LIB_PREFIX, LIB_METHODS),
    }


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
    evidence = canonical(audit(args.alshanex, args.irons, args.familiarslib, args.javap))
    if args.verify:
        require(evidence == SEAL.read_text(encoding='utf-8'), 'Alshanex 5.1 Fire Fist seal drift')
    else:
        args.output.write_text(evidence, encoding='utf-8')
    print('PASS: exact Fire Fist 5.1, seven spell registrations and 19 ritual recipes')


if __name__ == '__main__':
    main()
