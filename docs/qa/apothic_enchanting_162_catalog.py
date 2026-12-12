#!/usr/bin/env python3
"""Reproduce the Apothic Enchanting 1.6.2 catalog evidence from the publisher JAR."""

import argparse
import json
from collections import Counter
from pathlib import Path
from zipfile import ZipFile

from alexscaves_1010_armor_material_audit import canonical, digest, require, unique_pairs
from alshanex_403_end_mayhem import audit_jar


PIN = (
    5_415_666,
    '2623af251d3ddeae1d8e710afa76afe753834bab',
    '652406bc2e4c2d8488c93d35d38202390897e0ec6b4bc60b4813ce2fb6ad69f6',
)
PREFIX = 'dev/shadowsoffire/apothic_enchanting/'
DATA = 'data/apothic_enchanting/'
SEAL = (Path(__file__).resolve().parents[2] / 'wiki/modpack-catalog/providers'
        / '✅-apothic-enchanting/EXACT-1.6.2-N2-EVIDENCE.json')
METHODS = {
    'Ench$Blocks': {'<clinit>': []},
    'Ench$Items': {'<clinit>': []},
    'ApothicEnchanting': {'getDefaultMaxLevel': [], 'handleIMC': [], 'applyAttribs': []},
    'ApothEnchEvents': {
        name: [] for name in (
            'anvilEvent', 'repairEvent', 'drops', 'dropsLowest', 'healing', 'block', 'breakSpeed',
            'breakSpeedLow', 'blockDrops', 'rightClick', 'livingHurt', 'reload', 'sync', 'clamp', 'captureMobs',
        )
    },
    'advancements/EnchantedTrigger$TriggerInstance': {'test': []},
    'compat/RavenTransferHandler': {'transferRecipe': []},
    'enchantments/components/BoonComponent': {'provideBenefits': [], 'boonContext': []},
    'enchantments/ShearsEnchantments': {'applyChromatic': [], 'applyExploitation': [], 'applyGrowthSerum': []},
    'enchantments/ChainsawTask': {'attemptChainsaw': [], 'isTree': [], 'execute': []},
    'enchantments/CrescendoHooks': {
        'prepareCrescendoShots': [], 'reloadFromCrescendoCharge': [], 'markGeneratedArrows': [],
    },
    'enchantments/entity_effects/ReboundingEffect': {'apply': []},
    'library/EnchLibraryTile': {
        'depositBook': [], 'extractEnchant': [], 'levelToPoints': [], 'saveEnchData': [], 'loadEnchData': [],
    },
    'mixin/AnvilMenuMixin': {'apoth_removeLevelCap': [], 'apoth_chargeOptimalLevels': []},
    'mixin/CandleBlockMixin': {'getArcanaBonus': [(0, 'float 1.25f'), (3, 'CandleBlock.CANDLES:'), (16, 'fmul')]},
    'mixin/IShearableMixin': {
        'apoth_handleShearFortune': [
            (37, 'ItemStack.getEnchantmentLevel:'), (47, 'String apoth.sheep_fortune'), (51, 'CompoundTag.putInt:'),
        ],
        'apoth_handleShearEnchantments': [(42, 'applyExploitation:'), (61, 'applyChromatic:'), (70, 'applyGrowthSerum:')],
    },
    'mixin/ShearsItemMixin': {'supportsEnchantment': [(34, 'Enchantments.FORTUNE:')],
                             'getEnchantmentValue': [(0, 'bipush 15')]},
    'mixin/SheepMixin': {'apoth_shearFortune': [(7, 'String apoth.sheep_fortune'), (16, 'imul'), (17, 'iadd')]},
    'mixin/TemptGoalMixin': {'apoth_tempting': []},
    'mixin/ThrownTridentMixin': {'init': [], 'startHitEntity': [], 'endHitEntity': []},
    'mixin/TridentItemMixin': {'supportsEnchantment': []},
    'objects/EnderLeadItem': {'canLeash': [], 'interactLivingEntity': [], 'useOn': []},
    'objects/FilteringShelfBlock': {'getBlacklistedEnchantments': [], 'getEnchantPowerBonus': []},
    'objects/GeodeShelfBlock': {'providesStability': []},
    'objects/TreasureShelfBlock': {'allowsTreasure': []},
    'objects/TomeItem': {'isPrimaryItemFor': [], 'applyEnchantments': []},
    'objects/WardenLootModifier': {'doApply': []},
    'Ench$Attributes': {'<clinit>': []},
    'Ench$Enchantments': {'<clinit>': []},
    'table/ApothEnchantmentHelper': {
        'getEnchantmentCost': [],
        'selectEnchantment': [
            (10, 'ItemStack.getEnchantmentValue:'), (231, 'Math.log:'),
            (280, 'RandomSource.nextFloat:'), (287, 'fcmpl'), (288, 'iflt 320'),
            (339, 'EnchantableItem.selectEnchantments:'),
        ],
        'getPossibleEnchantments': [],
        'getQuantaFactor': [],
    },
    'table/Arcana': {'getForThreshold': [], 'adjustWeight': []},
    'table/ApothEnchantmentMenu': {'clickMenuButton': [], 'slotsChanged': [], 'getEnchantmentList': []},
    'table/EnchantmentTableStats': {'gatherStats': [], 'canReadStatsFrom': []},
    'table/EnchantmentTableStats$Builder': {'build': []},
    'table/RavenEnchantmentMenu': {'setPlayerStats': [], 'setRavenStats': [], 'gatherStats': []},
    'table/EnchantingStatRegistry': {'getEterna': [], 'getMaxEterna': [], 'getArcana': [], 'onReload': []},
    'table/infusion/InfusionRecipe': {'matches': [], 'findMatch': [], 'assemble': []},
    'table/infusion/KeepNBTInfusionRecipe': {'assemble': []},
    'EnchantmentInfo': {'load': [], 'getMaxLevel': [], 'getMaxLootLevel': []},
    'asm/EnchHooks': {'getMaxLevel': [], 'getMaxLootLevel': [], 'getTicksCaughtDelay': []},
    'util/MiscUtil': {'getExpCostForSlot': []},
}


