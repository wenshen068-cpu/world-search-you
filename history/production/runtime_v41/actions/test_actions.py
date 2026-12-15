import json
import unittest
from math import dist
from pathlib import Path

from . import sample as s, capture, SHOTS, tom

CONFIG = Path(__file__).resolve().parents[2] / "config_v4_1"


def read(name):
    return json.loads((CONFIG/name).read_text(encoding="utf-8-sig"))


class Actions(unittest.TestCase):
    def test_manifest_random_access(self):
        doc = read("shots_manifest_prod.json")
        self.assertEqual((doc["fps"],doc["canvas"]),(30,[1280,720]))
        ids = {k for k,a,b in SHOTS}
        self.assertEqual(SHOTS,tuple((r["id"],r["start"],r["end"])
                                    for r in doc["shots"] if r["id"] in ids))
        states = {f:s(f) for k,a,b in SHOTS for f in range(a,b+1)}
        self.assertEqual(len(states),893)
        for f in reversed(states):
            self.assertEqual(states[f],s(f))
        for f in (2776,2899,5593,6221,8566,8711):
            self.assertRaises(ValueError,s,f)
        self.assertRaises(TypeError,s,5890.0)

    def test_seams(self):
        for f in (2831,5681,5798,5890,5996,6101,8620):
            keys = ("arrow","paw")
            if f==6101:
                keys += ("long","bottom_cue")
            if f==8620:
                keys += ("held","plate_origin")
            for key in keys:
                if f==5681 and key=="paw":
                    self.assertIsNone(s(f)[key])
                    self.assertIsNotNone(s(f+1)[key])
                    continue
                self.assertEqual(s(f).get(key),s(f+1).get(key),(f,key))

    def test_cat(self):
        self.assertEqual({s(f)["arrow"] for f in range(2805,2818)},{(408,480)})
        self.assertEqual([s(f)["arrow"][0] for f in range(2825,2829)],[343,341,341,340])
        self.assertTrue(0<s(2829)["pressure"]<s(2830)["pressure"]<1)
        for f in range(2831,2899):
            d = s(f)
            self.assertEqual(d["arrow"],d["paw"])
            self.assertEqual(d["pressure"],1)
            self.assertEqual(d["flat"],f>=2835)
            self.assertEqual(abs(d["tail_dy"]),2 if 2858<=f<=2863 or 2870<=f<=2875 else 0)

    def test_retreat(self):
        self.assertEqual({s(f)["arrow"] for f in range(5632,5637)},{(340,480)})
        self.assertEqual({s(f)["arrow"] for f in range(5660,5753)},{(272,480)})
        self.assertEqual(max(s(f)["arrow"][0] for f in range(5753,5777)),274)
        self.assertEqual(s(5776)["arrow"],(272,480))

    def test_chase(self):
        self.assertEqual(s(5804)["paw"],s(5807)["paw"])
        self.assertLess(s(5805)["arrow"][0],272)
        self.assertLess(s(5808)["paw"][0],340)
        for f,a,p in [(5822,(-68,0),(0,0)),(5824,(-62,8),(0,0)),
                      (5836,(-26,56),(6,32)),(5848,(16,112),(16,88))]:
            for key,point in (("arrow",a),("paw",p)):
                self.assertEqual(s(f)[key],(250+point[0],480+point[1]))
        self.assertEqual(dist(s(5822)["arrow"],s(5848)["arrow"]),140)
        gaps = [s(f)["gap"] for f in range(5822,5891)]
        for a,b in zip(gaps,gaps[1:]):
            self.assertLessEqual(b,a+1e-8)
        for f in range(5849,5891):
            d = s(f)
            self.assertLess(d["arrow"][0],d["paw"][0])
            self.assertEqual(4<=d["gap"]<=6,f>=5879)
            self.assertLess(dist(d["arrow"],s(f-1)["arrow"]),18)

    def test_paper(self):
        g = capture(5890,(400,410),8633)
        self.assertRaises(ValueError,capture,5891,(400,410))
        for f in range(5799,5997):
            d = s(f,glass=g)
            self.assertEqual(d["sample_due"],f==5890)
            self.assertAlmostEqual(dist(d["paw"],d["stain"]),dist((282,332),g.xy))
            if f>=5891:
                self.assertEqual(d["clamp"],f>=5968)
                self.assertEqual(d["taut"],5968<=f<5973)
                self.assertEqual(d["release"],f==5973)
            if f>=5981:
                self.assertEqual(d["gap"],68)
                self.assertEqual(s(f,paw_width=72)["gap"],72)

    def test_difference(self):
        self.assertFalse(s(5997)["probe"])
        for key,f in (("table",6018),("paw",6044),("hand",6070)):
            self.assertTrue(s(f-1)[key])
            self.assertFalse(s(f)[key])
        self.assertEqual(s(6084)["short"],tuple(s(f)["arrow"] for f in range(2818,2832)))
        self.assertEqual([f for f in range(6071,6157) if s(f)["bottom_cue"]],list(range(6095,6137)))
        self.assertEqual(sum(s(f)["compression_px"]>0==s(f-1)["compression_px"]
                             for f in range(6137,6157)),2)
        self.assertEqual(s(6156)["ruler"],0)
        self.assertEqual(s(6214)["lid"],0)
        self.assertEqual(s(6214)["centers"],s(6220)["centers"])

    def test_tom(self):
        g = tom.Glass.from_registry(read("anchors_registry.json"))
        self.assertEqual(s(5890,glass=g)["stain"],g.xy)
        self.assertIsNone(s(8657)["seed"])
        self.assertTrue(s(8657,glass=tom.Glass((400,410)))["pending"])
        self.assertRaises(ValueError,tom.Glass,(400,410),8637)
        g = capture(5890,(400,410),8633)
        for f in range(8567,8711):
            d = s(f,glass=g)
            plate = tom.paper_at(f)
            self.assertEqual(d["plate"],plate.name if plate else None)
            self.assertEqual(d["held"],f<8653)
            self.assertEqual(d["wet"],8621<=f<=8626)
            self.assertTrue(g.verify(f,d["seed"]))
            self.assertEqual(bool(d["selection"]),8637<=f<8688)
            if d["selection"]:
                (x,y),(u,v) = d["selection"]
                self.assertTrue(x<u and y>v)
                # TOM burst 在 y<=94 的右侧轮廓控制点上界为 231。
                self.assertGreater(x,d["plate_origin"][0]+231)
        self.assertEqual(s(8626)["arrow"],s(8636)["arrow"])
        self.assertEqual(s(8657)["table_dx"],4)
        self.assertEqual(s(8660)["table_dx"],0)
        self.assertGreater(s(8688)["arrow"][0],s(8687)["selection"][1][0])
        self.assertEqual(s(8710)["arrow"],(640,360))



