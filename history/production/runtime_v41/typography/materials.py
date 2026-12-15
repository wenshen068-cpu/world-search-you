"""W1–3, W6–7. Pure analytical geometry in output pixels."""
from math import radians, sin, cos, floor, hypot
from .typecase import frame, progress, inside


def step(f, start=0):
    return (frame(f)-start)*12//30


def quiet(f):
    return (431 <= frame(f) <= 554 or 5100 <= f <= 5112 or
            5799 <= f <= 5890 or 8356 <= f <= 8359 or f >= 8766)


def desktop(f, box, *, travel, recoil, beats, shadow):
    """beats = start, preload end, delayed start, arrival (F)."""
    if quiet(f) or 5382 <= f <= 5479:
        return None
    a,b,c,d = beats
    l,t,r,h = box
    if not a < b <= c < d or not l < r or not t < h:
        raise ValueError('机关参数')
    def phase(i,j):
        return min(1,max(0,step(f,i)/max(1,step(j,i)))) if f<j else 1
    x = l-recoil*phase(a,b)+(travel+recoil)*phase(c,d)
    dx,dy = shadow
    return dict(paper='#EFECE6', window=box, shadow=(l+dx,t+dy,r+dx,h+dy),
                grid=tuple(((i,0),(i,720)) for i in range(0,1280,40))+
                     tuple(((0,i),(1280,i)) for i in range(0,720,40)),
                ruler=((x,h),(x,t),(x+r-l,t)),
                ticks=tuple(((x,y),(x+(8 if y%40==0 else 4),y))
                            for y in range(int(t),int(h),10)),
                glint=x+(r-l)*phase(c,d))


def moire(f, p, *, periods, speed, angle=5.2, paper=None, exclude=(), aligned=False):
    """Coverage of the two straight plates, 2x2 subpixel integration."""
    if aligned or quiet(f) or not (635<=f<674 or 1431<=f<=1529 or
            1837<=f<=1879 or 1940<=f<=2044 or 4010<=f<=4429 or
            4972<=f<=5093 or 5968<=f<=5996 or 7627<=f<=7726):
        return (0,0)
    if 5968<=f<=5996 and paper is None:
        raise ValueError('S7 必须传纸面遮罩')
    if min(periods)<=0 or len(periods)!=2:
        raise ValueError('periods')
    out = [0.,0.]
    for dx in (-.25,.25):
        for dy in (-.25,.25):
            x,y = p[0]+dx,p[1]+dy
            if (paper and paper((x,y))) or any(m((x,y)) for m in exclude):
                continue
            for i,period in enumerate(periods):
                drag = progress(f,7664,7680) if i and 7627<=f<=7726 else 0
                if x < drag*1280 or y < drag*720:
                    continue
                a = radians(angle*i)
                z = (x-drag*1280)*cos(a)+(y-drag*720)*sin(a)
                if (z+i*step(f)*speed)%period < .44*period:
                    out[i] += .25
    return tuple(out)


def plate(f,p,mask,*,ink,pattern,pitch,shift=(0,0),exclude=(),tip=False):
    """W3 limited to local foreground. Return ink at point or None."""
    if quiet(f) or any(m(p) for m in exclude):
        return None
    if ink not in ('indigo','gold','purple','blue','orange','paper'):
        raise ValueError('语义色')
    if ink=='orange' and not 8627<=f<=8710:
        raise ValueError('朱橙越窗')
    if ink=='blue' and not (tip and 2626<=f<=2629):
        raise ValueError('蓝尖越窗')
    if pitch<=0 or hypot(*shift)>2:
        raise ValueError('错版或节距')
    x,y = p[0]-shift[0],p[1]-shift[1]
    if not mask((x,y)):
        return None
    u,v = x/pitch,y/pitch
    shapes = {'solid':True, 'dots':hypot(u%1-.5,v%1-.5)<=.25,
              'hatch':(u-y/pitch)%1 < (.60 if 4430<=f<=4554 else .5),
              'check':(floor(u)+floor(v))%2==0}
    return ink if shapes[pattern] else None


def blend(a,b,mode):
    if mode not in ('multiply','screen') or len(a)!=3 or len(b)!=3:
        raise ValueError('RGB / blend')
    return tuple(round(x*y/255 if mode=='multiply' else 255-(255-x)*(255-y)/255)
                 for x,y in zip(a,b))


def fold(f,box,*,depth):
    """W6 folded paper quads, depth order and hard shadow polygons."""
    frame(f)
    l,t,r,b = box
    if depth<=0 or r<=l or b<=t:
        raise ValueError('折带尺寸')
    if 5058<=f<=5099:
        idx,local = divmod(f-5058,6)
        motif = ('错词','翘发','花瓣','蘑菇','肉垫','小钩','纯白')[idx]
        stock = ('深靛打孔','琥珀金网点','暖灰细格','牛皮雕版','浅紫斜纹','靛蓝暗纹','暖纸白')[idx]
        a = step(f,f-local)*1.5707963267948966
        x,z = r-(r-l)*cos(a),depth*sin(a)
        return dict(index=idx+1,motif=motif,stock=stock,
                    quad=((r,t),(x,t-z),(x,b-z),(r,b)),
                    shadow=((r,t),(x,t+z),(x,b+z),(r,b)))
    if 5100<=f<=5112:
        return dict(blank=True)
    if 5891<=f<=5996:
        a,b = ((5891,5928) if f<5929 else (5929,5967) if f<5968 else (5968,5972))
        return dict(stage=1+(f>=5929)+(f>=5968),fraction=progress(f,a,b),
                    chassis=f>=5968,release=f>=5973)
    if 6102<=f<=6220:
        mid=(l+r)/2
        return dict(rims=(((l,t),(mid,t)),((mid,t),(r,t))))
    if 4972<=f<=5057:
        return dict(curl=depth*progress(f,5015,5057))
    if not (4113<=f<=4429 or 5682<=f<=5798):
        return None
    start = 4113 if f<5000 else 5682
    amount = min(1,step(f,start)/max(1,step(4142 if f<5000 else 5720,start)))
    x=(l+r)/2
    d=min(depth,(r-l)/2)*amount
    y=depth*amount
    knots=((l,0),(x+d,0),(x-d,y),(r,y))
    faces=[]
    for i,((u,h),(v,k)) in enumerate(zip(knots,knots[1:])):
        quad=((u,t+h),(v,t+k),(v,b+k),(u,b+h))
        faces.append(dict(quad=quad, uv=(i/3,(i+1)/3),layer='back' if i else 'front',
                          shadow=tuple((a,c+y) for a,c in quad)))
    return tuple(faces)


