"""I-P1 archival backing. Run python -B render.py from this folder."""
import sys
sys.dont_write_bytecode=True
import csv, shutil, math
from sound import D, SONG, TRIM, measure, sp, np
from PIL import Image, ImageDraw
import shot52 as m
from shot52 import fx, cv
old=D.parent/'r02/52'
src=D/'source'
keys=D/'keys/I-P1'
for path in (keys,src): path.mkdir(parents=True,exist_ok=True)
base=fx.clean(m.bg)
rng=np.random.default_rng(720001)
y,x=np.ogrid[:720,:1280]
field=np.maximum(np.exp(-((x-772)/414)**2-((y-306)/293)**2),
                 .73*np.exp(-((x-300)/238)**2-((y-407)/200)**2))
noise=rng.normal(size=(720,1280)).astype('f')
fiber=noise*.86+cv.GaussianBlur(noise,(15,3),3)*3.8+cv.GaussianBlur(noise,(3,17),2)*1.75
paper=fx.clean(Image.fromarray(np.rint([20,25,40]+field[:,:,None]*[10,13,26]+fiber[:,:,None]).astype('uint8')))
d=ImageDraw.Draw(paper,'RGBA')
for side in (0,1):
 def X(i):return 1279-i if side else i
 d.line((X(24),0,X(24),719),(121,142,188,31))
 for j in range(16):
  t=45*j+6
  a,b=sorted((X(5),X(17)))
  d.rounded_rectangle((a,t,b,t+18),3,(100,125,164,30),(134,155,190,47))
  d.line((a+2,t+1,b-2,t+1),(21,27,44,200))
  for k in range(6):
   n=6 if ((j+16*side+1)>>k)&1 else 2
   d.line((X(6),t+23+2*k,X(6+n),t+23+2*k),(142,162,194,53))
  for k in range(5):
   d.line((X(21),t+9*k,X(18 if k==3 else 20),t+9*k),(144,155,206,48))
# 4x sampling of the two optical reticles, with unmarked centers.
def lens(im,cx,cy,r,alpha,hold=False):
 n=4; h=(r+14)*n
 layer=Image.new('RGBA',(2*h,2*h)); pen=ImageDraw.Draw(layer)
 def ring(radius,a,w):
  z=round(radius*n)
  pen.ellipse((h-z,h-z,h+z,h+z),outline=(192,172,247,round(alpha*a)),width=w)
 ring(r+1,.14,12);ring(r,1,4 if hold else 5)
 if hold:
  for dx,dy in [(0,1),(0,-1),(1,0),(-1,0)]:
   pen.line([(h+n*dx*k,h+n*dy*k) for k in (r-6,r+8)],(205,195,249,round(alpha*.86)),3)
 else:ring(5,.95,5)
 im.alpha_composite(layer.resize((2*h//n,)*2,fx.L),(cx-h//n,cy-h//n))
def plate(f):
 fade=min(1,(631-f)/6)
 im=paper.convert('RGBA')
 pen=ImageDraw.Draw(im)
 # Retract the readout into the right finder elbow. Lead frames unfold it.
 u=min(1,(f-554)/6,(629-f)/4)
 if u>0:
  cx=round(1214-153*u)
  pulse=(1+math.cos((f-575)*2*math.pi/56))/2
  lens(im,cx,50,10,round(142+66*pulse))
  label=Image.new('RGBA',(135,45))
  fx.text(label,3,12,'MEMORY_01',19,'#bab5db',False)
  fx.text(label,3,32,'REC_ARCHIVE',12,'#808aa9',False)
  im.alpha_composite(label.crop((0,0,int(135*u),45)),(cx+17,32))
 if 561<=f<=563:
  yy=68+(f-561)*210
  for xx in (31,1248):
   for k in range(150):
    pen.point((xx,yy+k),tuple(round(a+b*math.sin(math.pi*k/150)**2) for a,b in zip((28,34,52),(67,71,94))))
 if 565<=f<=628:
  end=round(68+1144*min(1,(f-564)/60))
  track=Image.new('RGBA',(1144,3))
  t=ImageDraw.Draw(track)
  for j,w in enumerate((.25,1,.25)):
   t.line((0,j,1143,j),(125,117,170,round(83*w)))
   t.line((0,j,end-69,j),(165,177,215,round(157*w)))
  im.alpha_composite(track,(68,693))
 if f in (629,630):lens(im,754,212,46,105 if f==629 else 78,True)
 return Image.blend(base,im.convert('RGB'),fade)
def render():
 obj=m.Backend()
 db,_=measure()
 with (old/'frames.csv').open(encoding='utf-8-sig') as handle:
  rows=list(csv.DictReader(handle))
 assert [int(r['F']) for r in rows]==list(range(555,635))
 with (D/'frames.csv').open('w',newline='',encoding='utf-8-sig') as handle:
  for f,row in enumerate(rows,555):
   original=Image.open(old/f'F{f:04}.png').convert('RGB')
   assert fx.clean(obj.render(f)).tobytes()==original.tobytes(),f
   mask=cv.inRange(cv.absdiff(np.asarray(original),np.asarray(base)),(0,0,0),(0,0,0))
   mask[np.asarray(obj.cover)>0]=0
   if f>=631:mask.fill(0)
   im=fx.clean(Image.composite(plate(f) if f<631 else base,original,Image.fromarray(mask)))
   assert not cv.countNonZero(cv.bitwise_and(cv.cvtColor(cv.absdiff(np.asarray(im),np.asarray(original)),cv.COLOR_RGB2GRAY),255-mask))
   assert np.array_equal(np.asarray(im)[mask==0],np.asarray(original)[mask==0])
   path=src/f'F{f:04}.png'
   im.save(path,compress_level=1)
   if f in (555,562,593,613,629,634):shutil.copyfile(path,keys/path.name)
   row.update(shot='I-P1',lyrics='',band_db=round(db[f-555],3),protected_pixels=int((mask==0).sum()),changed_protected=0,
              scan=int(561<=f<=563),memory=int(f<=628),track_step=min(60,f-564) if 565<=f<=628 else '',hold_ring=int(f in (629,630)))
   if f==555:w=csv.DictWriter(handle,row.keys());w.writeheader()
   w.writerow(row)
   if f%10==0:print(f,flush=True)
 sp.run(['ffmpeg','-v','error','-y','-framerate','30','-start_number','555','-i',src/'F%04d.png','-i',SONG,'-map','0:v','-map','1:a','-af',TRIM,'-c:a','aac','-b:a','320k','-c:v','libx264','-preset','fast','-threads','3','-crf','10','-pix_fmt','yuv420p','-video_track_timescale','15360','-movie_timescale','44100','-movflags','+faststart',D/'72.mp4'],check=True)
if __name__=='__main__':render()
