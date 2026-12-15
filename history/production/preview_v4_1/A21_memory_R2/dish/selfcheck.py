"""Motion/colour check of lossless draw calls before assembly. No approval implied."""
from pathlib import Path
import sys,csv,hashlib
import cv2 as cv,numpy as np
from PIL import Image as I, ImageDraw as D
cv.setNumThreads(1)
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent))
import scene as s
archive=root/'check'
archive.mkdir(exist_ok=True)
markers={2:[1856,1866,1883,1892,1896,1901,1914,1922,1930,1939],3:[3021,3032,3049,3061,3065,3066,3076,3084,3089,3096,3103,3112]}
for n,start,end,bodybox,detailbox,hold,full,spread in [
      (2,1856,1939,(300,35,1140,650),(305,342,865,618),[1884,1892,1901],1865,1917),
      (3,3021,3112,(310,25,1220,595),(330,125,845,591),[3066,3084],3032,3090)]:
    if len(sys.argv)>1 and int(sys.argv[1])!=n:continue
    old=None
    rows=[]
    checks=([*range(1880,1904)] if n==2 else [*range(3056,3080)])
    cols=4
    cw,ch=(detailbox[2]-detailbox[0]),(detailbox[3]-detailbox[1])
    audit=I.new('RGB',(cw*cols,(ch+24)*6),'#282537')
    picks=[1865,1872,1880,1883,1886,1890,1892,1895,1896,1899,1903,1906,1909,1913,1916] if n==2 else [3032,3038,3049,3056,3062,3065,3069,3072,3075,3078,3081,3084,3086,3088,3089]
    contact=I.new('RGB',(cw*3,(ch+24)*5),'#282537')
    for f in range(start,end+1):
        im=s.render(f,None)
        assert im.mode=='RGB' and im.size==(1280,720)
        if f in markers[n]:im.save(archive/f'F{f}.png')
        for listing,out,count in [(checks,audit,4),(picks,contact,3)]:
            if f in listing:
                i=listing.index(f)
                x,y=cw*(i%count),(ch+24)*(i//count)
                out.paste(im.crop(detailbox),(x,y))
                D.Draw(out).text((x+8,y+ch+1),f'F{f}',font=s.font(18),fill='white')
        arr=np.asarray(im)
        roi=np.asarray(im.crop(bodybox))
        if old is not None:
            dif=cv.absdiff(roi,old)
            diff=dif.mean()
            change=100*(dif.mean(axis=2)>25).mean()
            maxchange=100*(dif.max(axis=2)>25).mean()
        else:diff=change=maxchange=0
        old=roi
        assert (arr.min(axis=(0,1)) >= [12,10,24]).all()
        red=cv.countNonZero(cv.inRange(arr,(225,68,92),(225,68,92)))
        black=cv.countNonZero(cv.inRange(arr,(0,0,0),(0,0,0)))
        assert black==0 and red==0
        if n==3:
            st=s.grip_state(f)
            _,w,e,sh,P,r,*_=st
            action=(P*.71+[316,14]).tolist()
            gap=abs(np.linalg.norm(sh-e)-324)
            assert gap<.002
        else:action=s.scratch(f)[-1]
        rows.append([f,round(diff,4),round(change,4),round(maxchange,4),black,red,round(action[0],2),round(action[1],2),hashlib.sha256(arr).hexdigest()])
    audit.save(archive/f'motion{n}.png')
    contact.save(archive/f'contact{n}.png')
    with open(archive/f'motion{n}.csv','w',newline='') as fp:
        wr=csv.writer(fp);wr.writerow(['F','mean_diff','changed_mean_gt25_percent','changed_max_gt25_percent','black','red','mark_or_cap_x','mark_or_cap_y','rgb_sha256']);wr.writerows(rows)
    active=[r[:4] for r in rows if full<r[0]<spread]
    print(n,len(rows),'peak mean, max change',max(active,key=lambda r:r[2]),max(active,key=lambda r:r[3]))
    print([r for r in active if r[0] in hold],flush=True)

