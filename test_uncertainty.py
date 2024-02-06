import unittest
from fractions import Fraction as F
from uncertainty import estimate


class EstimateTests(unittest.TestCase):
    rows = [(0, 1), (1, 4), (2, 3)]

    def test_distinct_errors(self):
        p = estimate(self.rows, 1)
        self.assertEqual((p['residual_df'], p['mse'], p['leverage']), (1, F(8, 3), F(1, 3)))
        self.assertAlmostEqual(p['slope_se']**2, 4/3)
        self.assertAlmostEqual(p['mean_se']**2, 8/9)
        self.assertAlmostEqual(p['prediction_se']**2, 32/9)

    def test_boundary_and_extrapolation(self):
        self.assertEqual(estimate(self.rows, 0)['leverage'], F(5, 6))
        self.assertEqual(estimate(self.rows, 2)['leverage'], F(5, 6))
        for x in (F(-1, 1000), F(2001, 1000)):
            with self.assertRaisesRegex(ValueError, 'outside'):
                estimate(self.rows, x)

    def test_zero_scatter_flag(self):
        self.assertTrue(estimate([(0, 2), (1, 3), (2, 4)], 1)['zero_residual_variance'])
