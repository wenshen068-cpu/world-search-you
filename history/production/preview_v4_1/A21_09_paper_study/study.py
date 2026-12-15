from pathlib import Path
import sys, numpy as np, cv2 as cv, json, subprocess as sp
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
HERE=Path(__file__).resolve().parent
A=HERE.parent/'A21_memory'
sys.path.insert(0,str(A))
import make as m
from late import scene as sc
cv.setNumThreads(1)
back=sc.sheet
room=back(9)
intro=list(m.frames(A.parent/'A20_R1'/'opening_0_97.mkv',0,86))
# Remove the original insertion point so the memory renderer remains its only source.
def paper(n):
    p=intro[n].copy()
    p.paste(p.crop((1002,295,1013,389)),(990,295))
    return p
plain=paper(0);plain.paste(plain.crop((0,32,1280,63)),(0,0))
grid=paper(13)
grid.paste(plain.crop((0,0,1280,35)),(0,0))
grid.paste(grid.crop((70,440,810,515)),(70,175))
grid.paste(plain.crop((0,621,1280,720)),(0,621))
grid.paste(grid.crop((755,433,850,468)),(1057,175))
# Register a screen-space transition to the same physical paper as frame zero.
Y,X=np.mgrid[:720,:1280]
R=np.random.default_rng(27)
def blocks(a):return np.repeat(np.repeat(a,40,axis=0),40,axis=1)
dist=blocks(np.hypot(X[::40,::40]+20-995,Y[::40,::40]+20-342))
order=np.rint(8370+dist/53+blocks(R.uniform(-1.8,1.8,(18,32)))).astype('int16')
def cropink(out,src,box,power=1):
    a=np.asarray(src.crop(box));g=cv.cvtColor(a,cv.COLOR_RGB2GRAY)
    alpha=np.clip((192.-g)/60,0,1)
    out.paste(src.crop(box),box[:2],Image.fromarray(np.uint8(255*alpha*power)))
def bed(f,v):
    if f<8370:return room
    b=plain.copy()
    if f>=8390:
        k=min(1,(f-8389)/10)
        b=Image.blend(b,grid,k*.80)
    if f<8396:b.paste(room,(0,0),Image.fromarray(np.uint8(order>f)*255))
    # The dial fills in under the star, never on top of it.
    if f>=8394:
        top=paper(min(72,13+3*(f-8394)))
        b.paste(top.crop((1056,175,1143,215)),(1056,175))
    if v=='B' and f>=8396:
        # Reuse the six glyphs with the opening baseline and spacing.
        n=min(6,(f-8396)//3+1)
        cropink(b,intro[73],(479,301,[527,582,636,694,745,803][n-1],381))
        ImageDraw.Draw(b).line((481,394,[527,582,636,694,745,803][n-1],394),fill='#9c90a4')
    if f>=8414:
        # Restore the same reticle and parentheses as the opening. No blink or second you.
        p=paper(73)
        b.paste(p.crop((808,149,1175,432)),(808,149))
    return b
def sample(f,v):
    if f<8370:return sc.last(f,None).convert('RGB')
    sc.sheet=lambda kind:bed(f,v)
    try:return sc.last(f,None).convert('RGB')
    finally:sc.sheet=back
def check():
    out=Image.new('RGB',(3*480,5*270))
    for i,f in enumerate([8376,8386,8392,8396,8404,8410,8414,8418,8426,73,8414,8426,8359,8379,8427]):
        im=sample(f,'A' if i in (10,11) else 'B') if 8273<=f<=8426 else next(m.frames(m.FULL,f,f))
        if f in [8414,8418,8426]:im.save(HERE/f"{'B' if i<10 else 'A'}{f}.png")
        im=im.resize((480,270),Image.Resampling.LANCZOS)
        d=ImageDraw.Draw(im);d.rectangle((0,0,52,14),'#211e32');d.text((1,1),str(f),fill='#fff3dd')
        out.paste(im,(i%3*480,i//3*270))
    out.save(HERE/'look.jpg',quality=93)
if __name__=='__main__':check()