"""Timing in absolute, inclusive A23 frames. Y points down. Positive roll lowers the right side."""
from dataclasses import dataclass
from math import *
from plate import seq,q,mix
from bisect import bisect_right

IN, OUT = 4644,4909
FIRST, LAST = 4693,4848
CONTACTS=(4763,4780,4805,4814)
def panel_motion(f,x,y):
    # Let the panel glance off the typing caret. The item still lunges to the
    # left on MODEL / ASSET / LOGIC, but the stutter remains visible throughout.
    if 4719 <= f < 4756:
        x=seq(f,4719,716.4,4724,678,4727,708,4731,818,4734,804,4740,853,
              4745,786,4748,833,4751,794,4756,848)
    return x,y

@dataclass(frozen=True)
class Pose:
    f:int
    x:float
    y:float
    ang:float
    k:float
    w:float
    label:float
    load:float
    gap:float
    def pin(self,u,v):
        r=radians(self.ang)
        return self.x+u*cos(r)-v*sin(r),self.y+v*cos(r)+u*sin(r)
    def mount(self,d):
        return self.pin(d*self.gap,(80+11-6*self.load)*self.k)
    def toe(self,d):
        origin=self.x if self.f<=4765 else seq(self.f,4765,193,4773,449)
        return origin+d*self.gap,627.0
    def face(self):
        return self.pin(self.label*156*self.k,0)
    def unit(self):
        return (7.14-2.53*self.label)*self.k
    def point(self,side=1):
        return self.pin(side*(self.w/2-26*self.k),-14*self.k)

def state(f):
    label=1-q(f,4719,4727)
    # The tooltip folds into a small key, then expands as the latch lets go.
    g=q(f,4765,4773)
    k=seq(f,4720,.435,4726,.48,4730,.457,4735,.500,4739,.482,4746,.476,
          4759,.476,4763,.465,4765,.465,4772,1.015,4775,1)
    w=(498+170*label)*k
    x=seq(f,4719,212,4727,192,4735,197,4744,193,4765,193,4773,454,
          4777,447,4781,449,4786,449,4802,449,4806,445,4810,449,4814,452,
          4819,449,4826,449)
    # Authored key travel with a distinct leading edge at each beat. No idle
    # wiggle in the thinking holds, no separate scale or translation per glyph.
    y=seq(f,4717,593,4719,596,4722,589,4725,574,4727,567,4730,575,4733,572,
          4736,558,4740,566,4744,564,4749,564,4753,567,4758,567,
          4760,564,4763,590,4765,592,4770,414,4773,383,4775,392,
          4777,397,4778,410,4780,465,4782,464,4784,423,4786,385,
          4788,391,4791,409,4794,400,4797,401,4801,401,4802,398,
          4803,409,4805,460,4806,458,4808,419,4810,385,4811,392,
          4812,410,4814,465,4815,465,4816,440,4818,389,4819,380,
          4821,392,4824,409,4826,400,4828,402,4838,402,4842,407,4847,379,4848,378)
    ang=seq(f,4717,0,4719,1,4722,-1,4726,-6,4729,-4.1,4732,-4.1,
            4735,6.3,4739,4.4,4746,4.4,4751,-5.3,4755,-4.6,4760,-4.6,
            4763,0,4765,0,4770,-4.3,4773,-2.8,4777,-2,
            4780,5.7,4782,5,4786,-4.9,4790,-2.4,4794,-3.7,4802,-3.7,
            4805,-7.2,4806,-6.9,4809,3.8,4811,3.5,4814,6.4,
            4815,6.3,4817,0,4820,-4,4824,0.2,4826,-5.8,4828,-5.1,
            4838,-5.1,4847,-4)
    load=seq(f,4717,0,4719,.45,4723,0,4760,0,4763,1,4765,1,4769,0,
             4777,0,4780,1,4782,1,4786,0,4802,0,4805,1,4806,1,4809,0,
             4811,0,4814,1,4815,1,4818,0)
    return Pose(f,x,y,ang,k,w,label,load,seq(f,4719,95,4727,74,4765,74,4773,139))

def pointer(f,t):
    # The first click lands on the right ear of the little key. Thereafter
    # the point rides on the actual top edge, with the tail above the type.
    if f<4761:
        x=seq(f,4693,627,4708,863,4719,793,4725,723,4727,741,4731,854,4735,851,
              4739,920,4744,854,4749,925,4752,851,4756,698,4761,303)
        y=seq(f,4693,426,4708,272,4720,246,4726,248,4729,204,4733,126,4739,238,
              4745,287,4749,254,4752,317,4756,449,4761,551)
        rot=seq(f,4718,-21,4726,-25,4735,-12,4744,-28,4752,-20,4758,-51,4761,-51)
        return x,y,rot,1.30,4725<=f<=4728
    if f<=4774:
        x,y=t.point()
        dy=seq(f,4761,-2,4763,0,4769,0,4771,-28,4774,-73)
        x+=seq(f,4761,3,4763,0,4768,0,4772,41,4774,17)
        rot=seq(f,4761,-51,4765,-39,4769,-41,4774,-104)
        return x,y+dy,rot,1.22-.11*t.load,4762<=f<=4765
    if f<=4816:
        # Controlled arc along the rim between the two bearings.
        u=seq(f,4774,239,4778,146,4782,146,4786,192,4790,118,4796,-99,
              4799,-110,4803,-138,4806,-138,4809,-24,4810,36,4813,150,4816,150)
        x,y=t.pin(u,-69.4)
        lift=seq(f,4774,12,4776,23,4778,0,4783,0,4786,18,4790,20,4796,11,
                 4799,11,4803,0,4806,0,4809,15,4810,13,4813,0,4816,0)
        rot=seq(f,4774,-104,4779,-143,4782,-148,4786,-110,4793,-130,
                4802,-141,4805,-154,4808,-168,4810,-212,4814,-204,4816,-215)
        y-=lift
        # A grazing flight under the type, never through it.
        if 4785<=f<=4802: rot=max(rot,-120)
        if 4807<=f<=4812: rot=seq(f,4807,-164,4808,-185,4810,-230,4812,-208)
        return x,y,rot,1.15-.12*t.load, f in range(4779,4783) or f in range(4804,4807) or f in range(4813,4816)
    # The last upstroke flicks the pointer toward the question mark. Keep a
    # clear pocket between the text caret and the predictive list.
    x=seq(f,4816,604,4818,744,4820,784,4823,787,4826,747,4830,690,
          4833,684,4837,684,4845,638,4848,625)
    y=seq(f,4816,369,4818,277,4820,207,4822,200,4826,231,
          4830,236,4837,236,4845,348,4848,352)
    rot=seq(f,4816,-215,4819,-260,4822,-336,4826,-406,4831,-437,4837,-437,4848,-379)
    return x,y,rot,1.17,False

