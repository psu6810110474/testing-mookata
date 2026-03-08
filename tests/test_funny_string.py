import unittest
from coe_number.funny_string import funny_string

class TestFunnyString(unittest.TestCase):
    def test_give_acxz_return_Funny(self):
        result = funny_string("acxz")
        self.assertEqual(result, "Funny")

    def test_give_bcxz_return_NotFunny(self):
        result = funny_string("bcxz")
        self.assertEqual(result, "Not Funny")

    def test_give_lmnop_return_Funny(self):
        result = funny_string("lmnop")
        self.assertEqual(result, "Funny")

    def test_give_ivvkx_return_NotFunny(self):
        result = funny_string("ivvkx")
        self.assertEqual(result, "Not Funny")

    def test_give_ivvkz_return_NotFunny(self):
        result = funny_string("ivvkz")
        self.assertEqual(result, "Not Funny")
