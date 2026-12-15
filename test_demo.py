import unittest
import numpy as np
from demo import SIZES, WEIGHTS, boundaries, reveal, plates, ink, measure, pixels

class GridTest(unittest.TestCase):
    def test_symmetry(self):
        for n in set(SIZES):
            for d in (720,1280):
                edges = boundaries(d,n)
                np.testing.assert_array_equal(edges,d-edges[::-1])
                self.assertTrue((np.diff(edges)>0).all())

    def test_hold_and_exit(self):
        self.assertEqual(len(SIZES),40)
        self.assertEqual(len(WEIGHTS),40)
        self.assertEqual(SIZES[14:16],[80,80])
        a,b = plates()
        last = reveal(SIZES[-1],WEIGHTS[-1],a,b)
        np.testing.assert_array_equal(last,pixels(measure(b,6)[0],6))
        self.assertEqual(last.shape,(720,1280,3))

class TimelineTest(unittest.TestCase):
    def test_complete(self):
        import csv
        from pathlib import Path
        with Path(__file__).with_name("timeline.csv").open(encoding="utf8") as f:
            rows=list(csv.DictReader(f))
        self.assertEqual(len({r["shot"] for r in rows}),86)
        frames=[i for r in rows for i in range(int(r["start"]),int(r["end"])+1)]
        self.assertEqual(frames,list(range(8857)))
