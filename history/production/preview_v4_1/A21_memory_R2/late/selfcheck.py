
from pathlib import Path
import csv,sys,os,json
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import scene as S
from PIL import Image,ImageDraw
import cv2 as cv
import numpy as np
cv.setNumThreads(1)
os.environ.pop('A21_LOG',None)
here=Path(__file__).resolve().parent
base=next((here.parents[1]/'A20_R1').glob('A20_I-IX*.mp4'))
def strip(a,b,bounds,name,cols,size):
    w,h=size
    page=Image.new('RGB',(w*cols,(h+20)*((b-a+cols)//cols)),(40,33,56))
    draw=ImageDraw.Draw(page)
    for j in range(a,b+1):
        x=(j-a)%cols*w;y=(j-a)//cols*(h+20)
        draw.text((x+8,y+2),str(j),fill='white')
        page.paste(pool[j].crop(bounds).resize((w,h),Image.Resampling.LANCZOS),(x,y+20))
    page.save(here/(name+'.png'))
def main():
    summary={}
    for n,start,end,zone in [(8,7727,7831,(350,10,1180,550)),(9,8273,8426,(0,280,490,622))]:
        prev=None
        cap=cv.VideoCapture(str(base));cap.set(1,start)
        result=[]
        old=cv.VideoCapture(str(here.parents[1]/'A21_memory'/'parts'/f'{n:02}.mkv'))
        prior=None
        for f in range(start,end+1):
            ok,b=cap.read();assert ok
            im=S.render(f,Image.fromarray(cv.cvtColor(b,cv.COLOR_BGR2RGBA)))
            pix=np.asarray(im)
            assert im.size==(1280,720) and im.mode=='RGB'
            black=int((np.max(pix,axis=2)==0).sum())
            red=int(cv.inRange(pix,(225,68,92),(225,68,92)).sum()//255)
            assert black==0 and red==0
            if f>=8414:assert np.all(pix[298:386,993:998]==[156,106,247])
            if n==9:
                if 8327<=f<=8359:
                    alpha=np.asarray(S.puppy(f))[:,:,3]
                    assert cv.connectedComponents((alpha>120).astype('uint8'))[0]==2
                # Compare to a direct re-render of the approved recording independently
                # of the foreground. No changes are allowed except the channel floors.
                original=S.sheet(9).convert('RGBA')
                z=S.clear()
                if f<8379:
                    actor=S.clear();S.el(actor,798,663,282,23,'#a88e7d',None)
                    S.support['dog'](actor,f);S.put(z,actor.resize((960,540),S.L),297,180)
                S.memory(original,z,f,9,(958,337),(995,342),60)
                protect=np.maximum(np.asarray(original)[:,535:,:3],np.uint8((12,10,24)))
                assert (protect==pix[:,535:]).all()
            x1,y1,x2,y2=zone
            a=pix[y1:y2,x1:x2]
            changed=0 if prev is None else np.mean(cv.absdiff(a,prev).max(axis=2)>25)
            if 7759<=f<=7794:
                # Direct inspection of the camera-transformed preflight character matte.
                cam=cv.getRotationMatrix2D((445,561),-11.5*S.q(f,7773,7782),1.)
                mat,hand,star,anchor,angle=S.pose8(f,cam)
                a0=mat.getchannel('A').getbbox()[1];assert a0>8
            else:a0=''
            ok,oldim=old.read();assert ok
            c=oldim[y1:y2,x1:x2]
            change_old=0 if prior is None else np.mean(cv.absdiff(c,prior).max(axis=2)>25)
            result.append([f,round(100*changed,5),black,red,a0,round(100*change_old,5)])
            prior=c
            prev=a
            if 7755<=f<=7802 or 8327<=f<=8359:pool[f]=im
            if f in [7759,7761,7763,7768,7769,7774,7785,7789,7794,7798,7802,7810,7831,8327,8335,8341,8345,8347,8348,8351,8354,8359,8379,8414,8426]:
                im.save(here/(str(f)+'.png'))
            if f%30==0:print(f,flush=True)
        cap.release();old.release()
        with (here/f'change_{n}.csv').open('w',newline='') as h:
            wr=csv.writer(h)
            wr.writerow(['global_frame','roi_maxchannel_gt25_pct','pure_black','alert_red','actor_upper_margin','a21_same_roi_pct'])
            wr.writerows(result)
        summary[n]=dict(count=len(result),zone=zone,critical=[r for r in result if r[0] in [7761,7769,7789,8348]],black=0,red=0)
        print(n,summary[n],flush=True)
        if n==8:
            summary[n]['upper_margin_7759_7794']=min(r[4] for r in result if r[4]!='')
            strip(7758,7773,(380,314,740,546),'M_press',4,(360,232))
            strip(7759,7770,(651,0,1191,414),'M_blink',4,(405,310))
            strip(7785,7800,(690,80,1132,502),'M_smile',4,(352,336))
        else:
            strip(8336,8359,(0,294,470,628),'Pup_rise',4,(400,284))
            summary[n]['single_component_pup_poses']=33
            summary[n]['purple_pixels_exact']=13*88*5
            summary[n]['protected_x535_to_1279']=154
        pool.clear()
    (here/'checks.json').write_text(json.dumps(summary,indent=2))
pool={}
if __name__=='__main__':main()

