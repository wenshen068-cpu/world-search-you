"""Shot-specific W4/W5 selectors. No implicit asset or font lookup."""
from .typecase import Run, archive, frame, layout, progress, reveal
from .materials import step


def slots(f,box,*,avoid=()):
    """Supply the same full expansion rectangle to V-f and VI-S1."""
    frame(f)
    if not (4910<=f<=4971 or 5321<=f<=5364):
        return ()
    l,t,r,b=box
    pitch=(r-l)/12
    love=f>=5321
    stretch=1 if love else progress(f,4926,4955)
    gap=0 if love else (1-progress(f,4910,4921))*.5
    starts=[0,1+gap,2+2*gap+7*stretch,3+3*gap+7*stretch,4+4*gap+7*stretch]
    if not love:
        starts[-1] -= 3*progress(f,4922,4925)*(1-stretch)/pitch
    glyphs=[]
    def add(c,slot,dy=0,scale=1):
        x=l+pitch*slot
        glyphs.extend(layout(f,c,(x,t+dy,x+pitch,b+dy),avoid=avoid,scales=(scale,)).glyphs)
    for index,c in enumerate('DOPE?'):
        scale=1
        if love and index in (0,2):
            start,end,new=(5321,5330,'L') if index==0 else (5331,5342,'V')
            phase=0 if f<start else 3 if f>=end else min(2,step(f,start))
            scale=(1,.5,.5,1)[phase]
            if phase>=2:
                c=new
        if index==4 and love and f<5343:
            continue
        dy=-(b-t)*(1-progress(f,5343,5352)) if love and index==4 else 0
        add(c,starts[index],dy,scale)
        if index==1 and (not love or f<=5330):
            n=int(7*(progress(f,5321,5330) if love else stretch))
            for i,s in enumerate('-o-o-o-'[:n]):
                add(s,i+2)
    return (Run(''.join(g.char for g in glyphs),tuple(glyphs),'glass',0),)


def cues(f, boxes, *, avoid=(), fine=False, seed=0):
    """Select named slots. Missing slots fail explicitly. Returns independent runs."""
    frame(f)
    out=[]
    def put(key,text,role='headline',**kw):
        if fine and role=='headline':
            key,role='micro','micro'
        out.append(layout(f,text,boxes[key],role=role,avoid=avoid,seed=seed,**kw))
    tag=archive(f)
    if tag:
        put('tag',tag[0],'archive')
    if 613<=f<=634 and 'stopwatch' in boxes:
        put('stopwatch','03:12:44','live')
    if 5410<=f<=5471:
        put('name','Argon','name',layer='paper')
        put('time','LAST_SEEN // 03:12:44','name',layer='paper')
        if f>=5455:
            put('title','EVERYWHERE',layer='behind_shoulder')
    elif 2045<=f<=2126:
        if fine:
            put('micro','SEARCHING','micro')
        else:
            l,t,r,b=boxes['title']
            fall=-b*(1-progress(f,2045,2056))+3*(f==2056)
            spread=1280*progress(f,2099,2126)
            put('title','SEARCHING',offsets=tuple((spread*(-1 if i<4 else 1),fall)
                                                 for i in range(9)))
    elif 2624<=f<=2692:
        if f>=2655:
            put('micro','BLUEPOINT','micro')
        else:
            put('title','BLUEPOINT')
    elif 4113<=f<=4142:
        put('title','SEARCHING',layer='fold')
    elif 4850<=f<=4879:
        put('record','finishReason: RECITATION','record',layer='paper')
    elif 4910<=f<=4971 or 5321<=f<=5364:
        return slots(f,boxes['slots'],avoid=avoid)
    elif 5682<=f<=5798:
        put('title','TRANSFORMING',layer='fold')
    elif 5799<=f<=5890:
        put('glass','SEARCHING FOR','live')
    elif 6635<=f<=7012:
        put('title','PIECES' if f<6869 else 'EVOLVED','merge')
    elif 7318<=f<=7420:
        text='PERFECT FLOWER FOR ME'
        key='micro' if fine else 'title'
        l,t,r,b=boxes[key]
        delta=(r-l)/len(text)*.05*(progress(f,7347,7370)-progress(f,7318,7338))
        put(key,text,offsets=tuple(((i-(len(text)-1)/2)*delta,0) for i in range(len(text))))
    elif 7743<=f<=7765:
        l,t,r,b=boxes['statement']
        if abs(r-l-512)>1e-6:
            raise ValueError('NO_CORRECTION 宽度 40%')
        dx=1280*progress(f,7762,7765)
        put('statement','NO_CORRECTION','live',offsets=((dx,0),)*13,
            scales=(progress(f,7742,7750),)*13)
    elif 7832<=f<=7914:
        put('micro',"I'm searching",'micro')
    return tuple(out)


