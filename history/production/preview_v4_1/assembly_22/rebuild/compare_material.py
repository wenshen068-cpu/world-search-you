from pathlib import Path
import os,sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from qa_frames import *
from PIL import ImageFont
pairs=[('01   发丝的暗面与高光','第二次回忆','第三次回忆',1883,3062,(516,55,1156,415),(638,56,1278,416)),
       ('02   盆沿、叶片与投影','回忆结束','回到操作界面',3702,3703,(130,197,866,611),(130,197,866,611)),
       ('03   查询窗接入回忆','查询窗','回忆首帧',5197,5198,None,None),
       ('04   同一只手的两次测量','第四幕','第八幕',3863,7582,None,None),
       ('05   同一扇窗的两种光线','第四幕','第八幕',3453,7170,None,None),
       ('06   发丝与纸面','片尾','片头',8856,0,None,None)]
def extract(f):
 a=sp.check_output(opts+['-ss',str(f/30),'-i',str(target),'-frames:v','1','-vf','scale=in_color_matrix=bt709:in_range=tv,format=rgb24','-f','rawvideo','-'])
 return Image.frombytes('RGB',(1280,720),a)
def render():
 w=608;h=342
 im=Image.new('RGB',(w*2+54,len(pairs)*(h+74)+20),'#201d30');draw=ImageDraw.Draw(im)
 ft=ImageFont.truetype('./inputs/Windows/Fonts/msyh.ttc',19);bold=ImageFont.truetype('./inputs/Windows/Fonts/msyhbd.ttc',20)
 for j,(tag,sa,sb,a,b,boxA,boxB) in enumerate(pairs):
  y=16+(h+74)*j
  for n,(s,f,box) in enumerate([(sa,a,boxA),(sb,b,boxB)]):
   x=18+(w+18)*n
   draw.text((x,y),tag if not n else 'A22    /    '+('局部' if box else '全幅'),fill='#f7cb89',font=bold)
   draw.text((x+w,y+1),f'{s}   ·   F{f:04}',fill='#eee9dc',font=ft,anchor='ra')
   z=extract(f)
   if box:z=z.crop(box)
   im.paste(z.resize((w,h),Image.Resampling.LANCZOS),(x,y+39))
 im.save(q/'Pairs.jpg',quality=97,subsampling=0)
if __name__=='__main__':render()
