"""I-P1 V8 cut by exterior silhouette only. Global render(555..634, base)."""
from pathlib import Path
from functools import lru_cache
from math import *
import numpy as np
import cv2 as cv
from PIL import Image as I,ImageDraw as D
from dish.scene import archive, stamp, blank, put, xy, R, arr, Pen, spline, look, t, key
from disperse import memory
from pin import draw_pin

HERE=Path(__file__).resolve().parent
SRC=HERE.parents[3]/'review_director_brief03/refs/Argon_Style_01/I-P1_0001/I-P1_0001_turn_v08.png'
N,W,U,S=archive.N,archive.W,archive.U,archive.S
L=I.Resampling.LANCZOS

def trace(start,*segments):
    pts=[start]
    for seg in segments:
        if len(seg)==2:pts.append(seg)
        else:
            assert len(seg)==6
            pts.extend(map(tuple,spline([pts[-1]]+list(zip(seg[::2],seg[1::2])),38)[1:]))
    return arr(pts)
def matte(size,paths):
    s=5
    canvas=np.zeros((size[1]*s,size[0]*s),np.uint8)
    for ps in paths:
        cv.fillPoly(canvas,[np.rint((ps+.5)*s).astype('i')],255)
    return I.fromarray(cv.resize(canvas,size,interpolation=cv.INTER_AREA))
def outline():
    # One closed exterior over both shoulders, under-chin shadow and every
    # dark violet hair interior. The return edges only trace exposed tips.
    main=trace((773,168),(770,145,771,111,776,87),
        (803,104,854,125,881,138),(904,130,931,126,961,134),
        (980,135,987,141,996,142),(1030,132,1078,116,1099,106),
        (1103,144,1103,176,1097,203),(1102,209,1106,218,1107,223),
        (1182,224,1209,338,1133,365),(1124,368,1117,369,1114,369),
        (1119,414,1148,462,1218,453),(1288,437,1340,410,1400,440),
        (1447,464,1454,526,1407,542),(1396,545,1382,544,1376,533),
        (1391,543,1408,537,1417,515),(1437,457,1362,427,1302,445),
        (1270,451,1249,464,1226,468),(1301,463,1352,488,1368,543),
        (1388,606,1326,644,1289,660),(1361,651,1398,706,1469,685),
        (1438,712,1376,678,1341,674),(1424,744,1515,701,1493,648),
        (1479,614,1410,607,1408,644),(1407,653,1414,660,1421,662),
        (1392,660,1399,624,1427,611),(1470,585,1546,626,1536,692),
        (1534,717,1519,745,1501,762),(1459,851,1378,829,1321,798),
        (1268,773,1204,751,1170,798),(1147,837,1182,879,1220,884),
        (1194,890,1169,884,1145,868),(1215,950,1306,822,1249,822),
        (1235,820,1228,827,1224,838),(1225,812,1261,805,1276,830),
        (1303,877,1230,930,1138,921),(1084,924,1034,912,1006,891),
        (957,906,912,862,922,816),
        # The torso disappears behind the large curl. It sits behind the
        # articulated dark cloth below the native shoulder tattoo.
        (889,805,842,772,802,742),(807,727,814,715,818,701),
        (779,720,733,683,773,625),(794,594,807,589,823,573),
        (775,600,733,561,767,512),(782,488,792,478,790,466),
        (785,477,774,486,758,489),(784,477,780,458,776,451),
        (755,447,738,425,755,384),(730,395,711,366,717,331),
        (718,287,750,232,780,203),(774,205),(777,193),
        (765,197),(775,176),(760,176),(770,168),(773,168))
    # Detached tapered wisps are closed contours too. There are no internal
    # background tests, luminance thresholds, colour keys or erosion passes.
    fore=trace((795,192),(767,211,717,253,703,294),
        (693,325,702,341,718,350),(699,335,704,312,711,295),
        (730,248,780,219,795,192))
    curl=trace((936,147),(1006,118,1012,64,969,41),
        (943,23,896,33,897,57),(897,67,903,73,913,77),
        (884,77,883,47,907,31),(951,1,1019,30,1018,77),
        (1017,109,989,137,951,145),(936,147))
    return [main,fore,curl]
