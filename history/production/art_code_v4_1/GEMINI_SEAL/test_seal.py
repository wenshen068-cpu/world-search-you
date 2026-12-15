import csv
import json
from pathlib import Path
import unittest
from xml.etree import ElementTree as ET

import seal


class Contract(unittest.TestCase):
    def setUp(self):
        self.root = seal.master()
        self.ids = {e.get("id"): e for e in self.root.iter() if "id" in e.attrib}

    def test_registration(self):
        self.assertEqual(len(self.ids), len(self.root.findall(".//*[@id]")))
        self.assertEqual(self.root.get("viewBox"), "0 0 1000 1000")
        self.assertEqual([g.get("id") for g in self.root.findall("g")],
                         ["indigo", "gold", "emboss"])
        for name in seal.PLATES:
            self.assertNotIn("transform", self.ids[name].attrib)
            tree = seal.master(visible=[name])
            self.assertEqual([g.get("id") for g in tree.findall("g")
                              if g.get("display") == "inline"], [name])
        self.assertEqual(self.ids["twins"].get("mask"), "url(#reserve)")
        self.assertIs(self.ids["reserve"][1], self.ids["gap"])
        self.assertEqual(self.ids["gap"][0].tag, "circle")
        self.assertEqual(self.ids["gap"][0].get("fill", self.ids["gap"].get("fill")), "black")
        self.assertEqual(self.ids["twin_void"].get("fill"), "none")
        self.assertEqual(self.ids["twin_solid"].get("fill"), seal.Design.indigo)

    def test_detail(self):
        for group, prefix, n in (("ticks18","tick",18), ("holes63","hole",63),
                                 ("spectrum","bar",28)):
            self.assertEqual([e.get("id") for e in self.ids[group]],
                             [f"{prefix}_{i:02}" for i in range(1,n+1)])
        self.assertEqual(len({(c.get("cx"),c.get("cy")) for c in self.ids["holes63"]}),63)
        self.assertEqual(self.ids["rim"].get("mask"), "url(#punch)")
        self.assertEqual(list(self.ids["punch"])[1:], [self.ids["stain_notch"], self.ids["holes63"]])
        self.assertEqual([len(g.findall("circle"))-1 for g in self.ids["rings288"]],[2,8,8])
        self.assertEqual(self.ids["date"].text, "2026.10.13 - 2026.12.15 // 63D")
        self.assertEqual([self.ids["spectrum"].get("data-nm-"+k) for k in ("min","max")],
                         ["700","850"])
        self.assertTrue(all(int(b.get("y"))+int(b.get("height")) == 881
                            for b in self.ids["spectrum"]))

    def test_handoff(self):
        production = Path(__file__).resolve().parents[2]
        with (production/"art_intake_v4_1/分层交付.csv").open(encoding="utf-8-sig") as f:
            row = next(r for r in csv.reader(f) if r[0]=="SIGN-06/GEMINI_SEAL")
        self.assertTrue(set(row[4].split()) <= self.ids.keys())
        data = json.loads((production/"config_v4_1/shots_manifest_prod.json").read_text("utf-8-sig"))
        shots = {s["id"]:s for s in data["shots"]}
        a,b = shots["IX-2a"],shots["IX-2b"]
        self.assertEqual((a["start"],a["end"],b["start"],b["end"]),(8711,8765,8766,8856))
        self.assertEqual(seal.FREEZE,(b["freeze"]["source"],)*b["freeze"]["copies_total"])
        for f in range(8711,8857):
            source, plates = seal.state(f)
            self.assertEqual(source,min(f,8766))
            self.assertEqual(plates,("indigo","gold","emboss")[:sum(f>=x for x in (8731,8742,8752))])

    def test_static(self):
        calls = []
        result = seal.export_pair(lambda src, px: calls.append((src,px)))
        self.assertEqual(set(result),{"merged","thumb"})
        self.assertIs(calls[0][0],calls[1][0])
        self.assertEqual([c[1] for c in calls],[1000,160])
        raw = calls[0][0]
        self.assertEqual(raw,ET.tostring(self.root,encoding="utf-8"))
        self.assertNotIn(b"ARGON",raw.upper())
        self.assertLessEqual({e.tag.split("}")[-1] for e in ET.fromstring(raw).iter()},
                             {"svg","defs","g","mask","circle","rect","path","text"})

    def test_invalid(self):
        for f in (8710,8857,8766.5):
            with self.assertRaises(ValueError):
                seal.state(f)
        with self.assertRaises(ValueError):
            seal.master(seal.Design(bars=(1,)*27))
        with self.assertRaises(ValueError):
            seal.export_pair(None,thumb=1000)
