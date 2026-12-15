"""46 / silent animatic. Run python -B render.py, optionally with 'check'."""
import os,sys,csv,hashlib,subprocess as sp,json
from pathlib import Path
from math import *
from functools import lru_cache
os.environ['OPENBLAS_NUM_THREADS']='1'
sys.dont_write_bytecode=True
D=Path(__file__).resolve().parent
os.chdir(D)
P=D.parents[1]
sys.path.insert(0,str(P/'art_fill_v4_1/32_TOM/_work/lib'))
from psd_tools import PSDImage
from PIL import ImageChops,Image,ImageDraw,ImageOps
import numpy as np
import cv2
cv2.setNumThreads(1)
W,H=1280,720
paper='#efece6'; ink='#141928'; gold='#cd8b29'; violet='#756791'; faint='#c8c4bd'
def rows(p):
    return list(csv.reader(p.open(encoding='utf-8-sig')))
shots=[(r[2],int(r[3]),int(r[4])) for r in rows(P/'prep_v4_1/编码任务.csv') if r[0] in 'T23 T24 T56 T57 T58 T59 T60 T61 T83 T84'.split()]
frames=[(s,f) for s,a,b in shots for f in range(a,b+1)]
assert len(frames)==893
def master(key,version):
    r=next(r for r in rows(P/'acceptance/art_fill_v4_1/sign_review_39/版本链.csv') if r[:2]==[key,version])
    for k in (3,5):
        assert hashlib.sha256((P.parent/r[k]).read_bytes()).hexdigest()==r[k+1]
    return PSDImage.open(P.parent/r[3])
cat=master('SIGN-03/CAT','R37')
tom=master('SIGN-04/TOM','v001')
def layers(doc,names,exclude=()):
    a=Image.new('RGBA',doc.size)
    for g in doc:
        if g.name in names.split():
            for l in g:
                if l.name not in exclude:a.alpha_composite(l.topil(),l.offset)
    return a
pictures={}
for name,groups in dict(paw='paw pad paw_tip',hand='forearm support_hand',body='sleeping_body paw pad overlap ear_far ear_near nose paw_tip',all='forearm support_hand sleeping_body paw pad overlap ear_far ear_near nose paw_tip').items():
    a=layers(cat,groups,['right_cuff','ear_far_B','ear_near_B','nose_B','folded_B','front_B','folded_V' if name=='paw' else ''])
    pictures[name]=(a,(727,454))
for g in tom:
    if g.name!='sequence': pictures[g.name]=(layers(tom,g.name),(640,360))
@lru_cache(36)
def sprite(name,s):
    a,(x,y)=pictures[name]
    l,t,r,b=a.getbbox()
    return a.crop((l,t,r,b)).resize((round((r-l)*s),round((b-t)*s)),Image.Resampling.LANCZOS),round((l-x)*s),round((t-y)*s)
def put(name,x,y,s=1):
    a,u,v=sprite(name,s)
    im.paste(a,(round(x+u),round(y+v)),a)
def line(p,c=ink,w=3):d.line(p,c,w,joint='curve')
def box(p,c=None,w=3,o=ink):d.rectangle(p,c,o,w)
def oval(x,y,r,h=None,c=None,o=ink,w=3):
    h=h or r
    d.ellipse((x-r,y-h,x+r,y+h),c,o,w)
def poly(p,c=paper,w=3,o=ink):
    d.polygon(p,c)
    if w:line(p+[p[0]],o,w)
def dash(a,b,c=ink,w=4):
    n=max(1,round(dist(a,b)/22))
    for j in range(n):line([mix(a,b,j/n),mix(a,b,(j+.62)/n)],c,w)
def mix(a,b,t):return tuple(round(x+(y-x)*t) for x,y in zip(a,b))
def t(a,b):return max(0,min(1,(f-a)/(b-a)))
def ease(a,b):
    u=t(a,b)
    return u*u*(3-2*u)
