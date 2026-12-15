import sys
sys.dont_write_bytecode=True
import csv,json,hashlib,subprocess as sp
from pathlib import Path
import numpy as np,cv2 as cv
from PIL import Image
import render as r
from stage import lines,cue
D=Path(__file__).resolve().parent
song=D.parents[2]/'v27_pack/argon_climax_v27_render_pack/audio/Mili - world. search (you);.mp3'
movie=D/'73.mp4'
picks=(842,866,939,964,987,1051,1052,1093,1128,1146,1172,1226)
x=np.arange(256,dtype='f')/255
linear=np.where(x<=.04045,x/12.92,((x+.055)/1.055)**2.4)
def stats(a,old,row,prefix):
 for name,col in [('black',(0,0,0)),('red',(225,68,92))]:
  row[prefix+name]=cv.countNonZero(cv.inRange(a,col,col))
 row[prefix+'gold_pct']=round(cv.countNonZero(cv.inRange(cv.cvtColor(a,cv.COLOR_RGB2HSV),(10,65,115),(35,255,255)))/9216,6)
 lum=cv.transform(cv.LUT(a,linear),np.array([[.2126,.7152,.0722]],'f'))
 row[prefix+'change_pct']=round(np.count_nonzero((np.abs(lum-old)>=.1)&(np.minimum(lum,old)<.8))/9216,6)
 return lum
def main():
 lyrics=song.with_suffix('.lrc').read_text(encoding='utf-8-sig')
 assert '[00:28.050]'+lines[0][0] in lyrics and '[00:35.050]'+lines[1][0]+' '+lines[2][0] in lyrics
 cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','30','-i','-','-i',str(song),'-map','0:v','-map','1:a','-af','aresample=44100,atrim=start_sample=1237740:end_sample=1803690,asetpts=PTS-STARTPTS','-c:a','aac','-b:a','320k','-c:v','libx264','-preset','fast','-crf','10','-threads','3','-pix_fmt','yuv420p','-video_track_timescale','15360','-movie_timescale','44100','-movflags','+faststart',str(movie)]
 rows=[]
 old=stats(np.array(Image.open(D.parent/'r04/53/F0841.png').convert('RGB')),0,{},'')
 with sp.Popen(cmd,stdin=sp.PIPE) as proc:
  for f in range(842,1227):
   c=f<1052
   im,row=r.prev.frame(f) if c else r.frame(f)
   im=r.fx.clean(im)
   a=np.array(im)
   if f==1051:seam=a[197:398,676:940].copy()
   if f==1052:assert np.array_equal(seam,a[197:398,676:940])
   if f==964:held=a[233:417,556:858].copy()
   if 964<=f<=981:assert np.array_equal(held,a[233:417,556:858])
   if f==1126:pause=a[150:413,170:1110].copy()
   if 1126<=f<=1131:assert np.array_equal(pause,a[150:413,170:1110])
   row.update(shot='I-2c' if c else 'I-2d',index=f-842,sample_in=f*1470,sample_out=(f+1)*1470,**cue(f))
   old=stats(a,old,row,'src_')
   rows.append(row)
   if f in picks:
    key=D/'keys'/row['shot']/f'F{f:04}.png'
    key.parent.mkdir(exist_ok=True,parents=True)
    im.save(key)
    assert np.array_equal(a,np.asarray(Image.open(key)))
   proc.stdin.write(a.tobytes())
   if f%50==0:print(f,flush=True)
 assert proc.returncode==0
 v,a=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(movie)]))['streams']
 assert (v['codec_name'],v['width'],v['height'],v['pix_fmt'],v['avg_frame_rate'],v['time_base'],v['duration_ts'],v['start_pts'])==('h264',1280,720,'yuv420p','30/1','1/15360',385*512,0)
 assert (a['codec_name'],a['sample_rate'],a['duration_ts'],a['start_pts'])==('aac','44100',565950,0)
 data=movie.read_bytes();i=data.index(b'mvhd')
 assert int.from_bytes(data[i+16:i+20],'big')==44100
 old=stats(np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(D.parent/'r04/53/53.mp4'),'-vf','select=eq(n\\,206)','-frames:v','1','-an','-pix_fmt','rgb24','-f','rawvideo','-']),np.uint8).reshape(720,1280,3),0,{},'')
 with sp.Popen(['ffmpeg','-v','error','-i',str(movie),'-an','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=sp.PIPE) as proc:
  for row in rows:
   old=stats(np.frombuffer(proc.stdout.read(1280*720*3),np.uint8).reshape(720,1280,3),old,row,'dec_')
  assert not proc.stdout.read()
 assert proc.returncode==0
 with (D/'frames.csv').open('w',newline='',encoding='utf-8-sig') as h:
  w=csv.DictWriter(h,dict.fromkeys(k for row in rows for k in row));w.writeheader();w.writerows(rows)
 print(hashlib.sha256(data).hexdigest(),a['bit_rate'])
 for p in ('src_','dec_'):
  print(p,[sum(row[p+k] for row in rows) for k in ('black','red')])
  print([(row['F'],row[p+'change_pct']) for row in rows if row[p+'change_pct']>=25])
  for rr in (rows[:210],rows[210:]):
   g=[row[p+'gold_pct'] for row in rr]
   print(np.mean(g),max(g),rr[np.argmax(g)]['F'],max(row[p+'change_pct'] for row in rr))
if __name__=='__main__':main()