def profile(f, kind, box, mask, *, fill, dial, plaque=None):
    """mask((x,y)) tests integer alpha samples. fill/dial accept 12 fps ticks."""
    frame(f)
    windows={'roller':(1940,2044),'bellows':(2693,2898),'steak':(3200,3291),
             'palm':(3805,3906),'candidate':(4693,4765),'bucket':(6221,6559),
             'empty':(6221,6559),'touch':(7523,7626)}
    if kind not in windows or not windows[kind][0]<=f<=windows[kind][1]:
        raise ValueError('剖面禁区')
    l,t,r,b=box
    w,h=r-l,b-t
    if min(w,h)<=0 or (kind in ('palm','steak') and w*h<.35*1280*720):
        raise ValueError('剖面尺寸')
    if plaque:
        x,y,u,v=plaque
        if (kind in ('empty','touch') or not l<=x<u<=r or not t<=y<v<=b or v-y<16
                or not all(mask((i,j)) for i in range(x,u) for j in range(y,v))):
            raise ValueError('铭牌必须完整且水平')
    def clip(p):
        return inside(p,box) and mask(p) and not (plaque and inside(p,plaque))
    if kind=='empty':
        return dict(clip=clip,baseline=((l,b),(r,b)),dash=(10,7))
    tick=step(f,windows[kind][0])
    if kind=='palm':
        level=min(1,tick/12)
    elif kind=='touch':
        level=min(1,max(0,step(f,7541)/13))
    elif kind=='bucket':
        level=1
    else:
        level=fill(tick)
    if not 0<=level<=1:
        raise ValueError('液位')
    if kind=='touch':
        pipes=tuple(((l+.5*w,b),(l+.5*w,b-h*.5*level),
                     (l+w*(.5+(i/6-.5)*level),b-h*level)) for i in range(1,6))
        return dict(clip=clip,pipes=pipes)
    pipes=tuple(((l+.5*w,b),(l+.5*w,t+.5*h),
                 (l+w*i/6,t+h*(1-level)*.5)) for i in range(1,6))
    a=radians(dial(tick))
    x,y=l+.5*w,t+.4*h
    radius=.2*min(w,h)
    readings={}
    if kind=='palm':
        readings=dict(temperature=round(-185.85+222.65*level,2),
                      lock=f>=3836,readout=f<3850)
        if f>=3850 and plaque:
            raise ValueError('A-04 已收')
    return dict(clip=clip,plaque=plaque,pipes=pipes,**readings,
                liquid=(l+.1*w,t+h*(.9-.8*level),l+.3*w,t+.9*h),
                ticks=tuple(((l+.1*w,t+h*(.1+i*.08)),(l+.15*w,t+h*(.1+i*.08)))
                            for i in range(11)),
                needle=((x,y),(x+radius*cos(a),y+radius*sin(a))))


def fold_sample(run,faces,box,p,*,occluder=None):
    """Invert the piecewise affine texture map, checking frontmost face first."""
    l,t,r,b=box
    for face in faces:
        (x,y),(u,v),_,(_,bottom)=face['quad']
        if u==x:
            continue
        a=(p[0]-x)/(u-x)
        h=(p[1]-y-a*(v-y))/(bottom-y)
        if 0<=a<=1 and 0<=h<=1:
            if face['layer']=='back' and occluder and occluder(p):
                return 0
            i,j=face['uv']
            return run.sample((l+(r-l)*(i+a*(j-i)),t+(b-t)*h))
    return 0


def clip_lines(segments,mask,spacing=1):
    """Split line segments at alpha sample transitions. Keep the final hard clip."""
    from math import ceil
    if spacing<=0:
        raise ValueError('spacing')
    fragments=[]
    for (x,y),(u,v) in segments:
        n=max(1,ceil(hypot(u-x,v-y)/spacing))
        start=None
        for i in range(n+1):
            p=x+i*(u-x)/n,y+i*(v-y)/n
            if mask(p):
                if start is None:
                    start=p
                end=p
            elif start is not None:
                fragments.append((start,end))
                start=None
        if start is not None:
            fragments.append((start,end))
    return tuple(fragments)


def bluepoint(f,p,tip_mask,*,exclude=()):
    """Single swatch for both the type tips and the cat tip masks."""
    if not 2626<=frame(f)<=2692 or not tip_mask(p) or any(m(p) for m in exclude):
        return None
    return '#4A7BD0' if f<=2629 else '#9B51E0'


def fade(weight,*,side,dark=False,protected=False):
    if not 0<=weight<=1 or side not in ('left','right'):
        raise ValueError('次窗混合')
    if protected:
        return 0.
    if side=='left':
        return min(.30,weight)
    return weight*(.44 if dark else 1)


def relief(p,height,offset):
    """Signed directional plate-height difference in registered coordinates."""
    x,y=p[0]-offset[0],p[1]-offset[1]
    return height((x-1,y-1))-height((x+1,y+1))
