"""Relative archive times. Do not infer calendar dates or offset SYS_CLK."""
from sources import *
from math import sin,pi
OFFSET={1:'60 DAYS',2:'30 DAYS',3:'7 DAYS',4:'1 DAY',5:'6 HOURS',6:'1 HOUR',7:'3 MIN'}
# Frame bounds inclusive. Withdraw before the star-only beat.
DUR={1:(555,612),2:(1856,1916),3:(3021,3089),4:(3599,3679),5:(5211,5253),6:(5382,5454),7:(6511,6603),8:(7754,7802)}
POS={1:(182,44),2:(163,42),3:(182,44),4:(182,44),5:(146,71),6:(451,24),7:(491,618),8:(68,242)}
WIDTH,HEIGHT=292,68
V='#684586';K='#232036';L='#afa3a3'
@lru_cache(None)
def font(px):return ImageFont.truetype(str(A.parent/'95/NotoSansMono-Bold.ttf'),px)
def offset(n,f):
 if n==8:return f'{15-(f-7754)//30} SEC'
 return OFFSET[n]
def draw(n,f):
    s,e=DUR[n];x,y=POS[n]
    z=I.new('RGBA',(WIDTH,HEIGHT))
    d=ImageDraw.Draw(z)
    if n==6:
        # The shot already has a numbered PLAYBACK header and the fixed time.
        # Use its baseline and leave the dial, clock and reveal untouched.
        d.line((12,19,2,19,2,49,12,49),K,2)
        d.line((278,19,289,19,289,49,278,49),K,2)
        d.text((74,34),'−1 HOUR',K,font(25),anchor='mm')
        d.text((219,34),'LAST_SEEN',V,font(18),anchor='mm')
        d.line((141,35,161,35),V,2)
        d.polygon([(157,30),(164,35),(157,40)],V)
        return z
    if n==8:d.rectangle((0,0,WIDTH-1,HEIGHT-1),fill=(252,245,225,252))
    def text(x,y,label,sz,c):d.text((x,y),label,font=font(sz),fill=c,anchor='mm')
    for x0,sg in [(1,1),(WIDTH-3,-1)]:
        d.line((x0+sg*9,2,x0,2,x0,65,x0+sg*9,65),fill=K,width=2)
    text(78,15,f'PLAYBACK / {n:02}',16,V)
    text(215,15,'LAST_SEEN',16,V)
    text(78,44,'−'+offset(n,f),26,K)
    # The nine big ticks denote recordings, not evenly spaced calendar units.
    a,b=154,275
    t=(n-1+min(1,(f-s)/max(1,e-s))*.78)/8
    for j in range(33):
        h=9 if j%4==0 else 4
        cx=round(a+(b-a)*j/32)
        d.line((cx,45-h,cx,45+h),fill=V if j/32<=t else L,width=2 if j%4==0 else 1)
    cx=round(a+(b-a)*t)
    d.polygon([(cx-4,26),(cx+4,26),(cx,32)],V)
    d.line((cx,34,cx,57),fill=V,width=3)
    return z
def overlay(n,f,im):
    if n in DUR and DUR[n][0]<=f<=DUR[n][1]:
        z=draw(n,f);im.paste(z,POS[n],z)
    return im
if __name__=='__main__':
 poses=[[590],[1890],[3058],[3655],[5237],[5442],[6581],[7791],[8348]]
 sheet(poses,overlay,'vertical.jpg',w=504)
 v=I.open(C/'vertical.jpg');h=round(504*9/16)
 z=I.new('RGB',(1512,h*3))
 for k in range(9):z.paste(v.crop((0,h*k,504,h*(k+1))),(504*(k%3),h*(k//3)))
 z.save(C/'first.jpg',quality=96)
