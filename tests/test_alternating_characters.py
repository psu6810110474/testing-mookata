import unittest
from coe_number.alternating_characters import alternating_characters

class TestAlternatingCharacters(unittest.TestCase):
    def test_give_aaaa_return_3(self):
        result = alternating_characters("aaaa")
        self.assertEqual(result, 3)

    def test_give_bbbbb_return_4(self):
        result = alternating_characters("bbbbb")
        self.assertEqual(result, 4)

    def test_give_abababab_return_0(self):
        result = alternating_characters("abababab")
        self.assertEqual(result, 0)

    def test_give_bababa_return_0(self):
        result = alternating_characters("bababa")
        self.assertEqual(result, 0)

    def test_give_aaabbb_return_4(self):
        result = alternating_characters("aaabbb")
        self.assertEqual(result, 4)