def path(k,z=None):
    z=f if z==None else z
    for (a,x,y),(b,u,v) in zip(k,k[1:]):
        if z<=b:return mix((x,y),(u,v),max(0,(z-a)/(b-a)))
    return k[-1][1:]
def arrow(x,y,dir=1,angle=0,held=False,shake=0):
    # Local cursor points up left. The mirrored chase cursor clears the pad.
    a=radians(angle)
    def pt(u,v):return (round(x+dir*u*cos(a)-v*sin(a)),round(y+dir*u*sin(a)+v*cos(a)))
    tail=pt(39+shake,70)
    pts=[pt(u,v) for u,v in [(0,0),(59,40),(35,40),(49+shake,66),(30+shake,75),(17,48),(2,67)]]
    poly(pts,'white',4)
    if held:poly([pt(9,17),pt(32,33),pt(9,38)],violet,0)
    meta.update(ax=x,ay=y,held=int(held),tail_dx=shake)
    return tail
def cross(x,y):
    for j in [-1,1]:
        line([(x+j*9,y),(x+j*32,y)],violet)
        line([(x,y+j*9),(x,y+j*32)],violet)
def hook(z):
    return path([(2817,157,486),(2819,195,502),(2821,258,510),(2823,301,484),(2825,328,458),(2826,326,458),(2828,325,458)],z)