def rethread(b):
    # Old pin from V8 is gold on a lock with a dark left valley and two
    # separated groups of lavender streaks. Rejoin that lock along its grain.
    star=trace((938,270),(972,262),(987,222),(1003,264),(1034,278),
                (1001,290),(983,330),(969,288),(938,278))
    p=Pen((916,185,1047,372),4)
    p.im[:,:,:]=(21,1,53,255)
    # Continue tapered lines from above the old pin to their existing ends.
    for i,(x,x1,x2,x3) in enumerate([(968,977,975,970),(973,980,981,975),
               (978,985,986,979),(982,990,991,985),(986,994,995,991),
               (990,1000,1001,995),(995,1005,1007,1000),(998,1005,1009,1005)]):
        controls=[(x,221),(x1,255),(x2,289),(x3,328)]
        p.ink(controls,None,['8746ad','aa5cd9','8d4eb1','b369e2',
                   '9d52c7','ad68da','9452b4','9951ca'][i],2.25 if i in (0,7) else 3.1)
        if i<7:p.ink(controls,None,'b675e8',.88)
    for i in range(4):
        p.ink([(934+i*4,233),(936+i*4,256),(941+i*4,279),(953+i*4,309)],
              None,['ad68d6','8243a7','8550ad','68348f'][i],1.5)
        p.ink([(1018+i*4,249),(1022+i*4,269),(1026+i*4,288),(1027+i*4,304)],
              None,'b474ed',2)
    from PIL import ImageFilter
    texture=p.finish().filter(ImageFilter.GaussianBlur(.55))
    paths=matte((131,187),[star-xy(916,185)])
    mask=cv.GaussianBlur(np.asarray(paths),(9,9),1.8)
    b.paste(texture,(916,185),I.fromarray(mask))
@lru_cache(1)
def body():
    b=I.open(SRC).convert('RGBA')
    assert b.size==(1672,941)
    b.putalpha(matte(b.size,outline()))
    rethread(b)
    return b
if __name__=='__main__':
    a=body()
    a.save('V8_plate.png')
    b=I.new('RGBA',a.size,'#f4ebd9')
    put(b,a)
    b.crop((670,0,1550,941)).save('work_body.png')
    b.crop((912,195,1056,344)).resize((576,596)).save('work_hair.png')


INK='160336'; RIM='381151'; SKIN='ffe0bf'
SCALE=.662
OFFSET=xy(186,22)
ELBOW=xy(849,824)
def project(x):return arr(x)*SCALE+OFFSET
def gesture(f):
    settle=t(f,565,578)
    reach=t(f,578,604)
    back=t(f,604,610)
    bearing=-1.45*key(f,(555,0),(576,.51),(600,1),(612,.8))
    breath=R(bearing)
    # Support at the near shoulder. Head, shoulder and far curl lean about
    # the contact in a small arc, while the entire forearm has a planted pivot.
    origin=xy(893,720)
    def upper(pts):return (arr(pts)-origin)@breath+origin
    swing=R(4.4*(1-settle)-9.8*reach+.73*back)
    curl=R(-2.6*(1-settle)+6.2*t(f,582,600)-1.1*back)
    wrist=xy(657,746)
    def arm(pts):return (arr(pts)-ELBOW)@swing+ELBOW
    def palm(pts):return arm((arr(pts)-wrist)@R(1.6*reach)+wrist)
    def finger(pts):return palm((arr(pts)-xy(562,697))@curl+xy(562,697))
    def other(pts):
        lag=t(f,583,606)
        return palm((arr(pts)-xy(551,686))@R(4.8*lag-5.6*(1-settle))+xy(551,686))
    contact=finger((511,739))
    return bearing,upper,arm,palm,finger,other,project(contact)