def read_json(jar, path):
    return json.loads(jar.read(path), object_pairs_hook=unique_pairs)


def inventory(jar):
    files = sorted(entry.filename for entry in jar.infolist() if not entry.is_dir())
    require(len(set(files)) == len(files), 'duplicate archive entries')
    classes = [path for path in files if path.startswith(PREFIX) and path.endswith('.class')]
    data = [path for path in files if path.startswith('data/')]
    require(len(classes) == 153 and len(data) == 184, 'class or data roster drift')
    mixes = read_json(jar, 'apothic_enchanting.mixins.json')
    coremods = read_json(jar, 'META-INF/coremods.json')
    require(len(mixes['mixins']) == 17 and len(mixes['client']) == 3, 'mixin roster drift')
    require(len(coremods) == 3, 'coremod roster drift')

    recipes = {path: read_json(jar, path) for path in data if path.startswith(DATA + 'recipe/')}
    recipe_types = Counter(recipe['type'] for recipe in recipes.values())
    require(recipe_types == {
        'minecraft:crafting_shaped': 38, 'minecraft:crafting_shapeless': 2,
        'apothic_enchanting:infusion': 18, 'apothic_enchanting:keep_nbt_infusion': 1,
    }, 'recipe roster drift')
    enchants = [path for path in data if path.startswith(DATA + 'enchantment/')]
    stats = [path for path in data if path.startswith(DATA + 'enchanting_stats/')]
    require(len(enchants) == 20 and len(stats) == 26, 'enchantment or stat roster drift')
    overrides = [path for path in data if path.startswith('data/minecraft/enchantment/')]
    require(len(overrides) == 2, 'vanilla enchantment override roster drift')

    return {
        'enchantments': enchants,
        'enchanting_stats': stats,
        'infusion_recipes': {
            path: recipe['type'] for path, recipe in recipes.items()
            if recipe['type'].startswith('apothic_enchanting:')
        },
        'recipe_types': dict(recipe_types),
        'vanilla_enchantment_overrides': overrides,
        'common_mixins': mixes['mixins'],
        'client_mixins': mixes['client'],
        'coremods': coremods,
        'class_sha256': {path: digest(jar.read(path)) for path in classes},
        'data_sha256': {path: digest(jar.read(path)) for path in data},
        'metadata_sha256': {
            path: digest(jar.read(path)) for path in sorted([
                'META-INF/neoforge.mods.toml', 'apothic_enchanting.mixins.json',
                'META-INF/coremods.json', 'META-INF/accesstransformer.cfg', *coremods.values(),
            ])
        },
    }


def audit(jar, javap):
    methods = audit_jar(jar, PIN, javap, PREFIX, METHODS)
    with ZipFile(jar) as archive:
        contents = inventory(archive)
    return {
        'schema_version': 1,
        'claim_scope': 'STATIC_TECHNICAL_CATALOG_ONLY',
        'version': '1.6.2',
        'source_revision': 'Shadows-of-Fire/Apothic-Enchanting@00fbcf00a2f42701645daf8906e54f67ec65a5dc',
        'publisher_file_id': 8797650,
        'mutating_hook': 'NOT_VERIFIED',
        'physical_qa': 'NOT_TESTED',
        'mutation': 'NO_MUTATION',
        'archive_inventory': contents,
        'binary_methods': methods,
    }


SYSTEMS = {
    'candle-arcana', 'enchanting-advancement', 'enchanting-table', 'enchantment-level-limits',
    'enchantment-library', 'ender-lead', 'extraction-and-scrapping', 'fishing-lure-delay',
    'infusion-recipes', 'raven-enchanting-table', 'shearing-fortune', 'special-shelves',
    'table-statistics', 'trident-piercing', 'typed-tomes-and-anvil', 'warden-tendril-loot',
}


