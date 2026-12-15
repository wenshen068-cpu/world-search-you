import os
os.environ['OPENBLAS_NUM_THREADS']=os.environ['OMP_NUM_THREADS']='1'
import subprocess as sp, math, csv, json, hashlib, random
from pathlib import Path
from functools import lru_cache
from PIL import Image,ImageDraw,ImageFont
import numpy as np
from scipy.signal import correlate
os.chdir(Path(__file__).resolve().parent)
song=Path('../../../v27_pack/argon_climax_v27_render_pack/audio/Mili - world. search (you);.mp3')
assert hashlib.sha256(song.read_bytes()).hexdigest()=='6ae8be68b864216ed40cdc5c46c5e810aadc053878bcd68759bda8759986a1b2'
ff=['ffmpeg','-v','error','-threads','1','-filter_threads','1']
W,H=1280,720
N,P,G,V,L='#141928','#efece6','#efad37','#7847b8','#a49e99'
@lru_cache(None)
def font(s):return ImageFont.truetype('./inputs/Windows/Fonts/consolab.ttf',s)
def txt(d,x,y,t,s=16,c=N):d.text((x,y),t,font=font(s),fill=c,anchor='lt')
def u(f,a,b):return min(1,max(0,(f-a)/(b-a)))
def ease(t):return t*t*(3-2*t)
def poly(d,pts,c,w=3):
 d.polygon(pts,c);d.line(pts+[pts[0]],N,w,joint='curve')
def arrow(d,x,y):
 poly(d,[(x+a,y+b) for a,b in [(0,0),(5,52),(17,39),(28,61),(39,55),(27,34),(46,33)]],'white')
def paste(im,a,x,y):im.paste(a,(round(x),round(y)),a)
base=Image.new('RGB',(W,H),P)
d=ImageDraw.Draw(base)
for x in range(0,W,40):d.line((x,0,x,H),'#e1ddd6')
for y in range(0,H,40):d.line((0,y,W,y),'#e1ddd6')
for x in [40,1240]:
 for y in [40,680]:
  d.line((x-9,y,x+9,y),N,2);d.line((x,y-9,x,y+9),N,2)
