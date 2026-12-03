#!/usr/bin/env python3
"""Guard the typed operands used to compare shifted constant pools."""
import unittest
from types import SimpleNamespace

from alexscaves_1010_armor_material_audit import AuditError
from alshanex_51_end_mayhem import normalize_method


class ScopedComparisonTests(unittest.TestCase):
    def normalize(self, tag, value, opcode, operand, bootstraps=(), index=1):
        reader = SimpleNamespace(
            pool=[None] * index + [(tag, None)],
            resolve={index: value}.__getitem__,
            attributes={'bootstrap_methods': bootstraps},
        )
        return normalize_method('example/Class', reader, {'code_sha256': 'raw'},
                                {0: (opcode, operand, '')})

    def test_class_and_string_literals_remain_distinct(self):
        class_constant = self.normalize(7, 'example/Class', 'ldc', '#1')
        shifted_class = self.normalize(7, 'example/Class', 'ldc', '#3', index=3)
        string_constant = self.normalize(8, 'example/Class', 'ldc', '#1')
        self.assertEqual(class_constant, shifted_class)
        self.assertNotEqual(class_constant, string_constant)

    def test_bootstrap_target_survives_reindexed_constant_pool(self):
        signature = [12, 'get', '()Ljava/util/function/Supplier;']
        original = {'handle': {'reference_kind': 6}, 'arguments': ['targetA']}
        changed = {'handle': {'reference_kind': 6}, 'arguments': ['targetB']}
        first = self.normalize(18, [18, 0, signature], 'invokedynamic', '#1, 0', [original])
        shifted = self.normalize(18, [18, 1, signature], 'invokedynamic', '#2,0',
                                 [changed, original], index=2)
        other = self.normalize(18, [18, 0, signature], 'invokedynamic', '#1, 0', [changed])
        self.assertEqual(first, shifted)
        self.assertNotEqual(first, other)

    def test_switch_is_rejected_without_a_case_table(self):
        with self.assertRaisesRegex(AuditError, 'scoped control flow'):
            self.normalize(0, None, 'tableswitch', '{')


if __name__ == '__main__':
    unittest.main()
