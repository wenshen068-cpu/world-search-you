from wbase import *
import wave
OUT=ROOT/'media/WSY_R1_vs_R2_07.mp4'
CUTS=[(712,850),(2365,2632),(3181,3301),(3677,3784),(8678,8798)]
CHANGES=[(712,1,'伸手','纸面投影与发丝'),(2365,3,'0 MATCH','拉紧与绷断'),(2487,2,'托猫','手掌与指尖'),(3181,4,'牛排剖面','开合与取样'),(3677,5,'回忆 04','星饰与画面同帧退场'),(3709,6,'花变手','五瓣展开'),(8678,7,'回放 09','翻页与发丝')]
LB=1280*720
B=LB*3//2
def plane(u,w,h):
 n=w*h
 return (np.frombuffer(u,'uint8',n,0).reshape((h,w)),np.frombuffer(u,'uint8',n//4,n).reshape((h//2,w//2)),np.frombuffer(u,'uint8',n//4,n+n//4).reshape((h//2,w//2)))
def label(f):return next((n,s,t) for a,n,s,t in reversed(CHANGES) if f>=a)
@cache(8)
def top(n,s,t):
 im=I.new('RGB',(2560,80),'#161a32');d=ID.Draw(im)
 for off,lab,col,tag in [(0,'R1','#c2b5df','上一版'),(1280,'R2','#ffce7e','本轮修订')]:
  d.rectangle((off+23,13,off+103,64),col)
  d.text((off+63,37),lab,'#12152c',font('NotoSansMono-Bold.ttf',34),anchor='mm')
  d.text((off+127,38),tag,'#fff5ea',font('./inputs/Windows/Fonts/msyhbd.ttc',28),anchor='lm')
  d.text((off+659,38),f'{n:02}   /   {s}','white',font('./inputs/Windows/Fonts/msyhbd.ttc',29),anchor='mm')
  d.text((off+1247,39),t,col,font('./inputs/Windows/Fonts/msyh.ttc',24),anchor='rm')
  d.rectangle((off,77,off+1279,79),col)
 return im
@cache(8)
def heading(n,s,t):
 im=top(n,s,t)
 return plane(sp.check_output(ff(['-f','rawvideo','-s','2560x80','-pix_fmt','rgb24','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-pix_fmt','yuv420p','-f','rawvideo','-']),input=im.tobytes()),2560,80)
def tables():
 files={}
 for path in (ROOT/'work').glob('*_*_*.yuv'):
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
 assert len(files)==420,len(files)
 sound=np.frombuffer(sp.check_output(ff(['-i',BASE,'-map','0:a','-f','s16le','-'])),'<i2').reshape((-1,2))
 dest=ROOT/'work/compare.wav';total=0;row=['display_frame,global_frame,correction']
 with wave.open(str(dest),'wb') as out:
  out.setnchannels(2);out.setsampwidth(2);out.setframerate(44100)
  for a,b in CUTS:
   block=sound[a*1470:(b+1)*1470].copy()
   ramp=np.linspace(0,1,180)[:,None];block[:180]=(block[:180]*ramp).astype('int16')
   block[-180:]=(block[-180:]*ramp[::-1]).astype('int16');out.writeframes(block.tobytes())
   for f in range(a,b+1):
    row.append(f'{total},{f},{label(f)[0]}')
    total+=1
 (ROOT/'qa/EDL.csv').write_text('\n'.join(row))
 enc=sp.Popen(ff(['-f','rawvideo','-pix_fmt','yuv420p','-s','2560x800','-r',30,'-i','-','-i',dest,'-map','0:v','-map','1:a','-c:v','libx264','-crf','12','-preset','veryfast','-threads',7,'-g',45,'-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-c:a','aac','-b:a','320k','-movflags','+faststart','-video_track_timescale','44100','-movie_timescale','44100',OUT]),stdin=sp.PIPE)
 count=0
 try:
  for a,b in CUTS:
   for f,old in enumerate(decode(a,b,BASE,False),a):
    side=files.get(f,old);left=plane(old,1280,720);right=plane(side,1280,720)
    for i,head in enumerate(heading(*label(f))):
     enc.stdin.write(head)
     enc.stdin.write(np.hstack((left[i],right[i])))
    count+=1
   print(a,b,count,'frames',flush=True)
 finally:enc.stdin.close()
 assert enc.wait()==0 and count==total
 print('DONE',total,len(files))
if __name__=='__main__':render()

