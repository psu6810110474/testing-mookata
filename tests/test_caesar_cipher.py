import unittest
from coe_number.caesar_cipher import caesar_cipher

class TestCaesarCipher(unittest.TestCase):
    def test_give_middle_Outz_shift_2_return_okffng_Qwvb(self):
        result = caesar_cipher("middle-Outz", 2)
        self.assertEqual(result, "okffng-Qwvb")

    def test_give_Always_Look_on_the_Bright_Side_of_Life_shift_5_return_Fqbfdx_Qttp_ts_ymj_Gwnlmy_Xnij_tk_Qnkj(self):
        result = caesar_cipher("Always-Look-on-the-Bright-Side-of-Life", 5)
        self.assertEqual(result, "Fqbfdx-Qttp-ts-ymj-Gwnlmy-Xnij-tk-Qnkj")

    def test_give_abc_shift_3_return_def(self):
        result = caesar_cipher("abc", 3)
        self.assertEqual(result, "def")

    def test_give_xyz_shift_3_return_abc(self):
        result = caesar_cipher("xyz", 3)
        self.assertEqual(result, "abc")

    def test_give_hello_shift_26_return_hello(self):
        result = caesar_cipher("hello", 26)
        self.assertEqual(result, "hello")
