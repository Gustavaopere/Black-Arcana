#!/usr/bin/env python3
"""Reproduce the bounded End Mayhem comparison across two publisher stacks."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import subprocess
import zipfile

from alexscaves_1010_action_contract_audit import parse_javap
from alexscaves_1010_armor_material_audit import ClassReader, canonical, digest, require, unique_pairs
from alshanex_403_archmage_ritual_contract import BASE, LIBRARY as OLD_LIBRARY, PROVIDER, inspect_class, verify_artifact
from alshanex_403_end_mayhem import EFFECT, IRONS as OLD_IRONS, LIB_METHODS, LIB_PREFIX, SEAL as HISTORICAL_SEAL
from alshanex_51_fire_fist import IRONS, LIBRARY, PUBLISHER

SEAL = HISTORICAL_SEAL.with_name('EXACT-5.1-END-MAYHEM.json')
HISTORICAL_SHA256 = 'bff14f6a648ee5bff0cfedade49769fdf4ac65c6429ae0d5b7aac33a2789b623'
DRAGON = BASE + 'entity/DragonWarriorPetEntity'
PET = LIB_PREFIX + 'entity/AbstractSpellCastingPet'
COMPENDIUM = LIB_PREFIX + 'compendium/FamiliarCompendium'
REGISTRIES = {BASE + 'registry/PetSpellRegistry', BASE + 'registry/EffectRegistry'}
MAYHEM_CLASSES = {BASE + 'spells/EndMayhemSpell', BASE + EFFECT}
METHODS_TO_COMPARE = {
    DRAGON: {'registerGoals', 'createAttackGoal'},
    PET: {*LIB_METHODS['entity/AbstractSpellCastingPet'], 'updateAttackGoal'},
}
SCHOOL_RESOURCES = (
    'data/irons_spellbooks/tags/damage_type/ender_magic.json',
    'data/neoforge/tags/damage_type/is_magic.json',
)
DRAGON_TAGS = tuple(
    'data/alshanex_familiars/tags/irons_spellbooks/spells/dragon_warrior/' + name + '.json'
    for name in ('attack', 'defense', 'movement', 'support')
)
CP_OPERAND = re.compile(r'#(\d+)(?:,\s*(-?\d+))?')
EFFECT_SIGNATURE = '(Lnet/minecraft/world/entity/LivingEntity;I)Z'
PREDICATE_SIGNATURE = '(Lnet/minecraft/world/entity/LivingEntity;Lnet/minecraft/world/entity/LivingEntity;)Z'


def disassemble(java, jar, owner):
    output = subprocess.run(
        [java, '-p', '-c', '-s', '-classpath', str(jar), owner.replace('/', '.')],
        capture_output=True, text=True, check=True, timeout=60,
    )
    return parse_javap(output.stdout, owner)


def normalize_method(owner, reader, method, body):
    require(bool(body) and 'code_sha256' in method, 'missing method code: ' + owner)
    instructions = []
    for offset, (opcode, operand, _) in body.items():
        require(opcode not in {'lookupswitch', 'tableswitch'},
                'unhandled scoped control flow: ' + owner)
        constant = CP_OPERAND.fullmatch(operand)
        if constant:
            index, extra = constant.groups()
            number = int(index)
            value = reader.resolve(number)
            tag = reader.pool[number][0]
            require(tag != 17, 'unhandled dynamic constant in compared method: ' + owner)
            if tag == 18:
                _, bootstrap_index, signature = value
                bootstrap = reader.attributes['bootstrap_methods'][bootstrap_index]
                require(opcode == 'invokedynamic' and not any(
                    isinstance(arg, list) and arg[0] in {17, 18} for arg in bootstrap['arguments']),
                    'unhandled dynamic bootstrap: ' + owner)
                value = [signature, bootstrap]
            operand = [tag, value, int(extra) if extra is not None else None]
        else:
            require('#' not in operand, 'unexpected disassembly operand: ' + operand)
        instructions.append([offset, opcode, operand])
    return {key: value for key, value in method.items() if key != 'code_sha256'} | {
        'instructions': instructions,
    }


def compare_methods(java, jar_pair, old_raw, new_raw, owner):
    declarations = []
    classes = []
    selected = METHODS_TO_COMPARE[owner]
    for jar, raw in zip(jar_pair, (old_raw, new_raw), strict=True):
        reader = ClassReader(raw)
        require(reader.name == owner, 'class owner differs: ' + owner)
        bodies = disassemble(java, jar, owner)
        methods = {
            (method['name'], method['descriptor']): normalize_method(
                owner, reader, method, bodies[(method['name'], method['descriptor'])])
            for method in reader.methods if method['name'] in selected
        }
        require({name for name, _ in methods} == selected, 'scoped methods absent: ' + owner)
        declarations.append(methods)
        classes.append(reader)
    old, new = classes
    require((old.access, old.parent, old.major, old.minor) == (new.access, new.parent, new.major, new.minor)
            and set(old.interfaces).issubset(new.interfaces), 'scoped class metadata drift: ' + owner)
    require(declarations[0] == declarations[1], 'scoped methods differ: ' + owner)
    return {
        'prior_class_sha256': digest(old_raw),
        'current_class_sha256': digest(new_raw),
        'added_interfaces': sorted(set(new.interfaces) - set(old.interfaces)),
        'methods': [
            {'name': name, 'descriptor': desc, 'normalized_sha256': digest(canonical(data).encode()),
             'instruction_count': len(data['instructions'])}
            for (name, desc), data in sorted(declarations[1].items())
        ],
    }


def typed_mayhem_references(archive):
    owners = {}
    for path in sorted(p for p in archive.namelist() if p.endswith('.class')):
        raw = archive.read(path)
        if not any(token in raw for token in (b'MAYHEM', b'EndMayhemSpell', b'EndMayhemEffect')):
            continue
        reader = ClassReader(raw)
        require(reader.name + '.class' == path, 'typed reference owner mismatch: ' + path)
        refs = [reader.resolve(i) for i, entry in enumerate(reader.pool) if entry and entry[0] in {9, 10, 11}]
        matching = [ref for ref in refs if ref[1] in MAYHEM_CLASSES or (
            ref[0] == 9 and ref[1] in REGISTRIES and ref[2][1] == 'MAYHEM')]
        declared = [field['descriptor'] for field in reader.fields
                    if reader.name in REGISTRIES and field['name'] == 'MAYHEM']
        if matching or declared:
            owners[reader.name] = {'refs': sorted(matching, key=canonical), 'fields': declared}
    return owners


def predicate_binding(archive, jar, java):
    owner = BASE + EFFECT
    reader = ClassReader(archive.read(owner + '.class'))
    body = disassemble(java, jar, owner)[('applyEffectTick', EFFECT_SIGNATURE)]
    opcode, operand, _ = body[28]
    require(opcode == 'invokedynamic' and body[27][0] == 'aload_1'
            and 'Level.getEntitiesOfClass:' in body[33][2], 'selection call site drift')
    constant = CP_OPERAND.fullmatch(operand)
    require(constant is not None, 'missing predicate constant pool operand')
    tag, index, signature = reader.resolve(int(constant[1]))
    bootstrap = reader.attributes['bootstrap_methods'][index]
    target = {'reference_kind': 6, 'reference': [10, owner, [12, 'lambda$applyEffectTick$0', PREDICATE_SIGNATURE]]}
    factory_descriptor = (
        '(Ljava/lang/invoke/MethodHandles$Lookup;Ljava/lang/String;Ljava/lang/invoke/MethodType;'
        'Ljava/lang/invoke/MethodType;Ljava/lang/invoke/MethodHandle;Ljava/lang/invoke/MethodType;)'
        'Ljava/lang/invoke/CallSite;'
    )
    factory = {'reference_kind': 6, 'reference': [
        10, 'java/lang/invoke/LambdaMetafactory', [12, 'metafactory', factory_descriptor],
    ]}
    require(tag == 18 and signature == [12, 'test',
            '(Lnet/minecraft/world/entity/LivingEntity;)Ljava/util/function/Predicate;']
            and bootstrap['handle'] == factory
            and bootstrap['arguments'][1] == target, 'selection predicate bootstrap drift')
    return {'offset': 28, 'bootstrap_index': index, 'signature': signature, 'target': target}


def compare_stack_member(group, jars, pins, historical, changed, extra_resources, java):
    prior_jar, current_jar = jars
    prior = verify_artifact(prior_jar, pins[0])
    current = verify_artifact(current_jar, pins[1])
    require(prior == historical['publisher_artifact'], 'historical artifact pin drift: ' + group)
    report = {'previous_artifact': prior, 'publisher_artifact': current}
    with zipfile.ZipFile(prior_jar) as old, zipfile.ZipFile(current_jar) as new:
        for archive in (old, new):
            require(len(archive.namelist()) == len(set(archive.namelist())), 'duplicate archive paths')
        identical, checked_changes = {}, {}
        for owner, sealed in historical['classes'].items():
            old_raw, new_raw = old.read(owner + '.class'), new.read(owner + '.class')
            require(digest(old_raw) == sealed['class_sha256'], 'historical class hash differs: ' + owner)
            if old_raw == new_raw:
                identical[owner] = sealed['class_sha256']
            else:
                require(owner in changed, 'unexpected class delta: ' + owner)
                checked_changes[owner] = compare_methods(java, jars, old_raw, new_raw, owner)
        require(set(checked_changes) == changed, 'scoped class delta set differs: ' + group)
        resources = {}
        for path in sorted(set(historical['resource_sha256']).union(extra_resources)):
            raw = old.read(path)
            hash_ = digest(raw)
            require(raw == new.read(path) and historical['resource_sha256'].get(path, hash_) == hash_,
                    'resource differs: ' + path)
            resources[path] = hash_
        refs = typed_mayhem_references(old)
        require(refs == typed_mayhem_references(new), 'Mayhem reference census differs: ' + group)
        report.update(identical_classes=identical, compared_classes=checked_changes, identical_resources=resources,
                      typed_mayhem_reference_owners=sorted(refs))
        if group == 'alshanex':
            report['selection_predicate'] = predicate_binding(new, current_jar, java)
            method = 'getCompendiumSpells'
            report['compendium_producer'] = inspect_class(new, current_jar, java, DRAGON, {method}, {
                method: [(96, 'PetSpellRegistry.MAYHEM:'), (99, 'Supplier.get:'),
                         (107, 'List.add:'), (120, 'Stream.distinct:')],
            })
        if group == 'familiarslib':
            report['compendium_reader'] = inspect_class(new, current_jar, java, COMPENDIUM, {'spellsOf'}, {
                'spellsOf': [(9, 'AbstractSpellCastingPet.getCompendiumSpells:'),
                             (38, 'ifnull 59'), (42, 'SpellRegistry.none:'),
                             (50, 'AbstractSpell.getSpellResource:'), (53, 'Set.add:')],
            })
    return report


def audit(args):
    raw = HISTORICAL_SEAL.read_bytes()
    require(digest(raw) == HISTORICAL_SHA256, 'historical End Mayhem seal drift')
    historical = json.loads(raw, object_pairs_hook=unique_pairs)
    result = {
        'schema_version': 1, 'spell_id': 'alshanex_familiars:end_mayhem',
        'alshanex_version': '5.1', 'irons_version': '3.16.4', 'familiarslib_version': '2.1',
        'historical_seal_sha256': HISTORICAL_SHA256, 'artifact_identity': 'EXACT_PUBLISHER_ONLY',
        'installed_artifact_identity': 'NOT_VERIFIED', 'claim_scope': 'STATIC_TECHNICAL_CATALOG_ONLY',
        'mutating_hook': 'NOT_VERIFIED', 'physical_qa': 'NOT_TESTED', 'perk_certification': 'NOT_CERTIFIED',
        'mutation': 'NO_MUTATION', 'provider_universe_closed': False,
    }
    for group, current, prior, pins, changed, resources in (
        ('alshanex', args.alshanex, args.old_alshanex, (PROVIDER, PUBLISHER), {DRAGON}, DRAGON_TAGS),
        ('irons', args.irons, args.old_irons, (OLD_IRONS, IRONS), set(), SCHOOL_RESOURCES),
        ('familiarslib', args.familiarslib, args.old_familiarslib, (OLD_LIBRARY, LIBRARY), {PET}, ()),
    ):
        result[group] = compare_stack_member(group, (prior, current), pins, historical[group],
                                             changed, resources, args.javap)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('alshanex', 'irons', 'familiarslib'):
        parser.add_argument('--' + name, type=Path, required=True)
        parser.add_argument('--old-' + name, type=Path, required=True)
    parser.add_argument('--javap', default='javap')
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--verify', action='store_true')
    mode.add_argument('--output', type=Path)
    args = parser.parse_args()
    evidence = canonical(audit(args))
    if args.verify:
        require(evidence == SEAL.read_text(encoding='utf-8'), 'End Mayhem 5.1 comparison seal drift')
    else:
        args.output.write_text(evidence, encoding='utf-8')
    print('PASS: End Mayhem publisher 5.1, unchanged spell path and bounded familiar comparison')


if __name__ == '__main__':
    main()
