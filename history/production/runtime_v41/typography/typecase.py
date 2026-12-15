"""W4/W5. Vector centre lines, round joins, local boolean ink queries."""
from dataclasses import dataclass
from hashlib import blake2s
from math import hypot


def frame(f):
    if type(f) is not int or not 0 <= f <= 8856:
        raise ValueError("正片 F0000–8856")
    return f


def progress(f, a, b):
    return max(0, min(1, (frame(f)-a)/(b-a)))


def inside(p, box):
    x, y = p
    l, t, r, b = box
    return l <= x < r and t <= y < b


def path(char):
    # Paired decimal coordinates, separate pen strokes by spaces.
    alphabet = dict(zip("ABCDEFGHIJKLMNOPQRSTUVWXYZ", (
        "083068 1555", "080050616354046465675808", "601001071868",
        "08004062664808", "60000868 0353", "600008 0353",
        "601001071858676434", "0008 6068 0464", "0060 3038 0868",
        "6067581807", "0008 600468", "000868", "0800346068", "08006860",
        "100107185867615010", "08005061635404", "100107185867615010 4468",
        "08005061635404 3468", "60100103145465675808", "0060 3038",
        "000718586760", "003860", "0018345860", "0068 0860", "003460 3438",
        "00600868")))
    alphabet.update(zip("0123456789", (
        alphabet['O']+" 0761", "023038 1868", "01105061630868", "0060345465675808",
        "5058 400565", "6000035364675808", "50100207185867655404", "006028",
        "100103145463615010 1405071858676554", "5808 586761501001031464")))
    alphabet.update({'°':'1020211110', '⌘':'2226464222 2202002022 4240606242 4666684846 2628080626', '↵':'616515 321538', '>':'106418', ' ': '', '_':'0868', '-':'0464', '/':'0860', '.':'3838',
                     ':':'3232 3636', ';':'3232 3628', '?':'01105061633435 3838',
                     '(':'50222658', ')':'10424618', '^':'033063', '⇧':'0330634348282303',
                     "'":'3032', '#':'2028 5058 0262 0565', '[':'50101858', ']':'10505818',
                     'r':'0308 051343', 'g':'63531304165663 665818',
                     'o':'130407185867645313', 'n':'0803 0413536468',
                     'a':'13536468 6505071858', 'e':'056554431304071858',
                     'i':'3131 3338', 'l':'3038', 't':'303758 0353', 'h':'0008 0413536468',
                     'd':'6068 641304071858', 'w':'0318355863', 'u':'030718586763',
                     'c':'631304071868', 's':'631304055566675808', 'f':'182150 0353',
                     'm':'0803133438 34536368', 'x':'0368 0863'})
    code = alphabet[char]
    return tuple(tuple((int(s[i]), int(s[i+1])) for i in range(0,len(s),2))
                 for s in code.split())


def distance(p, a, b):
    x, y = p[0]-a[0], p[1]-a[1]
    u, v = b[0]-a[0], b[1]-a[1]
    t = max(0, min(1, (x*u+y*v)/(u*u+v*v or 1)))
    return hypot(x-u*t, y-v*t)


@dataclass(frozen=True)
class Glyph:
    char: str
    strokes: tuple
    radius: float
    cuts: tuple = ()
    # (source square, displacement), always clipped to the ink
    chips: tuple = ()

    def base(self, p):
        return any(distance(p,a,b) <= self.radius for line in self.strokes
                   for a,b in zip(line,line[1:]))

    def hit(self, p):
        if self.base(p) and (not any(inside(p,c) for c in self.cuts) or
                             any(distance(p,a,b) <= .45*self.radius for line in self.strokes
                                 for a,b in zip(line,line[1:]))):
            return True
        for box,(dx,dy) in self.chips:
            q = p[0]-dx,p[1]-dy
            if inside(q,box) and self.base(q):
                return True
        return False


