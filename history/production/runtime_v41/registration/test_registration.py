import csv
import io
import unittest
from unittest.mock import patch
from . import FIELDS, inventory, mask_report, read_map, register, requirements


class Structure(unittest.TestCase):
    def rows(self, *pairs):
        f = io.StringIO()
        w = csv.DictWriter(f, FIELDS)
        w.writeheader()
        for path, a, b in pairs:
            w.writerow({"层路径": path, "起帧": a, "止帧": b, "源画布": "1672×941"})
        f.seek(0)
        with patch("pathlib.Path.open", return_value=f):
            return read_map("mock.csv")

    def test_template(self):
        self.assertEqual(self.rows(), [])
        with patch("pathlib.Path.open", return_value=io.StringIO("包,源内分件\nP,clean star\n")):
            self.assertEqual(requirements("mock.csv", "P"), ["clean", "star"])

    def test_random_access(self):
        rows = self.rows(("组/star", "F0629", 630), ("clean", "", ""), ("复合/C", 631, 632))
        for n, active in [(631, [2]), (629, [0]), (630, [0]), (628, []), (631, [2])]:
            report = inventory(rows, ["star", "clean", "dial"], n)
            self.assertEqual(report["active"], active)
            self.assertEqual(report["pending"], [1])
            self.assertEqual(report["missing"], ["dial"])
            self.assertEqual(report["unmeasured"], [0, 1, 2])
        self.assertEqual(inventory(rows, ["diamond"], 0)["conflicts"], ["star"])

    def test_domain(self):
        self.rows(("a", 0, 8856))
        for n in (-1, 8857, "Kr1"):
            with self.assertRaises(ValueError):
                self.rows(("a", 0, n))
        with self.assertRaises(ValueError):
            self.rows(("a", 3, 2))

    def test_fit(self):
        a = dict(shoulder_L=[0, 0], shoulder_R=[2, 0], eye_L=[0, -1], eye_R=[1, -1])
        b = {k: [10-2*y, 20+2*x] for k, (x, y) in a.items()}
        for mode in ("both", "eyes", "shoulders"):
            r = register(a, b, mode)
            self.assertAlmostEqual(r["degrees"], 90)
            self.assertAlmostEqual(r["scale"], 2)
            self.assertAlmostEqual(r["fit_rms"], 0)
        b.update(eye_L=[12, 17], tips=[1, 1])
        r = register(a, b)["residuals"]
        self.assertEqual(r["eye_L"]["dy"], 3)
        self.assertIsNone(r["tips"])

    def test_invalid_fit(self):
        for p in (None, [0, 0], [float("nan"), 0]):
            a = dict(shoulder_L=[0, 0], shoulder_R=p)
            with self.assertRaises(ValueError):
                register(a, a)

    def setUp(self):
        self.parts = dict(clean=[[0, 0, 9]], star=[[0, 1, 2]])
        self.keep = {k: [[0, 3, 6]] for k in ("hair", "ear_tips", "chest", "star", "dial")}

    def test_protection(self):
        r = mask_report("Argon", [10, 1], self.parts, self.keep, [[0, 0, 10], [0, 3, 6]])
        self.assertEqual(r["blocked"], [[0, 1, 2], [0, 3, 6]])
        self.assertEqual(r["review"], [[0, 0, 1], [0, 2, 3], [0, 6, 9]])
        self.assertEqual(r["uncovered"], [[0, 9, 10]])
        self.assertEqual(r["overlap_by_mask"]["protect/hair"], 3)

    def test_fail_closed(self):
        self.assertFalse(mask_report("Argon", [10, 1], self.parts, self.keep)["manual_supplied"])
        del self.keep["hair"]
        self.assertEqual(mask_report("Argon", [10, 1], self.parts, self.keep, [[0, 6, 7]])["review"], [])
        with self.assertRaises(ValueError):
            mask_report("Argon", [10, 1], self.parts, self.keep, [[0, 0, 11]])

    def test_carbon(self):
        with self.assertRaises(ValueError):
            mask_report("Carbon", [10, 1], self.parts, {})
        self.parts["diamond"] = self.parts.pop("star")
        keep = {k: [[0, 4, 6]] for k in ("hair", "ear_tips", "chest", "diamond")}
        r = mask_report("Carbon", [10, 1], self.parts, keep, [[0, 4, 5]])
        self.assertEqual(r["blocked"], [[0, 4, 5]])