def verify_catalog(report, archive, root):
    """Bind the resource census and independently identified systems to the static certificates."""
    contents = report['archive_inventory']
    expected = {f'systems/{name}.md': None for name in SYSTEMS}
    for folder, key in [('enchantments', 'enchantments'), ('infusions', 'infusion_recipes'),
                        ('overrides', 'vanilla_enchantment_overrides'), ('table-stats', 'enchanting_stats')]:
        for path in contents[key]:
            rel = folder + '/' + Path(path).stem.replace('_', '-') + '.md'
            require(rel not in expected, 'duplicate card assignment: ' + rel)
            expected[rel] = path
    cards = {f.relative_to(root).as_posix() for f in root.glob('*/*.md') if f.name != 'INDEX.md'}
    require(cards == expected.keys(), f'card roster drift: {cards ^ expected.keys()}')
    ledger = root.parents[1] / 'meta/PERK-READY-CERTIFICATIONS.json'
    certificates = json.loads(ledger.read_text(encoding='utf-8'), object_pairs_hook=unique_pairs)
    prefix = root.name + '/'
    records = {key[len(prefix):]: value for key, value in certificates['objects'].items() if key.startswith(prefix)}
    require(records.keys() == cards, 'certificate roster drift')
    closure = certificates['providers'][root.name]
    scope = root / 'EXACT-1.6.2-N2-SCOPE.md'
    require(scope.is_file() and closure['evidence'] == scope.relative_to(root.parents[3]).as_posix()
            and closure['universe_closed'] is True and closure['object_count'] == len(cards), 'scope drift')
    identity = {
        'artifact_size_bytes': PIN[0], 'artifact_sha1': PIN[1], 'artifact_sha256': PIN[2],
        'version': report['version'], 'source_revision': report['source_revision'], 'claim_scope': report['claim_scope'],
    }
    require(identity.items() <= closure.items(), 'closure provenance drift')
    for rel, path in expected.items():
        cert = records[rel]
        require(identity.items() <= cert.items(), 'provenance drift: ' + rel)
        require(cert['status'] == 'COMPLETE_PERK_READY' and cert['mutating_hook'] == 'NOT_VERIFIED'
                and cert['physical_qa'] == 'NOT_TESTED' and cert['mutation'] == 'NO_MUTATION',
                'invalid scope for static evidence: ' + rel)
        text = (root / rel).read_text(encoding='utf-8')
        require(scope.name in text and SEAL.name in text, 'missing evidence link: ' + rel)
        if path:
            namespace = path.split('/')[1]
            key = ('infusion/' if rel.startswith('infusions/') else '') + Path(path).stem
            require(namespace + ':' + key in text, 'wrong resource identity: ' + rel)
            check_data_fields(rel, read_json(archive, path), text)


def check_data_fields(rel, data, text):
    if rel.startswith('table-stats/'):
        if 'tag' in data:
            selectors = ['#' + data['tag']]
        elif 'blocks' in data:
            selectors = data['blocks']
        else:
            selectors = [data['block']]
        require(all(key in text for key in selectors), 'wrong stat selector: ' + rel)
        defaults = {'maxEterna': 30, 'eterna': 0, 'quanta': 0, 'arcana': 0, 'clues': 0}
        for field, default in defaults.items():
            value = str(data['stats'].get(field, default)).replace('.', ',')
            origin = 'JSON' if field in data['stats'] else 'default do codec'
            require(f'| `{field}` | {value} | {origin} |' in text, f'{rel}: incorrect {field}')
    if rel.startswith('infusions/'):
        ingredients = data['input']
        for name in ('item', 'tag', 'items'):
            if name in ingredients:
                require(ingredients[name] in text, 'wrong ingredient: ' + rel)
        for key, value in ingredients.get('components', {}).items():
            require(key in text and value in text, 'wrong component predicate: ' + rel)
        output = data['result']
        require(data['type'] in text and f"`{output['id']}` ×{output.get('count', 1)}" in text,
                'wrong serializer or result: ' + rel)
        for field in ('eterna', 'quanta', 'arcana'):
            low = data['requirements'][field]
            high = data['max_requirements'][field] if 'max_requirements' in data else -1
            bound = 'aberto' if high < 0 else f'{high:g}'
            require(f'| {field.title()} | {low:g} | {bound} |' in text, f'{rel}: incorrect {field} range')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--jar', type=Path, required=True)
    parser.add_argument('--javap', default='javap')
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--verify', action='store_true')
    mode.add_argument('--output', type=Path)
    args = parser.parse_args()
    report = audit(args.jar, args.javap)
    if args.verify:
        require(canonical(report) == SEAL.read_text(encoding='utf-8'), 'Apothic Enchanting evidence drift')
        with ZipFile(args.jar) as archive:
            verify_catalog(report, archive, SEAL.parent)
    else:
        args.output.write_text(canonical(report), encoding='utf-8')
    print('PASS: Apothic Enchanting 1.6.2 pinned binary and native resource census')


if __name__ == '__main__':
    main()
