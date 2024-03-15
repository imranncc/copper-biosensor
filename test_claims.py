import unittest
from claims import discrepancies


class CaptionTests(unittest.TestCase):
    rows = [(0, 1), (0, 3), (1, 4)]

    def test_precision_is_part_of_the_claim(self):
        self.assertEqual(discrepancies(self.rows, '2', '2', '0.57'), [])
        self.assertEqual(discrepancies(self.rows, '2', '2', '0.570'), ['r2'])
        self.assertEqual(discrepancies(self.rows, '1', '3', '0.57'), ['slope', 'intercept'])

    def test_half_even(self):
        self.assertEqual(discrepancies([(0, 1), (2, 2), (4, 3)], '0', '1', '1'), [])

    def test_missing_statistic(self):
        with self.assertRaises(ValueError):
            discrepancies(self.rows, '2', '', '1')
