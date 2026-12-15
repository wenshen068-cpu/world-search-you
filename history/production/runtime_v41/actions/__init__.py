"""R1.1 无字动作数据。所有未定几何仅为可替换的灰模参数。"""
from math import cos, sin, pi, dist, isfinite
from production.art_code_v4_1.TOM import tom

SHOTS = (("III-e",2777,2831), ("III-f",2832,2898),
         ("VI-S4",5594,5681), ("VI-S5",5682,5798), ("VI-S6",5799,5890),
         ("VI-S7",5891,5996), ("VI-S8",5997,6101), ("VI-S9",6102,6220),
         ("IX-1e",8567,8620), ("IX-1f",8621,8710))
PAW = (340,480)


def ease(f, a, b):
    t = max(0, min(1, (f-a)/(b-a)))
    return t*t*(3-2*t)


def mix(p, q, t):
    return tuple(x+(y-x)*t for x,y in zip(p,q))


def add(p, q):
    return tuple(x+y for x,y in zip(p,q))


def capture(frame, observed_xy, contact=None):
    """只接收外部终幅测量，不从动画预测值回填。"""
    if type(frame) is not int or frame != 5890:
        raise ValueError("VI-S6 F5890 only")
    return tom.Glass(observed_xy, contact)


def _reverse(f):
    x = 343 - 2*(f>=2826) - (f>=2828)
    t = ease(f,2817,2825)
    return add(mix((408,480), (x,480), t),(0,24*t*(1-t)))