def load_hand(p,f,links):
    bearing,upper,arm,palm,finger,other,tip=links
    reach=t(f,578,604)
    # Upper arm follows the shoulder contour, slack is taken up at the elbow.
    a,b,c,d=upper([(805,739),(838,717),(916,698),(966,700)])
    e=arm((855,879))
    p.ink([a,b,c,d,(934,766),(931,835),e,(789,886),(757,803),a],INK)
    p.ink([d,(936,727),(891,775),(884,830),(885,785),(938,729),d],'8539c5')
    p.ink([c,(883,714),(852,777),(845,812),(868,737),(877,715),c],'552079')
    # A loose dark sleeve. Its welt sits behind the wrist, but the outer silk
    # covers the heel of the palm near the opening. Keep the folds subordinate.
    def silk(ps,*style):p.ink(arm(ps),*style)
    silk([(640,758),(647,742),(667,730),(680,725),(723,746),(780,770),(825,774),
          (865,773),(901,773),(901,813),(898,881),(845,907),(773,881),
          (712,858),(664,831),(618,799),(621,783),(629,768),(640,758)],INK,'12002b',3.2)
    silk([(622,793),(627,772),(651,733),(679,727),(670,754),(645,781),(622,793)],'0e0125')
    silk([(642,754),(678,714),(701,737),(766,767),(721,752),(674,730),(642,754)],'b45df0')
    silk([(623,798),(635,777),(649,750),(672,741),(653,758),(649,772),(632,803)],'ad55e6')
    silk([(704,792),(713,806),(748,862),(809,884),(745,853),(730,817),(704,792)],'7736ab')
    silk([(733,784),(745,798),(767,825),(821,845),(773,819),(751,800),(733,784)],'4f1b71')
    silk([(854,790),(831,806),(813,825),(803,856),(819,816),(843,795),(854,790)],'9846cf')
    # V8's three visible tapered fingertips in the order of their occlusions.
    def ink(link,ps,fill=SKIN,edge='1d0736',size=2.15):
        p.ink(link(ps),fill,edge,size)
    ink(other,[(588,690),(579,686),(555,682),(539,684),
        (526,694),(509,705),(496,716),(502,723),(512,718),(527,709),
        (539,705),(544,701),(550,700),(565,707),(588,697),(588,690)],SKIN,None)
    p.ink([palm((576,685)),palm((565,684)),other((555,682)),other((539,684)),
           other((526,694)),other((509,705)),other((496,716)),
           other((502,723)),other((512,718)),other((527,709)),
           other((539,705)),other((544,701)),other((550,700))],None,'1d0736',2.15)
    ink(other,[(498,716),(501,713),(507,710),(510,709),
        (508,713),(505,718),(498,716)],'fff0d9','ce966c',.75)
    ink(palm,[(591,687),(618,699),(650,719),(672,730),(664,737),(650,748),(642,760),
          (613,755),(606,744),(585,732),(567,725),(559,721),(540,722),
          (546,704),(570,682),(591,687)],SKIN,None)
    ink(palm,[(574,685),(580,685),(590,683),(597,686),(616,698),(650,718),(672,730),
           (666,736),(650,747),(642,760),(617,759),(599,739),(585,732)],None)
    ink(palm,[(658,725),(653,738),(643,750),(627,753),(631,756),(635,757),(641,758),
             (656,741),(663,736),(669,730)],'f7c596',None)
    # Interphalangeal flexion. The centre of the lower pad is also the
    # reference for the card's support line below.
    ink(finger,[(571,688),(560,686),(545,692),(539,697),
        (529,705),(516,719),(504,736),
        (508,738),(512,742),(526,732),(538,721),(547,714),(552,710),
        (567,709),(578,708),(588,705)],SKIN,None)
    ink(finger,[(577,695),(556,696),(549,697),(539,697),
        (529,705),(516,719),(504,736),(508,738),(512,742),(526,732)],None)
    ink(finger,[(573,706),(560,707),(551,706),(547,709),
        (534,718),(520,733),(512,739),(526,742),(537,729),(550,725),
        (562,725),(571,725),(584,729)],SKIN,None)
    ink(finger,[(579,708),(565,708),(553,706),(547,709),
        (534,718),(520,733),(512,739),(526,742),(537,729),(550,725)],None)
    p.ink([finger((550,725)),finger((562,725)),palm((579,730)),palm((585,732))],None,'1d0736',1.9)
    ink(finger,[(514,738),(521,732),(526,728),(529,730),
        (526,734),(520,738),(514,738)],'fff2db','b98474',.8)
    ink(finger,[(505,735),(509,728),(516,723),(518,724),
        (517,730),(510,735),(505,735)],'fff2db','b98474',.8)
    ink(palm,[(614,714),(603,706),(598,703),(587,705)],None,'f5c59b',.95)
