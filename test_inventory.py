import unittest
from inventory import available


class Capacity(unittest.TestCase):
    def test_odd_and_full(self):
        self.assertEqual(available(48, 35, 6), (3, 1))
        self.assertEqual(available(24, 20, 4), (0, 0))

    def test_invalid(self):
        for allocation in [(12, 10, 3), (12, -1, 0), (0, 0, 0)]:
            with self.assertRaises(ValueError):
                available(*allocation)
