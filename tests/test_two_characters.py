import unittest
from coe_number.two_characters import two_characters

class TestTwoCharacters(unittest.TestCase):
    def test_give_beabeefeab_return_5(self):
        result = two_characters("beabeefeab")
        self.assertEqual(result, 5)

    def test_give_aba_return_3(self):
        result = two_characters("aba")
        self.assertEqual(result, 3)

    def test_give_aaaa_return_0(self):
        result = two_characters("aaaa")
        self.assertEqual(result, 0)

    def test_give_abcde_return_2(self):
        result = two_characters("abcde")
        self.assertEqual(result, 2)

    def test_give_abaacdabd_return_4(self):
        # abaacdabd -> bdbd (len 4)
        result = two_characters("abaacdabd")
        self.assertEqual(result, 4)
