from core23 import *
sys.path.insert(0,str(show))
import rule,engine as e
s=e.Session(5)
g=s.scene
tm=s.native.__globals__['TIME']
tm[5]=(5197,5198,*tm[5][2:])
rows=[]
for f in range(5198,5211):
 desk=g.old.paper().copy()
 for j in range(90,1180,14):g.ln(desk,[(j,568),(j+45,618)],g.T)
 g.ln(desk,[(90,616),(1190,616)],g.N,4);g.ln(desk,[(90,627),(1190,627)],g.S,2)
 g.fold(desk,g.blank(),f)
 rows.append(np.array(desk.convert('RGB')))
np.save(d/'cache/open5.npy',np.stack(rows))
label=g.blank()
g.lyric(label,5207,'Oh, what?',[5172,5180],148,184,36,True)
label.save(d/'cache/phrase.png')
tracks=[]
# Premultiplied rail in RGB, transmittance from a neutral test surface.
for f in range(5198,5276):
 def get(c):
  z=np.full((720,1280,3),c,np.uint8)
  return rule.overlay(5,f,z)[649:676].copy()
 k=get(0);tracks.append(np.stack([k,cv.subtract(get(255),k)]))
np.save(d/'cache/rail5.npy',np.stack(tracks))

