from study import *
import inspect
# Extract only the existing foreground dog, pointer, lyrics. Do not bind to the live R2 work.
src=inspect.getsource(sc.last)
ns=dict(vars(sc))
exec('def present(b,f):\n'+src[src.index('    if f<8348:'):],ns)
P=ns['present']
def key(f):return (8414-f+29)//30 if f<8414 else 0
ink='#222337';violet='#684589';brass='#ad7627'
def timing(b,f):
    d=ImageDraw.Draw(b);t=(min(f,8414)-8264)/150
    def label(x,y,text,size,color):
        d.text((x,y),text,font=sc.font(size),anchor='mm',fill=color)
    label(646,57,'ARCHIVE  09/09',19,violet)
    label(646,96,'03:12:'+str(44-key(f)),36,ink if f<8414 else violet)
    label(995,57,'LAST_SEEN',19,violet)
    label(995,96,'03:12:44',36,ink)
    a=757;e=884
    for j in range(26):
        x=round(a+(e-a)*j/25);l=10 if j%5==0 else 5
        d.line((x,96-l,x,96+l),fill=violet if j/25<=t else '#aba6a5',width=2)
    x=round(a+(e-a)*t)
    d.polygon([(x-5,75),(x+5,75),(x,82)],violet)
    d.line((x,84,x,109),fill=violet,width=3)
    if f>=8414:
        d.line((911,119,1079,119),fill=violet,width=3)
        d.line((995,122,995,162),fill=violet,width=1)
    d.line((528,40,528,117),fill=ink,width=2)
    d.line((528,40,541,40),fill=ink,width=2)
    d.line((528,117,541,117),fill=ink,width=2)
# Use the paper of F0000 throughout and let the existing boot instrument develop on it.
grid.paste(plain.crop((0,0,1280,149)),(0,0))
grid.paste(grid.crop((728,432,876,476)),(1035,174))
def stage(f,v):
    b=plain.copy()
    k=min(1,max(0,(f-8379)/16))
    b=Image.blend(b,grid,.23+.77*k)
    # Archive window is the sole lower edge of a bust cut. Corners open when the subject leaves.
    if f<8379:
        d=ImageDraw.Draw(b)
        p=max(0,min(1,(f-8360)/18))
        x0=555-round(55*p);x1=1207+round(30*p);y0=168-round(14*p);y1=658+round(37*p)
        if p==0:
            b.paste(Image.blend(b.crop((x0,y0,x1,y1)),Image.new('RGB',(x1-x0,y1-y0),'#fffaf3'),.48),(x0,y0))
        else:
            b.paste(Image.blend(b.crop((x0,y0,x1,y1)),Image.new('RGB',(x1-x0,y1-y0),'#fffaf3'),.48*(1-p)),(x0,y0))
        d.rectangle((x0,y0,x1,y1),outline='#a39a9c')
        for a,dx in [(x0,1),(x1,-1)]:
            for h,dy in [(y0,1),(y1,-1)]:
                d.line((a,h+dy*25,a,h,a+dx*25,h),ink,3)
        for j in range(24):
            y=y0+41+j*17
            d.line((x1-14,y,x1-(27 if j%5==0 else 20),y),fill='#9d9594')
        d.text((x0+21,y0+23),'PLAYBACK  /  0009',anchor='lm',font=sc.font(16),fill=violet)
    if v=='B' and f>=8396:
        n=min(6,(f-8396)//3+1)
        edge=[527,582,636,694,745,803][n-1]
        cropink(b,intro[73],(479,301,edge,381))
        ImageDraw.Draw(b).line((481,394,edge,394),fill='#928499')
    if f>=8414:
        p=paper(73)
        b.paste(p.crop((808,150,1175,432)),(808,150))
    timing(b,f)
    return b.convert('RGBA')
def render(f,v):
    b=stage(f,v);z=sc.clear()
    if f<8379:
        actor=sc.clear()
        sc.support['dog'](actor,f)
        sc.put(z,actor.resize((960,540),sc.L),297,180)
        z.paste((0,0,0,0),(0,658,1280,720))
    sc.memory(b,z,f,9,(958,337),(995,342),60)
    P(b,f)
    rgb=np.maximum(np.asarray(b.convert('RGB')),np.uint8([12,10,24]))
    return Image.fromarray(rgb)
if __name__=='__main__':
    for f in [8334,8379,8402,8414,8426]:
        render(f,'B').save(HERE/f'look{f}.png')