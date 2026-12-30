"""機能対照表と実型番を混同しない。"""
import unittest

from check_overview import check, crossref


class CompatibilityTest(unittest.TestCase):
    def test_mutual_links(self):
        part = dict(PartNumber="8205", CompatiblePartNumbers=["74x405"],
                    Verified=False, isDIP=True, Rarity="")
        row = dict(PartNumber="74x405", CompatiblePartNumbers=["К155ЛА3", "4002", "8205"])
        self.assertEqual(crossref([part], [row]), [])
        self.assertTrue(crossref([], [row]))
        self.assertTrue(crossref([part], []))
        self.assertTrue(crossref([part], [row, row]))
        self.assertEqual(check([part]), [])
        for bad in [["7405"], ["74x405", "74x405"], [None], "74x405"]:
            self.assertTrue(check([dict(part, CompatiblePartNumbers=bad)]))

    def test_leads_are_not_inventory(self):
        from check_comparisons import render
        lead = dict(PartNumber="D100D", GenericPartNumber="74x00", Origin="RFT",
                    Reference="SN7400N", Source="https://example.org/",
                    Verification="research-lead", Planned=False)
        self.assertIn("D100D", render([], [lead], {"74x00"}))
        for parts, leads, numbers in [([lead], [lead], None), ([], [lead, lead], None),
                                      ([], [lead], {"74x03"})]:
            with self.assertRaises(ValueError):
                render(parts, leads, numbers)
