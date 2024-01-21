import unittest
from fractions import Fraction as F
from fit import fit


class FitTests(unittest.TestCase):
    def test_offset_survives_translation(self):
        offset = 10**20
        result = fit([(offset + i, 7 - 3*i) for i in range(3)])
        self.assertEqual(result, (-3, 7 + 3*offset, 1, (0, 0, 0)))

    def test_replicates_count_separately(self):
        result = fit([(0, 1), (0, 3), (1, 4)])
        self.assertEqual(result, (2, 2, F(4, 7), (-1, 1, 0)))

    def test_undefined_or_trivial(self):
        for rows in ([(0, 1), (1, 2)], [(0, i) for i in range(3)],
                     [(i, 1) for i in range(3)]):
            with self.assertRaises(ValueError):
                fit(rows)

    def test_missing_column_or_float(self):
        with self.assertRaises(ValueError):
            fit([(1, 1), (2,), (3, 3)])
        with self.assertRaises(TypeError):
            fit([(1, 1), (2, 2.0), (3, 3)])
