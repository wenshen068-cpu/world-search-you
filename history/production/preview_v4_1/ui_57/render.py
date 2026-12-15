from pathlib import Path
import sys,os,math,csv,subprocess as sp
from functools import lru_cache
import numpy as np
from PIL import Image,ImageDraw
sys.dont_write_bytecode=True
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D.parent/'r04'))
cwd=os.getcwd()
import shot54 as prev
os.chdir(cwd)
import finish_v4_1 as fx
prev.font=fx.font  # resolve receipt font from the production root
N,G,V,W,S=fx.N,fx.G,fx.V,fx.W,fx.S
B='#87501d'
H='#fff3c9'
L='#b3adab'
T=fx.text
def ease(f,a,b):return fx.ink.ease((f-a)/(b-a))
def mix(a,b,t):return round(a+(b-a)*t)
def panel(b,x,y,w,h,c):
 fx.drop(b,x,y,w,h)
 d=ImageDraw.Draw(b)
 d.rectangle((x+3,y+4,x+w+3,y+h+4),'#837970')
 d.rectangle((x,y,x+w,y+h),c,N,2)
 d.line((x+2,y+h-3,x+2,y+2,x+w-3,y+2),'white',2)

def lock(b,x,y,gap=0,flash=False):
 # Datum at top left of 160 x 75 body. Right leg captive throughout.
 d=ImageDraw.Draw(b)
 b.paste(fx.steel(138,26),(x+11,y-12))
 for i in (20,140):fx.rivet(b,x+i,y-5)
 for i in (46,114):d.ellipse((x+i-13,y-10,x+i+13,y+4),N,B,2)
 def bow(p,s):
  for width,col,off in [(22,N,2),(19,'#704321',1),(16,'#c08026',0),(12,G,-1),(6,'#ffe99b',-3),(2,'#fffde0',-4)]:
   pts=[(46+off,-gap)]
   for a in range(180,361,2):
    r=34-off
    pts.append((80+r*math.cos(math.radians(a)),-16-gap+r*math.sin(math.radians(a))))
   pts.append((114-off,4))
   p.line([(round(u*s),round((v+90)*s)) for u,v in pts],col,width*s,joint='curve')
  if gap>=9:p.line((37*s,(86-gap)*s,55*s,(86-gap)*s),B,3*s)
 fx.aa(b,x,y-90,160,96,bow)
 def path(a=0,dx=0,dy=0):
  return [(x+i+dx,y+j+dy) for i,j in [(9,a),(150,a),(159-a,9),(159-a,65),(150,74-a),(9,74-a),(a,65),(a,9)]]
 for dx,dy,c in [(4,7,'#85715b'),(2,5,N),(1,4,B),(0,0,N)]:d.polygon(path(0,dx,dy),c)
 m=Image.new('L',(160,75))
 ImageDraw.Draw(m).polygon([(u-x,v-y) for u,v in path(2)],255)
 b.paste(fx.metal(160,75,92),(x,y),m)
 d.line(path(4)[-1:]+path(4)[:3],H,2)
 d.line(path(4)[2:7],B,2)
 for j in range(10,66,3):d.line((x+7,y+j,x+11,y+j),B)
 for i in (18,142):fx.rivet(b,x+i,y+16,5)
 d.ellipse((x+73,y+8,x+87,y+22),N,H)
 d.polygon([(x+78,y+17),(x+82,y+17),(x+86,y+29),(x+74,y+29)],N)
 d.rectangle((x+13,y+34,x+147,y+61),outline=H)
 d.rectangle((x+12,y+33,x+146,y+60),outline=B)
 T(b,x+81,y+48,'DO_NOT_EVICT',17,H)
 T(b,x+80,y+47,'DO_NOT_EVICT',17,N)
 if flash:d.polygon([(x+113,y+2),(x+151,y+1),(x+158,y+9),(x+144,y+5)],'white')

