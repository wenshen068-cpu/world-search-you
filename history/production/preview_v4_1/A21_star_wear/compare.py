from base import *
from PIL import ImageFont
from functools import lru_cache
@lru_cache(10)
def face(sz,cn):
 path='./inputs/Windows/Fonts/msyhbd.ttc' if cn else str(A.parent/'95/NotoSansMono-Bold.ttf')
 return ImageFont.truetype(path,sz)
def draw(n,f,a,b):
 z=I.new('RGB',(1280,720),'#211d32');d=ImageDraw.Draw(z)
 def say(x,y,t,c='#f3eee7',size=24,cn=False,anchor='lm'):
    d.text((x,y),t,font=face(size,cn),fill=c,anchor=anchor)
 say(42,42,'MEMORY  /  %02d'%n,'#e4b766',25)
 say(1237,42,'F%04d     × 4    /    0.25×'%f,'#ede9fa',21,False,'rm')
 d.line((42,78,1238,78),'#5e536d',2)
 for j,(im,label) in enumerate([(a,'原版'),(b,'新版')]):
    x=42+j*620
    t=im.crop(area(n)).crop((14,22,158,150)).resize((576,512),I.Resampling.NEAREST)
    z.paste(t,(x,100))
    say(x,666,label,'#f3eee7' if not j else '#d2adff',25,True)
    say(x+88,666,('整体缩小' if not j else {7:'局部磨损',8:'零散色块',9:'磨尽后留线'}.get(n,'原尺寸切出')),'#b4a8c6',21,True)
    for k in range(9):d.rectangle((x+384+k*22,660,x+399+k*22,671),'#c3a0ff' if n==k+1 else '#5f556c')
 return z
def build():
 dst=D/'Star_compare.mp4'
 p=sp.Popen(['ffmpeg','-nostdin','-y','-v','error','-f','rawvideo','-s','1280x720','-pix_fmt','rgb24','-r','30','-i','-','-an','-c:v','libx264','-threads','4','-pix_fmt','yuv420p','-preset','veryfast','-crf','10','-movflags','+faststart',str(dst)],stdin=sp.PIPE)
 total=0
 try:
    for n in N:
        start=span(n).start-(4 if n<6 else 6)
        end=span(n).stop-1+(7 if n==9 else 0)
        a,b=RUN[n]
        for f,(im1,im2) in enumerate(zip(m.frames(src(n),start-a,end-a),m.frames(outf(n),start-a,end-a),strict=True),start):
            v=draw(n,f,im1,im2)
            for _ in range(4):p.stdin.write(v.tobytes());total+=1
            if f in [634,6634,7825,8404,8413,8414]:v.save(C/f'compare{f}.png')
 finally:p.stdin.close();assert p.wait()==0
 assert int(m.probe(dst)[0]['nb_frames'])==total
 print('comparison',total)
if __name__=='__main__':build()