import unittest
from support import holdouts


class SupportTests(unittest.TestCase):
    def test_remove_whole_level(self):
        rows = [(0, 0), (0, 0), (2, 8), (2, 12), (7, 7)]
        first, mid, last = holdouts(rows)
        self.assertEqual([first['status'], last['status']], ['edge', 'edge'])
        self.assertEqual((mid['span'], mid['prediction'], mid['errors']), (7, 2, [6, 10]))
        changed = holdouts(rows + [(2, 999)])[1]
        self.assertEqual(changed['prediction'], 2)
        self.assertEqual(changed['max_abs'], 997)

    def test_no_score_without_support(self):
        for ys, reason in [([(0, 1), (1, 2), (2, 4)], 'too few rows'),
                           ([(0, 1), (0, 1), (1, 9), (2, 1)], 'flat training response')]:
            mid = holdouts(ys)[1]
            self.assertEqual(mid['status'], reason)
            self.assertNotIn('errors', mid)
