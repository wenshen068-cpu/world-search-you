"""Numerical and in-memory vector contract checks. All layout inputs are fixtures."""
import json
import math
from pathlib import Path
import subprocess
import unittest
from xml.etree import ElementTree as ET

from .. import playback
from . import at, vectors, TOKENS, HANDS

HERE = Path(__file__).resolve().parent
FIXTURE = dict(center=(800,300),radius=295,axis=90,shoulder=(100,0))
B = dict(arcClip="local", vacancy="empty", nameLeft=735, visibility="back")


def q(f, **kwargs):
    return at(f, **{**FIXTURE, **kwargs})


def xml(s):
    return ET.fromstring('<svg>'+s+'</svg>')


class TestDial(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.palette, cls.reference = json.loads(subprocess.check_output([
            "node","-e","const m=require('../../acceptance/SIGN-DIAL/v002/source/dial.cjs');"
            "process.stdout.write(JSON.stringify([m.themes,m.build('B').dial]))"
        ],cwd=HERE))

    def test_all_frames(self):
        for f in range(8857):
            d = q(f)
            p = playback.at(f)
            if not p:
                self.assertEqual(d["phase"] != "off",
                    2312 <= f <= 2323 or 5891 <= f <= 5996 or 6857 <= f <= 7011, f)
            else:
                self.assertEqual(d["number"],p.spec.number)
                a,z = p.spec.entry,p.spec.exit
                if f < a or f >= z+4:
                    self.assertEqual(d["phase"],"off")
                elif f < a+2:
                    self.assertEqual(d["phase"],"rails")
                elif f < z:
                    self.assertEqual(d["phase"],"full")
                elif d["number"] != 9:
                    self.assertEqual(d["phase"],"rails" if f < z+2 else "off")
            if d["hands"]:
                self.assertEqual(d["hands"],HANDS)
            if d.get("parked") is False:
                self.assertTrue(3092 <= f <= 3100 or 7798 <= f <= 7825)

    def test_locked(self):
        for a,z in [(593,612),(8342,8351)]:
            for f in range(a,z+1):
                self.assertAlmostEqual(q(f)["rotation"]-q(f-1)["rotation"],-.075)
        self.assertEqual([at(f)["moving"] for f in (1883,1894,1900,1906)],[-3,-2,1,0])
        requests = [(at(f),dict(original=dict(center=[100,200],arc="arc",
            nodes=list("abcd" if f<1000 else "ab")))) for f in (561,612,1894,1906)]
        results = vectors(requests,{})
        self.assertEqual([len(list(xml(s).iter("use"))) for s in results],[1,5,3,3])
        self.assertIn("rotate(-2 ",results[2])
        self.assertNotIn("path",''.join(results))

    def test_actions(self):
        self.assertEqual([q(f)["rotation"] for f in (3065,3077,3091,3096)],[1,2,-2,5])
        self.assertAlmostEqual(q(3096)["satRatio"],1.06)
        self.assertTrue(q(3101)["parked"])
        for kwargs in [dict(radius=140),dict(scale=.5),dict(blocked=True),dict(legible=False)]:
            for f in (3096,7798):
                self.assertTrue(q(f,**kwargs)["parked"])
        d = q(3686)
        self.assertEqual(d["center"],(885,300))
        self.assertAlmostEqual((d["rotation"]+54-math.degrees(math.atan2(-95,-120)))%360,0)
        self.assertEqual([q(f)["rotation"] for f in (5221,5229,5238,5254)],[1.75,3.5,5.25,5.25])
        self.assertTrue(q(5239)["palm"])
        for a,z in [(5400,5471),(6574,6601),(7805,7823),(5891,5996),(6869,6960)]:
            self.assertEqual(len({tuple(q(f)[k] for k in ("rotation","main","sub","satAngle"))
                                  for f in range(a,z+1)}),1)
        self.assertEqual(at(5424)["sub"],98)
        self.assertAlmostEqual(q(6606)["rotation"]+72+324/17,90)
        self.assertNotEqual(q(6606)["sub"],q(6605)["sub"])
        angles = [at(f)["rotation"] for f in range(7793,7806)]
        self.assertTrue(all(x<y for x,y in zip(angles,angles[1:])))
        self.assertEqual((angles[5],angles[-1]),(1.5,5.75))
        self.assertEqual(at(7798)["reduction"],.38)
        self.assertEqual({at(f)["sub"] for f in range(7784,7824)},{103})

    def test_reference(self):
        # Compare every primitive and paint attribute, independent of group IDs.
        a,b,small,big = vectors([(at(5424),B),(at(7798),{}),
                                 (q(8342,radius=179),{}),(q(8342,radius=180),{})],self.palette)
        def primitives(s):
            return [e.attrib for e in xml(s).iter() if e.tag in ("circle","path")]
        self.assertEqual(primitives(b),primitives(self.reference))
        self.assertIn('opacity="0.62"',b)
        self.assertIn('width="693"',a)
        self.assertIn('rotate(98)',a)
        self.assertEqual(len(primitives(big))-len(primitives(small)),48+34)
        self.assertEqual(q(8342,radius=179)["minor"],17)
        self.assertEqual(q(8342,radius=180)["inner"],60)
        self.assertEqual(q(3096)["inner"],12)
        for key in TOKENS:
            self.assertIn(self.palette["warm"][key],b)
        with self.assertRaisesRegex(ValueError,"missing resolved"):
            vectors([(at(7798),{})],dict(warm=dict(self.palette["warm"],dial_glint=None)))
        with self.assertRaisesRegex(ValueError,"missing center"):
            vectors([(at(3096),B)],self.palette)

    def test_config(self):
        config = HERE.parents[1]/"config_v4_1"/"shots_manifest_prod.json"
        d = json.loads(config.read_text(encoding="utf8"))["dial"]
        self.assertEqual(d["decision"],"D-13")
        self.assertEqual(d["locked_arcs"],["0001","0002"])
        self.assertEqual(d["flash"],[2312,2323])
        self.assertEqual(d["reassemble"],[6857,6868])
        self.assertEqual(d["full_stop"],6869)
        self.assertEqual(d["paper_static"],at(5968)["shot"])
        self.assertEqual(vectors([(at(5424),{})]),vectors([(at(5424),dict(nameLeft=735))]))

    def test_global_palette(self):
        palette = json.loads((HERE.parents[1]/"config_v4_1"/"palette.json").read_text(encoding="utf8"))
        requests = [(at(5424),B),(at(7798),{})]
        for theme in ("indigo","warm"):
            for token in ("paper",*TOKENS):
                self.assertEqual(palette[theme][token], self.palette[theme][token])
        self.assertEqual(vectors(requests),vectors(requests,self.palette))
        alternate = dict(palette, warm=palette["indigo"])
        self.assertNotEqual(vectors(requests),vectors(requests,alternate))
        self.assertTrue(at(7798,avoid=[(890,140,910,170)])["parked"])
        self.assertFalse(at(7798,avoid=[(0,0,10,10)])["parked"])

    def test_partial_masks(self):
        parts = vectors([(q(f),B) for f in (3093,3686,5239,6606)])
        for s in parts:
            self.assertIn("url(#back)",s)
            xml(s)
        self.assertIn("url(#empty)",parts[1])
        for i in (0,2,3):
            self.assertIn("url(#local)",parts[i])

    def test_nonplayback(self):
        arc = dict(shortArc=dict(center=[1,2],radius=100,start=25,end=34,width=1),
                   darkPurple=self.palette["warm"]["dial_saturn_purple"])
        fragments = dict(fragments=[dict(offset=[3,4],region="tile")])
        results = vectors([(q(f),b) for f,b in [(2312,arc),(2323,arc),(5891,{}),(5996,{}),
            (6857,fragments),(6869,{}),(6961,dict(withdraw="lift")),(7012,{})]],self.palette)
        self.assertEqual(results[0],results[1])
        self.assertEqual(len(list(xml(results[0]).iter("path"))),1)
        self.assertEqual(results[2],results[3])
        self.assertIn("url(#tile)",results[4])
        self.assertEqual(len(list(xml(results[4]).iter("path"))),2)
        self.assertNotIn("url(#tile)",results[5])
        self.assertIn("url(#lift)",results[6])
        self.assertFalse(results[7])

    def test_clean_exit(self):
        results = vectors([(q(f),{}) for f in range(8351,8360)],self.palette)
        self.assertEqual([q(f)["phase"] for f in range(8352,8356)],["gold","rails","rails","off"])
        self.assertGreater(len(results[1]),len(results[2]))
        for i,s in enumerate(results):
            if i:
                for key in TOKENS[2:]:
                    self.assertNotIn(self.palette["warm"][key],s)
            if i >= 2:
                self.assertFalse(q(8351+i)["planets"])
            if i >= 4:
                self.assertEqual(s,"")
            if i >= 5:
                p = playback.at(8351+i)
                self.assertTrue(p.glass_clear and not p.broken_frame and not p.label)


if __name__ == "__main__":
    unittest.main()
