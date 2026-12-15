from strike import *
import build,subprocess as sp,csv,json
targets4=[('VII_R4_F6221-7012',6221,7012),('Merge_R4_F6818-7050',6818,7050),('Context_R4_F6094-7072',6094,7072)]
src4=ROOT/'Mixed_R2/Life_RGB.mkv'
def produce():
 cmd=['ffmpeg','-y','-loglevel','error','-f','rawvideo','-s','1280x720','-r','30','-pix_fmt','rgb24','-i','-','-i',str(S91/'song.mp3')]
 for name,lo,hi in targets4:
  cmd+=['-map','0:v:0','-map','1:a:0','-vf',f'trim=start_frame={lo-6094}:end_frame={hi-6093},setpts=PTS-STARTPTS,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-af',f'atrim=start_sample={lo*1470}:end_sample={(hi+1)*1470},asetpts=PTS-STARTPTS','-threads','3','-c:v','libx264','-preset','veryfast','-crf','13','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','256k','-ar','44100','-ac','2','-movie_timescale','44100','-movflags','+faststart',str(R4/(name+'.mp4'))]
 p=sp.Popen(cmd,stdin=sp.PIPE)
 hashes={int(r['frame']):r['sha256'] for r in csv.DictReader(open('RGB.csv'))}
 with open(R4/'source.csv','w',newline='') as fp:
  w=csv.writer(fp);w.writerow(['frame','source','sha256'])
  for f,z in enumerate(decode(src4,0,979),6094):
   origin='R1'
   if 6675<=f<6845:z=grid(f);origin='R3'
   elif 6845<=f<7010:z=strike(f);origin='R4'
   else:assert digest(z)==hashes[f],f
   w.writerow([f,origin,digest(z)])
   if f in [6844,6855,6858,6861,6863,6866,6868,6869,6878,6894,6927,6950,6962,6976,6985,6997,7009,7012,7013]:
    I.fromarray(z).save(R4/f'F{f}.png')
   if f%50==0 or (f>6840 and f%10==0):print(f,flush=True)
   p.stdin.write(z.tobytes())
 p.stdin.close();assert p.wait()==0
if __name__=='__main__':produce()
