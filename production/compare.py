from layers import *
from clean import restore
import wave

PARTS=[
 (1255,1314,'桌面与支架','BLUEPRINT'),
 (1739,1801,'滚动与刻痕','MEMORY'),
 (2686,2767,'收声喇叭','PURR'),
 (2918,2984,'菌盖与菌褶','KITCHEN'),
 (3050,3113,'餐盘与倒影','KITCHEN'),
 (3404,3478,'窗台与枝叶','SOMATIC'),
 (4997,5061,'怀表','SEARCH'),
 (5314,5372,'机械铰链','INPUT'),
 (5454,5814,'记忆的四个窗口','SEARCHING FOR'),
 (6345,6418,'微缩机关','MINIATURE'),
 (6636,6691,'抛接','MINIATURE'),
 (7373,7463,'最后一朵花','WARMTH'),
 (7755,7843,'键盘与按键','MEMORY'),
 (7969,8020,'隔离铭牌','ISOLATION')]
HERO='hero' in sys.argv
if HERO:PARTS=[p for p in PARTS if p[0]==5454]
CUTS=[(a,b) for a,b,_,_ in PARTS]
CHANGES=[(a,i+1,t,u) for i,(a,b,t,u) in enumerate(PARTS)]
STEM='WSY_VI_grid_R4_R5' if HERO else 'WSY_R4_R5'
OUT=ROOT/'media'/(STEM+'.mp4')
LB=1280*720
B=LB*3//2
def plane(u,w,h):
 n=w*h
 return (np.frombuffer(u,'uint8',n,0).reshape((h,w)),np.frombuffer(u,'uint8',n//4,n).reshape((h//2,w//2)),np.frombuffer(u,'uint8',n//4,n+n//4).reshape((h//2,w//2)))
def label(f):return next((n,s,t) for a,n,s,t in reversed(CHANGES) if f>=a)
@cache(8)
def top(n,s,t):
 im=I.new('RGB',(2560,80),'#161a32');d=ID.Draw(im)
 for off,lab,col,tag in [(0,'R4','#c2b5df','上一版'),(1280,'R5','#ffce7e','本轮修订')]:
  d.rectangle((off+23,13,off+103,64),col)
  d.text((off+63,37),lab,'#12152c',font('NotoSansMono-Bold.ttf',34),anchor='mm')
  d.text((off+127,38),tag,'#fff5ea',font('fonts/msyhbd.ttc',28),anchor='lm')
  d.text((off+659,38),f'{n:02}   /   {s}','white',font('fonts/msyhbd.ttc',29),anchor='mm')
  d.text((off+1247,39),t,col,font('fonts/msyh.ttc',24),anchor='rm')
  d.rectangle((off,77,off+1279,79),col)
 return im
@cache(8)
def heading(n,s,t):
 im=top(n,s,t)
 return plane(sp.check_output(ff(['-f','rawvideo','-s','2560x80','-pix_fmt','rgb24','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-pix_fmt','yuv420p','-f','rawvideo','-']),input=im.tobytes()),2560,80)
def tables(folder=ROOT/'work'):
 files={}
 for path in folder.glob('*_*_*.yuv'):
  _,l,r=path.stem.rsplit('_',2)
  a,b=int(l),int(r)
  assert path.stat().st_size==B*(b-a+1),path
  data=np.memmap(path,mode='r',dtype='uint8').reshape((-1,B))
  for f in range(a,b+1):
   assert f not in files
   files[f]=data[f-a]
 return files
def render():
 files=tables()
 assert all(i in files for i in range(5509,5810))
 prev=original()
 sound=np.frombuffer(sp.check_output(ff(['-i',BASE,'-map','0:a','-f','s16le','-'])),'<i2').reshape((-1,2))
 dest=ROOT/'work'/(STEM+'.wav');total=0;row=['display_frame,global_frame,correction']
 with wave.open(str(dest),'wb') as out:
  out.setnchannels(2);out.setsampwidth(2);out.setframerate(44100)
  for a,b in CUTS:
   block=sound[a*1470:(b+1)*1470].copy()
   ramp=np.linspace(0,1,180)[:,None];block[:180]=(block[:180]*ramp).astype('int16')
   block[-180:]=(block[-180:]*ramp[::-1]).astype('int16');out.writeframes(block.tobytes())
   for f in range(a,b+1):
    row.append(f'{total},{f},{label(f)[0]}')
    total+=1
 (ROOT/'qa'/(STEM+'.csv')).write_text('\n'.join(row))
 anchor=next(int(x.split(',')[0]) for x in row[1:] if x.split(',')[1]=='5483')
 force=','.join(f'{i/30:.8f}'for i in [anchor,anchor+1])
 enc=sp.Popen(ff(['-f','rawvideo','-pix_fmt','yuv420p','-s','2560x800','-r',30,'-i','-','-i',dest,'-map','0:v','-map','1:a','-c:v','libx264','-force_key_frames',force,'-qp','14','-x264-params','min-keyint=1:scenecut=0:mbtree=0:aq-mode=0','-preset','veryfast','-threads',4,'-g',45,'-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-c:a','aac','-b:a','320k','-movflags','+faststart','-video_track_timescale','44100','-movie_timescale','44100',OUT]),stdin=sp.PIPE)
 count=0
 try:
  for a,b in CUTS:
   for f,old in enumerate(decode(a,b,BASE,False),a):
    old=prev.get(f,old);side=restore(f,files.get(f,old));left=plane(old,1280,720);right=plane(side,1280,720)
    for i,head in enumerate(heading(*label(f))):
     enc.stdin.write(head)
     enc.stdin.write(np.hstack((left[i],right[i])))
    count+=1
   print(a,b,count,'frames',flush=True)
 finally:enc.stdin.close()
 assert enc.wait()==0 and count==total
 print('DONE',total,len(files))
if __name__=='__main__':render()

