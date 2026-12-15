"""Frame-exact A23 excerpt, replacement matte and side-by-side, AAC packets retained."""
from pathlib import Path
from functools import lru_cache
import os,sys,subprocess as sp,json,hashlib,csv,time
from PIL import Image,ImageDraw,ImageFont
from paint import CACHE,ROOT,SS,paint
from motion import IN,OUT,FIRST,LAST,state,pointer,panel_motion
from plate import cv,np
SRC=Path(os.environ.get('A23',r'./inputs/MV\world. search (you);\production\preview_v4_1\assembly_23\WSY_A23_I-IX_F0000-8856.mp4'))
MEDIA=ROOT/'media'
CLIP=MEDIA/'V_Shortcut_R1_F4644-4909.mp4'
DUAL=MEDIA/'V_A23_vs_R1_F4644-4909.mp4'
QA=ROOT/'qa'
N=OUT-IN+1
SAMPLES=N*1470
def sha(filename):
    with open(filename,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def frame_source(filename,start,n,w=1280,h=720,rgb=False):
    fmt='rgb24' if rgb else 'yuv420p'
    args=['ffmpeg','-v','error','-threads','3','-ss',f'{start/30:.12f}','-i',str(filename),
          '-map','0:v:0','-an','-frames:v',str(n),'-fps_mode','passthrough','-threads','2',
          '-pix_fmt',fmt,'-f','rawvideo','-']
    proc=sp.Popen(args,stdout=sp.PIPE)
    size=w*h*3//(1 if rgb else 2)
    try:
        for i in range(n):
            ar=proc.stdout.read(size)
            assert len(ar)==size,(filename,i,len(ar))
            buff=np.frombuffer(ar,np.uint8)
            if rgb:yield buff.reshape(h,w,3)
            else:yield [buff[:h*w].reshape(h,w),buff[h*w:h*w*5//4].reshape(h//2,w//2),buff[h*w*5//4:].reshape(h//2,w//2)]
        assert proc.stdout.read()==b''
    finally:
        proc.stdout.close()
        assert proc.wait()==0

# RGB (full range) to limited-range Rec.709 YUV. Chroma is box-averaged.
M=np.float32([[.2126*219/255,.7152*219/255,.0722*219/255,16],
              [-.114572*224/255,-.385428*224/255,.5*224/255,128],
              [.5*224/255,-.454153*224/255,-.045847*224/255,128]])
def half(a):return cv.resize(a,(a.shape[1]//2,a.shape[0]//2),interpolation=cv.INTER_AREA)
def planes(rgb):
    y,u,v=cv.split(cv.transform(rgb,M))
    return [y,half(u),half(v)]
def blend(old,new,m):
    # Preserve every sample outside the replacement matte, including both
    # handles and the native OS frame code. Any encoder drift is verified later.
    raw=cv.add(cv.multiply(old,cv.bitwise_not(m),dtype=cv.CV_16U),
               cv.multiply(new,m,dtype=cv.CV_16U))
    return cv.convertScaleAbs(raw,alpha=1/255)
def conform(f,old):
    if f<FIRST or f>LAST:return old
    cap=np.load(CACHE/f'{f}.npy')
    src=planes(cv.cvtColor(cap,cv.COLOR_RGBA2RGB))
    mask=cap[:,:,3].copy(); ms=half(mask)
    return [blend(x,y,m) for x,y,m in zip(old,src,(mask,ms,ms))]
def part(f):
    return 'V-b' if f<FIRST else 'V-c' if f<4766 else 'V-d' if f<=LAST else 'V-e'
@lru_cache(None)
def fonts():
    return (ImageFont.truetype(str(ROOT/'src/mono.ttf'),35),
            ImageFont.truetype('./inputs/Windows/Fonts/msyhbd.ttc',31),
            ImageFont.truetype(str(ROOT/'src/mono.ttf'),27))
@lru_cache(None)
def top():
    mono,zh,small=fonts()
    im=Image.new('RGB',(2560,80),'#171d31')
    g=ImageDraw.Draw(im)
    for left,title,desc,col in [(0,'A23','原版','#a3ddd4'),(1280,'R1','快捷键试样','#d5bced')]:
        g.rectangle((left+42,21,left+50,55),col)
        g.text((left+73,36),title,font=mono,fill=col,anchor='lm')
        g.text((left+172,36),desc,font=zh,fill='#fff9ed',anchor='lm')
        g.rectangle((left+18,77,left+1261,78),col)
    return im
def header(f):
    im=top().copy();g=ImageDraw.Draw(im)
    for right in [1238,2518]:
        g.text((right,36),f'{part(f)}   /   F{f}',font=fonts()[0],fill='#f6f2e9',anchor='rm')
    return planes(np.asarray(im))

def encoder(path,w,h):
    colors=['-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709']
    args=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','yuv420p',
          '-s',f'{w}x{h}','-r','30']+colors+['-i','pipe:0',
          '-ss',f'{IN/30:.12f}','-i',str(SRC),'-map','0:v:0','-map','1:a:0',
          '-t',f'{N/30:.12f}','-c:a','copy','-bsf:a',f"setts=duration='min(DURATION,{SAMPLES}-PTS)'",
          '-c:v','libx264','-preset','veryfast','-qp','9','-threads','4',
          '-force_key_frames','expr:eq(n,49)+eq(n,122)+eq(n,205)',
          '-x264-params','keyint=90:min-keyint=1:scenecut=0:aq-mode=0:mbtree=0',
          '-pix_fmt','yuv420p']+colors+['-video_track_timescale','44100','-movie_timescale','44100',
          '-movflags','+faststart',str(path)]
    return sp.Popen(args,stdin=sp.PIPE)

def assemble():
    assert SRC.is_file()
    MEDIA.mkdir(parents=True,exist_ok=True);QA.mkdir(parents=True,exist_ok=True)
    a=encoder(CLIP,1280,720);b=encoder(DUAL,2560,800)
    start=time.monotonic(); hashes=[hashlib.sha256(),hashlib.sha256()]
    try:
        for f,old in zip(range(IN,OUT+1),frame_source(SRC,IN,N),strict=True):
            new=conform(f,old)
            for j in range(3):
                hashes[0].update(old[j]);hashes[1].update(new[j])
                a.stdin.write(new[j])
            for t,l,r in zip(header(f),old,new):
                b.stdin.write(t);b.stdin.write(np.concatenate((l,r),axis=1))
            if f%50==0 or f==OUT:print('mux',f,round(time.monotonic()-start,2),flush=True)
    finally:
        a.stdin.close();b.stdin.close()
        status=[a.wait(),b.wait()]
        assert not any(status),status
    (QA/'preencode.json').write_text(json.dumps(dict(source=str(SRC),source_yuv420p=hashes[0].hexdigest(),
        edited_yuv420p=hashes[1].hexdigest(),count=N,ss=SS),indent=2,ensure_ascii=False),encoding='utf8')
if __name__=='__main__':
    if '--cached' not in sys.argv:paint(list(range(FIRST,LAST+1)))
    assemble()