def first():
    if f<2832:
        box((100,65,1180,305),'#e1ded7')
        for x in range(120,1160,32):line([(x,66),(x,82 if x%64 else 94)])
        h=round(68-42*t(2777,2785))
        for j in (-1,1):
            y=184+j*h
            box((140,min(y,y+j*30),682,max(y,y+j*30)),ink)
            line([(682,y),(756,y+j*24)],ink,10)
        line([(145+i*18,184+(-1)**i*(h-4)) for i in range(31)],violet,5)
        if f<2802:
            oval(1050,186,65,25,ink)
            oval(1050,186,47,12,paper)
        u=t(2785,2804)
        x,y=760+620*u,183-370*u+260*u*u
        def rot(i,j):return (x+i*cos(5*u)-j*sin(5*u),y+i*sin(5*u)+j*cos(5*u))
        poly([rot(*p) for p in [(-74,0),(-48,-31),(74,-31),(74,31),(-48,31)]],'#dbbc82')
        oval(*rot(-44,0),7,c=paper)
        for k in range(3):line([(755,182+k*16),(763+180*u,182+k*22)],violet,2)
    if f>=2829:
        u=t(2828,2831)
        x=round(914+325*(1-u))
        if f<2845:
            back=im.copy()
            box((x-235,344,x+235,594),'#dfd6c1')
            oval(x,462,91,c=paper)
            for j in range(13):
                a=pi*(1+j/12)
                line([(x+r*cos(a),462+r*sin(a)) for r in [66,81]])
            a=pi*(1+.94*u)
            line([(x,462),(x+65*cos(a),462+65*sin(a))],gold,8)
            for j in [-1,1]:
                for k in range(7):line([(x+j*(116+k*14),413),(x+j*(116+k*14),507)],ink,6)
            if f>=2836:
                for i in range(666,1160,18):
                    for j in range(342,610,18):
                        if (i//18+3*(j//18))%5<=int((f-2836)*.4):
                            im.paste(back.crop((i,j,i+18,j+18)),(i,j))
        else:
            for y in (350,595):dash((675,y),(1150,y),faint,2)
        line([(x-211+i*4,549+(round(16*sin(i*.28)) if f<2835 else 0)) for i in range(106)],ink,4+max(0,f-2895)*4)
        meta['pressure']=round(u,3)
    pos=mix((305,464),(157,486),ease(2797,2804)) if f<2818 else hook(f)
    shake=2*(-1)**f if 2858<=f<=2863 or 2870<=f<=2875 else 0
    arrow(*pos,angle={2814:-6,2815:-6,2816:5,2817:5}.get(f,0),shake=shake)
    if f>=2805:
        x,y=path([(2805,250,385),(2806,246,357),(2809,340,505)])
        save=im.crop((0,0,620,320))
        put('paw',x,y,1.85)
        im.paste(save,(0,0))
        meta.update(px=x,py=y-25)
def clamp(x,y,j):
    poly([(x,y),(x-j*20,y-25),(x-j*112,y-25),(x-j*112,y+25),(x-j*20,y+25)],gold)
    oval(x-j*33,y,9,c=paper)
    for k in range(4):line([(x-j*(53+12*k),y-23),(x-j*(53+12*k),y-9)],ink,2)
def icon(i,x,y):
    if i==0:
        box((x-94,y-60,x+94,y-36),ink)
        for j in [-1,1]:box((x+j*76-9,y-36,x+j*76+9,y+62-10*j),violet)
    if i==1:
        oval(x,y,74,39,violet)
        line([(x+55,y-23),(x+77,y-55),(x+62,y-69)],ink,9)
    if i==2:
        oval(x,y+35,56,16,gold)
        line([(x+50,y+32),(x+152,y+6)],ink,9)
        box((x-17,y-25,x+17,y+32),paper)
        d.pieslice((x-60,y-65,x+60,y+37),180,360,violet,ink,4)
    if i==3:put('paw',x,y+60)
def stage():
    u=1-ease(5594,5616)+ease(5682,5710)
    for i in range(4):
        j,k=2*(i%2)-1,2*(i//2)-1
        x,y=640+j*(286+535*u),360+k*(152+310*u)
        box((x-278,y-145,x+278,y+145),None,2,'#95939a')
        icon(i,x,y)
    x,y=path([(5594,640,380),(5616,495,408),(5632,640,360),(5636,640,360),(5660,572,360)])
    if f<5682:
        cross(640,360)
        for j in [-1,1]:
            z=640+j*(640-15*ease(5608,5616))
            clamp(z,425,-j)
            line([(z,425),(x-39,y+70)],'#cbb997',1)
    elif f<5711: icon((f-5682)//10,640,300)
    else:
        if f<=5776:
            a=-360+1520*t(5700,5776)
            poly([(a,128),(a+380,128),(a+315,238),(a-65,238)],'#d0c5b3',2)
            poly([(a-65,238),(a,128),(a+28,238)],violet,2)
        q,r=mix((735,300),(640,360),ease(5721,5752))
        s=round(.72+.12*ease(5721,5752),3)
        if f<5721:put('body',q,r,s)
        elif f<=5776:
            # Extend the proxy sleeve to the lower matte during the send.
            l=q-407*s
            b=r+433*s
            poly([(l,b-2),(l+124*s,b-2),(l+124*s-(720-b)*.65,723),(l-(720-b)*.65,723)],ink,0)
            put('all',q,r,s)
        else:put('paw',q,r,round(.84+.56*ease(5777,5798),2))
        stain(q,r,1)
        meta.update(px=q,py=r)
        if f in (5757,5758,5762,5763):x+=2
    arrow(x,y,-1)
def stain(x,y,s):
    p=mix((x,y),(x+110,y+104),s)
    oval(*p,round(10*s),c=ink)
    meta.update(mx=p[0],my=p[1])
    return p
def chase(z):
    if z<=5822:
        return (572-round(90*max(0,(z-5804)/18)),360),(640-round(90*max(0,(z-5807)/15)),360)
    a=path([(5822,482,360),(5824,488,368),(5836,524,416),(5848,566,472),(5855,493,485),(5861,586,387),(5873,805,298),(5878,830,283),(5879,830,280)],z)
    p=path([(5824,550,360),(5836,556,392),(5848,566,448),(5855,558,458),(5861,663,408),(5873,872,303),(5878,844,275),(5879,830,275)],z)
    return a,p
def glass():
    for x in [250,348,446,544,732,830,928]:
        rect=(x-15,225,x+16,270)
        a=im.crop(rect)
        inv=ImageOps.invert(a)
        im.paste(inv if f<=5890 else Image.blend(a,inv,.26),rect)
def pursuit():
    global anchor
    a,p=chase(f)
    put('paw',*p,1.4)
    point=stain(*p,1)
    if f==5890:anchor=point
    glass()
    arrow(*a,-1)
    meta.update(px=p[0],py=p[1],gap=round(dist(a,p),3))
def table(x,y):
    for i in [-1,1]:
        for j in [0,1]:
            u=x+i*(607-96*j)
            box((u-17,y+75,u+17,y+490-68*j-(48 if i==1 and not j else 0)),paper,5)
    box((x-700,y+35,x+700,y+98),'#d3cabc',5)
def plate():
    global im,d
    im=Image.new('RGB',(2100,1320),paper)
    d=ImageDraw.Draw(im)
    x,y=1270,665
    for r in [299,318]:oval(874,415,r,o='#d6bb81')
    for u,v in [(590,275),(936,103),(1094,185)]:oval(u,v,13,c=gold)
    # Fixed gaze, mannequin only
    oval(885,565,244,209,'#96919d')
    oval(881,341,198,225,violet)
    oval(921,346,161,166,paper)
    poly([(739,345),(777,194),(963,158),(1092,264),(970,238),(998,310),(889,249)],violet)
    for u in [902,1024]:
        d.arc((u-28,340,u+28,372),180,354,ink,6)
        oval(u+13,361,9,c=ink)
    line([(958,422),(978,421)],ink,4)
    table(x-125,y)
    put('all',x,y,.78)
    
    stain(x,y,1/1.4*.78)
    return im
def reveal():
    global im,d
    bg=im
    a=(830,280)
    if f<5929:
        x,y=path([(5891,830,275),(5897,730,320),(5911,595,320),(5928,755,320)])
        s=1.15
        a=(830+round(26*sin(pi*t(5897,5928)*2)),280)
    elif f<5968:
        x,y=path([(5929,755,320),(5948,653,310),(5967,765,310)])
        s=.706
    else:
        s=.4
        x,y=path([(5972,766,310),(5975,922,268),(5977,888,289),(5980,898,280)])
        box((0,0,W,H),ink)
        for k in range(-140,1300,9):
            line([(k,0),(k+97,720)],'#303445',2)
            line([(k+x//6,0),(k+135+x//6,720)],'#3b4052',1)
        for h in (367,392):line([(0,h),(1280,h)],faint,3)
    # Translate one raster including all props. Only the third step exposes edges.
    u,v=x-round(1270*s),y-round(665*s)
    bg.paste(plates[s],(u,v))
    if 5968<=f<5973:
        for j,z in [(1,u+24),(-1,u+round(2100*s)-24)]:
            line([(z,380),(a[0]-39,a[1]+70)],gold,4)
            clamp(z,380,j)
    glass()
    arrow(*a,-1)
    meta.update(px=x,py=y,mx=x+round(61*s),my=y+round(58*s),scale=s,grip=int(5968<=f<5973))
def outline(pts,c=ink):
    for a,b in zip(pts,pts[1:]+pts[:1]):dash(a,b,c)
def tracks():
    x,y=488,433
    if f<6070:
        if f<6018:table(590,377)
        elif f<6024:dash((0,413),(1280,413),faint,3)
        if 6044<=f<6050:dash((x-25,y),(x+30,y),violet,4)
        if f<6044:put('body',x,y,.82)
        put('hand',x,y,.82)
        cross(x,y)
        if f<6008:
            ghost=ImageOps.colorize(ImageOps.grayscale(im),violet,paper)
            im.paste(Image.blend(im,ImageChops.offset(ghost,round(31*(1-t(5997,6007))),0),.45))
    if f<6102:
        z=2831 if f<6071 else min(2831,2817+max(1,f-6070))
        short=[(x+i-325,y+j-458) for i,j in map(hook,range(2817,z+1))]
        line(short,violet,9 if f>=6071 else 4)
        oval(*short[-1],7,c=violet,o=violet)
    if 6044<=f<6157:
        k=[(6043,x,y),(6052,580,397),(6065,750,306),(6077,835,291),(6084,1010,146),(6094,1110,117)]
        line([path(k,z) for z in range(6043,min(6094,f)+1)],gold,8)
    if f<6102:return
    if f<6157:
        u=ease(6101,6136)
        pts=[(x,y),mix((x,y),(445,181),u),(1110,117),mix((1110,117),(1150,366),u)]
        outline(pts)
        q,r=mix((x,y),(459,310),ease(6136,6141))
        if 6128<=f<=6156:
            z=round(459*ease(6127,6136)*(1-ease(6151,6156)))- (0 if f in (6142,6143,6148,6149) else 12)
            clamp(z,310,1)
        arrow(q,r,1,-28*ease(6136,6141))
    else:
        u=ease(6156,6186)
        v=ease(6186,6220)
        for j in [-1,1]:
            x=640+j*262
            left=0 if j<0 else 1
            old=[(445+332*left,181-32*left),(777+333*left,149-32*left),(819+331*left,399-33*left),(488+331*left,433-34*left)]
            new=[(x-183,207),(x+183,207),(x+183,449),(x-183,449)]
            pts=[mix(a,b,u) for a,b in zip(old,new)]
            if f<=6186:
                outline(pts)
                if j<0 or f<6176:oval(*mix((613+332*left,307-32*left),(x,320),u),17,c=gold if j<0 else faint)
            else:
                rim=[(x+183*cos(k*pi/48),207+47*sin(k*pi/48)) for k in range(96)]
                rect=[(x+183*cos(k*pi/48)/max(abs(cos(k*pi/48)),abs(sin(k*pi/48))),328+121*sin(k*pi/48)/max(abs(cos(k*pi/48)),abs(sin(k*pi/48)))) for k in range(96)]
                p=[mix(a,b,v) for a,b in zip(rect,rim)]
                for k in range(96):
                    if j<0 or k%4<2:line([p[k-1],p[k]],ink,5)
                for m in (-1,1): (dash if j>0 else lambda a,b:line([a,b]))((x+m*183,328-121*v),(x+m*183,449+40*v))
        line([(900,320),mix((900,320),(1200,95),t(6171,6186))],gold,3)
        arrow(459,310,1,-28)
def finale():
    dy=path([(8653,0,0),(8656,0,4),(8660,0,0)])[1]
    if f<8695:
        # Left-low reverse, planar rear and front edges
        poly([(145,534+dy),(205,177+dy),(1280,92+dy),(1280,445+dy)],'#e3dfd6',2,'#aaa49d')
        for y in [534,573]:
            line([(145,y+dy),(1280,y-89+dy)],ink,5)
        box((145,534+dy,164,691+dy),ink)
        box((210,565+dy,248,680+dy),ink)
    if f<8627:
        idx=sum(f>=z for z in [8590,8598,8605])
        shake=(-1)**int((f-8583)*.4) if 8583<=f<=8605 else 0
        x=323-round(27*ease(8567,8582))+round(59*ease(8582,8605))+shake
        put('dent' if f>=8621 else 'dent_'+str(idx+1),x,354+shake,.74)
        a=(x+round((193-18*idx)*.74),308+shake)
        if f>=8606:line([(a[0]-10,307),(a[0]-5,290),(a[0]+5,283)],'white',4)
        arrow(*a,1,-68,True)
        return
    origin=(458,308)
    end=(1106,90)
    if f<8695:
        put('burst',355,354+dy,.74)
        for i in range(7):
            u=ease(8626,8637)
            oval(220-(78+i*14)*u,341+(-205+i*49)*u+dy,round((9+i%3)*max(0,1-t(8636,8646))),c='#ed672f',o=None)
        put('seed',*anchor,.164)
        meta.update(sx=anchor[0],sy=anchor[1],table_dy=dy)
    a=path([(8636,*origin),(8639,545,291),(8646,920,139),(8652,*end),(8671,*end),(8675,1185,122),(8680,1266,122),(8683,1183,191),(8688,1183,191),(8710,640,360)])
    if 8637<=f<8688:
        b,c=a if f<=8652 else end
        outline([origin,(origin[0]-round((b-origin[0])*.05),c+round((b-origin[0])*.07)),(b,c),(b+round((b-origin[0])*.05),origin[1]-round((b-origin[0])*.06))])
    if 8669<=f<=8682:
        clamp(path([(8668,1305,122),(8671,1185,122),(8675,1185,122),(8680,1266,122),(8682,1305,122)])[0],122,-1)
    if f==8688:oval(*a,29,o=gold,w=5)
    arrow(*a,-1 if f>=8637 else 1,-68 if f<8637 else 0,f<=8652 or f==8688)
def draw(z):
    global f,im,d,meta
    f=z
    im=Image.new('RGB',(W,H),paper)
    d=ImageDraw.Draw(im)
    meta={}
    if f<3000:first()
    elif f<5799:stage()
    elif f<=5890:pursuit()
    elif f<5997:reveal()
    elif f<=6220:tracks()
    else:finale()
    return im
meta={}
src=plate()
plates={s:src.resize((round(src.width*s),round(src.height*s)),Image.Resampling.LANCZOS) for s in (1.15,.706,.4)}
draw(5890)
def sheet(get,items,name):
    a=Image.new('RGB',(1280,180*ceil(len(items)/4)))
    for i,z in enumerate(items):a.paste(get(z).resize((320,180)),(320*(i%4),180*(i//4)))
    a.save(name+'.png')
items=[2782,2810,2828,2860,5661,5756,5848,5890,5907,5947,5970,5981,6036,6086,6144,6220,8624,8627,8652,8676]
if 'test' in sys.argv:
    sheet(draw,items,'test')
    sys.exit()
movie='46.mp4'
def encode():
    cmd='ffmpeg -loglevel error -y -f rawvideo -pixel_format rgb24 -video_size 1280x720 -framerate 30 -i pipe:0 -an -filter_threads 1 -c:v libx264 -threads 2 -preset veryfast -crf 11 -pix_fmt yuv420p -force_key_frames 4.066667,24.966667 -movflags +faststart'.split()
    data=[]
    with sp.Popen(cmd+[movie],stdin=sp.PIPE) as ff:
        for i,(s,z) in enumerate(frames):
            ff.stdin.write(draw(z).tobytes())
            data.append(dict(index0=i,pts=f'{i}/30',shot=s,global_F=z,**meta))
        ff.stdin.close()
        assert ff.wait()==0
    with open('frames.csv','w',newline='',encoding='utf-8-sig') as fp:
        w=csv.DictWriter(fp,list(dict.fromkeys(k for r in data for k in r)))
        w.writeheader()
        w.writerows(data)
def verify():
    info=json.loads(sp.check_output('ffprobe -v error -threads 1 -show_streams -show_frames -show_entries frame=pts:stream=codec_type,codec_name,width,height,time_base,r_frame_rate -of json 46.mp4'.split()))
    stream,=info['streams']
    assert (stream['codec_name'],stream['width'],stream['height'],stream['r_frame_rate'])==('h264',1280,720,'30/1')
    n,b=map(int,stream['time_base'].split('/'))
    assert len(info['frames'])==893 and all(r['pts']*30*n==i*b for i,r in enumerate(info['frames']))
    cap=cv2.VideoCapture(movie,cv2.CAP_FFMPEG,[cv2.CAP_PROP_N_THREADS,1])
    selected={}
    errors=[]
    offsets=[]
    gaps={}
    rowlist=list(csv.DictReader(open('frames.csv',encoding='utf-8-sig')))
    assert len(rowlist)==893
    for i,(s,z) in enumerate(frames):
        ok,a=cap.read()
        assert ok
        r=rowlist[i]
        assert (int(r['index0']),int(r['global_F']),r['shot'])==(i,z,s)
        ref=cv2.cvtColor(np.array(draw(z)),cv2.COLOR_RGB2GRAY)
        g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY)
        errors.append(cv2.mean(cv2.absdiff(g,ref))[0])
        if z in items:selected[z]=Image.fromarray(cv2.cvtColor(a,cv2.COLOR_BGR2RGB))
        if z in (2846,5981,8606,8661):still=g
        if 2847<=z<=2895:
            diff=cv2.absdiff(g,still)
            if z in range(2858,2864) or z in range(2870,2876):
                assert (diff[496:540,320:395]>100).sum()>15
            else:assert diff.max()<85
            diff[490:550,310:410]=0
            assert diff.max()<85
        if 5982<=z<=5996 or 8607<=z<=8620 or 8662<=z<=8668:
            assert cv2.absdiff(g,still).max()<85
        if 5799<=z<=5890:
            gaps[z]=meta['gap']
            # Exclude shared edge outlines by testing the solid cursor against the paw alpha.
            (x,y),(u,v)=chase(z)
            mask=Image.new('L',(W,H))
            ImageDraw.Draw(mask).polygon([(x-i,y+j) for i,j in [(0,0),(59,40),(35,40),(49,66),(30,75),(17,48),(2,67)]],255)
            paw,dx,dy=sprite('paw',1.4)
            assert not np.any((np.asarray(mask.crop((u+dx,v+dy,u+dx+paw.width,v+dy+paw.height)))>0)&(np.asarray(paw)[:,:,3]>127)),z
        if z==5890 or 8627<=z<=8694:
            x,y=anchor
            crop=a[y-43:y+44,x-43:x+44].astype('int16')
            m=(crop.max(2)<70) if z==5890 else (crop[:,:,2]-crop[:,:,0]>95)
            yy,xx=np.where(m)
            pos=np.array([(xx.min()+xx.max())/2+x-43,(yy.min()+yy.max())/2+y-43])
            if z==5890:inkcenter=pos
            else:offsets.append(float(np.linalg.norm(pos-inkcenter)))
        if z==8653:table_ref=g[380:620,750:810]
        if 8654<=z<=8660:
            loc=cv2.minMaxLoc(cv2.matchTemplate(g[370:630,750:810],table_ref,cv2.TM_SQDIFF))[2]
            assert loc[1]-10==meta['table_dy'],(z,loc)
        if z==8695:assert not ((a[:,:,2].astype(int)-a[:,:,0])>95).any()
    assert not cap.read()[0]
    cap.release()
    assert max(errors)<5 and max(offsets)<=2
    assert min(gaps[z] for z in gaps if z<5879)>6 and all(4<=gaps[z]<=6 for z in range(5879,5891))
    sheet(selected.get,items,'review')
    result=dict(stream=stream,frames=len(errors),all_pts_exact=True,shots=shots,review_F=items,
        max_frame_mean_luma_error=max(errors),gap_px={z:gaps[z] for z in (5822,5824,5836,5848,5879,5890)},
        P_STAIN_SCREEN_XY=anchor,ink_bbox_center=inkcenter.tolist(),seed_bbox_center=pos.tolist(),
        max_seed_to_ink_px=max(offsets),seed_frames=len(offsets),table_shift_verified=True,
        sha256=hashlib.sha256(Path(movie).read_bytes()).hexdigest())
    Path('checks.json').write_text(json.dumps(result,indent=2),encoding='utf8')
    print(result)
if __name__=='__main__':
    if 'check' not in sys.argv:encode()
    verify()