def frame(f):
    links=gesture(f)
    bearing,upper,arm,palm,finger,other,tip=links
    pos=project(upper((985,274)));bun=project(upper((1102,297)))
    reach=t(f,578,604)
    b=archive.paper().copy()
    d=D.Draw(b)
    by=571
    d.rectangle((0,by,1279,719),'#d6c8bb')
    for i in (0,4,17,21,61,63,70):archive.ln(b,[(0,by+i),(1279,by+i)],N if i in (0,61) else W,2)
    for i in range(108):archive.ln(b,[(i*12,by+6),(i*12+8,by+14)],S,1)
    # Card pivots at its left corner. The support line is solved through the
    # lowest pad rather than moving by an independent approximation.
    anchor=xy(45,project((511,739))[1])
    angle=max(0,degrees(atan2(*(tip-anchor)[::-1])))
    stamp(b,archive.card(),R(angle),xy(20,20),anchor)
    cx=289
    pad=anchor[1]+tan(radians(angle))*(cx-anchor[0])
    sink=(pad-anchor[1])
    # Glass expands laterally at contact and settles against the printed rail.
    cy=pad-111+sink*.44
    rx=111+sink*.72
    ry=111-sink*.44
    for dr,col,w in [(0,N,3),(-6,U,2),(-12,S,1)]:
        archive.ell(b,cx,cy,rx+dr,ry+dr,None,col,w)
    d.arc((cx-.73*rx,cy-.74*ry,cx+.73*rx,cy+.74*ry),209,260,W,7)
    d.arc((cx-rx+12,cy-ry+12,cx+rx-12,cy+ry-12),17,49,'#a695ae',2)
    if f>578:
        for j in range(3):
            rad=rx+7+j*4
            d.arc((cx-rad,cy-ry-4-j*3,cx+rad,cy+ry+4+j*3),279,279+int(45*t(f,578+j*4,601+j*4)),U,1)
    z=blank()
    archive.ell(z,872,598,225,12,'#aa998c',None)
    a=body().copy()
    look(a,[(820,366,14,17),(921,374,18,17)],-2.6*t(f,557,580),2.75*t(f,563,598))
    stamp(z,a,SCALE*R(bearing),(893,720),project((893,720)))
    p=Pen((451,619,990,943),3)
    load_hand(p,f,links)
    stamp(z,p.finish(),R(0)*SCALE,(0,0),project(p.o))
    memory(b,z,f,1,tuple(map(float,pos)),tuple(map(float,bun)),68)
    if f<=624:
        d.rounded_rectangle((62,48,143,81),4,fill='#f4e7d9',outline='#9e433b',width=2)
        archive.text(b,90,64,'REC',23,'#9e433b')
        archive.ell(b,78,64,6,6,'#9e433b',None)
    archive.optics(b)
    return b
def render(f,base):
    if f<555 or f>634:raise ValueError(f)
    return I.fromarray(np.maximum(np.asarray(frame(f))[:,:,:3],np.array([12,10,24],np.uint8)))

