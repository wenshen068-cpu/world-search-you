"""A single warm key from camera right. Reflect in the bevels and fall away with the facets."""
from jewel import *
def ramp(a):
 t=np.clip(a,0,1);return t*t*(3-2*t)
def add(im,v,tint):
 # local optical exposure, in source RGB
 im+=v[:,:,None]*np.asarray(tint,np.float32)[None,None,:]
def gauze(f,b):
 # A sloping window falloff, no animation outside the memory plate.
 if f<8274 or f>=8399:return
 amp=q(f,8274,8295)*(1-q(f,8365,8399))
 lift=q(f,8310,8357)
 y,x=np.mgrid[144:720,545:1203].astype(np.float32)
 src=b[144:,545:1203].astype(np.float32)
 ink=ramp((src[:,:,0]+src[:,:,2]-70)/210)
 hair=ramp((src[:,:,2]-src[:,:,1]-15)/50)
 tv=q(f,8320,8352)
 h=x+(y-330)*.64-887-88*lift-17*q(f,8356,8387)
 window=ramp((h+174)/132)*ramp((154-h)/108)
 ribbon=ramp((h+201)/12)*ramp((-h-168)/20)
 thread=ramp((h+222)/7)*ramp((-h-209)/8)
 slant=(window+.49*ribbon+.22*thread)
 spill=np.exp(-((x-939)/225)**2-((y-320)/303)**2)
 edge=ramp((1203-x)*.014)*ramp((x-545)*.014)*ramp((y-144)/60)
 attenuation=amp*edge
 # Transition from cool register shadows to honey ink, preserve engraved contours.
 add(src,attenuation*(1-window)*(.52+.5*hair),[-11,-12,-8])
 cream=ramp((src[:,:,0]-231)/18)*ramp((src[:,:,0]-src[:,:,2]-8)/20)
 add(src,attenuation*ink*(1-.81*cream)*(.56+.30*tv)*slant,[31,19,1.5])
 add(src,spill*attenuation*ink*(1-.78*cream)*(.50+.5*tv),[9,7,1])
 # Two chiselled planes of highlights following the strands.
 h2=h+19*np.sin((y-296)*.019)
 hairlight=(ramp((h2+84)/52)*ramp((-h2+60)/73)+.31*np.exp(-((h2-54)/8)**2))
 add(src,attenuation*hair*ink*spill*hairlight,[28,18,6])
 # Slivers of the upper rim of the eyes turn into the key when the gaze rises.
 glance=q(f,8331,8348)*(1-q(f,8363,8368))
 if glance>.001:
  for px,py in [(834,413),(908,402)]:
   ring=((x-px)/10)**2+((y-py)/10)**2
   br=ramp((src[:,:,0]-80)/105)
   add(src,glance*ramp(1.6-ring)*br,[24,17,5])
 b[144:,545:1203]=np.uint8(np.clip(src+.5,0,255))
def illuminate(f,s,x,y):
 # Light crosses the centre when her eyes settle, then catches the last sliver of brass.
 hue=q(f,8331,8348)*(1-q(f,8350,8365))
 last=q(f,8368,8379)*(1-q(f,8379,8392))
 k=q(f,8285,8316)*(1-q(f,8382,8396))
 g=seq(f,8321,-50,8336,-20,8348,0,8357,14,8367,35,8379,8,8389,-28)
 if g>22:g=22+(g-22)*.6
 theta=.49
 Y,X=np.mgrid[-R:R,-R:R].astype(np.float32)
 a=s[:,:,:3].astype('f')
 band=X-theta*Y-g
 metal=ramp((a[:,:,0]-a[:,:,2]+10)/82)
 side=1-ramp((a[:,:,0]+a[:,:,1]+a[:,:,2]-346)/344)
 h=np.exp(-(band/6.2)**2)
 spec=np.exp(-(band/1.7)**2)
 add(a,(.37+.63*metal)*(h*66+spec*122)*k,[1.0,.94,.72])
 add(a,(hue+.5*last)*np.exp(-((X*.8)**2+Y**2)/90),[44,35,19])
 s=s.copy()
 s[:,:,:3]=np.uint8(np.clip(a+.5,0,255))
 return s
def glint(f,b,x,y,after):
 if f<8281 or f>=8405:return
 # Angle of the two actual pairs of arms, counter-drawn reflections (no star sprite).
 y0=y-148;x0=x-148
 src=b[y0:y0+296,x0:x0+296].astype('f')
 Y,X=np.mgrid[-148:148,-148:148].astype(np.float32)
 d2=X*X+Y*Y
 taper=ramp((148-np.sqrt(d2))/36)
 hot=q(f,8338,8348)*(1-q(f,8348,8358))
 leave=q(f,8364,8378)*(1-q(f,8379,8394))
 hue=q(f,8281,8312)*(1-q(f,8381,8401))
 bright=.85*hot+leave*.7
 if not after:
  # An amber reflection falls on her hair. The paper retains a cooler lavender caustic.
  near=np.exp(-d2/849)
  broad=np.exp(-d2/4918)*taper
  add(src,(near+.28*broad)*(.36*hue+bright),[61,37,14])
  add(src,near*leave,[2,7,7])
  # As the last cells come forward, light gathers on the intact pieces.
  if 8360<=f<8379:
   ink=1-ramp((src[:,:,1]-104)/82)
   add(src,ink*broad*leave,[33,17,5])
 else:
  # Gold flash at one facet, diffraction only at its maximum. No change to the hair layer.
  xx=X-.5;yy=Y-.5
  u=.98*xx-.192*yy;v=.192*xx+.98*yy
  gl=hot+.49*leave
  g1=(np.exp(-np.abs(u)/35-(v/1.25)**2)+np.exp(-np.abs(v)/21-(u/.86)**2))
  g2=np.exp(-(u/12)**2-(v/6)**2)
  add(src,taper*(g1*gl**1.8+.68*g2*gl),[96,94,73])
  add(src,gl*np.exp(-d2/165),[54,35,22])
  # A moving amber fleck travels on the upper-left bevel.
  p=q(f,8336,8357)
  xx=X+31-21*p;yy=Y-6+16*p
  add(src,hot*np.exp(-(xx*xx+yy*yy)/15),[89,83,66])
 b[y0:y0+296,x0:x0+296]=np.uint8(np.clip(src+.5,0,255))
