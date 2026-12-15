from compare import *
new=ROOT/'media/WSY_VIII_R4.mp4'
slow=ROOT/'media/WSY_VIII_R4_Half.mp4'
def make():
 files=tables()
 prev=tables(ROOT.parent/'WSY_W1W7_R3/work')
 assert all(np.array_equal(v,files[i]) for i,v in prev.items())
 assert sorted(files.keys()-prev.keys())==list(range(7421,7483))
 cfg=['-c:v','libx264','-crf',11,'-preset','veryfast','-threads',5,'-g',30,'-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-movflags','+faststart','-video_track_timescale',44100,'-movie_timescale',44100]
 inp=['-f','rawvideo','-pix_fmt','yuv420p','-s','1280x720','-r',30,'-i','-']
 one=sp.Popen(ff(inp+['-i',ROOT/'work/compare.wav','-map','0:v','-map','1:a','-c:a','aac','-b:a','320k']+cfg+[new]),stdin=sp.PIPE)
 two=sp.Popen(ff(inp+['-vf','crop=740:528:222:120,scale=1110:792:flags=lanczos,settb=1/30,setpts=2*PTS,fps=30','-frames:v','180','-an']+cfg+[slow]),stdin=sp.PIPE)
 try:
  for i,raw in enumerate(decode(7395,7544,BASE,False),7395):
   frame=files.get(i,raw)
   one.stdin.write(frame)
   if 7410<=i<=7499:two.stdin.write(frame)
 finally:
  one.stdin.close();two.stdin.close()
 assert one.wait()==two.wait()==0
def check():
 for file,n in [(OUT,150),(new,150),(slow,180)]:
  a=json.loads(sp.check_output(['ffprobe','-v','error','-of','json','-show_entries','stream=width,height,nb_frames,codec_name,r_frame_rate,duration:format=duration',str(file)]))
  print(file.name,a,flush=True)
  assert int(a['streams'][0]['nb_frames'])==n
  if file!=slow:assert abs(float(a['streams'][1]['duration'])-n/30)<.002
  sp.run(ff(['-xerror','-i',file,'-f','null','-']),check=True)
 data=[];out=[];samples=[7420,7429,7434,7441,7452,7458,7464,7468,7473,7482];last=None
 for i,z in enumerate(decode(0,149,new),7395):
  if last is not None:data.append((i,round(cv.absdiff(last,z)[170:617,320:900].mean(),3)))
  last=z
  if i in samples:out.append(cv.resize(z[156:640,283:903],(318,248),interpolation=cv.INTER_AREA))
 print('edge pairs',[(i,d) for i,d in data if i in [7420,7421,7422,7481,7482,7483]],'max change',max(data,key=lambda z:z[-1]))
 (ROOT/'qa/check.json').write_text(json.dumps(data))
 board=I.new('RGB',(1626,524),'#171a2d')
 for n,v in enumerate(out):board.paste(I.fromarray(v),(6+324*(n%5),8+260*(n//5)))
 board.save(ROOT/'qa/VIII_turn.jpg',quality=96,subsampling=0)
if __name__=='__main__':make();check()
