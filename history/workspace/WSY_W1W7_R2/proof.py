from compare import *
import csv
times={int(r['global_frame']):int(r['display_frame']) for r in csv.DictReader((ROOT/'qa/EDL.csv').read_text().splitlines())}
cases=[(798,(266,129,946,569)),(2584,(123,310,778,587)),(2468,(0,67,1280,627)),(3210,(0,67,1280,627)),(3706,(613,107,913,315)),(3740,(362,123,879,612)),(8733,(0,0,1280,720))]
def extract(f):
 raw=sp.check_output(ff(['-ss',f'{times[f]/30:.8f}','-threads',2,'-i',OUT,'-map','0:v:0','-an','-frames:v',1,'-vf','scale=in_color_matrix=bt709:out_range=full:flags=accurate_rnd+full_chroma_int+bicubic','-pix_fmt','rgb24','-f','rawvideo','-']))
 return I.fromarray(np.frombuffer(raw,'uint8').reshape(800,2560,3))
def board():
 arr=[]
 for f,(x,y,u,v) in cases:
  a=extract(f);n,title,t=label(f)
  width=852;h=round((v-y)*width/(u-x))
  if f==3706:width=492;h=round((v-y)*width/(u-x))
  if f==3740:width=656;h=round((v-y)*width/(u-x))
  b=I.new('RGB',(1744,h+78),'#161a32');d=ID.Draw(b)
  for j,c,side in [(0,'#c2b5df','R1'),(1,'#ffce7e','R2')]:
   im=a.crop((x+j*1280,y+80,u+j*1280,v+80)).resize((width,h),I.Resampling.LANCZOS)
   xx=12+868*j;b.paste(im,(xx+(852-width)//2,62))
   d.text((xx+9,31),side,c,font('NotoSansMono-Bold.ttf',30),anchor='lm')
   d.text((xx+425,31),f'{n:02}   /   {title}','#f3ede2',font('./inputs/Windows/Fonts/msyhbd.ttc',26),anchor='mm')
   d.text((xx+841,31),f'F{f:04}',c,font('NotoSansMono-Bold.ttf',23),anchor='rm')
  arr.append(np.asarray(b))
 im=I.fromarray(np.vstack(arr))
 im.save(ROOT/'qa/WSY_R1_vs_R2.jpg',quality=97,subsampling=0)
 im.resize((685,round(im.height*685/im.width)),I.Resampling.LANCZOS).save(ROOT/'qa/thumb.jpg',quality=90)
if __name__=='__main__':board()

