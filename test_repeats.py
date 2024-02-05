import unittest
from fractions import Fraction as F
from repeats import partition
from fit import fit


class PartitionTests(unittest.TestCase):
    def test_unbalanced_identity(self):
        rows = [(0, 1), (0, 3), (1, 7), (2, 5), (2, 7), (2, 9)]
        parts = partition(rows)
        self.assertEqual([g['count'] for g in parts['levels']], [2, 1, 3])
        self.assertEqual((parts['pure_ss'], parts['pure_df'], parts['lack_df']), (10, 3, 1))
        self.assertEqual(parts['lack_ss'] + 10, sum(r*r for r in fit(rows).residuals))
        self.assertEqual(parts, partition(reversed(rows)))

    def test_no_repeats_is_not_perfect_repeatability(self):
        p = partition([(0, 1), (1, 2), (2, 4)])
        self.assertEqual((p['pure_df'], p['lack_ss']), (0, F(1, 6)))

    def test_two_levels_have_no_shape_check(self):
        p = partition([(0, 1), (0, 3), (1, 4)])
        self.assertEqual((p['lack_df'], p['pure_ss']), (0, 2))

    def test_high_r2_can_hide_curvature(self):
        rows = [(x, 100*x + x*x) for x in range(5) for _ in range(2)]
        self.assertGreater(fit(rows).r2, F(999, 1000))
        p = partition(rows)
        self.assertEqual((p['pure_ss'], p['lack_ss']), (0, 28))
