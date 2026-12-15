from touch import *
sys.path.insert(0,str(P))
from runtime_v41 import playback
R42=P/'art_fill_v4_1/repair_R1_3_42'
axis=json.loads((P/'art_fill_v4_1/repair_R1_3_01/axis.json').read_text('utf8'))
tilt=json.loads(Path('../83/anchors.json').read_text())['ANGLE_TILT_E2']
assert abs(axis['target']-axis['ref']-tilt)<.0001 and tilt==ANGLE_TILT_E2
def pose(f):return 1+sum(f>=a for a in [7788,7791,7794,7798,7802])
@lru_cache(10)
def plate(name):
 z=I.open(R42/f'0008_{name}.png').convert('RGBA')
 return z.resize((1190,669),L)
def actor(f):
 z=plate(f'K0{pose(f)}_ACTOR')
 if 7806<=f<=7823:
  k=tick(f,7806)
  step=seq(k,7806,0,7809,2,7813,0,7816,-2,7819,1,7823,0)
  if step:
   y,x=np.indices((669,1190),dtype='f')
   weight=np.clip((y-437)/165,0,1)*np.clip((abs(x-590)-147)/55,0,1)
   z=I.fromarray(cv.remap(np.asarray(z.convert('RGBa')),x-step*weight,y,cv.INTER_LINEAR),'RGBa').convert('RGBA')
 return z
def brackets(b,f):
 u=prog(f,7831,7844);s=prog(f,7793,7802)
 z=plate('BRACKETS')
 for j in [-1,1]:
  a=z.crop((195 if j<0 else 887,120,305 if j<0 else 997,550))
  w=round(110-108*u);h=round(430-348*u);x=round(640+j*(345+31*s-56*u))
  if u:a=a.resize((w,h),L)
  put(b,a,x-w//2,360-h//2)
def w5(b,f):
 q=1 if f<7798 else .62
 box(b,38,23,385,40,PAPER)
 txt(b,52,45,'ARCHIVE_PLAYBACK // 0008 // (^ M)',18,U)
 x=52+round(fx.font(18).getlength('ARCHIVE_PLAYBACK // 0008 // (^'))+5
 poly(b,[(x,37),(x+6,45),(x+3,45),(x+3,52),(x-3,52),(x-3,45),(x-6,45)],None,U,1)
 for a in [46,55,83,112,132,137,192,258,265,331,398]:
  box(b,a,23,6,7,S);box(b,a+4,29,3,3,S)
 tx(b,1148,47,'MEMORY_08',21,U)
 dot(b,1068,47,13+round(2*sin(f*.15)),None,U,2);dot(b,1068,47,6,None,V,2)
 ln(b,[61,693,1219,693],F)
 ln(b,[61,693,61+round((f-7779)*23.16),693],U if q==1 else '#978394',2)
def memory(b,f):
 st=playback.at(f)
 if f<7830:
  b.paste(I.blend(old,darkroom(),.64 if f<7798 else .395),(0,0));w5(b,f)
 if f<=7825:put(b,art('d'+str(f)),300,0)
 if st.body!='off':
  z=actor(f)
  if st.body=='grid':
   p=st.pitch;z=z.resize((ceil(1190/p),ceil(669/p)),I.Resampling.BOX).resize((1190,669),I.Resampling.NEAREST)
   mask=I.new('L',z.size)
   for l,t,r,h in playback.rectangles(st,(45,16,1235,685)):box(mask,l-45,t-16,r-l,h-t,255)
   z.putalpha(I.fromarray(cv.bitwise_and(np.asarray(mask),np.asarray(z.getchannel('A')))))
  put(b,z,45,16)
 if 7824<=f<=7829:
  z=plate('STAR')
  if f>=7828:
   x,y,r,h=z.getbbox()
   for rad in [61,66]:dot(b,45+(x+r)//2,16+(y+h)//2,rad,None,'#bda7d0')
  put(b,z,45,16)
 brackets(b,f)
def quiet(b,f):
 u=prog(f,7831,7844);t=prog(f,7875,7914)
 if u<1:brackets(b,f)
 if u:
  h=round(41*(1-t));x=round(320*(1-t));w=round((640-x)*u)
  for y in set([360-h,360+h]):ln(b,[x,y,x+2*w,y],N,1 if h==0 else 2)
  if u==1 and h:
   for a in [x,1280-x]:ln(b,[a,360-h,a,360+h],N,2)
  if f>=7844 and h>=19:
   z=layer();txt(z,358,360,'world. search (',29,J)
   box(z,632,342,3,36,U if f%30<17 else '#c3afcf')
   soften(b,z,1-prog(f,7882,7895))
 if 7835<=f<=7910:
  w=round(302*(prog(f,7834,7842)-prog(f,7903,7911)))
  y=98+3*int(7858<=f<=7859)
  if w:
   ID.Draw(b).rounded_rectangle((640-w//2,y-23,640+w//2,y+23),min(w//2,23),PAPER,J,2)
   if w>=251:
    a=I.new('RGB',(245,35),PAPER)
    tx(a,122,17,'MODE: TASK' if f<7862 else 'MODE: CHAT [QUIET]',21,J if f<7862 else U)
    h=seq(f,7858,35,7861,4,7865,35);put(b,a.resize((245,h),L),518,y-h//2)
 if 7845<=f<=7896:
  q=prog(f,7844,7852)-prog(f,7865,7896)
  arrow(b,round(904-149*q),round(305-184*q),-30,.91 if 7858<=f<=7859 else 1)
def air(b,f):
 if f>=8151:edge(b,f)
 else:ln(b,[0,360,1279,360],N)
 if f<=8212:
  for i in range(-30,31):
   x=640+i*20;t=prog(f,7914,7946)-prog(f,8150+abs(i),8181+abs(i))
   r=round((46 if i%5==0 else 11 if i%2 else 20)*t)
   if r:
    ln(b,[x,360-r,x,360-1],'#d7d3d0');ln(b,[x,361,x,360+r],'#d7d3d0')
    if i%5==0:dot(b,x,360-r,2,'#d7d3d0')
 if f<8151:
  a=seq(f,7915,0,7922,45,7928,90,7936,90,7948,0)
  ln(b,[polar(239,172,11,a+130),polar(239,172,8,a),polar(239,172,11,a-130)],U,4)
 if 7960<=f<=8020:
  box(b,419,636,442,27,N);tx(b,640,649,'PRIOR // ISOLATION (0016)',24,W)
  for x in (419,857):box(b,x,636,4,27,G)
 if 8040<=f<=8150:
  q=prog(f,8039,8053)-prog(f,8143,8151);w=round(600*q)
  if w:
   a=old.crop((340,342,940,378));tx(a,300,18,'ATMOS_RATIO: 0.934% // CHAMBER: Ar-18',22,B)
   for y in [0,35]:ln(a,[0,y,599,y],F)
   put(b,a.crop((0,0,w,36)),340,342)
   put(b,silver(13,46),340+w,337);box(b,340+w,337,13,46,None,N)
   for j in [5,13,30,39]:ln(b,[342+w,337+j,350+w,337+j])
  arrow(b,round(288-112*(1-q)),round(466+102*(1-q)),36,max(.1,q))


