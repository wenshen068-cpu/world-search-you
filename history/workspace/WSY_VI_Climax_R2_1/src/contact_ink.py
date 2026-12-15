"""R2.1: the only new element over the old macro mechanism is the ink at the reticle."""
from press import *
def bead(f):
 # All measurements in screen space. The original lens zoom is centred at (640,380).
 # Under load a flattened bead wets the paper. On release its volume gathers below the die.
 lift=q(f,5774,5797)
 swell=q(f,5797,5809)
 x=640-29*swell
 y=380+53*swell
 rx=seq(f,5753,6.4,5756,8.2,5760,10.3,5772,13.6,5778,15.9,5789,23,5797,30,5803,51,5809,96)
 ry=rx*seq(f,5753,.70,5756,.92,5760,.57,5773,.61,5781,.94,5794,1,5809,1)
 return x,y,rx,ry,lift,swell
def wet(f):
 from cuts import stain,ripples
 x,y,rx,ry,lift,swell=bead(f)
 # The stain is a contact shadow in the plane; its scallops are exactly the same path as F5810.
 bloom=q(f,5799,5809)
 if bloom>0:
  px=640-23*swell;py=y+49*swell
  stain(px,py,92*bloom,92*bloom,0,U)
  stain(px,py+5*swell,88*bloom,88*bloom,0,N)
 oval(x,y,rx,ry,N)
 with tr(x,y,0,rx/96,ry/96):
  if f>5755:arc(0,0,78,197,48,V,9)
  dot(-30,-50,14,W)
  if f>=5768:dot(-46,-34,5,W)
 if f>=5797:
  r=q(f,5796,5809)
  with tr(x+5*swell,y+78*swell,0,.12+.88*r):
   ripples(0,0,87,0,a(V,.87*r))

