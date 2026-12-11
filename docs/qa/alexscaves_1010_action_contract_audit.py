#!/usr/bin/env python3
"""Seal a bounded Alex's Caves contract family against one exact JAR; no runtime claims."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import zipfile

SHA1 = "6960b299a39a039ac8a5eb9b07be4ad0e3e0a570"
SHA256 = "36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c1c32e9f2e95bffae0e7c"
SIZE_BYTES = 75279314
ACTIONS = frozenset("actions/" + name + ".md" for name in (
    "sea-staff-water-bolt", "sugar-staff-peppermint-cast", "sugar-staff-hex-cast",
    "magic-conch-summon-deep-ones", "totem-possession-remote-control",
    "occult-gem-beholder-observation", "cloak-darkness-incarnate",
    "conversion-crucible-biome-conversion"))
EFFECTS = frozenset("effects/" + name + ".md" for name in (
    "irradiated", "magnetizing", "rage", "stunned", "bubbled", "deepsight",
    "darkness-incarnate", "sugar-rush"))
DREADBOW = frozenset(("equipment/dreadbow.md", "damage-types/dark-arrow.md"))
ACID = frozenset(("damage-types/acid.md",))
RADIATION = frozenset(("damage-types/radiation.md",))
RADIATION_CLASS_NAMES = frozenset((
    "server/event/CommonEvents",
    "server/item/HazmatArmorItem",
    "server/misc/ACDamageTypes",
    "server/misc/ACTagRegistry",
    "server/potion/ACEffectRegistry",
    "server/potion/ACMobEffect",
    "server/potion/IrradiatedEffect"
))
RADIATION_REQUIRED_METHODS = {
    "server/misc/ACDamageTypes": frozenset({"causeRadiationDamage"}),
    "server/potion/IrradiatedEffect": frozenset({"shouldTick", "tick"}),
    "server/potion/ACMobEffect": frozenset({"applyEffectTick", "shouldApplyEffectTickThisTick"}),
    "server/item/HazmatArmorItem": frozenset({"getWornAmount"}),
    "server/event/CommonEvents": frozenset({"acLivingHeal", "livingHeal"}),
}
RADIATION_RESOURCE_PATHS = frozenset((
    "data/alexscaves/damage_type/radiation.json",
    "data/alexscaves/tags/entity_type/resists_radiation.json"
))

DESOLATE_DAGGER = frozenset(("equipment/desolate-dagger.md", "damage-types/desolate-dagger.md"))
FORSAKEN = frozenset(("damage-types/forsaken-sonic-boom.md",))
GUMBALL = frozenset(("equipment/shot-gum.md", "damage-types/gumball.md"))
NUCLEAR = frozenset(("damage-types/intentional-game-design.md", "damage-types/nuke.md"))
SPIRIT_DINOSAUR = frozenset(("damage-types/spirit-dinosaur.md",))
HEAVY_SLAM = frozenset(("enchantments/heavy-slam.md",))
HERD_PHALANX = frozenset(("enchantments/herd-phalanx.md",))
IMPENDING_STAB = frozenset(("enchantments/impending-stab.md",))
LASTING_MORALE = frozenset(("enchantments/lasting-morale.md",))
MULTIPLE_MINT = frozenset(("enchantments/multiple-mint.md",))
RELENTLESS_DARKNESS = frozenset(("enchantments/relentless-darkness.md",))
SATED_BLADE = frozenset(("enchantments/sated-blade.md",))
SEAPAIRING = frozenset(("enchantments/seapairing.md",))
SHADED_RESPITE = frozenset(("enchantments/shaded-respite.md",))
SHARP_CANE = frozenset(("enchantments/sharp-cane.md",))
TRIPLE_SPLASH = frozenset(("enchantments/triple-splash.md",))
TRIPLE_SPLIT = frozenset(("enchantments/triple-split.md",))
TSUNAMI = frozenset(("enchantments/tsunami.md",))
ARROW_INDUCTING = frozenset(("enchantments/arrow-inducting.md",))
ASTRAL_TRANSFERRING = frozenset(("enchantments/astral-transferring.md",))
BONKING = frozenset(("enchantments/bonking.md",))
SCOPE = {"schema_version": 1, "version": "1.0.10",
         "claim_scope": "STATIC_TECHNICAL_CATALOG_ONLY",
         "evidence_grade": "SHA_EXACT_BINARY_BEHAVIOR", "mutating_hook": "NOT_VERIFIED",
         "physical_qa": "NOT_TESTED", "provider_universe_closed": False,
         "semantic_magic_roots": 8, "artifact_sha1": SHA1,
         "artifact_sha256": SHA256, "artifact_size_bytes": SIZE_BYTES}
EFFECT_SCOPE = {**SCOPE, "catalog_family": "MOB_EFFECTS"}
DREADBOW_SCOPE = {**SCOPE, "catalog_family": "DREADBOW_AND_DARK_ARROW"}
ACID_SCOPE = {**SCOPE, "catalog_family": "ACID_DAMAGE_CONTRACT"}
RADIATION_SCOPE = {**SCOPE, "catalog_family": "RADIATION_DAMAGE_CONTRACT"}
DESOLATE_DAGGER_SCOPE = {**SCOPE, "catalog_family": "DESOLATE_DAGGER_CONTRACTS"}
FORSAKEN_SCOPE = {**SCOPE, "catalog_family": "FORSAKEN_SONIC_CONTRACT"}
GUMBALL_SCOPE = {**SCOPE, "catalog_family": "GUMBALL_CONTRACTS"}
NUCLEAR_SCOPE = {**SCOPE, "catalog_family": "NUCLEAR_DAMAGE_CONTRACTS"}
SPIRIT_DINOSAUR_SCOPE = {**SCOPE, "catalog_family": "SPIRIT_DINOSAUR_DAMAGE_CONTRACT"}
HEAVY_SLAM_SCOPE = {**SCOPE, "catalog_family": "HEAVY_SLAM_ENCHANTMENT_CONTRACT"}
HERD_PHALANX_SCOPE = {**SCOPE, "catalog_family": "HERD_PHALANX_ENCHANTMENT_CONTRACT"}
IMPENDING_STAB_SCOPE = {**SCOPE, "catalog_family": "IMPENDING_STAB_ENCHANTMENT_CONTRACT"}
LASTING_MORALE_SCOPE = {**SCOPE, "catalog_family": "LASTING_MORALE_ENCHANTMENT_CONTRACT"}
MULTIPLE_MINT_SCOPE = {**SCOPE, "catalog_family": "MULTIPLE_MINT_ENCHANTMENT_CONTRACT"}
RELENTLESS_DARKNESS_SCOPE = {**SCOPE, "catalog_family": "RELENTLESS_DARKNESS_ENCHANTMENT_CONTRACT"}
SATED_BLADE_SCOPE = {**SCOPE, "catalog_family": "SATED_BLADE_ENCHANTMENT_CONTRACT"}
SEAPAIRING_SCOPE = {**SCOPE, "catalog_family": "SEAPAIRING_ENCHANTMENT_CONTRACT"}
SHADED_RESPITE_SCOPE = {**SCOPE, "catalog_family": "SHADED_RESPITE_ENCHANTMENT_CONTRACT"}
SHARP_CANE_SCOPE = {**SCOPE, "catalog_family": "SHARP_CANE_ENCHANTMENT_CONTRACT"}
TRIPLE_SPLASH_SCOPE = {**SCOPE, "catalog_family": "TRIPLE_SPLASH_ENCHANTMENT_CONTRACT"}
TRIPLE_SPLIT_SCOPE = {**SCOPE, "catalog_family": "TRIPLE_SPLIT_ENCHANTMENT_CONTRACT"}
TSUNAMI_SCOPE = {**SCOPE, "catalog_family": "TSUNAMI_ENCHANTMENT_CONTRACT"}
ARROW_INDUCTING_SCOPE = {**SCOPE, "catalog_family": "ARROW_INDUCTING_ENCHANTMENT_CONTRACT"}
ASTRAL_TRANSFERRING_SCOPE = {**SCOPE, "catalog_family": "ASTRAL_TRANSFERRING_ENCHANTMENT_CONTRACT"}
BONKING_SCOPE = {**SCOPE, "catalog_family": "BONKING_ENCHANTMENT_CONTRACT"}
ADJACENT_SOURCE = {"repository": "Codx-org/AlexsCavesContinued",
                   "revision": "523308608422ab8e31974befa7111ecdf495dd37",
                   "declared_version": "1.1.1",
                   "role": "CORROBORATION_ONLY_NOT_INSTALLED_PARAMETERS"}


class AuditError(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise AuditError(message)


def profile_spec(profile):
    """Select a literal family without changing the existing action contract."""
    require(profile in ("actions", "effects", "dreadbow", "acid", "desolate_dagger", "forsaken", "gumball", "radiation", "nuclear", "spirit_dinosaur", "heavy_slam", "herd_phalanx", "impending_stab", "lasting_morale", "multiple_mint", "relentless_darkness", "sated_blade", "seapairing", "shaded_respite", "sharp_cane", "triple_splash", "triple_split", "tsunami", "arrow_inducting", "astral_transferring", "bonking"), "unknown catalog profile")
    if profile == "effects":
        return EFFECT_SCOPE, EFFECTS, "effect_evidence"
    if profile == "dreadbow":
        return DREADBOW_SCOPE, DREADBOW, "contract_evidence"
    if profile == "acid":
        return ACID_SCOPE, ACID, "contract_evidence"
    if profile == "radiation":
        return RADIATION_SCOPE, RADIATION, "contract_evidence"
    if profile == "desolate_dagger":
        return DESOLATE_DAGGER_SCOPE, DESOLATE_DAGGER, "contract_evidence"
    if profile == "forsaken":
        return FORSAKEN_SCOPE, FORSAKEN, "contract_evidence"
    if profile == "gumball":
        return GUMBALL_SCOPE, GUMBALL, "contract_evidence"
    if profile == "nuclear":
        return NUCLEAR_SCOPE, NUCLEAR, "contract_evidence"
    if profile == "spirit_dinosaur":
        return SPIRIT_DINOSAUR_SCOPE, SPIRIT_DINOSAUR, "contract_evidence"
    if profile == "heavy_slam":
        return HEAVY_SLAM_SCOPE, HEAVY_SLAM, "contract_evidence"
    if profile == "herd_phalanx":
        return HERD_PHALANX_SCOPE, HERD_PHALANX, "contract_evidence"
    if profile == "impending_stab":
        return IMPENDING_STAB_SCOPE, IMPENDING_STAB, "contract_evidence"
    if profile == "lasting_morale":
        return LASTING_MORALE_SCOPE, LASTING_MORALE, "contract_evidence"
    if profile == "multiple_mint":
        return MULTIPLE_MINT_SCOPE, MULTIPLE_MINT, "contract_evidence"
    if profile == "relentless_darkness":
        return RELENTLESS_DARKNESS_SCOPE, RELENTLESS_DARKNESS, "contract_evidence"
    if profile == "sated_blade":
        return SATED_BLADE_SCOPE, SATED_BLADE, "contract_evidence"
    if profile == "seapairing":
        return SEAPAIRING_SCOPE, SEAPAIRING, "contract_evidence"
    if profile == "shaded_respite":
        return SHADED_RESPITE_SCOPE, SHADED_RESPITE, "contract_evidence"
    if profile == "sharp_cane":
        return SHARP_CANE_SCOPE, SHARP_CANE, "contract_evidence"
    if profile == "triple_splash":
        return TRIPLE_SPLASH_SCOPE, TRIPLE_SPLASH, "contract_evidence"
    if profile == "triple_split":
        return TRIPLE_SPLIT_SCOPE, TRIPLE_SPLIT, "contract_evidence"
    if profile == "tsunami":
        return TSUNAMI_SCOPE, TSUNAMI, "contract_evidence"
    if profile == "arrow_inducting":
        return ARROW_INDUCTING_SCOPE, ARROW_INDUCTING, "contract_evidence"
    if profile == "astral_transferring":
        return ASTRAL_TRANSFERRING_SCOPE, ASTRAL_TRANSFERRING, "contract_evidence"
    if profile == "bonking":
        return BONKING_SCOPE, BONKING, "contract_evidence"
    return SCOPE, ACTIONS, "action_evidence"


def unique_pairs(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, "duplicate JSON key: " + key)
        result[key] = value
    return result


def load_manifest(path):
    require(Path(path).stat().st_size <= 2_000_000, "manifest exceeds size limit")
    return json.loads(Path(path).read_text(encoding="utf8"), object_pairs_hook=unique_pairs)


def canonical(path):
    return (isinstance(path, str) and bool(path) and not any(c in path for c in "\\\x00:")
            and all(part not in {"", ".", ".."} for part in path.split("/")))


def digest(value):
    return isinstance(value, str) and re.fullmatch(r"[0-9a-f]{64}", value) is not None


def descriptor(value):
    return isinstance(value, str) and re.fullmatch(
        r"\((?:\[*(?:[BCDFIJSZ]|L[^.;\[()]+;))*\)(?:V|\[*(?:[BCDFIJSZ]|L[^.;\[()]+;))", value) is not None


def parse_javap(raw, owner):
    """Parse instructions only; numeric switch-case rows are not instructions."""
    owner = owner.removesuffix(".class").replace("/", ".")
    declarations = re.findall(
        r"^[ \t]*(?:(?:public|protected|private|abstract|final|static|strictfp|sealed|non-sealed)[ \t]+)*"
        r"(?:class|interface|enum|record)[ \t]+([^ \t<({]+)[^\r\n]*\{[ \t]*$", raw, re.M)
    require(declarations == [owner], "javap declaration owner mismatch: " + owner)
    methods, pending, current = {}, None, None
    for line in raw.splitlines():
        header = line.strip()
        if line.startswith("  ") and not line.startswith("    "):
            if header == "static {};":
                pending, current = "<clinit>", None
            elif "(" in header and header.endswith(";"):
                name = header.split("(", 1)[0].rsplit(" ", 1)[-1]
                pending = "<init>" if name in {owner, owner.rsplit(".", 1)[-1]} else name
                current = None
            elif header and not header.startswith("descriptor:"):
                pending, current = None, None
        if header.startswith("descriptor:") and pending is not None:
            current = (pending, header.split(":", 1)[1].strip())
            require(current not in methods, "duplicate method descriptor: " + str(current))
            require(descriptor(current[1]), "invalid method descriptor: " + current[1])
            methods[current], pending = {}, None
        instruction = re.fullmatch(r"\s+(\d+):\s+([a-z][a-z0-9_]*)\b(?:\s+(.*))?", line)
        if instruction and current is not None:
            offset, opcode, tail = instruction.groups()
            operand, separator, symbol = (tail or "").partition("//")
            offset = int(offset)
            require(offset not in methods[current], "duplicate instruction offset: " + str(offset))
            methods[current][offset] = (opcode, " ".join(operand.split()), symbol.strip() if separator else "")
    return methods


# Bonking's declarations are separate evidence, never zero-instruction anchors.
BONKING_PREFIX = 'com/github/alexmodguy/alexscaves/'
BONKING_OWNERS = (
    'server/event/CommonEvents', 'server/item/PrimitiveClubItem', 'server/misc/ACCompat',
    'mixin/MobMixin', 'server/enchantment/ACEnchantmentRegistry', 'server/item/ACItemRegistry')
BONKING_INTERFACE = BONKING_PREFIX + 'server/entity/util/EntityDropChanceAccessor.class'
BONKING_RESOURCES = frozenset((
    'META-INF/neoforge.mods.toml', 'assets/alexscaves/lang/en_us.json',
    'assets/alexscaves/lang/pt_br.json', 'alexscaves.mixins.json',
    'data/alexscaves/enchantment/bonking.json',
    'data/alexscaves/tags/item/enchantable/primitive_club.json',
    'data/alexscaves/recipe/primitive_club.json',
    *('data/minecraft/tags/enchantment/' + name + '.json' for name in (
        'in_enchanting_table', 'non_treasure', 'on_random_loot', 'tradeable'))))


def class_metadata(raw):
    """Read Java 21 declarations, annotations, bootstrap handles and Code handlers.

    Instructions remain the responsibility of the existing javap parser. This
    reader never turns an abstract declaration into an executable method.
    """
    require(raw[:4] == b'\xca\xfe\xba\xbe' and raw[6:8] == b'\x00A',
            'metadata class is not Java 21')
    position = 8
    def take(size):
        nonlocal position
        require(position + size <= len(raw), 'truncated metadata class')
        value = raw[position:position + size]
        position += size
        return value
    def number(size=2):
        return int.from_bytes(take(size), 'big')
    pool, index, count = {}, 1, number()
    while index < count:
        tag = number(1)
        if tag == 1:
            value = take(number()).decode('utf8', errors='replace')
        elif tag in (7, 8, 16, 19, 20):
            value = number()
        elif tag in (9, 10, 11, 12, 17, 18):
            value = (number(), number())
        elif tag == 15:
            value = (number(1), number())
        elif tag in (3, 4, 5, 6):
            value = take(8 if tag in (5, 6) else 4).hex()
        else:
            raise AuditError('unknown metadata constant-pool tag')
        pool[index] = (tag, value)
        index += 2 if tag in (5, 6) else 1
    def resolve(index):
        tag, value = pool[index]
        if tag == 1:
            return value
        if tag in (7, 8, 16, 19, 20):
            return resolve(value)
        if tag in (9, 10, 11, 12, 17, 18):
            return [tag, *(resolve(i) if tag not in (17, 18) or j else i
                            for j, i in enumerate(value))]
        if tag == 15:
            return {'reference_kind': value[0], 'reference': resolve(value[1])}
        return {'constant_tag': tag, 'hex': value}
    def annotation():
        kind, values = resolve(number()), {}
        for _ in range(number()):
            key = resolve(number())
            values[key] = element()
        return {'type': kind, 'values': values}
    def element():
        tag = chr(number(1))
        if tag == '@':
            return {'annotation': annotation()}
        if tag == '[':
            return [element() for _ in range(number())]
        if tag == 'e':
            return {'enum': [resolve(number()), resolve(number())]}
        if tag == 'c':
            return {'class': resolve(number())}
        require(tag in 'BCDFIJSZs', 'invalid annotation element')
        return {'tag': tag, 'constant': resolve(number())}
    def attributes():
        nonlocal position
        result = {'annotations': []}
        for _ in range(number()):
            name, size = resolve(number()), number(4)
            end = position + size
            require(end <= len(raw), 'truncated metadata attribute')
            if name in ('RuntimeVisibleAnnotations', 'RuntimeInvisibleAnnotations'):
                result['annotations'].extend({'visibility': name, **annotation()}
                                             for _ in range(number()))
            elif name == 'Code':
                number(); number(); take(number(4))
                handlers = []
                for _ in range(number()):
                    start, stop, target, catch = number(), number(), number(), number()
                    handlers.append({'start': start, 'end': stop, 'handler': target,
                                     'catch': resolve(catch) if catch else None})
                result['exception_handlers'] = handlers
            elif name == 'BootstrapMethods':
                result['bootstrap_methods'] = [
                    {'handle': resolve(number()),
                     'arguments': [resolve(number()) for _ in range(number())]}
                    for _ in range(number())]
            position = end
        return result
    access, name, parent = number(), resolve(number()), number()
    result = {'access': access, 'name': name, 'super': resolve(parent) if parent else None,
              'interfaces': [resolve(number()) for _ in range(number())]}
    for kind in ('fields', 'methods'):
        result[kind] = []
        for _ in range(number()):
            flags, member, desc = number(), resolve(number()), resolve(number())
            result[kind].append({'access': flags, 'name': member, 'descriptor': desc,
                                 **attributes()})
    result.update(attributes())
    require(position == len(raw), 'trailing metadata class bytes')
    return result


def instruction_fingerprint(path, method, body):
    instructions = [dict(offset=o, opcode=v[0], operand=v[1], symbol=v[2])
                    for o, v in sorted(body.items())]
    document = dict(owner=path, name=method['name'], descriptor=method['descriptor'],
                    instructions=instructions)
    return hashlib.sha256(json.dumps(document, ensure_ascii=False, sort_keys=True,
                                    separators=(',', ':')).encode()).hexdigest()


def bonking_native_metadata(archive, classes, parsed):
    """Derive declaration and complete-body evidence directly from this archive."""
    declarations = {path: class_metadata(archive.read(path)) for path in classes}
    interface_raw = archive.read(BONKING_INTERFACE)
    event_path, _, _, mixin_path, _, item_path = (
        BONKING_PREFIX + owner + '.class' for owner in BONKING_OWNERS)
    event = next(m for m in declarations[event_path]['methods'] if m['name'] == 'livingDie')
    mixin = declarations[mixin_path]
    shadow = 'Lorg/spongepowered/asm/mixin/Shadow;'
    coverage = []
    for path, entry in classes.items():
        for method in entry['methods']:
            key = (method['name'], method['descriptor'])
            body = parsed[path][key]
            declaration = next(m for m in declarations[path]['methods']
                               if (m['name'], m['descriptor']) == key)
            coverage.append(dict(owner=path, name=key[0], descriptor=key[1],
                coverage='PARTIAL_REGISTRY_WINDOW' if key[0] == '<clinit>' else 'FULL_BODY',
                instruction_count=len(body), selected_anchors=len(method['anchors']),
                parsed_method_sha256=instruction_fingerprint(path, method, body),
                branch_edges=[{'offset': o, 'opcode': v[0], 'target': int(v[1])}
                              for o, v in sorted(body.items())
                              if v[0].startswith('if') or v[0] in ('goto', 'goto_w', 'jsr', 'jsr_w')],
                exception_handlers=declaration['exception_handlers']))
    return {
        'interface': {'path': BONKING_INTERFACE,
                      'sha256': hashlib.sha256(interface_raw).hexdigest(),
                      'declaration': class_metadata(interface_raw)},
        'living_die_annotations': event['annotations'],
        'mixin': {key: mixin[key] for key in ('access', 'name', 'super', 'interfaces', 'annotations')} | {
            'shadows': [m for kind in ('fields', 'methods') for m in mixin[kind]
                        if any(a['type'] == shadow for a in m['annotations'])]},
        'item_bootstrap_52': declarations[item_path]['bootstrap_methods'][52],
        'method_coverage': sorted(coverage, key=lambda m: (m['owner'], m['name'], m['descriptor']))}


def validate_bonking_structure(manifest):
    classes, native = manifest['classes'], manifest['native_metadata']
    expected = {BONKING_PREFIX + owner + '.class' for owner in BONKING_OWNERS}
    require(set(classes) == expected and set(manifest['resources']) == BONKING_RESOURCES,
            'bonking exact class/resource roster drift')
    require(isinstance(native, dict) and set(native) == {
        'interface', 'living_die_annotations', 'mixin', 'item_bootstrap_52', 'method_coverage'},
        'invalid bonking native metadata')
    interface = native['interface']
    require(isinstance(interface, dict) and set(interface) == {'path', 'sha256', 'declaration'}
            and interface['path'] == BONKING_INTERFACE and digest(interface['sha256']),
            'invalid bonking interface declaration seal')
    methods = {(path, m['name'], m['descriptor']): m
               for path, entry in classes.items() for m in entry['methods']}
    require(len(methods) == 26 and sum(len(m['anchors']) for m in methods.values()) == 678,
            'bonking bounded method/anchor roster drift')
    expected_methods = (
        {'livingDie': 229},
        {'<init>': 22, 'getStatsForEnchantmentLevel': 33, 'getEnchantmentValue': 2,
         'isEnchantable': 8, 'hurtEnemy': 6, 'acHurtEnemy': 171, 'mineBlock': 15,
         'acExtraRepairMaterials': 9, 'isValidRepairItem': 13, 'acModifiers': 17,
         'getDefaultAttributeModifiers': 8, 'initializeClient': 6, 'onLeftClickEntity': 16,
         'onEntitySwing': 24, 'acInventoryTick': 27, 'lambda$getDefaultAttributeModifiers$0': 4},
        {'enchantLevel': 24, 'createEntity': 4},
        {'ac_getEquipmentDropChance': 4, 'ac_setDropChance': 5, 'ac_dropCustomDeathLoot': 8},
        {'key': 6, '<clinit>': 3}, {'<clinit>': 5, 'lambda$static$40': 9})
    for owner, expected_counts in zip(BONKING_OWNERS, expected_methods):
        selected = classes[BONKING_PREFIX + owner + '.class']['methods']
        require({m['name']: len(m['anchors']) for m in selected} == expected_counts
                and len(selected) == len(expected_counts), 'bonking exact method selection drift: ' + owner)
    for owner, expected_offsets in ((BONKING_OWNERS[4], [132, 134, 137]),
                                    (BONKING_OWNERS[5], [967, 970, 973, 978, 981])):
        selected = next(m for m in classes[BONKING_PREFIX + owner + '.class']['methods']
                        if m['name'] == '<clinit>')
        require([a['offset'] for a in selected['anchors']] == expected_offsets,
                'bonking partial registry offsets drift')
    coverage = native['method_coverage']
    require(isinstance(coverage, list) and len(coverage) == len(methods),
            'bonking method coverage roster drift')
    seen = set()
    for record in coverage:
        require(isinstance(record, dict) and set(record) == {
            'owner', 'name', 'descriptor', 'coverage', 'instruction_count', 'selected_anchors',
            'parsed_method_sha256', 'branch_edges', 'exception_handlers'}, 'invalid bonking coverage record')
        key = (record['owner'], record['name'], record['descriptor'])
        require(key in methods and key not in seen, 'unknown/duplicate bonking coverage method')
        seen.add(key)
        method = methods[key]
        require(type(record['instruction_count']) is int and record['instruction_count'] >= len(method['anchors'])
                and type(record['selected_anchors']) is int and record['selected_anchors'] == len(method['anchors'])
                and digest(record['parsed_method_sha256']) and isinstance(record['branch_edges'], list)
                and isinstance(record['exception_handlers'], list), 'invalid bonking body fingerprint')
        if key[1] == '<clinit>':
            require(record['coverage'] == 'PARTIAL_REGISTRY_WINDOW'
                    and record['instruction_count'] > record['selected_anchors'],
                    'bonking registry must remain partial')
        else:
            body = {a['offset']: (a['opcode'], a['operand'], a['symbol']) for a in method['anchors']}
            require(record['coverage'] == 'FULL_BODY' and record['instruction_count'] == len(body)
                    and record['parsed_method_sha256'] == instruction_fingerprint(key[0], method, body),
                    'bonking full-body fingerprint/anchor drift')
            branches = [{'offset': o, 'opcode': v[0], 'target': int(v[1])}
                        for o, v in sorted(body.items())
                        if v[0].startswith('if') or v[0] in ('goto', 'goto_w', 'jsr', 'jsr_w')]
            require(record['branch_edges'] == branches, 'bonking branch target metadata drift')
    living = [r for r in coverage if r['name'] == 'livingDie']
    require(len(living) == 1 and living[0]['instruction_count'] == 229
            and len(living[0]['branch_edges']) == 21 and living[0]['exception_handlers'] == [],
            'bonking livingDie complete flow drift')



def validate_structure(manifest, *, profile="actions"):
    scope, roster, evidence_key = profile_spec(profile)
    require(isinstance(manifest, dict), "manifest must be an object")
    extra = {"native_metadata"} if profile == "bonking" else set()
    require(set(manifest) == set(scope) | {"adjacent_source", "cards", evidence_key, "classes", "resources"} | extra,
            "unexpected or missing manifest fields")
    for key, value in scope.items():
        require(type(manifest[key]) is type(value) and manifest[key] == value, "scope/identity mismatch: " + key)
    require(manifest["adjacent_source"] == ADJACENT_SOURCE, "adjacent source is not the declared corroboration snapshot")
    cards, evidence, classes, resources = (manifest[key] for key in ("cards", evidence_key, "classes", "resources"))
    require(isinstance(cards, dict) and set(cards) == roster and all(digest(h) for h in cards.values()),
            "cards must seal exactly the " + str(len(roster)) + " literal " + profile + " paths")
    require(isinstance(evidence, dict) and set(evidence) == roster,
            "evidence must cover exactly the " + str(len(roster)) + " " + profile + " cards")
    require(isinstance(classes, dict) and len(roster) <= len(classes) <= 128
            and isinstance(resources, dict) and len(resources) <= 256,
            "invalid class/resource mapping limits")
    if profile == "radiation":
        prefix = "com/github/alexmodguy/alexscaves/"
        expected = {prefix + name + ".class" for name in RADIATION_CLASS_NAMES}
        require(set(classes) == expected, "radiation exact class roster drift")
        require(set(resources) == RADIATION_RESOURCE_PATHS,
                "radiation exact damage/resource roster drift")
        for owner, methods in RADIATION_REQUIRED_METHODS.items():
            actual = {m["name"] for m in classes[prefix + owner + ".class"]["methods"]}
            require(methods <= actual, "radiation required JVM methods missing: " + owner)
    method_classes, total_anchors = set(), 0
    for path, entry in classes.items():
        require(canonical(path) and path.startswith("com/github/alexmodguy/alexscaves/") and path.endswith(".class"),
                "noncanonical provider class path")
        require(isinstance(entry, dict) and set(entry) == {"sha256", "methods"} and digest(entry["sha256"])
                and isinstance(entry["methods"], list) and len(entry["methods"]) <= 128, "invalid class record")
        seen = set()
        for method in entry["methods"]:
            require(isinstance(method, dict) and set(method) == {"name", "descriptor", "anchors"}, "invalid method record")
            name, desc, anchors = (method[key] for key in ("name", "descriptor", "anchors"))
            require(isinstance(name, str) and re.fullmatch(r"(?:[\w$]+|<init>|<clinit>)", name)
                    and descriptor(desc), "invalid method name/descriptor")
            require((name, desc) not in seen, "duplicate method record")
            seen.add((name, desc))
            require(isinstance(anchors, list) and 1 <= len(anchors) <= 256, "method needs bounded anchors")
            offsets = set()
            for anchor in anchors:
                require(isinstance(anchor, dict) and set(anchor) == {"offset", "opcode", "operand", "symbol"}, "invalid anchor")
                offset = anchor["offset"]
                require(type(offset) is int and 0 <= offset <= 65535 and offset not in offsets, "invalid/duplicate anchor offset")
                require(isinstance(anchor["opcode"], str) and re.fullmatch(r"[a-z][a-z0-9_]*", anchor["opcode"])
                        and all(isinstance(anchor[key], str) and len(anchor[key]) <= 4096 for key in ("operand", "symbol")),
                        "invalid anchor operation")
                offsets.add(offset)
            method_classes.add(path)
            total_anchors += len(anchors)
    require(len(method_classes) >= len(roster) and total_anchors <= 8192,
            "need at least " + str(len(roster)) + " critical classes within anchor limit")
    require(all(canonical(path) and not path.endswith(("/", ".class")) and digest(h) for path, h in resources.items()),
            "invalid resource paths/hashes")
    referenced_classes, referenced_resources = set(), set()
    for card, record in evidence.items():
        require(isinstance(record, dict) and set(record) == {"classes", "resources"}, "invalid card evidence")
        for key, mapping, referenced in (("classes", classes, referenced_classes), ("resources", resources, referenced_resources)):
            paths = record[key]
            require(isinstance(paths, list) and all(isinstance(path, str) for path in paths)
                    and len(paths) == len(set(paths)) and all(path in mapping for path in paths), "unknown/duplicate evidence paths")
            referenced.update(paths)
        require(set(record["classes"]) & method_classes, "card lacks an anchored class: " + card)
    require(referenced_classes == set(classes) and referenced_resources == set(resources), "unreferenced class/resource evidence")
    if profile == "bonking":
        validate_bonking_structure(manifest)


def validate_cards(manifest, providerroot, *, profile="actions"):
    _, roster, _ = profile_spec(profile)
    root = Path(providerroot).resolve(strict=True)
    for relative, expected in manifest["cards"].items():
        require(relative in roster and canonical(relative), "invalid card path")
        card_path = root / relative
        require(not card_path.is_symlink(), "card escapes provider root (symlink): " + relative)
        card = card_path.resolve(strict=True)
        require(card.is_relative_to(root) and card.is_file(), "card escapes provider root: " + relative)
        require(hashlib.sha256(card.read_bytes()).hexdigest() == expected, "stale card seal: " + relative)


def pinned_identity():
    return {"sha1": SHA1, "sha256": SHA256, "size_bytes": SIZE_BYTES}


def artifact_identity(path):
    sha1, sha256, size = hashlib.sha1(), hashlib.sha256(), 0
    with Path(path).open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            sha1.update(chunk)
            sha256.update(chunk)
            size += len(chunk)
    return {"sha1": sha1.hexdigest(), "sha256": sha256.hexdigest(), "size_bytes": size}


def audit(jar, manifest, providerroot, javap, *, expected_identity=None, profile="actions"):
    """expected_identity is a zero-argument synthetic-test seam, never a CLI option."""
    scope, roster, _ = profile_spec(profile)
    validate_structure(manifest, profile=profile)
    validate_cards(manifest, providerroot, profile=profile)
    jar = Path(jar).resolve(strict=True)
    observed = artifact_identity(jar)
    require(observed == (expected_identity or pinned_identity)(), "exact publisher artifact identity mismatch")
    initial_stat = jar.stat()
    checked_methods = checked_anchors = 0
    bonking_parsed = {}
    with zipfile.ZipFile(jar) as archive:
        names = archive.namelist()
        require(len(names) == len(set(names)), "duplicate ZIP member names")
        for path, expected in manifest["resources"].items():
            require(path in names, "missing resource: " + path)
            require(hashlib.sha256(archive.read(path)).hexdigest() == expected, "resource hash mismatch: " + path)
        for path, entry in manifest["classes"].items():
            require(path in names, "missing class: " + path)
            raw = archive.read(path)
            require(len(raw) >= 8 and raw[:4] == b"\xca\xfe\xba\xbe" and int.from_bytes(raw[6:8], "big") == 65,
                    "class is not Java 21 major 65: " + path)
            require(hashlib.sha256(raw).hexdigest() == entry["sha256"], "class hash mismatch: " + path)
            if not entry["methods"]:
                continue
            owner = path.removesuffix(".class").replace("/", ".")
            result = subprocess.run([str(javap), "-p", "-c", "-s", "-classpath", str(jar), owner],
                                    capture_output=True, text=True, check=False, timeout=60)
            require(result.returncode == 0, "javap failed for " + owner)
            parsed = parse_javap(result.stdout, owner)
            if profile == "bonking":
                bonking_parsed[path] = parsed
            for method in entry["methods"]:
                key = (method["name"], method["descriptor"])
                require(key in parsed, "method ABI missing: " + owner + "." + str(key))
                for anchor in method["anchors"]:
                    expected = (anchor["opcode"], anchor["operand"], anchor["symbol"])
                    require(parsed[key].get(anchor["offset"]) == expected,
                            "instruction anchor mismatch: " + owner + "." + method["name"] + "@" + str(anchor["offset"]))
                    checked_anchors += 1
                checked_methods += 1
        if profile == "bonking":
            require(BONKING_INTERFACE in names, "missing bonking accessor interface")
            observed_metadata = bonking_native_metadata(archive, manifest["classes"], bonking_parsed)
            require(observed_metadata == manifest["native_metadata"], "bonking native metadata mismatch")
    final_stat = jar.stat()
    require(all(getattr(initial_stat, field) == getattr(final_stat, field)
                for field in ("st_dev", "st_ino", "st_size", "st_mtime_ns", "st_ctime_ns"))
            and artifact_identity(jar) == observed, "artifact changed during audit")
    validate_cards(manifest, providerroot, profile=profile)
    report = {"status": "PASS", "version": "1.0.10", "artifact": observed,
            "claim_scope": scope["claim_scope"], "evidence_grade": scope["evidence_grade"],
            "mutating_hook": "NOT_VERIFIED", "physical_qa": "NOT_TESTED", "provider_universe_closed": False,
            "semantic_magic_roots": 8, "cards_checked": len(roster), "classes_checked": len(manifest["classes"]),
            "resources_checked": len(manifest["resources"]), "methods_checked": checked_methods,
            "instruction_anchors_checked": checked_anchors}
    if profile == "bonking":
        report["declaration_classes_checked"] = 1
        report["complete_method_bodies_checked"] = 24
        report["partial_registry_windows_checked"] = 2
        report["native_metadata_checked"] = True
    if "catalog_family" in scope:
        report["catalog_family"] = scope["catalog_family"]
    return report


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    for flag in ("jar", "manifest", "provider-root", "javap"):
        parser.add_argument("--" + flag, required=True, type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--profile", choices=("actions", "effects", "dreadbow", "acid", "desolate_dagger", "forsaken", "gumball", "radiation", "nuclear", "spirit_dinosaur", "heavy_slam", "herd_phalanx", "impending_stab", "lasting_morale", "multiple_mint", "relentless_darkness", "sated_blade", "seapairing", "shaded_respite", "sharp_cane", "triple_splash", "triple_split", "tsunami", "arrow_inducting", "astral_transferring", "bonking"), default="actions")
    args = parser.parse_args(argv)
    try:
        report = audit(args.jar, load_manifest(args.manifest), args.provider_root, args.javap,
                       profile=args.profile)
    except (AuditError, OSError, zipfile.BadZipFile, subprocess.SubprocessError, json.JSONDecodeError) as error:
        parser.exit(1, "audit failed: " + str(error) + "\n")
    rendered = json.dumps(report, indent=2) + "\n"
    if args.output:
        args.output.write_text(rendered, encoding="utf8")
    print(rendered, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
