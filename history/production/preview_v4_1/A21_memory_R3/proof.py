from pack import *
r2=D.parent/'A21_memory_R2/A21_01-05_07-08_R2.mp4'
from PIL import ImageFont
font=ImageFont.truetype('./inputs/Windows/Fonts/consolab.ttf',19)
def board(n,keys,box):
 x,y,w,h=box
 first,_,a,b=WATCH[n]
 out=Image.new('RGB',(w*2,(h+26)*len(keys)),'#221934')
 pen=ImageDraw.Draw(out)
 for j,p in enumerate([r2,OUT]):
  c=cv.VideoCapture(str(p))
  c.set(1,first+keys[0]-a)
  for f in range(keys[0],keys[-1]+1):
   assert c.grab()
   if f not in keys:continue
   im=c.retrieve()[1][y:y+h,x:x+w]
   i=keys.index(f)
   out.paste(Image.fromarray(im[:,:,::-1]),(j*w,i*(h+26)+26))
   pen.text((j*w+5,i*(h+26)+2),f'R{j+2}   F{f}',font=font,fill='#efd9ae')
  c.release()
 out.save(QC/f'R2_R3_{n:02}.png')
def proof(n):
 s,e,g,b=WATCH[n]
 dest=D/f'R3_{n:02}_F{g:04}-{b:04}.mp4'
 ff('-i',OUT,'-map','0:v','-map','0:a','-vf',f'trim=start_frame={s}:end_frame={e+1},setpts=PTS-STARTPTS','-af',f'atrim=start_sample={s*1470}:end_sample={(e+1)*1470},asetpts=PTS-STARTPTS','-c:v','libx264','-preset','veryfast','-crf','9','-pix_fmt','yuv420p','-c:a','aac','-b:a','320k','-movie_timescale','44100','-movflags','faststart',dest)
 v,aud=probe(dest)
 assert int(v['nb_frames'])==e-s+1 and abs(float(aud['duration'])-(e-s+1)/30)<.002

 print(dest,sha(dest))
if __name__=='__main__':
 for n in (3,4,8): proof(n)
 board(8,list(range(7754,7760)),(320,245,545,311))
 board(3,[3055,3065,3069,3073,3078,3084],(280,12,615,531))
 board(4,[3622,3642,3646,3651,3656,3668],(212,58,876,537))

