import json
from pathlib import Path
import unittest
import tom


def registry():
    path = Path(__file__).resolve().parents[2] / "config_v4_1/anchors_registry.json"
    return json.loads(path.read_text(encoding="utf-8-sig"))


class Structure(unittest.TestCase):
    def test_sheet(self):
        plates = tom.build("sequence")
        self.assertEqual(tuple(p.name for p in plates), tom.STATES)
        for p in plates:
            self.assertEqual(tuple(p.layers), tom.LAYERS)
            self.assertEqual(p, tom.build(p.name))
            self.assertEqual(bool(p.layers["glass_seed"]), p.plane == "L-Glass")
        self.assertEqual([k for k,v in plates[-1].layers.items() if v], ["glass_seed"])
        self.assertGreater(plates[1].mark[0], 200)
        self.assertLess(plates[2].mark[0], 200)
        self.assertTrue(plates[2].layers["juice"][1].dots)

    def test_keys(self):
        shapes = set()
        for f in range(8530, 8695):
            p = tom.paper_at(f)
            self.assertEqual(p.plane, "L-Paper")
            self.assertTrue(p.layers["calyx"] and p.layers["dots"])
            self.assertEqual(bool(p.layers["dimple"]), 8567 <= f <= 8626)
            self.assertEqual(len(p.layers["drop"]), int(8621 <= f <= 8626))
            for k in ("split", "juice"):
                self.assertEqual(bool(p.layers[k]), f >= 8627)
            self.assertEqual(tom.Style().orange in repr(p), f >= 8627)
            if p.name == "dent":
                shapes.add(p.layers["skin"])
        self.assertEqual(len(shapes), 4)
        self.assertEqual(tom.paper_at(8620).layers["skin"], tom.paper_at(8621).layers["skin"])
        for f in range(8695, 8711):
            self.assertIsNone(tom.paper_at(f))

    def test_pending(self):
        data = registry()
        p = data["anchors"][tom.ANCHOR]["parameters"]
        self.assertEqual((*p["table_shake"], p["table_shift_px"]), tom.SHAKE)
        self.assertEqual(tom.Glass.from_registry(data).xy,
                         None if p["screen_xy"] is None else tuple(p["screen_xy"]))
        for g in (tom.Glass(), tom.Glass(None, 8627), tom.Glass((12, 13))):
            with self.assertRaises(ValueError):
                g.position(8654)

    def test_reject(self):
        data = registry()
        data["anchors"][tom.ANCHOR]["sources"][0]["shot"] = "VI-S7"
        with self.assertRaises(ValueError):
            tom.Glass.from_registry(data)
        for xy in ((1280, 4), (float("nan"), 6), (True, 1)):
            with self.assertRaises(ValueError):
                tom.Glass(xy, 8627)
        for f in (8626, 8637):
            with self.assertRaises(ValueError):
                tom.Glass((24, 8), f)
        for key in ("orange", "gold"):
            with self.assertRaises(ValueError):
                tom.Style(**{key: "#e1445c"})

    def test_lock(self):
        for contact in range(8627, 8637):
            g = tom.Glass((101, 240), contact)
            self.assertIsNone(g.position(contact-1))
            for f in range(contact, 8695):
                self.assertEqual(g.position(f), (101, 240))
            self.assertIsNone(g.position(8695))
            self.assertTrue(g.verify(8654, (103, 240)))
            self.assertFalse(g.verify(8654, (103, 241)))
            self.assertFalse(g.verify(8660, (105, 240)))
            self.assertEqual(tom.reverse_table(101, 240), (1178, 240))
            self.assertFalse(g.verify(8655, (1178, 240)))

    def test_zero_placeholder(self):
        data = registry()
        entry = data["anchors"][tom.ANCHOR]
        entry["measured"] = None
        entry["parameters"]["screen_xy"] = [0, 0]
        with self.assertRaises(ValueError):
            tom.Glass.from_registry(data)
