"""Extract the actual end-to-start transition. Do not bridge, retime, or fade the seam."""
from proof23 import frames,A,target
from clips23 import probe_clip
from core23 import *
from strand1 import planes
def loop():
 start=8656;finish=110;count=8857-start+finish+1
 name=d/'A23_IX_to_I_loop.mp4'
 chain=(f'[0:v:0]trim=end_frame={8857-start},setpts=PTS-STARTPTS[v0];'
 f'[0:a:0]atrim=end_sample={(8857-start)*1470},asetpts=PTS-STARTPTS[a0];'
 f'[1:v:0]trim=end_frame={finish+1},setpts=PTS-STARTPTS[v1];'
 f'[1:a:0]atrim=end_sample={(finish+1)*1470},asetpts=PTS-STARTPTS[a1];'
 '[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]')
 sp.run(ff+['-y','-ss',str(start/30),'-i',str(target),'-i',str(target),'-filter_complex_threads','2','-filter_complex',chain,'-map','[v]','-map','[a]','-c:v','libx264','-threads','4','-preset','veryfast','-qp','9','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-c:a','aac','-b:a','256k','-video_track_timescale','44100','-movie_timescale','44100','-movflags','+faststart',str(name)],check=True)
 probe_clip(name,count)
def cells():
 ix=list(frames(target,8856,8856))[0][1]
 old=list(frames(A,0,0))[0][1]
 boot={f:z for f,z in frames(target,0,81)}
 for f in [0,12,72,76,77,79,80,81]:checktile(boot[f],'strand'+str(f))
 roi=np.s_[296:388,990:1002]
 def diff(x,y):
  err=cv.absdiff(x[roi],y[roi]);return [round(float(err.mean()),4),int(err.max())]
 def solid(x):
  r=x[roi].astype(np.int16)
  return (r[:,:,2]-r[:,:,1]>59)&(r[:,:,2]-r[:,:,0]>35)
 def count(x):return int(np.count_nonzero(solid(x)^solid(ix)))
 err=[diff(boot[f],ix) for f in range(77)]
 stats=dict(old_first_vs_last=diff(old,ix),new_first_vs_last=err[0],max_frame_mean_difference_77=max(x[0] for x in err),mask_diff_open=count(boot[0]),mask_diff_old=count(old),mask_diff_worst=max(count(boot[f]) for f in range(77)),tip_pixel_count=[int(solid(boot[f]).sum()) for f in (76,77,78,79,80)])
 print('Loop decoded checks',stats,flush=True)
 (qadir/'strand.json').write_text(json.dumps(stats,indent=2))
 # The film itself never magnifies the strand. Use one common crop on this viewing sheet.
 w=284;top=85;r=6
 img=I.new('RGB',(w*4,top+116*r+26),'#201e30');pen=ImageDraw.Draw(img)
 ft=ImageFont.truetype('./inputs/Windows/Fonts/msyhbd.ttc',22)
 sub=ImageFont.truetype('./inputs/Windows/Fonts/msyh.ttc',16)
 for j,(title,t,z) in enumerate([('A22  原片头','F0000',old),('A23  片尾','F8856',ix),('A23  片头','F0000',boot[0]),('A23  输入前','F0076',boot[76])]):
  pen.text((j*w+18,10),title,fill='#fff1dc' if j==0 else '#ffd794',font=ft)
  pen.text((j*w+19,45),t+'    /    6×',fill='#ede8de',font=sub)
  tile=I.fromarray(z[284:400,972:1018]).resize((46*r,116*r),I.Resampling.LANCZOS)
  img.paste(tile,(j*w+4,top))
 img.save(qadir/'Strand.png')
def gauge():
 from instrument8 import a
 ft=ImageFont.truetype('./inputs/Windows/Fonts/msyhbd.ttc',22)
 seq=[7956,7963,7966,7968]
 b=I.new('RGB',(1360,4*252+69),'#201e30');p=ImageDraw.Draw(b)
 p.text((20,16),'A22   原片',fill='#f7eedd',font=ft)
 p.text((700,16),'A23   刻度留在尺面，按支架轮廓遮挡',fill='#ffd794',font=ft)
 for j,file in enumerate([A,target]):
  for f,img in frames(file,min(seq),max(seq)):
   if f not in seq:continue
   x=round(a.seq(f,7896,149,7938,284,7982,555,8010,606,8040,781,8150,781,8179,981,8192,1090))
   tt=I.fromarray(img[295:459,x-224:x+224]).resize((672,246),I.Resampling.LANCZOS)
   yy=62+seq.index(f)*252
   b.paste(tt,(4+j*680,yy))
   p.text((12+j*680,yy+4),'F'+str(f),fill='#20233b',font=ft)
 b.save(qadir/'Gauge.jpg',quality=97,subsampling=0)
def hashes():
 clip=d/'WSY_A23_VIII-j_IX_F7896-8856.mp4'
 ix=d/'WSY_A23_IX_F8273-8856.mp4'
 def digest(p,l):return sp.check_output(ff+['-ss',str(l/30),'-i',str(p),'-map','0:v:0','-pix_fmt','yuv420p','-f','hash','-'],text=True).strip()
 table={}
 for p,f in ((clip,7896),(ix,8273)):
  h=digest(p,0)
  assert digest(target,f)==h
  table[p.name]=h
 (qadir/'standalones.json').write_text(json.dumps(table,indent=2))
 print('Both standalone video streams agree with the final main cut',flush=True)
if __name__=='__main__':
 cells();gauge();loop();hashes()