@dataclass(frozen=True)
class Run:
    text: str
    glyphs: tuple
    layer: str
    level: int
    subdued: bool = False

    def sample(self, p, *, invert=None, exclude=()):
        """0 transparent, 1 ink, -1 reversed ink. Masks are screen point predicates."""
        if any(mask(p) for mask in exclude):
            return 0
        if not any(g.hit(p) for g in self.glyphs):
            return 0
        return -1 if invert and invert(p) else 1


def archive(f):
    frame(f)
    for i,(start,end,title,level) in enumerate((
            (555,630,'world.execute(me);',1), (1880,1935,'EGGPLANT',2),
            (3055,3108,'STEAK',2), (3650,3698,'FLOWER',3),
            (5210,5258,'LO-O-OVE',3), (5382,5477,'LAST_SEEN',4),
            (6560,6630,'BUCKET',4), (7780,7827,'(^⇧M)',4),
            (8320,8355,'PUPPY',5)),1):
        if start <= f <= end:
            return f'ARCHIVE_PLAYBACK // {i:04} // {title}',level,i
    return None


def reveal(f):
    frame(f)
    if not 5382 <= f <= 5479:
        return ()
    if f == 5400:
        return ('12.14 23:59:59','12.15 00:00:00')
    if 5410 <= f <= 5471:
        return ('Argon','LAST_SEEN // 03:12:44') + (('EVERYWHERE',) if f >= 5455 else ())
    return ()


