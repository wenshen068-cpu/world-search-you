"""Only #08. Compare all 105 raw frames against the R2 lossless segment."""
import sys,os,json,hashlib
from pathlib import Path
from PIL import Image,ImageDraw
import cv2 as cv
import numpy as np
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
import scene as s
import disperse as d
cv.setNumThreads(1)
os.environ.pop('A21_LOG',None)
def floor(im):
    return np.maximum(np.asarray(im.convert('RGB')),np.uint8((12,10,24)))
def entry_reference(f):
    # Independent hand-region reconstruction. Compose the entire actor onto an
    # empty grid and overlay the resolved character cells onto the keyboard
    # inside the moving hand bounds, without any sharp hand or shadow passes.
    m=cv.getRotationMatrix2D((445,561),0,1.)
    z,h,*_=s.pose8(f,m)
    board=s.move(s.room(),m,cv.BORDER_REPLICATE).convert('RGBA')
    s.put(board,s.move(s.keyboard(11.5,0),m),0,0)
    cells=s.clear()
    d.pixel_entry(cells,z,f,8,7754,7759)
    s.put(board,cells,0,0)
    return floor(board),np.asarray(cells.getchannel('A'))
def run():
    old=cv.VideoCapture(str(here.parents[1]/'A21_memory_R2/parts/08.mkv'))
    count=0; recent=[]; changed=[]
    grid=Image.new('RGB',(1392,4*292),'#211f31')
    label=ImageDraw.Draw(grid)
    crop=(370,260,834,530)
    base=Image.new('RGBA',(1280,720))
    for f in range(7727,7832):
        ok,a=old.read();assert ok
        r2=cv.cvtColor(a,cv.COLOR_BGR2RGB)
        im=s.render(f,base)
        rgb=np.asarray(im)
        diff=np.any(r2!=rgb,axis=-1)
        if diff.any():changed.append(f)
        if 7754<=f<=7758:
            ref,alpha=entry_reference(f)
            # x=380..599 spans only the hand and the keys. The sleeve is
            # behind the keybed. Compare all the way below the shadow.
            assert np.array_equal(ref[290:562,380:600],rgb[290:562,380:600]),f
            assert (not alpha.any()) if f==7754 else bool(alpha[345:486,390:600].any())
            yy,xx=np.nonzero(diff)
            assert xx.min()>=400 and xx.max()<613 and yy.min()>=425 and yy.max()<=496
            assert (rgb.max(axis=2)>0).all()
            assert not cv.inRange(rgb,(225,68,92),(225,68,92)).any()
            recent.append(dict(f=f,changed=int(diff.sum()),bbox=[int(xx.min()),int(yy.min()),int(xx.max()),int(yy.max())],
                               entry_tile={7754:0,7755:40,7756:20,7757:10,7758:5}[f],
                               unexpected_hand_or_shadow=0))
        else:
            assert not diff.any(),f
            count+=1
        if 7753<=f<=7759:
            im.save(here/f'F{f}.png')
        if 7754<=f<=7759:
            x=(f-7754)%3*464;y=(f-7754)//3*584
            for j,img in enumerate([Image.fromarray(r2),im]):
                label.text((x+7,y+292*j+4),f'F{f}     R{j+2}',fill='white')
                grid.paste(img.crop(crop),(x,y+j*292+22))
        if f%25==0:print(f,flush=True)
    old.release()
    assert count==100 and changed==list(range(7754,7759))
    grid.save(here/'entry.png')
    rec=dict(shot='08',changed=changed,identical=count,frames=recent,scene_sha256=hashlib.sha256((here/'scene.py').read_bytes()).hexdigest())
    (here/'entry_check.json').write_text(json.dumps(rec,indent=2))
    print(rec)
if __name__=='__main__':run()

