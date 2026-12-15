"""Package only the R2 range. The independent context view borrows adjacent A20 frames read-only."""
from pathlib import Path
import subprocess as sp,hashlib,json,sys,shutil,csv
import numpy as np,cv2 as cv
from PIL import Image,ImageDraw,ImageFont
ROOT=Path(__file__).resolve().parents[1]
P=ROOT/'work/rgb';M=ROOT/'media';A=ROOT/'assets';D=ROOT/'frames'
OLD=Path.home()/'Documents/MV/world. search (you);/production/preview_v4_1/A20_R1/A20_VI_F5198-6242.mp4'
SONG=A/'song_5559-6136.wav'
names=[('VI_R2_2_F5594-6111',5594,6111),('VI_R2_2_CONTEXT_F5559-6136',5559,6136),('VI_R2_2_IMPACTS_F5985-6115',5985,6115)]
shots=[
('01','四窗合拢与退让',5594,5681,[5594,5616,5633,5657,5665,5681]),
('02','旧回车键压空',5682,5776,[5682,5704,5723,5748,5753,5776]),
('03','近景蓄力',5777,5809,[5777,5786,5798,5800,5805,5809]),
('04','斜键拍墨',5810,5835,[5810,5816,5819,5824,5830,5835]),
('05','黄铜压辊',5836,5861,[5836,5841,5846,5850,5855,5861]),
('06','墨点入眼',5862,5889,[5862,5869,5876,5880,5885,5889]),
('07','印版掀角',5890,5915,[5890,5895,5901,5904,5910,5915]),
('08','四足犁地',5916,5941,[5916,5921,5926,5930,5936,5941]),
('09','旧纸斜拖',5942,5967,[5942,5949,5956,5962,5964,5967]),
('10','双金规撞限位与回弹',5968,5986,[5968,5973,5978,5980,5983,5986]),
('11','停机与移近',5987,6008,[5987,5994,6001,6004,6006,6008]),
('12','按住 R',6009,6017,[6009,6010,6012,6014,6016,6017]),
('13','撞穿四十机',6018,6043,[6018,6024,6036,6037,6039,6043]),
('14','撞断 18 外环',6044,6069,[6044,6050,6062,6063,6065,6069]),
('15','击碎 (you) 镜片',6070,6093,[6070,6076,6087,6088,6091,6093]),
('16','同源双轨与松手',6094,6111,[6094,6095,6104,6108,6110,6111])]
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def run(*args):
 sp.check_call(['ffmpeg','-nostdin','-v','error','-y',*map(str,args)])
def pad():
 P.mkdir(parents=True,exist_ok=True)
 pad_frames=[*range(5559,5594),*range(6112,6137)]
 if all((A/f'context/{f}.png').is_file() for f in pad_frames):
  for f in pad_frames:shutil.copyfile(A/f'context/{f}.png',P/f'{f}.png')
  return
 assert sha(OLD)=='44b17f0152f89dfd6e1d65933b882e5111f222b2c69858a337f713bd79391120'
 for l,h in [(5559,5593),(6112,6136)]:
  run('-ss',(l-5198)/30,'-i',OLD,'-frames:v',h-l+1,'-threads',3,'-start_number',l,'-compression_level',1,P/'%d.png')
def encode(name,l,h,loss=False):
 n=h-l+1;off=(l-5559)*1470
 print(name,l,h,loss,flush=True)
  # Duration is restricted at the demuxer to keep audio through the last sample.
 args=['-framerate',30,'-start_number',l,'-t',f'{n/30:.10f}','-i',P/'%d.png','-i',SONG,'-map','0:v','-map','1:a','-af',f'atrim=start_sample={off}:end_sample={off+1470*n},asetpts=PTS-STARTPTS','-threads',4]
 if loss:
  run(*args,'-c:v','libx264rgb','-preset','ultrafast','-crf','0','-g',30,'-c:a','pcm_f32le',M/(name+'_RGB_PCM.mkv'))
 else:
  keys=[str((s-l)/30) for i,_,s,e,_ in shots if l<=s<=h]
  run(*args,'-vf','scale=out_color_matrix=bt709:flags=accurate_rnd+full_chroma_int,format=yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:v','libx264','-preset','veryfast','-crf',11,'-g',60,'-force_key_frames',','.join(keys),'-c:a','aac','-b:a','320k','-movflags','+faststart','-movie_timescale',44100,'-video_track_timescale',15360,M/(name+'.mp4'))
def pngs():
 with (ROOT/'原帧索引.csv').open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(['镜','动作','起','止','原曲全局帧','样片本地帧','相对路径','SHA256'])
  for i,t,l,h,fs in shots:
   folder=D/(i+f'_F{l}-{h}');folder.mkdir(exist_ok=True)
   assert len(set(fs))==6 and min(fs)==l and max(fs)==h
   for n in fs:
    dst=folder/f'F{n}.png';src=P/f'{n}.png'
    shutil.copyfile(src,dst);assert sha(src)==sha(dst)
    w.writerow([i,t,l,h,n,n-5594,dst.relative_to(ROOT).as_posix(),sha(dst)])
def beats():
 colors=['#f9f1da','#cfa4ff','#ffc556'];navy='#151930';mono=lambda s: ImageFont.truetype(str(A/'mono.ttf'),s)
 rows=[(*shots[i][1:4],v) for i,v in zip([3,4,5,6,7,8,12,13,14],[5824,5850,5876,5904,5930,5956,6032,6058,6084])]
 with (ROOT/'起拍落拍.csv').open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(['动作','起声','FOR','尾帧或破口','样片起声帧','样片FOR帧','样片尾帧','六刀片起声帧','六刀片FOR帧','六刀片尾帧','起声采样点','末端采样点不含'])
  for t,l,h,b in rows:w.writerow([t,l,b,h,l-5594,b-5594,h-5594,*([l-5810,b-5810,h-5810] if l<5968 else ['','','']),l*1470,(h+1)*1470])
 for base,n,title in [(0,6,'SIX CUTS'),(6,3,'THREE IMPACTS')]:
  panel=Image.new('RGB',(1616,118+n*340),navy);p=ImageDraw.Draw(panel)
  p.text((26,16),'VI   /   R2      '+title,colors[0],font=mono(30))
  p.text((1444,22),'30 FPS',colors[2],font=mono(22))
  for c,title2 in enumerate(['SEARCHING','FOR','LAST FRAME' if not base else 'BREAK']):
   p.text((26+530*c,68),title2,colors[c],font=mono(22))
  for r,(t,l,h,b) in enumerate(rows[base:base+n]):
   for c,fr in enumerate([l,b,h]):
    x=26+c*530;y=108+r*340
    panel.paste(Image.open(P/f'{fr}.png').resize((512,288),Image.Resampling.LANCZOS),(x,y))
    p.text((x,y+292),f'F{fr}   /   R2 +{fr-5594:03d}',colors[c],font=mono(20))
    p.text((x+382,y+294),f'{fr//1800:02d}:{fr//30%60:02d}:{fr%30:02d}',colors[c],font=mono(17))
  panel.save(ROOT/('三撞起落拍.png' if base else '六刀起落拍.png'))
if __name__=='__main__':
 for folder in (M,D):folder.mkdir(exist_ok=True)
 if 'pad' in sys.argv:pad()
 if 'out' in sys.argv:
  for data in names:encode(*data)
 if 'keys' in sys.argv:pngs()
 if 'master' in sys.argv:encode(*names[0],True)
