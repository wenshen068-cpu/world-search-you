from pathlib import Path
import sys,os
DIR=Path(__file__).resolve().parent
sys.path.insert(0,str(DIR.parent))
from pen import *
v=ROOT.parent/'WSY_W1W7_R4'/'work'
cc=[]
frames=[int(n) for n in sys.argv[1:]]
def baseline(f):
    z=DIR/f'b{f}.png'
    if z.exists():return np.array(I.open(z))
    for p in v.glob('*.yuv'):
        a,b=map(int,p.stem.split('_')[-2:])
        if a<=f<=b:
            im=np.frombuffer(sp.check_output(ff(['-ss',str((f-a)/30),'-f','rawvideo','-s','1280x720','-pix_fmt','yuv420p','-framerate','30','-i',p,'-frames:v',1,'-vf','scale=in_color_matrix=bt709:out_range=full:flags=accurate_rnd+full_chroma_int+bicubic','-pix_fmt','rgb24','-f','rawvideo','-'])),np.uint8).reshape(720,1280,3).copy()
            I.fromarray(im).save(z,compress_level=1)
            return im
    im=list(decode(f,f))[0]
    I.fromarray(im).save(z,compress_level=1)
    return im
if os.environ.get('KITCHEN'):
    import kitchen
for n in frames:
    z=baseline(n)
    if os.environ.get('KITCHEN'):
        z=kitchen.apply(n,z);I.fromarray(z).save(DIR/f'k{n}.jpg',quality=96,subsampling=0)
    z=cv.resize(z,(480,270),interpolation=cv.INTER_AREA)
    cv.putText(z,str(n),(6,20),cv.FONT_HERSHEY_SIMPLEX,.5,(198,57,10),2)
    cc.append(z)
while len(cc)%3:cc.append(cc[-1]*0)
a=np.vstack([np.hstack(cc[i:i+3]) for i in range(0,len(cc),3)])
I.fromarray(a).save(DIR/('ksheet.jpg' if os.environ.get('KITCHEN') else 'bsheet.jpg'),quality=94,subsampling=0)


