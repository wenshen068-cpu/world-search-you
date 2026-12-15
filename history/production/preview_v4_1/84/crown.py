from base import *

def comb(f):
 # The carriage sweeps the outside shoulder. The tines grow into contact.
 return (seq(f,3963,1290,3995,492,4003,486,4013,546,4021,595,4032,1290),
         seq(f,3995,94,4003,97,4013,133,4018,156,4021,171),
         seq(f,3995,31,4003,35,4013,49,4021,76))

def crown(f,X,Y,a,lag):
 # Coordinates relative to parting. Same four cubic spans throughout.
 flat=max(0,1-a/31.8)
 dx=145+64*flat-1.1*max(0,a-31.8)
 dy=-(dx+7)*tan(radians(a))
 crest=-135+46*flat-.55*max(0,a-31.8)
 mid=76+24*flat
 rx=47-22*flat
 bottom=36-9*flat+lag*.4
 spans=[[(0,4),(-6,-60),(9,crest),(mid,crest)],
        [(mid,crest),(dx-26,crest),(dx,dy-31+1.15*max(0,a-31.8)),(dx,dy)],
        [(dx,dy),(dx,dy+bottom*.76),(dx-rx*.46,dy+bottom),(dx-rx*.69,dy+bottom)],
        [(dx-rx*.69,dy+bottom),(dx-rx*.94,dy+bottom),(dx-rx*1.19,dy+bottom*.69),(dx-rx,dy+bottom*.42+lag*.55)]]
 t=np.linspace(0,1,61)[:,None]
 path=np.vstack([((1-t)**3*p+3*(1-t)**2*t*q+3*(1-t)*t*t*r+t**3*s)[:-1] for p,q,r,s in spans])
 tangent=np.gradient(path,axis=0)
 norm=tangent[:,::-1]*[1,-1]/np.linalg.norm(tangent,axis=1)[:,None]
 radius=np.interp(np.arange(len(path)),[0,16,37,58,83,120,152,180,215,239],[.45,4,9,11,10,7,4,2.8,1.4,.12])[:,None]
 z=I.new('RGBA',(247,235))
 def paint(d,s):
  def edge(u,l=0,h=240):
   return list(map(tuple,np.rint((path+norm*radius*u+[18,164])[l:h]*s).astype(int)))
  for v,c in [(-1,'#211130'),(-.72,'#6f249a'),(-.50,'#af4bd8'),(-.09,'#ce79f3'),(.57,'#b253da')]:
   d.polygon(edge(1)+edge(v)[::-1],c)
  for v in [-1,1]:d.line(edge(v),'#271137',round(1.45*s))
  for i,v in enumerate([-.61,-.41,-.24,-.06,.17,.39,.56,.76]):
   d.line(edge(v,4+i,184-i*4),'#edacff' if i%3==1 else '#762499',2)
   d.line(edge(v,34+i,42+i*2),'#fad4ff',s)
  d.line(edge(.8,80,114),'#f2baff',s)
 fx.aa(z,0,0,*z.size,paint)
 return z,(X+round(dx+7),Y+round(dy))