hand=Image.new('RGBA',(260,136));d=ImageDraw.Draw(hand)
poly(d,[(48,57),(100,28),(138,18),(245,16),(254,19),(257,25),(254,31),(242,34),(161,43),(191,50),(197,58),(193,70),(182,76),(179,87),(165,92),(158,102),(139,105),(96,93),(69,107)],'#ffe2c8')
for p in [(148,51,182,76),(137,67,165,92),(126,80,150,97),(235,23,248,22)]:d.line(p,N,2)
poly(d,[(1,54),(56,35),(87,105),(1,134)],N)
for i in (0,12,24):d.line((48-i,42+i*.34,74-i,108+i*.34),V,5)
rng=random.Random(47)
bits=[(rng.random()*6.283,rng.uniform(170,745),rng.randint(3,16)) for _ in range(175)]
def pop(f):
 im=base.copy();d=ImageDraw.Draw(im)
 txt(d,65,34,'01   /   MEMORY     +     0001')
 txt(d,1000,674,'SYS_CLK   12.14 23:57:%02d'%(f//30))
 for y in range(92,625,10):d.line((112,y,125+15*(y%50==2),y),N,2)
 d.line((112,92,112,624),N,2);txt(d,111,65,'TOP',19)
 d.line((155,92,1160,92),N,2)
 if f<730:
  angle=5.2*(1-ease(u(f,656,674)))
  if angle:
   z=Image.new('RGB',(860,364),P);q=ImageDraw.Draw(z)
   for j in range(-60,940,9):
    q.line((j,0,j,364),'#b0b2b5',4)
    q.line((j+angle*4,0,j-angle*2.35,364),'#9396a1',4)
   im.paste(z,(210,225))
  card=Image.new('RGBA',(1020,550));q=ImageDraw.Draw(card)
  q.rectangle((155,145,875,425),N);q.rectangle((150,140,870,420),P,N,3)
  q.rectangle((165,155,855,405),outline=L,width=1)
  txt(q,184,174,'MEM  /  01');txt(q,750,375,'+    01')
  for k in range(25):q.line((186+k*4,360,186+k*4,385),N,1+k%3)
  off=int(690*(1-ease(u(f,642,654))))
  for sign in [1,-1]:
   def pt(x,y):return (510+sign*(x-360-off),280+sign*(y-140-off))
   poly(q,[pt(x,y) for x,y in [(-30,-30),(232,-30),(232,0),(0,0),(0,114),(-30,114)]],G)
   for x in range(5,230,5):q.line([pt(x,0),pt(x,-12 if x%25==0 else -6)],N,2)
   q.line([pt(-27,-27),pt(228,-27)],'#ffebaf',2)
  if 675<=f<=680:txt(q,174,114,'ALIGN: 0.00°',15)
  paste(im,card.rotate(-angle,Image.Resampling.BICUBIC),130,125)
 cy=406-182*ease(u(f,681,720))+(-16)*u(f,720,729)
 rx=206+35*u(f,720,729);ry=132+(-16)*u(f,720,729)
 if f<730:
  d.ellipse((640-rx,cy-ry,640+rx,cy+ry),'#faf7ee',N,4)
  d.arc((650-rx,cy-ry+10,630+rx,cy+ry-10),202,250,V,5)
  if f>=681:txt(d,153,cy-68,'Reach for the top',17)
 elif f<760:
  for i,(a,r,s) in enumerate(bits):
   k=i%3;t=f-[730,734,738][k]
   if t<0:continue
   b=1-u(f,741,760);x=640+math.cos(a)*(185+r*(1-.76**(t+1)));y=cy+math.sin(a)*(110+.68*r*(1-.76**(t+1)))+t*t*.25
   if k==0:d.line((x,y,x+math.sin(a)*s*4*b,y-math.cos(a)*s*4*b),N,max(1,int(6*b)))
   elif k==1:d.ellipse((x-s*b,y-s*b,x+s*b,y+s*b),V)
   else:d.rectangle((x,y,x+s*2*b,y+s*b),G)
  if f<=738:d.rectangle((844,124,1028,159),P);txt(d,852,132,'POP! // 0x01',24)
 h=ease(u(f,733,749));w=ease(u(f,737,752))
 x=650-112*h;y=cy-17+134*h
 if f==841:
  d.rectangle((232,145,550,325),outline=N,width=3)
 paste(im,hand.resize((172+round(85*h),90+round(45*h))),x-170-85*h,y-16-9*h)
 a=round(737+196*w);b=round(cy+125*w-47*math.sin(w*math.pi))
 d.rectangle((a-15,b-65,a+15,b-49),G,N,3);d.ellipse((a-55,b-55,a+55,b+55),P,N,3)
 for j in range(60):
  t=j*math.pi/30
  d.line([(a+math.cos(t)*r,b+math.sin(t)*r) for r in (49,41 if j%5==0 else 46)],N,2)
 d.rectangle((a-52,b-14,a+52,b+14),G,N,2);txt(d,a-43,b-7,'03:12:44',19)
 chase=u(f,741,759)**2
 arrow(d,640-90*chase,(cy+ry+4)*(1-chase)+325*chase)
 return im
@lru_cache(None)
def dog(k):return Image.open('dog_'+k+'.png').convert('RGBA')
def ruff(f):
 im=base.copy();d=ImageDraw.Draw(im)
 hit=f>=8460
 slope=-math.tan(math.radians(4.5)) if hit else 0
 def top(x):return round(212+(x-890)*slope)
 def flip(x):return 1279-x
 d.line((75,608,1210,608),N,2)
 for j,orig in enumerate([865,449,941,389]):
  x=flip(orig);y=top(x);z=608 if j>1 else 550
  dx=42 if hit and j==2 else 0
  if j==2 and not hit:
   d.rectangle((x-32,568,x+32,608),G,N,3);z=569
  poly(d,[(x-16,y),(x+16,y),(x+dx+14,z),(x+dx-14,z)],P if j>1 else '#b9b4ae')
  d.line((x-9,y+25,x+dx-9,z-8),L,2)
  if j==2:d.line((x+dx-13,z-18,x+dx+13,z-18),V,6)
 poly(d,[(262,top(262)),(964,top(964)),(964,top(964)+33),(262,top(262)+33)],P,4)
 d.line((263,top(263)+26,964,top(964)+26),N,5)
 x=682-6*max(0,f-8474)**2;y=top(x)-44
 d.ellipse((x-43,y-43,x+43,y+43),P,N,4)
 t=(682-x)/43
 d.line((x-35*math.sin(t),y-35*math.cos(t),x-54*math.sin(t+.16),y-54*math.cos(t+.16)),N,5)
 arrow(d,205-15*hit,528-36*hit)
 if f<8443:
  a=dog('ruff1').copy()
  if f<8430:
   ImageDraw.Draw(a).polygon([(147,0),(394,0),(394,224),(339,199),(335,184),(271,180),(162,212)],(0,0,0,0))
   tmp=Image.new('RGBA',(410,504));paste(tmp,a,0,51);a=tmp
   poly(ImageDraw.Draw(a),[(265,158),(341,149),(332,232),(265,238)],'#ffede1',2)
   paste(a,dog('turn').resize((241,245)),160,36+int(12*(1-u(f,8417,8429))))
  X,Y=460,608-round(a.height*.76);s=.76;tx,ty=311,190+int(f<8430)*51
 elif 8456<=f<8460:
  a=dog('jump');s=.76;X,Y=393,608-round(401*s)-[30,64,78,47][f-8456];tx,ty=370,151
 else:
  a=dog('land' if hit else 'ruff2').copy();s=.76;X,Y=489,608-round(359*s);tx,ty=342,219
  if hit:
   ImageDraw.Draw(a).polygon([(0,0),(179,0),(179,150),(113,132),(74,137),(37,159),(14,204),(0,204)],(0,0,0,0))
   tail=dog('sweep_tail').resize((180,80))
   theta=0 if f<=8461 else -25*ease(u(f,8461,8470))
   pad=Image.new("RGBA",(240,200));paste(pad,tail,30,78)
   paste(im,pad.rotate(theta,center=(186,135),resample=Image.Resampling.BICUBIC),337,334)
   if f<=8464:
    for k in [-1,0,1]:d.line((350,464+12*k,309,464+39*k),V,5)
 paste(im,a.resize((round(a.width*s),round(a.height*s))),X,Y)
 tag=Image.alpha_composite(dog('tag_paper'),dog('FOREST_PUPPY')).resize((111,47))
 paste(im,tag,X+tx*s-55,Y+ty*s-5)
 for i,start in enumerate([8430,8443,8456]):
  if start<=f<(start+13 if i<2 else 8475):
   x=916;y=306-55*i-9*max(0,2-(f-start))
   poly(d,[(x,y),(x+286,y),(x+286,y+92),(x+60,y+92),(x-42,y+125),(x+8,y+81)],G if i==2 else P,4)
   txt(d,x+18,y+22,'[ RUFF ]',56)
 if f<8475:
  label=Image.new('RGBA',(144,36));txt(ImageDraw.Draw(label),0,4,'SWITCH_MODEL',20)
  for j in range(8):
   for k in range(2):
    if f<8462+(j+k)%3:paste(im,label.crop((18*j,18*k,18*j+18,18*k+18)),925+j*18,57+k*18)
  y=61-([2,5,4,1,0,0][(f-8462)*12//30] if hit and f>=8462 else 0)
  for line in [[(5,0),(1,5),(1,14),(5,19)],[(10,9),(15,2),(20,9)],[(24,9),(31,1),(38,9),(34,9),(34,17),(28,17),(28,9),(24,9)],[(43,17),(43,2),(49,12),(55,2),(55,17)],[(61,0),(65,5),(65,14),(61,19)]]:
   d.line([(1090+a,y+b) for a,b in line],V,2)
 return im
shots=[('I-2b',635,841,pop,{635:'tilt',642:'clamp',654:'hold',674:'aligned',675:'signature',681:'lift',720:'squeeze',730:'pops / ink',734:'violet',738:'gold',759:'stop',760:'clear',841:'card'}),('IX-1c',8417,8481,ruff,{8417:'Going',8430:'RUFF 1',8443:'RUFF 2',8456:'RUFF 3 / jump',8460:'land / impact',8462:'E3',8475:'roll'})]
def encode(name,a,b,draw,events):
 out=name+'.mp4'
 cut=f'atrim=start_sample={a*1470}:end_sample={(b+1)*1470},asetpts=PTS-STARTPTS'
 cmd=ff+['-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','30','-i','-','-threads','1','-i',str(song),'-map','0:v','-map','1:a:0','-map_metadata','-1','-af',cut,'-c:a','aac','-b:a','256k','-c:v','libx264','-preset','veryfast','-threads','2','-crf','14','-pix_fmt','yuv420p','-movie_timescale','44100','-movflags','+faststart',out]
 with sp.Popen(cmd,stdin=sp.PIPE) as p:
  for f in range(a,b+1):p.stdin.write(draw(f).tobytes())
  p.stdin.close()
  assert p.wait()==0
 return cut
if __name__=='__main__':
 sp.run(['node','dog.cjs'],check=True)
 for shot in shots:encode(*shot)
