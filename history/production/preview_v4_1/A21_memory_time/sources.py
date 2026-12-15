from pathlib import Path
from functools import lru_cache
from PIL import ImageFont
import sys
ROOT=Path(__file__).resolve().parent
W=ROOT.parent/'A21_star_wear'
sys.path.insert(0,str(W))
import base
from base import m,I,ImageDraw,cv,np,json,sp,A
D=ROOT; C=D/'checks'
RUN={n:base.RUN[n] if n!=6 else m.RUN[6] for n in range(1,10)}
def src(n):return A/'parts/06.mkv' if n==6 else base.outf(n)
def dest(n):return D/'parts'/f'{n:02}.mkv'
def frames(n,ids,op=None):
 s,e=RUN[n];ids=set(ids)
 for f,im in enumerate(m.frames(src(n),0,max(ids)-s),s):
    if f in ids:yield f,im if op is None else op(n,f,im)
def sheet(poses,op=None,name='marks.jpg',w=410):
 h=round(w*9/16);cols=len(poses[0]);z=I.new('RGB',(cols*w,len(poses)*h))
 for n,ids in enumerate(poses,1):
    for j,(f,a) in enumerate(frames(n,ids,op)):
        a=a.resize((w,h),I.Resampling.LANCZOS)
        p=ImageDraw.Draw(a);p.rectangle((w-38,h-14,w,h),'#271935');p.text((w-35,h-14),str(f),fill='#ffffff')
        z.paste(a,(j*w,(n-1)*h))
 z.save(C/name,quality=96)
if __name__=='__main__':
 sheet([[567,604,627],[1869,1913,1925],[3036,3079,3102],[3611,3653,3685],[5205,5238,5261],[5390,5416,5467],[6514,6569,6609],[7756,7777,7797],[8295,8374,8414]])