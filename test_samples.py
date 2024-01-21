import unittest
from fractions import Fraction as F
from samples import parse


class TableTests(unittest.TestCase):
    def test_decimal_and_repeat(self):
        self.assertEqual(parse("x,y\r\n-1,0.1\r\n-1,0.1"), ((-1, F(1, 10)),)*2)

    def test_no_silent_row_loss(self):
        for bad in ("", "y,x\n1,2", "x,y", "x,y\n1", "x,y\n1,2,3",
                    "x,y\n1,2\n\n3,4", "x,y\n1,2\n3,", 'x,y\n1,"2'):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                parse(bad)

    def test_bounded_finite_numbers(self):
        for bad in ("NaN", "inf", "1e30", "0.0000001", "1/3", " 1"):
            with self.assertRaisesRegex(ValueError, "line 2"):
                parse("x,y\n1," + bad)
        with self.assertRaises(ValueError):
            parse("x,y\n" + "1,2\n"*501)
