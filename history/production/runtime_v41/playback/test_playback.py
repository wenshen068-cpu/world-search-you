import json
import random
import unittest
from pathlib import Path

from . import at, rectangles, SHOTS, PAPER, INDIGO


class PlaybackTests(unittest.TestCase):
    def test_manifest(self):
        root = Path(__file__).resolve().parents[2] / "config_v4_1"
        def read(name):
            return json.loads((root / name).read_text(encoding="utf-8-sig"))
        rows = read("shots_manifest_prod.json")["playbacks"]
        anchors = read("anchors_registry.json")["anchors"]
        self.assertEqual(len(rows), len(SHOTS))
        self.assertEqual(len(rows), 9)
        for s, row in zip(SHOTS, rows):
            self.assertEqual((s.shot, s.number, s.end-s.start+1),
                             (row["shot"], int(row["id"]), int(row["frames"])))
            self.assertEqual(row["range"], f"F{s.start:04d}–F{s.end:04d}")
            if s.anchor:
                self.assertIn(dict(shot=s.shot, start=s.start, end=s.end),
                              anchors[s.anchor]["reuse"])
            self.assertIsNone(at(s.start-1))
            self.assertIsNone(at(s.end+1))
            for key in ("entry", "hd", "break_up", "star_only", "clear", "crystals"):
                if key not in row:
                    continue
                a, b = row[key]
                for f in range(a, b+1):
                    st = at(f)
                    self.assertEqual(st.phase, "break_up" if key == "crystals" else key)
                    self.assertEqual(st.crystal_count, 3 if key == "crystals" else 0)
                    self.assertEqual(st.step, f-a+(2 if key == "crystals" else 0))
            self.assertEqual([at(i).pitch for i in range(s.entry,s.entry+4)], [16,16,8,8])
            lv = (1,2,2,3,3,4,4,4,5)[s.number-1]
            expected = {1:[6,6,10,10],2:[10,10,16,16],3:[16,16,24,24],
                        4:[24,24,40,40],5:[48,48,None,None]}[lv]
            self.assertEqual([at(s.exit+i).pitch for i in range(4)], expected)
            for f in range(s.start, s.end+1):
                st = at(f)
                self.assertEqual(st.protected, s.exit <= f < s.exit+6)
                self.assertFalse(st.cursor or st.taskbar_clock)
                self.assertEqual(st.background, INDIGO if row["background"]=="深靛" else PAPER)
                self.assertEqual(bool(st.terminal_fill), s.number==5)
                self.assertEqual(bool(st.keyline), s.number in (1,5,6) and s.entry<=f<s.exit+4)
                self.assertEqual(st.broken_frame, f<s.exit+(4 if s.number==9 else 6))
                if st.label:
                    self.assertEqual((st.label.effect, st.label.level, st.label.ordinal),
                                     ("W5", lv, s.number))
                    self.assertEqual(st.label.layer, "L-Paper" if s.number<=2 else "L-Glass")

    def test_director_r12(self):
        for start,last,end,plane,level in (
                (555,630,634,"L-Paper",1), (5382,5477,5479,"L-Glass",4),
                (8320,8355,8359,"L-Glass",5)):
            for f in range(start,end+1):
                st = at(f)
                self.assertEqual(st.frame_label_hard_cut, f == start)
                self.assertEqual(st.frame_layer, plane if f <= last else None)
                self.assertEqual(st.frame_screen_locked, plane=="L-Glass" and f<=last)
                self.assertEqual(st.glass_clear, f >= 8356)
                self.assertEqual(st.label is not None, f <= last)
                if st.label:
                    self.assertEqual((st.label.layer,st.label.level), (plane,level))
                    self.assertEqual(st.label, at(start).label)
                self.assertEqual(st.reveal is not None, 5410<=f<=5471)
                if st.reveal:
                    self.assertEqual(st.reveal.lines, ("Argon","LAST_SEEN // 03:12:44"))
                    self.assertEqual((st.reveal.layer,st.reveal.level), ("L-Paper",0))
                    self.assertEqual(st.reveal.subdued, f>=5455)
                self.assertEqual("subdued_Argon_LAST_SEEN" in st.cues, 5455<=f<=5471)
        for s in SHOTS:
            if s.number not in (1,6,9):
                for f in range(s.start,s.end+1):
                    self.assertEqual(at(f).label is not None, f < s.exit+4)

    def test_archive_contract(self):
        from ..typography import archive
        for s in SHOTS:
            for f in range(s.start, s.end+1):
                st = at(f)
                label = st.label
                self.assertEqual(label is not None, f < s.exit + (6 if s.number in (1,6) else 4))
                value = (label.text, label.level, label.ordinal) if label else None
                self.assertEqual(value, archive(f), f)
            for f in (s.exit+4, s.exit+5):
                self.assertEqual(at(f).broken_frame, s.number != 9)
                self.assertTrue(at(f).protected)

    def test_typography_runs(self):
        from ..typography import cues
        boxes = {key: (12, 10+i*80, 1212, 70+i*80)
                 for i, key in enumerate(("tag","stopwatch","name","time","title"))}
        for s in SHOTS:
            for f in range(s.start, s.end+1):
                runs = cues(f, boxes)
                tag = at(f).label
                expected = []
                if tag:
                    plane = {"L-Paper":"paper", "L-Glass":"glass"}[tag.layer]
                    expected.append((tag.text, plane, tag.level))
                if 613 <= f <= 634:
                    expected.append(("03:12:44", "glass", 0))
                if 5410 <= f <= 5471:
                    expected.extend([("Argon","paper",0), ("LAST_SEEN // 03:12:44","paper",0)])
                    if f >= 5455:
                        expected.append(("EVERYWHERE","behind_shoulder",0))
                if 5410 <= f <= 5471:
                    for run in runs:
                        if run.text in at(f).reveal.lines:
                            self.assertEqual(run.subdued, f >= 5455)
                self.assertCountEqual([(r.text,r.layer,r.level) for r in runs], expected, f)

    def test_time_separation(self):
        for f in range(5382,5478):
            self.assertEqual(at(f).label.text, "ARCHIVE_PLAYBACK // 0006 // LAST_SEEN")
            self.assertEqual("solid_Argon_LAST_SEEN" in at(f).cues, 5410 <= f <= 5454)
        for f in range(555,635):
            self.assertEqual("stopwatch_03:12:44" in at(f).cues, f >= 613)
        for f in range(629,635):
            self.assertEqual(at(f).label is not None, f <= 630)
            self.assertEqual(at(f).broken_frame, f <= 630)

    def test_random_access(self):
        roi = (7, 17, 365, 265)
        def snapshot(f):
            st = at(f)
            masks = tuple(tuple(rectangles(st, roi, channel=c)) for c in ("body","star","keyline"))
            if st.protected:
                self.assertEqual(masks[1], (roi,))
            if st.body == "grid":
                self.assertTrue(masks[0], f)
            elif st.body == "original":
                self.assertEqual(masks[0], (roi,))
            else:
                self.assertFalse(masks[0])
            return st, masks
        frames = [f for f in range(8857) if at(f)]
        self.assertEqual(len(frames), sum(s.end-s.start+1 for s in SHOTS))
        expected = {f:snapshot(f) for f in frames}
        random.Random(41).shuffle(frames)
        for f in frames:
            self.assertEqual(snapshot(f), expected[f])

    def test_clipping_and_seams(self):
        def points(f, roi):
            result = set()
            for x,y,r,b in rectangles(at(f), roi):
                self.assertTrue(0<=x<r<=1280 and 0<=y<b<=720)
                self.assertLess(r-x, at(f).pitch)
                self.assertLess(b-y, at(f).pitch)
                for i in range(x,r):
                    for j in range(y,b):
                        self.assertNotIn((i,j), result)
                        result.add((i,j))
            return result
        for s in SHOTS:
            for f in (*range(s.entry,s.entry+4), *range(s.exit,s.exit+4)):
                self.assertEqual(points(f,(-10,-20,96,72)),
                                 points(f,(0,0,41,72)) | points(f,(41,0,96,72)))
                points(f,(1200,650,1320,742))

            roi = (0,0,128,96)
            masks = [points(f,roi) for f in range(s.exit,s.exit+4)]
            for before, after in zip(masks, masks[1:]):
                self.assertTrue(after <= before)

    def test_cuts(self):
        for f in range(555,561):
            self.assertEqual(at(f).phase,"lead")
            self.assertFalse(list(rectangles(at(f),(0,0,100,100))))
        for f in (633,634):
            self.assertEqual(at(f).phase,"outro")
            self.assertEqual(at(f).cues,("V7_terminal","stopwatch_03:12:44"))
        for f,cue in ((1939,"three_marks"),(5400,"SYS_CLK_flip"),
                      (5410,"solid_Argon_LAST_SEEN"),(5455,"soft_name_solid_EVERYWHERE"),
                      (6596,"tap_no_response"),(6606,"cross"),(6634,"cross"),
                      (7798,"smile_clear_face"),(7831,"purple_brackets")):
            self.assertIn(cue,at(f).cues)
        self.assertNotIn("cross", at(6605).cues)
        self.assertNotIn("solid_Argon_LAST_SEEN",at(5409).cues)
        self.assertEqual([at(f).exclusive_layers for f in range(8356,8360)],
                         [("paper","original")]*2+[("paper","purple_dot"),("paper",)])
        with self.assertRaises(TypeError):
            at(561.0)

