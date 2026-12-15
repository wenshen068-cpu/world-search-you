"""Synthetic geometry only. No image, font or asset access."""
import json
from pathlib import Path
import unittest
from . import (archive, blend, clip_lines, cues, desktop, fold, fold_sample, inside,
               layout, moire, plate, profile, reveal, slots, step)


class Structure(unittest.TestCase):
    def setUp(self):
        self.box=(100,100,612,160)
        self.boxes=dict.fromkeys('title tag name time slots micro glass record statement'.split(),self.box)
        self.full=lambda p:True

    def test_contract(self):
        root=Path(__file__).resolve().parents[2]/'config_v4_1'
        for name in ('anchors_registry','shots_manifest_prod'):
            data=json.loads((root/(name+'.json')).read_text(encoding='utf-8-sig'))
            self.assertEqual((data['canvas'],data['fps'],data['version']),([1280,720],30,'v4.1-R1.3'))
        self.assertEqual(data['total_frames'],8857)
        for f in (-1,8857,1.2,True):
            self.assertRaises(ValueError,cues,f,{})
        for s in data['shots']:
            for f in (s['start'],s['end']):
                self.assertEqual(cues(f,self.boxes),cues(f,self.boxes))

    def test_desktop(self):
        def rig(f):
            return desktop(f,self.box,travel=80,recoil=5,beats=(0,5,8,18),shadow=(3,2))
        self.assertEqual([rig(f)['ruler'][0][0] for f in (0,5,8,18,19)],[100,95,95,180,180])
        self.assertEqual(rig(0)['grid'][1],((40,0),(40,720)))
        self.assertEqual(len(set(step(i) for i in range(30))),12)
        self.assertIsNone(rig(5890))

    def test_moire(self):
        def m(f,**kw):
            return moire(f,(1,1),periods=(40,41),speed=0,**kw)
        for f in (554,5100,5799,5890,5967,8711):
            self.assertEqual(m(f),(0,0))
        self.assertRaises(ValueError,m,5968)
        self.assertEqual(m(5968,paper=self.full),(0,0))
        self.assertEqual(m(5968,paper=lambda p:False),(1,1))
        self.assertEqual(m(7627,exclude=(self.full,)),(0,0))
        self.assertEqual(m(7680),(1,0))
        self.assertEqual(m(7627,angle=0,aligned=True),(0,0))

    def test_riso(self):
        def ink(f,color,**kw):
            return plate(f,(1,1),self.full,ink=color,pattern='hatch',pitch=10,**kw)
        for f,c in ((8626,'orange'),(8711,'orange'),(2626,'blue'),(4010,'#E1445C')):
            self.assertRaises(ValueError,ink,f,c)
        self.assertEqual(ink(8627,'orange'),'orange')
        self.assertEqual(ink(2626,'blue',tip=True),'blue')
        self.assertIsNone(ink(2626,'gold',exclude=(self.full,)))
        self.assertRaises(ValueError,ink,100,'indigo',shift=(2,2))
        self.assertEqual(blend((128,)*3,(128,)*3,'multiply'),(64,)*3)
        self.assertEqual(blend((128,)*3,(128,)*3,'screen'),(192,)*3)

    def test_clip(self):
        a=cues(5799,self.boxes)[0]
        self.assertEqual(a,cues(5890,self.boxes)[0])
        p=a.glyphs[0].strokes[0][0]
        self.assertEqual(a.sample(p),1)
        self.assertEqual(a.sample(p,invert=self.full),-1)
        self.assertEqual(a.sample(p,invert=self.full,exclude=(self.full,)),0)
        self.assertEqual(a.sample((0,0),invert=self.full),0)
        self.assertRaises(ValueError,layout,5799,'UI',self.box)
        self.assertRaises(ValueError,layout,2045,'A',self.box,avoid=(self.box,))
        self.assertRaises(ValueError,layout,2045,'A',self.box,role='headline',fine=True)
        self.assertEqual(layout(2045,'I',self.box,vertical=True).glyphs[0].strokes[0][0][0],
                         layout(2045,'I',self.box,vertical=True).glyphs[0].strokes[0][1][0])

    def test_tags(self):
        for i,f in enumerate((555,1880,3055,3650,5210,5382,6560,7780,8320)):
            run=cues(f,self.boxes)[0]
            self.assertEqual(run.level,(1,2,2,3,3,4,4,4,5)[i])
            self.assertTrue(run.glyphs[0].cuts)
            self.assertEqual(archive(f)[2],i+1)
        self.assertIsNotNone(archive(8355))
        self.assertIsNone(archive(8356))

    def test_wear(self):
        def old(n,seed=0):
            return layout(4850,'finishReason: RECITATION',self.box,role='record',level=n,seed=seed)
        for n in range(1,6):
            g=old(n).glyphs[0]
            self.assertEqual(g,old(n).glyphs[0])
            self.assertNotEqual(g,old(n,1).glyphs[0])
            self.assertTrue(all(g.hit(p) for s in g.strokes for p in s))
            if n>1:
                before=old(n-1).glyphs[0].cuts
                self.assertEqual(g.cuts[:len(before)],before)
                self.assertGreater(len(g.cuts),len(before))
        for n in (0,6):
            self.assertRaises(ValueError,old,n)
        self.assertFalse(cues(4880,self.boxes))
        self.assertTrue(layout(5125,'LO-O-OVE',self.box,role='record').subdued)
        for role,text in [('live','DOPE'),('record','DOPE'),('ui','USER'),('ruler','ALIGN'),
                          ('live','03:12:44'),('live','Argon'),('live','EVOLVED')]:
            self.assertRaises(ValueError,layout,6869,text,self.box,role=role,level=1)

    def test_merge(self):
        def at(f):
            return cues(f,self.boxes)[0]
        self.assertEqual([at(f).level for f in (6674,6675,6700,6868,6869)],[0,1,5,5,0])
        self.assertEqual(at(6868).text,'PIECES')
        self.assertEqual(at(6869).text,'EVOLVED')
        self.assertEqual(at(6857),at(6859))
        self.assertNotEqual(at(6857),at(6868))
        self.assertFalse(any(g.cuts or g.chips for g in at(6869).glyphs))
        self.assertTrue(at(6895).subdued)

    def test_slots(self):
        def at(f):
            return slots(f,self.box)[0]
        self.assertEqual(at(4925).text,'DOPE?')
        self.assertEqual(at(4955).text,'DO-o-o-o-PE?')
        self.assertEqual(at(5342).text,'LOVE')
        self.assertEqual(at(5352).text,'LOVE?')
        for f in range(4910,4972):
            self.assertFalse(any(g.cuts for g in at(f).glyphs))
        for f in range(5321,5365):
            for c in 'OE':
                self.assertEqual(at(f).glyphs[at(f).text.index(c)],at(4971).glyphs[at(4971).text.index(c)])

    def test_protected(self):
        self.assertEqual(reveal(5400)[1],'12.15 00:00:00')
        self.assertFalse(reveal(5409))
        for f in range(5410,5455):
            self.assertEqual(reveal(f),('Argon','LAST_SEEN // 03:12:44'))
            self.assertTrue(all(g.cuts==() for r in cues(f,self.boxes)[1:] for g in r.glyphs))
        self.assertEqual(reveal(5455)[-1],'EVERYWHERE')
        self.assertFalse(reveal(5472))
        for f,text in ((5409,'Argon'),(5454,'EVERYWHERE'),(4790,'HISTORY: 4N -> 4A'),
                       (4796,'4C'),(4800,'PRIOR //')):
            self.assertRaises(ValueError,layout,f,text,self.box)
        layout(4789,'HISTORY: 4N -> 4A',self.box)
        layout(4795,'4C',self.box)
        self.assertRaises(ValueError,layout,4900,'A',(10,620,100,637))
        layout(5125,'PRIOR // LO-O-OVE x3',(50,636,500,663),role='log')
        self.assertEqual([len(cues(f,self.boxes)) for f in (7742,7743,7762,7766)],[0,1,1,0])

    def test_fold(self):
        def at(f):
            return fold(f,self.box,depth=10)
        self.assertEqual([at(f)['motif'] for f in range(5058,5100,6)],
                         ['错词','翘发','花瓣','蘑菇','肉垫','小钩','纯白'])
        self.assertEqual(at(5100),{'blank':True})
        self.assertIsNone(at(5799))
        self.assertEqual([at(f)['stage'] for f in (5891,5929,5968)],[1,2,3])
        run=cues(4142,self.boxes)[0]
        self.assertEqual(len(at(4142)),3)
        self.assertEqual(fold_sample(run,at(4142),self.box,(0,0)),0)

    def test_profile(self):
        def make(f,k,plaque=None):
            return profile(f,k,(0,0,900,400),lambda p:p[0]>20,fill=lambda n:.5,
                           dial=lambda n:n,plaque=plaque)
        self.assertRaises(ValueError,make,3200,'mushroom')
        self.assertRaises(ValueError,make,3200,'steak',(20,10,100,30))
        self.assertRaises(ValueError,make,7523,'touch',(21,10,100,30))
        self.assertNotIn('liquid',make(6431,'empty'))
        a=make(3200,'steak',(21,10,100,30))
        self.assertFalse(a['clip']((30,20)))
        self.assertEqual(clip_lines([((0,20),(120,20))],a['clip']),(((100,20),(120,20)),))


    def test_specific_frames(self):
        def palm(f):
            return profile(f,'palm',(0,0,900,400),self.full,fill=None,dial=lambda tick:0)
        self.assertEqual(palm(3805)['temperature'],-185.85)
        self.assertEqual(palm(3835)['temperature'],36.8)
        self.assertFalse(palm(3835)['lock'])
        self.assertTrue(palm(3836)['lock'])
        self.assertTrue(palm(3849)['readout'])
        self.assertFalse(palm(3850)['readout'])
        self.assertEqual(moire(674,(1,1),periods=(40,41),speed=0),(0,0))
        self.assertNotEqual(cues(7338,self.boxes),cues(7370,self.boxes))
        self.assertEqual(cues(7370,self.boxes),cues(7420,self.boxes))
        for c in '⌘↵⇧':
            self.assertEqual(layout(100,c,self.box).glyphs[0].radius,1)
        self.assertRaises(ValueError,layout,2858,'PURR',self.box,role='headline')

    def test_all_frames_random_access(self):
        # Per-frame signatures, no raster or asset lookup.
        def signature(f):
            return tuple((r.text,r.level,r.layer) for r in cues(f,self.boxes))
        expected=[signature(f) for f in range(8857)]
        for f in range(8856,-1,-1):
            self.assertEqual(signature(f),expected[f])

    def test_material_priority(self):
        from . import bluepoint, fade, relief
        self.assertEqual([bluepoint(f,(0,0),self.full) for f in (2625,2626,2629,2630)],
                         [None,'#4A7BD0','#4A7BD0','#9B51E0'])
        self.assertEqual(fade(.5,side='right',dark=True),.22)
        self.assertEqual(fade(.8,side='left'),.30)
        self.assertEqual(fade(.8,side='left',protected=True),0)
        self.assertEqual(relief((3,3),lambda p:int(p[0]<1),(3,3)),1)

    def test_archive_layer_contract(self):
        windows=((555,630),(1880,1935),(3055,3108),(3650,3698),(5210,5258),
                 (5382,5477),(6560,6630),(7780,7827),(8320,8355))
        for n,(start,end) in enumerate(windows,1):
            layer='paper' if n<=2 else 'glass'
            for f in range(start,end+1):
                text,level,ordinal=archive(f)
                run=cues(f,self.boxes)[0]
                self.assertEqual((run.text,run.level,ordinal,run.layer),(text,level,n,layer))
                self.assertEqual(run,layout(f,text,self.box,role='archive'))
                self.assertEqual(run,layout(f,text,self.box,role='archive',layer=layer))
            wrong='glass' if n<=2 else 'paper'
            self.assertRaises(ValueError,layout,start,archive(start)[0],self.box,
                              role='archive',layer=wrong)
            for f in range(end+1,min(end+5,5480) if n==6 else end+5):
                self.assertIsNone(archive(f))
                self.assertFalse(cues(f,self.boxes))
                self.assertRaises(ValueError,layout,f,'UI',self.box)
                if n!=1:
                    self.assertRaises(ValueError,layout,f,'03:12:44',self.box)

    def test_stopwatch_exception(self):
        boxes=dict(self.boxes,stopwatch=self.box)
        for f in range(612,636):
            clocks=[r for r in cues(f,boxes) if r.text=='03:12:44']
            self.assertEqual(len(clocks),int(613<=f<=634))
            if clocks:
                self.assertEqual(clocks[0],layout(f,'03:12:44',self.box))
                self.assertEqual((clocks[0].layer,clocks[0].level),('glass',0))
        for f in range(629,635):
            for kw in (dict(role='ui'),dict(role='archive'),dict(layer='paper'),dict(level=1)):
                self.assertRaises(ValueError,layout,f,'03:12:44',self.box,**kw)
            self.assertRaises(ValueError,layout,f,'03:12:45',self.box)
            self.assertRaises(ValueError,layout,f,'03:12:44',(20,636,200,660))

    def test_six_no_secondary_time(self):
        for f in range(5382,5478):
            runs=cues(f,dict(self.boxes,tag_time=self.box))
            self.assertEqual(runs[0].text,'ARCHIVE_PLAYBACK // 0006 // LAST_SEEN')
            times=[r for r in runs if '03:12:44' in r.text]
            self.assertEqual(len(times),int(5410<=f<=5471))
            if times:
                self.assertEqual((times[0].text,times[0].level),('LAST_SEEN // 03:12:44',0))

    def test_playback_handoff(self):
        from production.runtime_v41.playback import at
        mapped={'L-Paper':'paper','L-Glass':'glass'}
        boxes=dict(self.boxes,stopwatch=self.box)
        for f in range(8857):
            state=at(f)
            label=state.label if state else None
            tag=archive(f)
            self.assertEqual(label is None,tag is None,f)
            if state is None:
                continue
            runs=cues(f,boxes)
            self.assertEqual('stopwatch_03:12:44' in state.cues,
                             any(r.text=='03:12:44' for r in runs),f)
            if state.spec.number in (1,6,9):
                self.assertEqual(state.frame_label_hard_cut,f in (555,5382,8320))
                self.assertEqual(state.broken_frame,label is not None,f)
                self.assertEqual(state.frame_layer,label.layer if label else None,f)
                self.assertEqual(state.frame_screen_locked,bool(label and label.layer=='L-Glass'))
            if label:
                self.assertEqual((label.text,label.level,label.ordinal),tag,f)
                self.assertEqual((label.role,label.effect),('archive_playback','W5'))
                direct=layout(f,label.text,boxes['tag'],role='archive',layer=mapped[label.layer])
                self.assertEqual(runs[0],direct,f)

    def test_r12_hard_cut(self):
        for start,end,layer,level in ((555,630,'paper',1),(5382,5477,'glass',4),
                                      (8320,8355,'glass',5)):
            self.assertIsNone(archive(start-1))
            first=cues(start,self.boxes)[0]
            self.assertEqual((first.layer,first.level),(layer,level))
            self.assertTrue(first.glyphs[0].cuts)
            self.assertRaises(ValueError,layout,start,first.text,self.box)
            self.assertRaises(ValueError,layout,start,first.text,self.box,role='archive',
                              offsets=((1,0),)*len(first.text))
            for f in range(start,end+1):
                self.assertEqual(first,cues(f,self.boxes)[0],f)
            self.assertIsNone(archive(end+1))
            self.assertRaises(ValueError,layout,end+1,first.text,self.box,role='archive')
        for f in (629,630,5476,5477):
            self.assertRaises(ValueError,layout,f,'UI',self.box)
            self.assertEqual(len(cues(f,self.boxes)),1)
        for f in (631,632,5478,5479,8356,8357,8358,8359):
            self.assertFalse(cues(f,self.boxes))
            self.assertRaises(ValueError,layout,f,'UI',self.box)

    def test_r12_single_paper_reveal(self):
        words=('Argon','LAST_SEEN // 03:12:44')
        for f in range(5382,5480):
            runs=cues(f,dict(self.boxes,tag_time=self.box,stopwatch=self.box))
            visible=5410<=f<=5471
            self.assertEqual(sum(r.text.count('03:12:44') for r in runs),int(visible))
            for role in ('live','name','archive','ui'):
                for layer in ('glass','paper'):
                    self.assertRaises(ValueError,layout,f,'03:12:44',self.box,role=role,layer=layer)
            for word in words:
                if not visible:
                    self.assertRaises(ValueError,layout,f,word,self.box)
                    continue
                r=layout(f,word,self.box)
                self.assertIn(r,runs)
                self.assertEqual((r.layer,r.level,r.subdued),('paper',0,f>=5455))
                self.assertEqual(r,layout(f,word,self.box,role='name',layer='paper'))
                self.assertRaises(ValueError,layout,f,word,self.box,role='name',layer='glass')
                self.assertFalse(any(g.cuts or g.chips for g in r.glyphs))