def _bite(g, level, seed, closing, episode):
    if not level or not g.strokes:
        return g
    digest = blake2s(seed.encode()).digest()
    r = g.radius
    size = .42*r
    cuts, chips = [], []
    edges = [(a,b) for line in g.strokes for a,b in zip(line,line[1:]) if a != b]
    if not edges:
        return g
    for j in range(level):
        a,b = edges[(digest[0]+j)%len(edges)]
        u,v = b[0]-a[0], b[1]-a[1]
        length = hypot(u,v)
        side = 1 if v+u >= 0 else -1
        nx,ny = side*v/length,-side*u/length
        t = .15+.7*digest[j+1]/255
        # Keep the central stroke intact even at Lv.5.
        x,y = a[0]+u*t+nx*r*.8, a[1]+v*t+ny*r*.8
        for k in range(1+j//2):
            cx,cy = x+k*size*u/length,y+k*size*v/length
            box = cx-size/2,cy-size/2,cx+size/2,cy+size/2
            cuts.append(box)
            shift = size*(1+episode/10)*(1-closing)
            chips.append((box,(shift,-shift) if episode==3 else (nx*shift,ny*shift)))
    return Glyph(g.char,g.strokes,r,tuple(cuts),tuple(chips))


def layout(f, text, box, *, role='live', layer=None, vertical=False,
           seed=0, level=None, avoid=(), fine=False, offsets=None, scales=None):
    """Fit geometric strokes to a supplied frame. Only whitelisted roles may wear."""
    frame(f)
    if 5382 <= f <= 5479 and text in ('Argon','LAST_SEEN // 03:12:44'):
        if role not in ('live','name') or layer not in (None,'paper'):
            raise ValueError('揭名仅纸层主字')
        role,layer = 'name','paper'
    if text.startswith('ARCHIVE_PLAYBACK //') and role != 'archive':
        raise ValueError('回放标必须走 archive')
    if role == 'archive':
        tag = archive(f)
        if not tag or text != tag[0]:
            raise ValueError('回放标')
        if tag[2] in (1,6,9) and (offsets is not None or scales is not None):
            raise ValueError('硬切固定字模不接受逐字位移或缩放')
        expected = 'paper' if tag[2] <= 2 else 'glass'
        if layer is not None and layer != expected:
            raise ValueError('回放标层位不符')
        layer = expected
    elif layer is None:
        layer = 'glass'
    l,t,r,b = box
    if not text or r <= l or b <= t or role not in (
            'live','log','archive','record','merge','headline','name','micro','ui','ruler'):
        raise ValueError('layout')
    upper = text.upper()
    if any(code in upper for code in ('4N','4A','4H','4C')):
        if not 4780<=f<=4795 or ('HISTORY' in upper and f>4789):
            raise ValueError('旧代号越窗')
    if 'PRIOR //' in upper and role!='log':
        raise ValueError('日志前缀')
    if (r-l if vertical else b-t) < 16:
        raise ValueError('可读字级 ≥16 px')
    if role == 'log':
        if t < 636 or b > 663:
            raise ValueError('日志越界')
    elif b > 636 and t < 663:
        raise ValueError('日志专带')
    if (fine or 2814<=f<=2898 or 7592<=f<=7626) and role == 'headline':
        raise ValueError('请改用微表头')
    if 5799 <= f <= 5890 and (text != 'SEARCHING FOR' or layer != 'glass'):
        raise ValueError('S6 仅玻璃字脚')
    # R1.2: the character-only star hold does not remove the frame index.
    if 629 <= f <= 634:
        tag_hold = f <= 630 and role == 'archive'
        clock = text == '03:12:44' and role == 'live' and layer == 'glass'
        if not (tag_hold or clock):
            raise ValueError('仅保留指定角标与停表')
    if (5100 <= f <= 5112 or 8356 <= f <= 8359 or
            any(end < f <= end+4 for end in (1935,3108,3698,5258,6630,7827))):
        raise ValueError('净场')
    if text == 'EVERYWHERE' and not 5455 <= f <= 5471:
        raise ValueError('扩词越窗')
    if 'argon' in text.lower() and f < 5410:
        raise ValueError('提前揭名')
    if 5382 <= f <= 5479 and role != 'archive' and text not in reveal(f):
        raise ValueError('揭名窗')
    if role == 'name' and text not in reveal(f):
        raise ValueError('揭名窗')
    wear = episode = 0
    if role == 'archive':
        _,wear,episode = tag
    elif role == 'record':
        if not (4850 <= f <= 4879 and text == 'finishReason: RECITATION'
                or 5113 <= f <= 5167 and text in ('LO-O-OVE','RECITATION')):
            raise ValueError('旧记录')
        wear = level if level is not None else 1
        if type(wear) is not int or not 1 <= wear <= 5:
            raise ValueError('Lv.1–5')
    elif role == 'merge':
        if not 6635 <= f <= 7012 or text != ('PIECES' if f < 6869 else 'EVOLVED'):
            raise ValueError('合拢时窗')
        if 6675 <= f < 6869:
            wear = min(5,1+(f-6675)*12//30//2)
    if level is not None and (role != 'record' or level != wear):
        raise ValueError('禁止手动覆盖磨损')
    width,height = (b-t,r-l) if vertical else (r-l,b-t)
    pitch = width/len(text)
    radius = min(height/11,pitch/10)
    glyphs = []
    for i,c in enumerate(text):
        dx,dy = offsets[i] if offsets else (0,0)
        sy = scales[i] if scales else 1
        def point(x,y):
            a = (i+.5)*pitch+(x-3)*(pitch-4*radius)/6+dx
            h = height/2+(y-4)*(height-3*radius)*sy/10+dy
            return (r-h,t+a) if vertical else (l+a,t+h)
        lines = tuple(tuple(point(x,y) for x,y in line) for line in path(c))
        g = _bite(Glyph(c,lines,1 if c in '⇧⌘↵' else radius),wear,f'{seed}/{i}/{c}',
                  min(1,max(0,(f-6857)*12//30/5)),episode)
        if role=='log' and any(not 636+g.radius<=y<=663-g.radius for line in lines for _,y in line):
            raise ValueError('日志越界')
        for left,top,right,bottom in (*avoid,(0,636,1280,663)) if role!='log' else avoid:
            pad = g.radius*2 if wear else g.radius
            for line in lines:
                xs,ys = zip(*line)
                if min(xs)-pad < right and max(xs)+pad > left and min(ys)-pad < bottom and max(ys)+pad > top:
                    raise ValueError('保护区相交')
        glyphs.append(g)
    return Run(text,tuple(glyphs),layer,wear,
               (role=='merge' and 6895<=f<=6960) or
               (episode==6) or
               (role=='name' and f>=5455 and text!='EVERYWHERE') or
               (role=='record' and f>=5113))
