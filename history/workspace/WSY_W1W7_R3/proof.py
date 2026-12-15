from compare import *
import csv
edl={int(r['global_frame']):int(r['display_frame']) for r in csv.DictReader((ROOT/'qa/EDL.csv').read_text().splitlines())}
def check():
 assert len(edl)==240 and len(set(edl.values()))==240
 f=OUT
 for file,length in [(f,240),(SLOW,180)]:
  probe=json.loads(sp.check_output(['ffprobe','-v','error','-of','json','-show_entries','stream=width,height,nb_frames,codec_name,r_frame_rate,duration:format=duration',str(file)]))
  print(file.name,probe)
  assert int(probe['streams'][0]['nb_frames'])==length and abs(float(probe['format']['duration'])-length/30)<.01
  sp.run(ff(['-xerror','-i',file,'-f','null','-']),check=True)
 prev=tables(ROOT.parent/'WSY_W1W7_R2/work');new=tables()
 diff=[t for t in prev if not np.array_equal(prev[t],new[t])]
 assert all((2565<=t<=2622 or 3709<=t<=3762) for t in diff)
 print('unchanged',len(prev)-len(diff),'of',len(prev),'R2 layers')
def stills():
 def shot(f):
  raw=sp.check_output(ff(['-ss',f'{edl[f]/30:.8f}','-threads',2,'-i',OUT,'-an','-frames:v',1,'-vf','scale=in_color_matrix=bt709:out_range=full:flags=accurate_rnd+full_chroma_int+bicubic','-pix_fmt','rgb24','-f','rawvideo','-']))
  return I.fromarray(np.frombuffer(raw,'uint8').reshape(800,2560,3))
 cat=shot(2587)
 board=I.new('RGB',(1360,938),'#161a32');d=ID.Draw(board)
 for j,lab,c in [(0,'R2','#c2b5df'),(1,'R3','#ffce7e')]:
  off=1280*j
  board.paste(cat.crop((off+112,362,off+780,676)),(8+676*j,47))
  d.text((26+676*j,24),lab+'    /    F2587',c,font('NotoSansMono-Bold.ttf',23),anchor='lm')
 d.text((26,392),'R3    /    F3708 – F3767','#ffce7e',font('NotoSansMono-Bold.ttf',23),anchor='lm')
 for i,f in enumerate([3708,3716,3725,3736,3743,3748,3753,3767]):
  left=221 if i==0 else 285 if i==1 else 326
  im=shot(f).crop((1280+left,224,1280+left+596,680)).resize((330,253),I.Resampling.LANCZOS)
  board.paste(im,(8+338*(i%4),415+262*(i//4)))
 board.save(ROOT/'qa/WSY_R2_vs_R3.jpg',quality=97,subsampling=0)
SLOW=ROOT/'media/WSY_R3_Flower_050x.mp4'
def slow():
 frames=tables()
 enc=sp.Popen(ff(['-f','rawvideo','-pix_fmt','yuv420p','-s','1280x720','-r',15,'-i','-','-an','-vf','crop=660:512:240:108,scale=1156:896:flags=lanczos,setsar=1,fps=30','-c:v','libx264','-crf',12,'-threads',5,'-preset','veryfast','-g',30,'-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-movflags','+faststart',SLOW]),stdin=sp.PIPE)
 try:
  for f,old in enumerate(decode(3695,3784,BASE,False),3695):
   enc.stdin.write(frames.get(f,old))
 finally:enc.stdin.close()
 assert not enc.wait()
if __name__=='__main__':slow();check();stills()
