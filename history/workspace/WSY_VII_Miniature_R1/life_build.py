import build
from domestic import *
def run():
 proof()
 replace=out/'Life_RGB.mkv'
 p=sp.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-s','1280x720','-r','30','-pix_fmt','rgb24','-i','-','-c:v','libx264rgb','-crf','0','-preset','ultrafast',str(replace)],stdin=sp.PIPE)
 touched=[]
 for f,z in enumerate(decode(master,0,979),6094):
  if 6675<=f<=6868:
   updated=grid(f)
   if not np.array_equal(updated,z):touched.append(f)
   z=updated
  p.stdin.write(z.tobytes())
 p.stdin.close();assert p.wait()==0
 print(min(touched),max(touched),len(touched),flush=True)
 build.master=replace
 build.targets=[(str(out/'Life_F6660-6885'),6660,6885),(str(out/'VII_Life_F6221-7012'),6221,7012)]
 build.export()
 for name,lo,hi in build.targets:
  src=name+'.mp4'
  info=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',src]))['streams']
  assert int(info[1]['duration_ts'])==(hi-lo+1)*1470
  assert sum(1 for z in decode(src,0,hi-lo+1))==hi-lo+1
  print('verified',hi-lo+1,info[1]['duration_ts'],flush=True)
if __name__=='__main__':run()