def palm(d,x,y):
 outline=[(27,97),(25,84),(6,59),(5,53),(9,51),(15,54),(26,65),(20,21),(22,16),(27,16),(30,20),(36,48),(35,8),(39,4),(43,5),(45,9),(46,47),(51,14),(55,10),(59,12),(60,16),(57,51),(66,28),(70,26),(74,29),(74,34),(69,59),(67,72),(59,86),(58,97)]
 def stroke(pts,c,w=1):d.line([(x+i,y+j) for i,j in pts],c,w,joint='curve')
 stroke(outline,G,4);stroke(outline,B,1)
 for j in range(5):
  stroke([(28+j*2,57-j),(36+j,66-j),(39+j,76),(37+j,84)],B if j==0 else G)
  stroke([(39,53+j*2),(49,57+j*2),(64,54+j*2)],B if j==0 else G)
 for r in (5,9,13):d.arc((x+51-r,y+71-r,x+51+r,y+71+r),-80,190,B)
@lru_cache(None)
def card(warm):
 c=B if warm else S
 b=fx.stock(416,228,[250,241,216] if warm else [238,240,242],21+warm)
 fx.mesh(b,8,8,400,212);fx.lace(b,3,3,410,222)
 d=ImageDraw.Draw(b)
 d.rectangle((11,11,404,216),outline=c,width=2)
 d.rectangle((16,16,399,43),N)
 T(b,26,29,'06 WARMTH' if warm else 'LAST_SEEN  //  STOP',22,W,False)
 if warm:
  d.rectangle((15,46,400,212),outline=G,width=2)
  for j in range(17):
   u=180+j*6
   d.line((u,59,u,77-j%4*3),B,1+j%2)
  palm(d,309,64)
  T(b,158,129,'36.8°C',68,B)
 else:
  for i in range(60):
   a=i*math.pi/30
   d.line([(61+r*math.cos(a),108+r*math.sin(a)) for r in (38,30 if i%5==0 else 35)],S,2 if i%5==0 else 1)
  for angle,r in [(96.37,18),(76.4,26),(264,31)]:
   a=math.radians(angle);d.line((61,108,61+r*math.sin(a),108-r*math.cos(a)),N,3)
  d.ellipse((57,104,65,112),V)
  T(b,250,110,'03:12:44',56,N)
 for i in range(58):
  u=26+3*i;d.line((u,181,u,202-i%3*3),c,1+(i*i%7<2))
 for j in range(6):d.rectangle((209+j*8,183,213+j*8,201),c if j%3 else G)
 return fx.raised_card(b)

base=fx.desk_chrome(False).copy()
d=ImageDraw.Draw(base)
d.rectangle((40,48,400,72),N)
T(base,52,59,'02 / MEMORY_COMPARE',18,W,False)
for x in (55,1131):
 panel(base,x,145,94,264,'#e1ded9')
 fx.mesh(base,x+5,151,84,252)
 T(base,x+47,166,'A / 01' if x==55 else 'B / 06',16)
 for j in range(4):
  y=188+j*48
  base.paste(fx.steel(82,5),(x+6,y))
  for i in range(15):d.line((x+12+i*5,y+9,x+12+i*5,y+13+5*(i%5==0)),S)
  for i in (10,84):fx.rivet(base,x+i,y+36,4)
fx.lace(base,57,88,1166,42)
T(base,86,109,'SWEETNESS',27,N,False)
for x in (166,618,656,1110):
 for y in (158,402):
  d.line((x-7,y,x+7,y),S);d.line((x,y-7,x,y+7),S)
for x in (66,895):
 panel(base,x,540,317,63,'#e6e2db')
 fx.mesh(base,x+3,544,311,55)
 for i in range(9):d.line((x+12,550+i*5,x+305,550+i*5),L)
 for i in range(29):d.line((x+20+i*10,551,x+20+i*10,594),L)
panel(base,406,540,464,63,W)
fx.lace(base,411,544,453,54)
for x in (427,849):fx.rivet(base,x,572)
for x in (55,1131):fx.cue(base,(x-3,142,x+102,414),.31)