def _cat(f):
    t = max(0,min(1,(f-2785)/19))
    paw = mix((250,390),(240,366),ease(f,2804,2806))
    paw = mix(paw, PAW, ease(f,2806,2809))
    tail = 2858<=f<=2863 or 2870<=f<=2875
    return dict(arrow=mix((830,340),_reverse(f),ease(f,2785,2804)),
                tilt_deg=(3,-3,2,0)[f-2814] if 2814<=f<=2817 else 0,
                paw=paw if f>=2805 else None,
                impact_px=(3,-2,1,0)[f-2810] if 2810<=f<=2813 else 0,
                tail_dy=(2 if f%2==0 else -2) if tail else 0,
                valve=ease(f,2776,2785), mouth=f<2802,
                tag=(800+540*t,250-150*t-500*t*(1-t),540*t) if f<=2804 else None,
                pressure=ease(f,2828,2831), flat=f>=2835,
                clear=min(4,max(0,(f-2835)*12//30))/4,
                rim=ease(f,2895,2898))


def _chase(f):
    # F5822 爪尖原点。第二拍分段共用时参，保持相对间隙单调。
    if f<=5822:
        return (22-90*ease(f,5804,5822),0), (90-90*ease(f,5807,5822),0)
    keys = ((5822,(-68,0),(0,0)),(5824,(-62,8),(0,0)),
            (5836,(-26,56),(6,32)),(5848,(16,112),(16,88)))
    for (a,p,q),(b,r,s) in zip(keys,keys[1:]):
        if f<=b:
            t = (f-a)/(b-a)
            return mix(p,r,t), mix(q,s,t)
    # 先沿爪尖左侧四分之一圆，再保持在侧面上冲。
    theta = pi/2*ease(f,5848,5858)
    paw = mix((16,88),(32,80),ease(f,5848,5858))
    paw = mix(paw,(32,-148),ease(f,5858,5879))
    radius = 24-17*ease(f,5858,5878)-2*ease(f,5878,5879)
    return add(paw,(-radius*sin(theta),radius*cos(theta))), paw


def _paper(f,w,glass):
    rest = (340-w,480)
    if f<5799:
        join = ease(f,5593,5616)
        arrow = mix((830,340),PAW,ease(f,5616,5632))
        arrow = mix(arrow,rest,ease(f,5636,5660))
        twitch = 2*(ease(f,5752,5757)-ease(f,5757,5763))
        zoom = ease(f,5776,5798)
        paw = mix((250,345),PAW,ease(f,5720,5752))
        return dict(arrow=mix(add(arrow,(twitch,0)),(272,480),zoom),
                    paw=paw if f>=5682 else None, cross=PAW, windows=join*(1-zoom),
                    clamp=join*(1-ease(f,5681,5720)), fold=ease(f,5681,5720)*(1-zoom),
                    hand=ease(f,5720,5752)*(1-zoom), zoom=zoom)
    origin = (250,480)
    a,p = _chase(f)
    arrow,paw = add(origin,a),add(origin,p)
    if f>=5891:
        pull = (ease(f,5891,5901)+ease(f,5928,5939)+ease(f,5967,5972))/3
        wobble = 16*(ease(f,5901,5913)-ease(f,5913,5928))
        slide = 24*(ease(f,5939,5951)-ease(f,5951,5967))
        arrow = add(mix(arrow,rest,pull),(wobble+slide,0))
        paw = add(arrow,(5,0))
        if f>=5973:
            spring = (0.30,0.75,1.07,1.12,1.04,0.98,0.99,1)[min(f-5973,7)]
            paw = mix(paw,PAW,spring)
    else:
        pull = 0
    shift = (paw[0]-282,paw[1]-332)
    return dict(arrow=arrow,paw=paw,gap=dist(arrow,paw),paper_delta=shift,
                stain=add(glass.xy,shift) if glass.xy is not None else None,
                sample_due=f==5890, foot=(282,332) if f<=5890 else None,
                inverted=5879<=f<=5890, pullback=pull, legs=f>=5929,
                table_deg=4.5, clamp=f>=5968, taut=5968<=f<=5972,
                release=f==5973, probe=tuple(add(origin,_chase(k)[0]) for k in range(5799,min(f,5890)+1)))


def _difference(f,w):
    start = (340-w,480)
    short = tuple(_reverse(k) for k in range(2818, min(2832,2819+f-6071)))
    long = mix(PAW,(1050,162),ease(f,6043,6094))
    box = ease(f,6101,6136)
    split = ease(f,6156,6186)
    bucket = ease(f,6186,6213)
    # 12 fps 阻尼推力采样，箭尖固定，规脚自身压缩。
    push = (0,3,0,2,0,0)[(f-6137)*12//30] if 6137<=f<=6151 else 0
    ruler = ease(f,6127,6136)-ease(f,6151,6156)
    # 两半沿共享斜边分离，去斜、开顶、延底，保留同宽同高。
    halves = []
    for side in (-1,1):
        cx = 695+side*(177.5+65*split)
        def corner(dx,dy):
            x = cx+dx
            return (x,321+dy+(x-695)*0.06*(1-split))
        halves.append((corner(-177.5,-159),corner(177.5,-159),
                       corner(177.5,159+100*bucket),corner(-177.5,159+100*bucket)))
    return dict(arrow=mix(start,(340,400),ease(f,6136,6139)) if f<6018 or 6137<=f<=6156 else None,
                cross=PAW if f<=6007 else None, table=f<6018,
                paw=PAW if f<6044 else None, hand=f<6070, probe=(),
                short=short, short_path=tuple(_reverse(k) for k in range(2818,2832)) if f>=6044 else (), long=(PAW,long) if f>=6044 else (),
                bottom_cue=6095<=f<=6136, box_open=box, skew=0.06*(1-split), ruler=ruler,
                brace=6139<=f<=6151, compression_px=push, split=split,
                names_cue=6160<=f<=6185, streak=6168<=f<=6210,
                centers=((517.5-65*split,321),(872.5+65*split,321)),
                halves=tuple(halves) if f>=6157 else (), bucket_depth_px=100*bucket, lid=1-bucket, dashed=(False,True))


def _tomato(f,glass):
    plate = tom.paper_at(f)
    shake = 4*(ease(f,8653,8657)-ease(f,8657,8660))
    jitter = (-1)**((f-8583)*12//30) if 8583<=f<=8605 else 0
    # 把 TOM 局部原点平移到终幅。塌皮后保留同一次按压的终点。
    base = (150+30*ease(f,8582,8605)+shake,390+jitter)
    anchor = (433,484)
    end = (1100,125)
    arrow = add(base,plate.mark) if f<8627 else mix(anchor,end,ease(f,8636,8652))
    ruler = ease(f,8668,8671)-ease(f,8674,8682)
    if f>=8672:
        arrow = mix(end,(1180,125),ease(f,8671,8674))
        arrow = mix(arrow,(1270,125),ease(f,8674,8682))
    arrow = mix(arrow,(640,360),ease(f,8694,8710))
    pending = tuple(k for k,v in (("screen_xy",glass.xy),("contact_frame",glass.contact)) if v is None)
    seed = None if pending else glass.position(f)
    return dict(arrow=arrow, plate=plate.name if plate else None,
                plate_origin=base if plate else None, table_dx=shake,
                tension=8606<=f<=8626, wet=8621<=f<=8626,
                burst=f==8627, held=f<8653, blank_under_tip=8627<=f<=8636,
                selection_skew=0.04, selection=(anchor,arrow if f<8653 else end) if 8637<=f<8688 else None,
                ruler=ruler, ruler_x=1270-90*ruler, cancel=f==8688, seed=seed, pending=pending,
                cue=tom.CUES.get(f), withdrawal=ease(f,8694,8710))


def sample(frame, *, glass=None, paw_width=None):
    """全局零基 F，返回独立字典。arrow 在 III 为箭尾配准点，其余为箭尖。"""
    if type(frame) is not int:
        raise TypeError("integer F")
    w = 68 if paw_width is None else paw_width
    if type(w) not in (int,float) or not isfinite(w) or w<=0:
        raise ValueError("paw_width")
    glass = tom.Glass() if glass is None else glass
    for name,start,end in SHOTS:
        if start<=frame<=end:
            if frame<5594:
                state = _cat(frame)
            elif frame<5997:
                state = _paper(frame,w,glass)
            elif frame<8567:
                state = _difference(frame,w)
            else:
                state = _tomato(frame,glass)
            return dict(frame=frame,shot=name,**state)
    raise ValueError("outside action ranges")



