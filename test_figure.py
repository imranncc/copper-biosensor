import unittest
from xml.etree import ElementTree as ET
from figure import draw, verify


class FigureTests(unittest.TestCase):
    rows = [(0, 2), (1, 6), (2, 6), (2, 6)]

    def test_independent_geometry(self):
        root = ET.fromstring(draw(self.rows))
        dots = root.findall('.//{*}circle')
        self.assertEqual(len(dots), 8)
        self.assertEqual([d.get('cx') for d in dots[::2]], ['100.000', '410.000', '720.000', '720.000'])
        # Regression gives intercept 30/11 and slope 20/11.
        self.assertEqual(dots[0].get('cy'), '262.000')
        self.assertEqual(dots[2].get('cy'), '104.333')
        self.assertEqual(dots[3].get('cy'), '338.000')

    def test_perfect_negative_fit(self):
        root = ET.fromstring(draw([(1, -1), (0, 0), (-1, 1)]))
        self.assertEqual([d.get('cy') for d in root.findall('.//{*}circle')[1::2]], ['398.000']*3)

    def test_tamper_or_stale_source(self):
        svg = draw(self.rows).encode()
        verify(self.rows, svg)
        for candidate in (svg.replace(b'262.000', b'250.000'), svg + b'<script/>',
                          svg.replace(b'R', b'X'), draw(self.rows[:-1]).encode()):
            with self.assertRaises(ValueError):
                verify(self.rows, candidate)