def pointer(f):
 if f<1088:return None
 points=[(1088,1275,429),(1105,1045,410),(1115,723,316),(1126,511,337),(1131,511,337),(1135,495,341),(1145,792,279),(1153,1006,346),(1156,1006,359),(1160,1006,353)]
 for (a,x,y),(z,u,v) in zip(points,points[1:]):
  if f<=z:
   t=ease(f,a,z)
   return mix(x,u,t),mix(y,v,t)
 return 1006,353


# Optical gates use physical scan positions, independent of the ruler scale.
UPPER = [('Which',118,240),('one',94,384),('is',74,532),
         ('the',91,676),('sweetest?',203,833)]
LOWER = [('Save',86,0),('it',54,548),('before',118,681),
         ('the',72,814),('last',90,953)]

def slug(b,x,y,w,word,mode,press=0):
 d=ImageDraw.Draw(b)
 d.rectangle((x,y,x+w-1,y+30),N)
 top=y+1+press
 if mode=='foil':
  b.paste(fx.metal(w-4,26,92),(x+2,top))
 else:
  c={'idle':'#e4e3df','violet':V,'amber':'#503727'}[mode]
  d.rectangle((x+2,top,x+w-3,top+25),c)
 d.line((x+2,top+25,x+2,top,x+w-4,top),H if mode=='foil' else S)
 d.line((x+3,top+26,x+w-3,top+26),B if mode=='foil' else S)
 col={'idle':'#424960','violet':W,'amber':'#ffca61','foil':N}[mode]
 # Shared baseline across ascenders, descenders and punctuation.
 ft=fx.font(25)
 pos=(x+w//2,top+21)
 d.text((pos[0]+1,pos[1]+1),word,H if mode in ('idle','foil') else N,ft,anchor='ms')
 d.text(pos,word,col,ft,anchor='ms')

def compare(b,sx,scan):
 d=ImageDraw.Draw(b)
 left=278
 for i,(word,w,gate) in enumerate(UPPER):
  mode=('violet' if i<3 else 'foil') if sx>=gate else 'idle'
  slug(b,left,89,w,word,mode,int(sx>=gate))
  left+=w+5
 u=278+round(600*scan)
 for j in range(101):
  x=278+j*6
  d.line((x,121,x,124+4*(j%5==0)),N if x<=u else S,1+(j%5==0))
 d.line((278,130,u,130),B if sx>=676 else V,2)
 d.polygon([(u-5,134),(u,125),(u+5,134)],G if sx>=676 else V,N)
 T(b,930,109,f'{round(scan*100):03}%',18)
 return sum(sx>=gate for _,_,gate in UPPER)

def dock(b,t,arrow,morph):
 # A sprung insert on the SAVE_BEFORE_LAST housing. The word blocks
 # travel apart on the same carriage that broadens the table edge.
 d=ImageDraw.Draw(b)
 count=sum(t>=1132 and (gate==0 or arrow[0]>=gate) for _,_,gate in LOWER)
 latched=t>=1172
 if morph>=1:return count
 top=mix(488,471,morph)
 left=mix(410,29,morph)
 gap=mix(5,195,morph)
 right=left+420+4*gap
 foot=mix(540,505,morph)
 for x in (430,848):
  d.rectangle((x-6,top+31,x+6,foot),S,N)
  d.line((x-3,top+32,x-3,foot-1),W,2)
  d.line((x+2,top+32,x+2,foot-1),G if latched else N,2)
 d.rectangle((left-10,top-7,right+9,top+39),N)
 b.paste(fx.metal(right-left+16,43,93) if latched else fx.steel(right-left+16,43),(left-8,top-5))
 x=left
 for i,(word,w,gate) in enumerate(LOWER):
  mode='foil' if latched else 'amber' if i<count else 'idle'
  slug(b,x,top,w,word,mode,2 if 1172<=t<=1174 else int(i<count))
  if i<4 and gap>8:
   for q in range(x+w+4,x+w+gap-3,8):
    d.line((q,top+7,q,top+13+7*(q%5==0)),N)
  x+=w+gap
 if t>=1132:
  u=right if latched else left+round((right-left)*max(0,(arrow[0]-495)/511))
  d.line((left,top+34,u,top+34),H if latched else B,2)
  if not latched:d.polygon([(u-5,top+37),(u,top+31),(u+5,top+37)],G,N)
 return count

def frame(f):
 t=1126 if 1126<=f<=1131 else f
 b=base.copy();d=ImageDraw.Draw(b)
 k=(t-1052)*2//5
 scan=min(1,(t-1052)/53)
 sx=mix(157,1120,scan)
 save=ease(t,1179,1206)
 morph=ease(t,1206,1226)
 arrow=pointer(t)
 for x in (55,1131):
  for j in range(4):
   for i in range(10):
    u=x+19+i*6;y=228+j*48
    h=3+round(12*(.5+.5*math.sin(k*.45+j+u*.108)))
    d.rectangle((u,y-h,u+3,y),V if x==55 else B)
 for j,x in enumerate((66,895)):
  for m in range(2):
   d.line([(x+10+i,570+round((9+6*m)*math.sin((i+3*k)*(.08+.025*m)+j)*math.cos((i-5*k)*.031))) for i in range(296)],S if m else (B if j else V),1+m)
 upper=compare(b,sx,scan)
 if t>=1179:b.paste(fx.metal(344,38,92),(466,552))
 T(b,638,571,'[ SAVE_BEFORE_LAST ]' if t<1179 else f'[ SAVED  {round(save*100):03}% ]',25)
 for j,x in enumerate((184,676)):
  y=170
  active=(sx>=x and (t<1106 or (t<1136)==(j==0)))
  c=G if j else V
  # Stepped press travel, matching the raised stock.
  press=j and 1156<=t<=1159
  fx.drop(b,x,y,416,228)
  b.paste(fx.sheen(card(j),(sx-x)/416),(x,y))
  if active:
   d.rectangle((x-5,y-5,x+420,y+232),outline=c,width=2)
   for u,a in [(x-7,1),(x+422,-1)]:
    for v,h in [(y-7,1),(y+234,-1)]:
     d.line((u+a*27,v,u,v,u,v+23*h),c,5)
  u=x+268;v=344+3*press
  d.rectangle((u,344,u+124,378),N)
  hot=(j==0 and 1123<=t<=1134) or (j and t>=1153)
  d.rectangle((u+1,v,u+123,v+30),c if hot else W,N,2)
  T(b,u+62,v+15,'[ SAVE ]' if t<1172 or not j else 'SAVED',20,W if hot and not j else N)
  if not j:fx.cue(b,(x-12,155,x+428,408),.49*ease(t,1135,1151))
 if t<1106:
  g=ImageDraw.Draw(b,'RGBA')
  for i in range(37):g.line((sx-i,145,sx-i,404),(104,76,144,round(52*(1-i/37))))
  d.line((sx,145,sx,404),N,2);d.line((sx+2,145,sx+2,404),'white')
  d.polygon([(sx-9,137),(sx+9,137),(sx,148)],V)
 # Pin remains in absolute screen coordinates.
 prev.pin(b,1051)
 lift=4 if 1165<=t<=1169 else 2 if 1162<=t<=1164 else 0
 gap=20 if t<1170 else 12 if t<1172 else 0
 if t>=1060:lock(b,972,156-lift,gap,t==1172)
 if 1172<=t<1177:
  for j in range(3):
   r=8+j*4+(t-1172)*2
   d.arc((1018-r,156-r,1018+r,156+r),202,247,B,2)
 if arrow:fx.cursor(b,*arrow)
 # Progress bar's upper edge is the next shot's datum.
 x=mix(160,0,morph);y=mix(451,480,morph);w=1280-2*x;h=mix(18,31,morph)
 lower=dock(b,t,arrow,morph)
 d.rectangle((x,y,x+w-1,y+h),N)
 d.rectangle((x+2,y+3,x+w-3,y+h-2),'#c4beba')
 fill=scan if t<1106 else save
 n=round((w-4)*fill)
 if n:
  if t<1106:d.rectangle((x+2,y+3,x+1+n,y+h-2),V)
  else:b.paste(fx.metal(n,h-4,93),(x+2,y+3))
 for i in range(0,w-4,8):
  u=x+2+i
  d.line((u,y+4,u,y+7+(i%40==0)*5+round(morph*7)*(i%80==0)),W if t<1106 and i<n else N)
 if t<1060:
  # Two mechanical leaves expose the comparison plate from the pinned receipt.
  u=[0,.39,.81,1,1][k]
  old=prev.paper.copy();prev.scene=old;prev.prep(old);prev.blueprint(1051)
  fx.card6(old,676,218);prev.pin(old,1051)
  for a,z in [(0,round(676*(1-u))),(round(940+340*u),1280)]:
   if z>a:b.paste(old.crop((a,40,z,625)),(a,40))
  if u==0:b.paste(old.crop((676,40,940,625)),(676,40))
  if u<1:
   b.paste(old.crop((676,197,940,398)),(676,197))
  # The first leaf step pulls the lock out beside the pin (808,236; r=24).
  # Interpolate the leaf travel between its stepped exposures, then settle.
  if u>0:
   travel=.75*ease(t,1054,1060)+.25*u
   lock_x=mix(832,972,travel);lock_y=mix(201,156,travel)
   layer=b.copy()
   lock(layer,lock_x,lock_y,gap)
   edge=lock_x+round(164*travel)
   b.paste(layer.crop((lock_x,lock_y-90,edge,lock_y+82)),(lock_x,lock_y-90))
 fx.shell(b,t)
 d.rectangle((28,5,360,29),W);T(b,35,17,'02 / SWEETNESS',18,N,False)
 d.rectangle((145,681,354,708),W);T(b,250,695,'[ SWEETNESS ]',18)
 pixels=np.array(fx.clean(b))
 fx.cv.max(pixels,(16,23,45,0),dst=pixels)
 return Image.fromarray(pixels),dict(F=f,upper_words=upper,lower_words=lower,latched=int(t>=1172),morph=round(morph,6),local=f-1052,sample=f*1470,arrow_x=arrow[0] if arrow else '',arrow_y=arrow[1] if arrow else '',scan_x=sx,hold=int(1126<=f<=1131),lift=lift,gap=gap,save=round(save,5),rail_y=y,rail_width=w)

def counts(a):
 cv=fx.cv
 return [cv.countNonZero(cv.inRange(a,c,c)) for c in ((0,0,0),(225,68,92))]

if __name__=='__main__':
 keys=D/'keys'/'I-2d'
 keys.mkdir(parents=True,exist_ok=True)
 song=D.parents[2]/'v27_pack/argon_climax_v27_render_pack/audio/Mili - world. search (you);.mp3'
 cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','30','-i','-','-i',str(song),'-map','0:v','-map','1:a','-af',f'aresample=44100,atrim=start_sample={1052*1470}:end_sample={1227*1470},asetpts=PTS-STARTPTS','-c:a','aac','-b:a','320k','-c:v','libx264','-preset','fast','-crf','10','-threads','3','-pix_fmt','yuv420p','-video_track_timescale','15360','-movie_timescale','44100','-movflags','+faststart',str(D/'57.mp4')]
 with sp.Popen(cmd,stdin=sp.PIPE) as proc,(D/'frames.csv').open('w',encoding='utf-8-sig',newline='') as out:
  for f in range(1052,1227):
   im,row=frame(f)
   row['black'],row['red']=counts(np.asarray(im))
   if f==1052:
    writer=csv.DictWriter(out,fieldnames=list(row));writer.writeheader()
   writer.writerow(row)
   if f in (1057,1093,1144,1172,1214,1226):im.save(keys/f'F{f}.png')
   proc.stdin.write(im.tobytes())
 if proc.returncode:raise SystemExit(proc.returncode)

