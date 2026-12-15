import mixed as mx
from mixed import *
dest=ROOT/'Gesture_R3';dest.mkdir(exist_ok=True)
artroot=VROOT.parent/'art_fill_v4_1'
src=[artroot/'19_DIFF/layers/0005_palm_127_194.png',artroot/'A20_hands_NAI_R1/select/05_catch_layer.png']
def loadpic(p):
 z=I.open(p).convert('RGBA')
 return bitmap(z.crop(z.getbbox()))
left,right=map(loadpic,src)
def arm(x,y,r,night):
 with tr(x,y,r):
  if night:press.b.scale(-1,1)
  h.sleeve(0,0,0,night)
@cache(160)
def together(j,t):
 s=5
 surf=sk.Surface(320*s,72*s);old=getattr(press,'b',None);press.b=surf.getCanvas();press.b.scale(s,s)
 press.b.clear(rgb('#4e4266'))
 for x in range(-72,320,9):line(x,0,x+72,72,a(H,.15),1)
 u=q(t,0,13)-q(t,20,29);v=q(t,3,16)-q(t,23,31)
 k=q(t,3,14)-q(t,20,30);l=q(t,6,17)-q(t,22,31)
 x=41+41*u;y=36+5*u
 with tr(x,y,-76-7*k, .55,-.55):pic(left,-29,-128)
 arm(x+1,y,4-7*u,False)
 x=279-34*v;y=25+3*v
 with tr(x,y,-4-10*l,.46):
  for dx,dy in [(2,0),(-2,0),(0,2),(0,-2)]:pic(right,-179+dx,-48+dy,tint=h.edge)
  pic(right,-179,-48)
 arm(x-2,y,14-9*v,True)
 for x in (0,160):
  for i in (x+7,x+153):
   for y in (6,66):bolt(i,y,2.3)
  box(x+1,1,158,70,None,W,2)
 press.b=old
 return I.fromarray(surf.makeImageSnapshot().toarray(colorType=sk.ColorType.kRGBA_8888_ColorType)[:,:,:3])
def proof():
 z=I.new('RGB',(1280,576))
 for i,t in enumerate([0,5,10,13,16,19,24,28]):
  z.paste(together(i%4,t).resize((640,144),I.Resampling.LANCZOS),(i%2*640,i//2*144))
 z.save(dest/'proof.png')
if __name__=='__main__':proof()
@cache(160)
def pair(j,t):
 return together(j,t).resize((320,72),I.Resampling.LANCZOS)
def swap(g,row,col,side,f):
 if g==3 and col==1:return pair(row,cells.key(g,row,col,f)).crop((side*160,0,side*160+160,72))
 return mx.varied(g,row,col,side,f)
def run():
 import build
 cells.life91=swap
 z=I.new('RGB',(1280,576),N)
 for i,t in enumerate([1,10,16,26]):
  for side,im in enumerate([h.upgraded(3,i,t),pair(i,t)]):
   z.paste(im.resize((640,144),I.Resampling.LANCZOS),(side*640,i*144))
 z.save(dest/'before_after.png')
 m=dest/'insert.mkv'
 p=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-s','1280x720','-r','30','-pix_fmt','rgb24','-i','-','-c:v','libx264rgb','-crf','0','-preset','ultrafast',str(m)],stdin=sp.PIPE)
 changes=[]
 for f,raw in enumerate(decode(ROOT/'Mixed_R2/Life_RGB.mkv',0,979),6094):
  if 6675<=f<=6868:
   cur=grid(f)
   if f<6841:assert np.array_equal(raw[:342],cur[:342]) and np.array_equal(raw[:,:960],cur[:,:960]),f
   if not np.array_equal(raw,cur):changes.append(f)
   if f==6719:I.fromarray(cur).save(dest/'6719.png')
   raw=cur
  p.stdin.write(raw.tobytes())
 p.stdin.close();assert p.wait()==0
 print(len(changes),min(changes),max(changes),flush=True)
 build.master=m
 build.targets=[(str(dest/'Gesture_F6660-6885'),6660,6885),(str(dest/'VII_R3_F6221-7012'),6221,7012)]
 build.export()
 for name,lo,hi in build.targets:
  src=name+'.mp4'
  info=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',src]))['streams']
  assert int(info[1]['duration_ts'])==(hi-lo+1)*1470
  assert sum(1 for z in decode(src,0,hi-lo+1))==hi-lo+1
  print('verified',hi-lo+1,info[1]['duration_ts'],flush=True)
if __name__=='__main__' and 'build' in sys.argv:run()
