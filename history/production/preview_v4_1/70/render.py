import sys
sys.dont_write_bytecode=True
from sound import D,ROOT,SONG,TRIM,measure,sp,np
from functools import lru_cache
from PIL import Image,ImageDraw,ImageColor
import csv,shutil,math
sys.path.insert(0,str(ROOT/'review_I12_fix01/qa/round-07-v4-darkroom'))
from render_v4 import q,m,wave,RULERS,text,line,PAPER,BRIGHT
N='#20243C'
V='#6932BE'
L='#B996FF'
S='#677994'
G='#266A63'
W='#FFFDF6'
A='#F4BC55'
B='#ADBBCB'
Y=m.position
db,eq=measure()
def ease(t):
    t=max(0,min(1,t))
    return t*t*(3-2*t)
def step(f,a,b):
    return ease(((f-a)*2//5)/max(1,(b-a)*2//5))
def led(d,x,y,c,r=4):
    d.ellipse((x-r,y-r,x+r,y+r),c,N)
    d.line((x-1,y-2,x+1,y-2),W)
def ticks(d,x,y,n,c,dx=5):
    for j in range(n):
        u=x+j*dx
        line(d,(u,y,u,y+(7 if j%5==0 else 3)),c)
@lru_cache(None)
def card_light(w,z):
    # r03 ink_i1 signed-distance light, adapted to a raised ticket
    y,x=np.mgrid[-14:68,-16:w+16]
    dist=np.hypot(np.maximum(0,np.maximum(3-x,x-w+4)),np.maximum(0,np.maximum(4+z-y,y-45-z)))
    return Image.fromarray(((115-4*z)*np.exp(-dist/(2.1+.56*z))).astype('uint8'))
@lru_cache(None)
def ticket(w,n,mode):
    hit=mode=='hit'
    c=A if hit else V if mode=='up' else G if mode=='ref' else [N,S,G,V,S,G][n-1]
    base=N if hit else ['#F7F3EA','#E3EAF0','#E1EDE8','#EDE7F6','#F6F3EB','#E0EBED'][n-1] if not mode else '#FCF9FF' if mode=='up' else '#EDF6F0'
    rng=np.random.default_rng(69+n)
    y,x=np.mgrid[:45,:w]
    relief=12*np.exp(-y/3)-21*np.exp((y-44)/3)+rng.normal(0,2,x.shape)
    # offset honeycomb intaglio on the unprinted stock
    for j in range(-1,5):
        u=abs((x+8*(j%2))%16-8)
        v=abs(y-14*j)
        relief-=6*(abs(np.maximum(u,.5*u+.866*v)-7)<.55)
    im=Image.fromarray(np.clip(np.array(ImageColor.getrgb(base))+relief[:,:,None],10,255).astype('uint8'))
    d=ImageDraw.Draw(im)
    d.rectangle((0,0,w-1,44),outline=c if mode else S,width=2 if mode else 1)
    line(d,(3,2,w-4,2),A if hit else W)
    line(d,(3,42,w-4,42),S)
    d.rectangle((3,3,20,41),N if not hit else '#424768')
    for i in (8,15,29,36):
        d.ellipse((10,i-1,13,i+2),B)
    led(d,12,22,A if hit else '#B18BFF' if mode=='up' else '#61D2AF' if mode else S)
    ink=A if hit else N
    text(d,28,22,f'{n:02}',23,ink)
    for i in range(5,41,6):line(d,(66,i,66,i+2),c)
    text(d,76,22,'EXEC_0001' if n==1 else 'MEMORY_'+f'{n:02}' if w>=500 else 'KEY',18 if w>=500 else 16,ink)
    k=286 if w>=500 else 182
    text(d,k,22,m.KEYS[n],17,ink)
    wave(d,k+70,34,n,c,count=19 if w>=500 else 8,stride=7 if w>=500 else 6)
    if w>=620:
        for i in range(3):
            line(d,[(x,23+round(8*math.sin(x*.22+i*.7)*math.cos(x*.053))) for x in range(500,546)],c)
        d.rectangle((553,7,w-16,37),outline=c)
        text(d,560,16,f'M{n:02} / {m.KEYS[n]}',12,c)
        ticks(d,560,25,RULERS[n],c,7)
    elif w<500:
        ticks(d,w-22,17,3,c,4)
    for j in (7,36):line(d,(w-10,j,w-5,j),c,2)
    return im
def mount(im,x,y,w,n,z,mode,dim):
    mask=card_light(w,z)
    im.paste(N,(x-16,y-14,x+w+16,y+68),mask)
    d=ImageDraw.Draw(im)
    for j,c in enumerate([S,BRIGHT,'#61687D']):
        line(d,(x+1,y+45+j,x+w-1,y+45+j),c)
    face=ticket(w,n,mode)
    if dim:face=Image.blend(face,Image.new('RGB',face.size,PAPER),.33)
    im.paste(face,(x,y))
def state(f):
    p=sum(f>=a for a in (478,490,531))
    start,end=[(451,472),(480,485),(508,530),(532,537)][p]
    swap=p in (0,2)
    t=step(f,start,end) if swap else 0
    a=[436,478,490,531][p]
    k=ease((f-a+1)/5)*ease(([477,490,531,540][p]-f)/4)
    status='IDLE' if f<436 else ('SWAPPED' if swap else 'NO_SWAP') if f>=end else 'SWAPPING' if swap and f>=start else 'CHECK'
    return p,t,k,status
# Visible width of a full 700px ticket, in paired mechanical strokes.
FEED=((170,0,0),(442,0,0),(648,170,0),(700,442,0),
      (700,648,170),(700,700,506),(700,700,700))

def bed(d,y,i,visible):
    # Recessed rails with two interlaced engraved ribbons and registration teeth.
    for j in range(5):
        line(d,[(x,round(y+25+10*math.sin(.064*x+j*.59+i)*math.cos(.018*x)))
                for x in range(62,757,2)],('#B0BACA','#BEC7CE')[j%2])
    ticks(d,64,y+4,138,'#8898AB')
    for x in range(66,754,8):
        line(d,(x,y+44,x,y+40-(4 if (x-66)%40==0 else 0)),S)
    for x in (312,679):
        d.rectangle((x,y+14,x+64,y+35),'#C9D3DC',S)
        for j in range(17):
            u=x+6+3*j
            line(d,(u,y+18,u,y+31),S,1+((i+3)*(j+5)%7<3))
        led(d,x+59,y+24,B,3)
    line(d,(60,y+47,757,y+47),W)
    if visible:line(d,(59+visible,y+2,59+visible,y+45),V,2)

def feed_card(im,y,n,visible):
    if not visible:return
    box=(59,y,759,y+49)
    tile=im.crop(box)
    mount(tile,visible-700,0,700,n,0,'',False)
    im.paste(tile,box)

def left(im,d,f,p,t,k,status):
    hit=f>=540
    text(d,53,104,'MEMORY SORT / 06',23,N)
    text(d,572,104,'COMPARE '+m.pair_name(p),18,N)
    line(d,(54,125,769,125),N,2)
    ticks(d,59,130,140,S)
    line(d,(49,148,49,491),S,2)
    order=[m.INITIAL,m.FIRST_SWAP,m.FIRST_SWAP,m.SORTED][p]
    slots=[]
    for i,n in enumerate(order):
        y=Y(i)
        d.rectangle((58,y-1,759,y+48),'#D4D6D8',S)
        line(d,(60,y+1,757,y+1),'#84899A',2)
        for u in (75,445):
            ticks(d,u,y+8,54,'#A2ACBC')
            text(d,u,y+30,f'// {i+1:02}    MEMORY_BANK',12,S)
        led(d,49,y+22,V if k and i in (p,p+1) else B)
        active=i in (p,p+1) and k>0
        z=round(k*(7 if i==p+1 else 4)) if active else 0
        w=700-round(375*k) if active else 700
        x=759-w if active and i==p+1 else 59
        if f<438 and FEED[f-431][i//2]<700:
            visible=FEED[f-431][i//2]
            bed(d,y,i,visible)
            feed_card(im,y,n,visible)
            led(d,49,y+22,L if visible else S)
            slots.append((59,y,0,n,0,'',False))
            continue
        if i in (p,p+1):y+=round(58*t)*(1 if i==p else -1)
        y-=z
        mode='hit' if hit and n==1 else ('up' if i==p+1 else 'ref') if active else ''
        slots.append((x,y,w,n,z,mode,hit and n!=1))
    for args in sorted(slots,key=lambda a:a[4]):
        if args[2]:mount(im,*args)
    by=slots[p+1][1]+22
    if k:
        ay=slots[p][1]+22
        if k>.94:
            a,b=sorted((ay,by))
            d.rectangle((401,a-13,413,b+13),B,N)
            for j in range(a-10,b+11,4):line(d,(402,j,408 if j%8 else 411,j),S)
            line(d,(384,ay,401,ay),G,3)
            line(d,(413,by,433,by),V,3)
            led(d,407,by,L,6)
        line(d,(48,Y(p)+13,48,Y(p+1)+22),V,2)
        d.polygon([(41,by+5),(49,by-6),(56,by+5)],V)
    return by

def controls(d,f,p,by,status):
    depth=max([0]+[[2,5,5,3,1][f-a] for a in (433,448,478,490,505,531) if 0<=f-a<5])
    d.rounded_rectangle((55,519,278,576),6,N,S,2)
    y=521+depth
    d.rounded_rectangle((58,y,275,y+47),5,V if depth>=3 else '#D9E2EC',B,2)
    if depth<3:
        for j in range(4,43):
            tone=round(208+12*math.cos(j*.111)+4*math.sin(j*4))
            line(d,(61,y+j,272,y+j),(tone,tone+9,tone+19))
    line(d,(62,y+3,271,y+3),W)
    line(d,(62,y+44,271,y+44),S,2)
    for x in (67,265):
        for j in (9,38):led(d,x,y+j,S,3)
    text(d,80,y+23,'[ STEP_SORT ]',19,W if depth>=3 else N)
    text(d,306,538,'BUBBLE_SORT',17,N)
    text(d,306,561,status,16,V)
    for i in range(4):
        x=465+i*75
        d.rectangle((x,528,x+64,568),N if p==i else BRIGHT,S)
        text(d,x+7,543,m.pair_name(i).replace(' ',''),16,W if p==i else S)
        line(d,(x+7,560,x+57,560),L if p==i else G if i<p else B,3)
    ticks(d,59,588,141,S)
    if depth:q.cursor(d,241,y+23)
    elif 436<=f<540:q.cursor(d,744,by+6)
def right(d,f,p,t,k,status,by):
    line(d,(835,163,1226,163),N,2)
    text(d,836,178,'COMPARE_LOG',21,N)
    for i in range(4):
        y=197+24*i
        d.rectangle((835,y,1227,y+22),'#E4DAF8' if i==p else BRIGHT,V if i==p else B)
        if i<=p:
            text(d,847,y+11,m.pair_name(i),16,N)
            text(d,1028,y+11,status if i==p else 'NO_SWAP' if i==1 else 'SWAPPED',16,N)
            led(d,1209,y+11,L if i==p else G)
        else:line(d,(847,y+11,874,y+11),S)
    m.box(d,(834,422,1228,502),'SWAP_DELTA / METRIC')
    a,b=m.PAIRS[p]
    text(d,847,463,f'KEY {int(m.KEYS[b],16)-int(m.KEYS[a],16):+06X}',19,N)
    text(d,847,486,m.pair_name(p),16,S)
    wave(d,1016,493,a,G,count=12)
    wave(d,1120,493-round(11*k*t),b,V,count=12)
    m.box(d,(834,507,1228,606),'ROUTE_PULSE // ms')
    for y in (549,565,581):line(d,(847,y,1215,y),B)
    for j in range(6):
        x=1138+j*14
        led(d,x,521,L if eq[f-431,j]>.7 else B)
    power=np.clip((db[f-431]+36)/22,0,1)
    line(d,[(x,round(576+(4+power*7)*math.sin(x*.14-f*.4)*math.cos(x*.041)-k*26*math.exp(-((x-893-255*t)/10)**2))) for x in range(848,1215)],V if k else S,2)
    if f>=436:
        text(d,836,102,'LAST_SEEN',17,S)
        ticks(d,1020,104,42,S)
        text(d,1020,135,'LOCAL // 06',18,G)
        d.text((919,135),'03:12:44',N,q.os_ui.font('mono',32),anchor='mm')
    return power
def lyrics(im,d,f,by,p,t,k,power):
    if f<434:return ''
    if f>=538:
        dy=[9,3,0][min(2,f-538)]
        d.rectangle((835,331+dy,1227,392+dy),N)
        text(d,852,361+dy,'ARCHIVE_HIT // 0001',27,A if f>=540 else W)
        return ''
    # Moving type carriage and its optical path
    yy=359
    if f>=508:
        yy=389-round(28*(t if p==2 else 1))
    if f>=436:
        line(d,((758,by),(779,by),(805,by+12 if by<yy else by-12),(805,yy),(844,yy)),N,3)
        line(d,((758,by),(779,by),(805,by+12 if by<yy else by-12),(805,yy),(844,yy)),L,1)
        led(d,776,by,V)
        led(d,805,yy,L,5)
    # Do not cover the incoming clock before it docks.
    if f<436:
        x=851+60*(f-434)
        line(d,(845,359,x+32,359),V,2)
        led(d,x+32,359,L)
        return ''
    text(d,847,307,'LYRIC // 01',13,S)
    ticks(d,953,303,47,S)
    word=''
    if f<=478:
        slide=round(12*(1-ease((f-435)/3)))
        text(d,857+slide,359,'SIDE',41,N)
        word='SIDE'
        line(d,(862,390,862+round(110*ease((f-436)/10)),390),V,2)
        line(d,(984,330,984,388),V,3)
        if f>=448:
            x=998+round(14*(1-ease((f-447)/4)))
            d.rectangle((x,330,x+205,389),N,S)
            text(d,x+18,359,'BY SIDE',36,W)
            line(d,(x+14,383,x+14+round(176*ease((f-448)/17)),383),L,3)
            word+=' BY SIDE'
    elif f>=490:
        text(d,850,334,'the lovelier',28,N)
        word='the lovelier'
        line(d,(850,353,850+round(208*ease((f-489)/16)),353),V,2)
        if f>=508:
            line(d,((844,yy),(851,yy),(851,362),(1066,362)),S)
            led(d,1056,362,L)
            # Vertical track to the right of the first line.
            x=1066
            d.rectangle((x,yy-23,1226,yy+23),N,B)
            text(d,x+9,yy,'GOES UP',25,W)
            line(d,(1205,yy+13,1205,yy-12),L,3)
            line(d,((1197,yy-4),(1205,yy-12),(1213,yy-4)),L,3)
            for j in range(5):
                u=860+38*j
                d.rectangle((u,396-j*5,u+32,405),V if j<=4*(t if p==2 else 1) else B)
            word+=' GOES UP'
    else:
        ticks(d,854,353,72,S)
        line(d,(855,371,855+round(351*ease((f-479)/10)),371),V,2)
    if word:
        for i in range(5):
            d.rectangle((1198+6*i,301,1201+6*i,310),V if i<round(5*power) else B)
    if f in (476,477,478,535,536,537):
        box=(845,318,1229,416)
        tile=im.crop(box)
        im.paste(Image.blend(tile,Image.new('RGB',tile.size,PAPER),(.14,.36,.65)[f-(476 if f<480 else 535)]),box)
    return word
def flip(im,d,f):
    # The outgoing leaf closes to a steel edge before the new face opens.
    j=f-431
    box=(39,45,365,76)
    plate=im.crop(box)
    if j<2:
        plate.paste(q.INK,(0,0,326,31))
        q.os_ui.text(ImageDraw.Draw(plate),6,15,'SEARCH_OS // 01',20,PAPER)
    h=(27,15,3,16,26)[j]
    top=60-h//2
    d.rectangle((39,45,364,75),'#363C54')
    im.paste(plate.resize((326,h),Image.Resampling.LANCZOS),(39,top))
    line(d,(39,top,364,top),B if j<2 else L,2)
    line(d,(39,top+h,364,top+h),S)
    for x in (39,364):led(d,x,60,L,3)

def transit(im,d,f,p,t,k,status,by):
    # A moving shutter releases complete instruments only behind its trailing edge.
    j=f-431
    x,y,w,h=((1032,511,196,62),(1020,454,177,54),(993,351,151,45),
             (957,238,125,37),(928,163,100,30))[j]
    layer=im.copy()
    power=right(ImageDraw.Draw(layer),f,p,t,k,status,by)
    for lo,hi in ((163,196),(197,221),(221,245),(245,269),(269,294),(421,504),(506,608)):
        if lo>y+h+3:
            box=(832,lo,1231,hi)
            im.paste(layer.crop(box),box)
        else:
            ticks(d,841,lo+5,76,B)
            line(d,(839,hi-3,1221,hi-3),B)
            if hi-lo>50:
                for u in range(850,1218,12):line(d,(u,lo+22,u+8,lo+30),B)
    d.rectangle((x-w,y-h,x+w,y+h),BRIGHT,N,2)
    line(d,((x-w,y),(805,y),(805,60),(788,60)),V,2)
    led(d,805,y,L,5)
    led(d,805,60,L,4)
    ticks(d,x-w+7,y-h+5,(2*w-14)//5,S)
    if not j:text(d,854,470,'LAST_SEEN',18,S)
    d.text((x,y),'03:12:44',N,q.os_ui.font('mono',50-4*j),anchor='mm')
    line(d,(x-w+8,y+h-6,x+w-8,y+h-6),S)
    return power

def frame(f):
    im,d=q.shell(f,'MEMORY_SORT // 01','ROUTE_TRACE // 01')
    if f<436:flip(im,d,f)
    p,t,k,status=state(f)
    by=left(im,d,f,p,t,k,status)
    controls(d,f,p,by,status)
    power=transit(im,d,f,p,t,k,status,by) if f<436 else right(d,f,p,t,k,status,by)
    word=lyrics(im,d,f,by,p,t,k,power)
    d.rectangle((865,682,923,711),q.INK)
    for j,h in enumerate(eq[f-431]):
        x=876+7*j
        d.rectangle((x,704-round(h*17),x+4,704),L if j%2 else W)
    d.rectangle((31,636,189,668),q.os_ui.DESKTOP)
    for j,v in enumerate(('0x02C0 / 0x001E','0x07D0 / 0x04E0')):text(d,36,644+j*17,v,16,N)
    return q.os_ui.paper_finish(im),(f,f-431,1470*f,1470*(f+1),round(db[f-431],3),word,m.pair_name(p),status,round(t,3),by,int(f>=540))
def main():
    src=D/'source'
    keys=D/'keys/I-2a'
    keys.mkdir(parents=True,exist_ok=True)
    src.mkdir(exist_ok=True)
    with (D/'frames.csv').open('w',newline='') as out:
        w=csv.writer(out)
        w.writerow('frame local in_sample end_exclusive mid_band_dBFS lyric pair state swap_progress probe_y hit'.split())
        for f in range(431,555):
            im,row=frame(f)
            w.writerow(row)
            file=src/f'F{f:04}.png'
            im.save(file,compress_level=2)
            if f in (431,436,465,490,517,540):shutil.copyfile(file,keys/file.name)
    sp.run(['ffmpeg','-y','-loglevel','error','-framerate','30','-start_number','431','-i',src/'F%04d.png','-i',SONG,'-map','0:v','-map','1:a:0','-af',TRIM,'-c:a','aac','-b:a','320k','-ar','44100','-c:v','libx264','-crf','10','-pix_fmt','yuv420p','-video_track_timescale','15360','-movie_timescale','44100',D/'70.mp4'],check=True)
if __name__=='__main__':main()

