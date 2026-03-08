import unittest
from coe_number.grid_challenge import grid_challenge

class TestGridChallenge(unittest.TestCase):
    def test_give_abc_ade_efg_return_YES(self):
        grid = ["abc", "ade", "efg"]
        result = grid_challenge(grid)
        self.assertEqual(result, "YES")

    def test_give_ebacd_fghij_olmkn_trpqs_xywuv_return_YES(self):
        grid = ["ebacd", "fghij", "olmkn", "trpqs", "xywuv"]
        result = grid_challenge(grid)
        self.assertEqual(result, "YES")

    def test_give_mpxz_abcd_wlmf_return_NO(self):
        grid = ["mpxz", "abcd", "wlmf"]
        result = grid_challenge(grid)
        self.assertEqual(result, "NO")

    def test_give_abc_hjk_mpq_rtv_return_YES(self):
        grid = ["abc", "hjk", "mpq", "rtv"]
        result = grid_challenge(grid)
        self.assertEqual(result, "YES")

    def test_give_abc_bbc_ccb_return_YES(self):
        grid = ["abc", "bbc", "ccb"]
        result = grid_challenge(grid)
        self.assertEqual(result, "YES")
