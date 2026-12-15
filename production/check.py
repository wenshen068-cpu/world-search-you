from build import *
import csv
def inspect(src,first=0):
 marks=[5482,5483,5484,5485,5492,5504,5505,5508,5509,5510,5515,5534,5535,5551,5589,5651,5750,5808,5809,5810]
 cmd=ff(['-ss',f'{(marks[0]-first)/30:.8f}','-threads',4,'-i',src,'-frames:v',marks[-1]-marks[0]+1,'-an','-pix_fmt','yuv420p','-f','rawvideo','-'])
 d=sp.Popen(cmd,stdout=sp.PIPE);pixels=1920*1080
 native=table(ROOT/'native',pixels*3//2)
 hold={};errs={}
 for f in range(marks[0],marks[-1]+1):
  p=d.stdout.read(pixels*3//2)
  if f not in marks:continue
  assert len(p)==pixels*3//2
  hold[f]=hashlib.sha256(p).hexdigest()
  y=np.frombuffer(p,'uint8',pixels)
  if f in native:
   err={o:round(float(cv.norm(y,native[f+o][:pixels],cv.NORM_L1)/pixels),3) for o in [-1,0,1] if (f+o) in native}
   print(f,err)
   errs[f]=err
  elif f==5810:print('5810 delta',round(float(cv.norm(y,native[5809][:pixels],cv.NORM_L1)/pixels),2))
 assert d.wait()==0
 print('hold',hold[5483]==hold[5484],hold[5483],hold[5484])
 assert hold[5483]==hold[5484]
 assert all(i[0]<3 and i[0]-min(i.values())<.15 for i in errs.values())
 return hold[5483]
def sound(src):
 return sp.check_output(ff(['-i',src,'-map','0:a:0','-c','copy','-f','hash','-hash','sha256','-'])).decode().strip()
def check(src):
 hold=inspect(src)
 probe=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',src]))
 assert len(probe['streams'])==2
 v,a=probe['streams']
 assert v['codec_name']=='h264' and a['codec_name']=='aac'
 assert a['channels']==2 and a['sample_rate']=='44100'
 assert int(v['nb_frames'])==N and v['avg_frame_rate']=='30/1' and v['pix_fmt']=='yuv420p'
 assert v['width']==1920 and v['height']==1080 and v['color_space']=='bt709'
 assert v['time_base']==a['time_base']=='1/44100' and v['start_pts']==a['start_pts']==0
 assert v['duration_ts']==a['duration_ts']==N*1470
 x=sound(BASE);y=sound(src)
 assert x==y,(x,y)
 print('audio',x,flush=True)
 cmd=ff(['-xerror','-threads',6,'-i',src,'-an','-vf','crop=2:2,showinfo','-fps_mode','passthrough','-f','framecrc','-'])
 pts=[int(z.split(',')[2]) for z in sp.check_output(cmd).decode().splitlines() if z and z[0]!='#']
 assert pts==list(range(N))
 print('video decode and PTS',len(pts),flush=True)
 tailcmd=ff(['-ss','292.2','-i',src,'-c:v','rawvideo','-filter_threads','1','-an','-f','framemd5','-'])
 tail=[s.split(',')[-1] for s in sp.check_output(tailcmd).decode().splitlines() if s and s[0]!='#']
 print('final hold',len(tail),len(set(tail)),flush=True)
 assert len(tail)==91 and len(set(tail))==1
 probe['verified']={'decoded_frames':len(pts),'frame_rate':'30/1','shared_grid_5483_5484_SHA256':hold,'AAC_bitstream':x,'last_identical':len(tail)}
 (ROOT/'qa/verification.json').write_text(json.dumps(probe,ensure_ascii=False,indent=2),encoding='utf-8')
 print('ok',flush=True)
if __name__=='__main__':
 if 'test' in sys.argv:inspect(ROOT/'qa/encode_test.mp4',5440)
 else:check(OUT)

