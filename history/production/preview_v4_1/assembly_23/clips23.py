from assemble23 import *
def probe_clip(file,count):
 meta=json.loads(sp.check_output(['ffprobe','-v','error','-show_entries','stream=codec_type,width,height,nb_frames,avg_frame_rate,start_time,duration,time_base,sample_rate,color_space','-of','json',str(file)]))
 v0,a=meta['streams']
 print(file.name,v0['nb_frames'],v0['duration'],a['duration'],v0['start_time'],a['start_time'],flush=True)
 assert int(v0['nb_frames'])==count and abs(float(v0['duration'])-count/30)<.0001
 assert v0['avg_frame_rate']=='30/1' and abs(float(a['duration'])-count/30)<.0001
 assert float(a['start_time'])==float(v0['start_time'])==0
 sp.run(ff+['-i',str(file),'-map','0:v','-map','0:a','-f','null','-'],check=True)
 return meta
def clip(src,lo,hi,name):
 out=d/(name+'.mp4')
 # Both standalone extracts begin on a forced keyframe of the assembled video.
 a=['-ss','%.10f'%(lo/30),'-i',str(src),'-map','0:v','-map','0:a','-c:v','copy','-af',f'atrim=end_sample={(hi-lo+1)*1470},asetpts=PTS-STARTPTS','-c:a','aac','-b:a','256k','-video_track_timescale','44100','-movie_timescale','44100','-movflags','+faststart']
 sp.run(ff+['-y']+a+[str(out)],check=True)
 probe_clip(out,hi-lo+1)
def zoom(src):
 spans=[(8336,8426,'crop=704:396:546:222'),(8380,8419,'crop=304:172:793:254'),(8420,8478,'crop=528:298:0:290'),(8482,8559,'crop=528:298:0:290'),(8560,8725,'crop=528:298:0:290')]
 # Additional slow detail reel, intentionally silent.
 args=[];fs=[]
 for i,(l,h,crop) in enumerate(spans):
  args+=['-ss',str(l/30),'-i',str(src)]
  fs.append(f'[{i}:v]trim=end_frame={h-l+1},setpts=PTS-STARTPTS,{crop},scale=1280:720:flags=lanczos,setsar=1[s{i}]')
 join=''.join(f'[s{i}]' for i in range(len(spans)))+f'concat=n={len(spans)}:v=1:a=0,setpts=2*PTS,fps=30[v]'
 out=d/'A23_IX_detail_half_silent.mp4'
 sp.run(ff+['-y']+args+['-filter_complex_threads','2','-filter_complex',';'.join(fs+[join]),'-map','[v]','-an','-c:v','libx264','-threads','4','-crf','12','-preset','veryfast','-movflags','+faststart',str(out)],check=True)
if __name__=='__main__':
 src=target if target.exists() else d/'cache/pre_instrument.mp4'
 if 'ix' in sys.argv:clip(src,8273,8856,'WSY_A23_IX_F8273-8856')
 if 'meter' in sys.argv:clip(target,7896,8856,'WSY_A23_VIII-j_IX_F7896-8856')
 if 'zoom' in sys.argv:zoom(src)

