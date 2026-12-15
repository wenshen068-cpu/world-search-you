from base import *
ANGLE_TILT_E2=-11.5
X=[400,560,720,880];Y=386
keys=[[4555,4559,4596,4609,4619,4643],[4644,4653,4655,4660,4675,4692],[4693,4712,4726,4735,4753,4765],[4778,4786,4796,4814,4829,4848],[4850,4868,4879,4880,4896,4909],[4914,4921,4926,4934,4947,4960],[4972,4988,5007,5014,5030,5057],[5061,5067,5074,5079,5082,5091],[5113,5121,5125,5144,5151,5167],[5168,5175,5188,5192,5200,5209],[5219,5228,5234,5244,5248,5259],[5263,5272,5284,5298,5303,5320]]
lines=[l.split(']',1)[1] for l in Path('v27.lrc').read_text('utf8').splitlines() if '[02:31.840]'<=l<'[02:57.350]' and l.startswith('[02:')]
cues=[[4559,4596,4602,4609],[4646,4651,4659,4665],[4699,4706,4712,4726],[4770,4804,4810,4816],[4854,4860,4867,4874],[4914],[4976,5012,5018,5024],[5062,5069,5076,5083,5089],[5115,5121,5139],[5172,5180,5219,5225,5231],[5270,5278,5284,5291]]
ends=[4629,4685,4748,4835,4895,4969,5040,5099,5159,5246,5312]
def lineat(f):return next((i for i,c in enumerate(cues) if c[0]<=f<=ends[i]),None)
def loglyrics():
 assert len(lines)==11
 with open('lyrics.csv','w',encoding='utf-8-sig',newline='') as fp:
  w=csv.writer(fp);w.writerow(['line','word','estimated_in','to_next_or_tail','line_last','subbeats'])
  for l,c,e in zip(lines,cues,ends):
   assert len(l.split())==len(c)
   for a,z,t in zip(c,c[1:]+[e+1],l.split()):w.writerow([l,t,a,z-1,e,{'U-Um?':str(a)+' / '+str(a+9),lines[5]:'4914 / 4926 / 4934 / 4947 / 4960'}.get(t,'')])
 Path('anchors.json').write_text(json.dumps(dict(ANGLE_TILT_E2=ANGLE_TILT_E2,slots=[[x,Y] for x in X],O=[560,Y],E=[880,Y],box_wh=[132,158],cursor=[306,386],cut=5320),indent=2))
def phrase(i,f):
 if lineat(f)!=i:return ''
 s=' '.join(t for t,a in zip(lines[i].split(),cues[i]) if a<=f)
 return s[:-3] if s.endswith('U-Um?') and f<cues[i][-1]+9 else s
K='#141928';J='#475471';F='#8993ae';C='#366c68';Q='#dfac4b';PAPER='#efece6'
def txt(b,x,y,s,n=30,c=W): 
 if s:fx.text(b,x,y,s,n,c,False)
def ruler(b,x,y,w,c=F):
 ln(b,[x,y,x+w,y],c)
 for j in range(0,w,6):ln(b,[x+j,y,x+j,y+(11 if j%60==0 else 7 if j%12==0 else 3)],c)
def casing(b,x,y,w,h,label='',bright=False):
 box(b,x+6,y+8,w,h,'#b5afa8' if bright else K)
 box(b,x,y,w,h,PAPER if bright else N,N if bright else F,2)
 box(b,x+5,y+5,w-10,h-10,None,T if bright else J)
 if label:
  put(b,silver(w-4,32),x+2,y+2);txt(b,x+15,y+18,label,21,N);controls(b,x+w-71,y+9)
 for u in [x+12,x+w-13]:fx.rivet(b,u,y+h-12,4)
def corner(b,x,y,w,h,s,c):
 for i,u in [(x,1),(x+w,-1)]:
  for j,v in [(y,1),(y+h,-1)]:ln(b,[(i+u*s,j),(i,j),(i,j+v*s)],c,3)
def gear(b,x,y,r,a):
 p=[polar(x,y,r-(j%4<2)*6,a+360*j/64) for j in range(64)]
 poly(b,p,F,N,2)
 for k,c in [(8,N),(10,J),(13,K)]:dot(b,x,y,r-k,c)
 for j in range(6):ln(b,[(x,y),polar(x,y,r-11,a+60*j)],F,5)
 dot(b,x,y,10,G,N,2);fx.rivet(b,x,y)
@lru_cache(None)
def board(light=False):
 b=old.copy() if light else fx.stock(1280,720,[33,39,61],14,1.25)
 c='#e0ded7' if light else '#343b56'
 for x in range(0,1280,40):ln(b,[x,0,x,720],c)
 for y in range(0,720,40):ln(b,[0,y,1280,y],c)
 for x in [22,1241]:
  for y in range(81,611,12):box(b,x,y,16 if y%60==21 else 8,2,T if light else J)
 corner(b,47,65,1186,549,36,S if light else F)
 for x in (67,1213):
  for y in (85,595):dot(b,x,y,5,None,S);ln(b,[x-9,y,x+9,y],S);ln(b,[x,y-9,x,y+9],S)
 if not light:
  for x in [115,1165]:
   for r in range(53,213,9):
    ID.Draw(b).arc((x-r,340-r,x+r,340+r),0,360,'#37405b')
   for i in range(80):ln(b,[polar(x,340,166,4.5*i),polar(x,340,181 if i%4 else 198,4.5*i)],J)
  for y in [102,581]:
   ruler(b,148,y,984,J)
   for x in [128,1152]:fx.rivet(b,x,y)
  for j in range(9):
   ln(b,[(152+i,548+9*sin(i*.023+j*.32)+5*cos(i*.045)) for i in range(978)],J)
 return b
def clock(f):
 s=(23*3600+57*60+f//30)%86400
 return f'{s//3600:02}:{s//60%60:02}:{s%60:02}'
def clock_layer(f):
 if f<4563:return 'seam_mask'
 if 5058<=f<=5112 or 5210<=f<=5262:return 'hidden'
 return 'bar'
def chrome(b,f,name,light=False):
 b.paste(bar,(0,674));box(b,145,681,232,28,W);tx(b,261,695,'[ '+name+' ]',21)
 s=f//30;box(b,1039,682,207,28,N);tx(b,1143,696,'12.14 '+clock(f),24,W)
 box(b,0,0,1280,39,PAPER if light else N);ln(b,[0,38,1280,38],F,2)
 txt(b,33,19,'05 / '+name,23,N if light else W)
 tx(b,1100,19,f'00:{s//60:02}:{s%60:02}.{f%30:02}   //   F{f}',20,B if light else W)
 for i in range(51):box(b,395+i*9,14,5,10,C if i<=(f-4555)/15 else F)
def log(b,t):
 box(b,411,636,458,27,N);tx(b,640,649,t,29 if 'x3' in t else 24,W)
 for x in [424,854]:dot(b,x,649,4,G)
def chip(b,x,y,f):
 box(b,x-25,y-25,50,50,N,W);box(b,x-21,y-21,42,42,'#d895ad',A,4)
 for i in range(4):ln(b,[x-14,y-14+i*8,x+14,y-7+i*8],U,2)
 ln(b,[(x,y+3),polar(x,y+3,33,-49+sin(f*.14)*7)],N,4);dot(b,x,y+3,4,W,N)
@lru_cache(None)
def censor():
 z=I.new('RGB',(452,114),B)
 for i in range(-130,460,24):
  for dx,c in [(2,'#b283bc'),(0,'#78538d')]:ln(z,[i+dx,113,i+113+dx,0],c,13)
 fx.riso_halftone(z,(0,0,452,114),4)
 box(z,0,0,452,114,None,H,3);box(z,28,21,396,72,K,H,2)
 txt(z,44,57,'[ REDACTED:',37)
 for j in range(4):box(z,299+j*24,47,18,20,W)
 tx(z,405,57,']',37,W)
 return z
def specimen(b,f):
 # The pinion descends from the existing slot before the censor hits.
 q=prog(f,4644,4654)
 x=round(865-54*q);y=round(365+116*q)
 r=round(36+55*q)
 a=-56+6*min(1,max(0,(f-4656)/36))
 u=round(25+61*q);v=round(25+48*q)
 cx=round(773-66*q);cy=round(365+93*q)
 box(b,cx-u+5,cy-v+8,2*u,2*v,K)
 box(b,cx-u,cy-v,2*u,2*v,A,W,2)
 box(b,cx-u+8,cy-v+8,2*u-16,2*v-16,'#db94a6','#743849',4)
 for j in range(-v+17,v-21,10):
  ln(b,[cx-u+14,cy+j,cx+u-14,cy+j+8],U,2)
  ln(b,[cx-u+14,cy+j+3,cx+u-14,cy+j+11],'#f4b9b9')
 for j,c in [(0,K),(3,F),(5,B),(9,A),(12,W),(15,'#eee7df')]:dot(b,x,y,r-j,c)
 for j in range(61):
  angle=148+4.4*j
  ln(b,[polar(x,y,r-17,angle),polar(x,y,r-(30 if j%5==0 else 22),angle)],N if j<48 else U,3 if j%5==0 else 1)
 if r>80:
  for j in (0,10,20,40,50,60):tx(b,*polar(x,y,r-43,148+4.4*j),j,16)
  ID.Draw(b).arc((x-34,y-34,x+34,y+34),20,160,B,2)
 tip=polar(x,y,r-18,a)
 for width,ink in [(11,N),(5,Q)]:ln(b,[polar(x,y,22,a+180),tip],ink,width)
 dot(b,x,y,11,N);dot(b,x,y,7,Q);fx.rivet(b,x,y,4)
 if f>=4691:rail(b,tip[0],tip[1],seq(f,4691,128,4692,324),10)

def first(b,f):
 u=prog(f,4555,4559);x=round(640-468*u);w=1280-x*2
 if w>45:
  casing(b,x,218,w,244);ruler(b,x+10,433,w-20)
 ln(b,[172,277,1108,277],G,3)
 if f<=4640:tx(b,640,245,'PROFILE: COMPLEX_TASKS // FAIL: 1_WORD',26,W)
 if u>.85:
  rail(b,210,293,725,14);box(b,209,317,733,97,K,J,2)
  corner(b,210,317,732,96,17,G)
 dx=round(1280-314*prog(f,4555,4567))
 if f<4644:
  casing(b,dx,122,240,240,'HISTORY')
  box(b,dx+17,171,207,133,B,F);fx.mesh(b,dx+20,174,201,127)
  dialface(b,dx+153,235,59,.58+(f-4555)*.0008)
  box(b,dx+28,199,62,72,None,G);rail(b,dx+20,319,201)
  txt(b,dx+28,184,'03',16)
  t=prog(f,4592,4609);xx=round((dx+58)*(1-t)+773*t);yy=round(235+129*t-44*sin(pi*t))
  phrase0=phrase(0,f)
  if f>4629:phrase0=lines[0]
  if phrase0:
   # The caret pulls out a type bed which latches to the specimen socket.
   end=246+round(27.6*len(phrase0))
   if f<=4629:
    edge=seq(f,4559,301,4591,301,4596,495,4602,549,4609,715,4614,733)
    ln(b,[(233,340),(233,398),(edge,398),(edge,390)],G,3)
    for i in range(241,edge,11):box(b,i,401,3,5 if (i-241)%55==0 else 2,F)
    if f>=4609:poly(b,[(716,357),(728,364),(716,371)],G)
   txt(b,246,364,phrase0,46,W if f<=4629 else F)
  cx=round(636-390*u+27.6*len(phrase0))
  if f<4609:
   box(b,cx-14+round(14*u),331,36,58,None,W,2);box(b,cx,344,3,33,W if f%21<15 else J)
  else:
   box(b,733,326,83+round(104*prog(f,4609,4615)),77,B,G,2)
   if f>4613:dialface(b,865,365,36,.6+.27*sin((f-4614)*.7)*exp(-(f-4614)/7))
  chip(b,xx,yy,f)
  if f>=4565:arrow(b,seq(f,4575,697,4588,1024,4591,1020,4592,1024,4609,773,4628,773,4643,840),seq(f,4575,415,4588,235,4591,231,4592,235,4609,364,4628,364,4643,412)-round(44*sin(pi*t)),-20)
 else:
  # Three plungers feed the fourth, censored socket.
  for j,(word,x,w) in enumerate(zip(lines[1].split(),[247,356,477],[50,149,72])):
   if f<cues[1][j]:continue
   y=364-round(13*(1-prog(f,cues[1][j],cues[1][j]+4)))
   if f<=4685:
    box(b,x-w//2,329,w,72,B,J,2)
    box(b,x-w//2,y-30,w,60,U if j==1 else N,H)
    ln(b,[x,402,x,409,522,409,522,379],G,2)
   tx(b,x,y,word,41,W if f<=4685 else F)
  for j in range(4):box(b,554+j*97,323,89,78,B,F,2)
  specimen(b,f)
  if f>=4652:box(b,538,311,452,100,K)
  if f>=4655:
   put(b,censor(),527,293+(3 if f<4657 else -3 if f<4659 else 0))
   if 4665<=f<=4685:
    for j in range(4):
     box(b,826+24*j,340,18,20,G)
     box(b,825+24*j,365,20,5+round(7*(1-prog(f,4665,4671))),H)
   if f<=4690:log(b,'PRIOR // ILLEGAL ARGUMENTS')
  arrow(b,seq(f,4644,840,4654,974,4655,986),412,-20)

def bank(b,f):
 u=prog(f,4692,4704);x=round(1280-624*u)
 if f<4766:put(b,I.blend(I.new('RGB',(452,114),N),censor(),.65),round(527-390*u),293)
 casing(b,x,124,537,445,'PREDICTIVE   /   05')
 rail(b,x+28,531,473,15)
 for i in range(5):
  y=206+i*69
  gear(b,x+54,y,35,(-1)**i*tick(f,4693)*4)
  box(b,x+95,y-26,408,54,K,J,2)
  j=(i+(f-4693)//9+int(f>=4722)+int(f>=4746))%5
  gap=(i==0 and 4722<=f<=4728) or (i==1 and 4746<=f<=4751)
  if not gap:
   h=48 if f%9>1 else 32
   put(b,silver(394,h),x+102,y-h//2)
   box(b,x+112,y-h//2+3,153,h-6,C if i==0 else B)
   tx(b,x+188,y,'TOKEN_0'+str(j+1),23,W)
   tx(b,x+368,y,['LOGIC','ASSET','OBJECT','MODEL','NULL'][j],30)
   fx.rivet(b,x+480,y)
  if f==4733 and i==3:oval(b,x+302,y,14,5,None,F)
 if f<4766:
  casing(b,104,166,498,91,'INPUT')
  s=phrase(2,f)
  if s:
   # The missed candidate drops the hesitation into a sprung detent.
   txt(b,126,226,s.split(' U-')[0],37)
   if f>=4726:
    dx=seq(f,4726,0,4730,19,4734,19,4735,-6,4740,0,4748,0)
    ln(b,[(389,224),(405,224),(422+dx,251)],G,3)
    box(b,420+dx,207,153,49,U,H,2)
    tx(b,496+dx,231,s.split()[-1],37,W)
    for i in range(4):box(b,442+dx+32*i,259,21,4,H if f>=4735 else F)
   else:
    x1=126+round(len(s)*22.2)
    rail(b,126,245,x1-126,7);box(b,x1+3,211,4,29,G)
  if f>=4754:key(b,f)
  x=seq(f,4693,986,4703,1126,4722,1000,4725,1000,4746,1070,4753,1070,4765,338)
  y=seq(f,4693,412,4703,330,4722,206,4725,206,4746,275,4753,275,4765,369)
  for t,xx,yy in [(4724,1000,206),(4748,1070,275)]:
   if t<=f<t+8:dot(b,xx,yy,6+(f-t)*4,None,G,3)
  arrow(b,x,y,-24)
@lru_cache(None)
def cap(tilt):
 z=I.new('RGBA',(368,188))
 for i,c in [(21,K),(17,J),(11,F),(5,N),(0,W)]:
  poly(z,[(21,123+i),(45,48+i),(323,48+i),(347,123+i)],c,N,2)
 z.alpha_composite(silver(276,73).convert('RGBA'),(46,49))
 box(z,51,54,266,63,None,N,2)
 box(z,56,59,256,53,None,W)
 for x,t in [(83,'['),(130,'^'),(237,'M'),(284,']')]:tx(z,x,86,t,49)
 ln(z,[(164,84),(184,64),(204,84),(194,84),(194,104),(174,104),(174,84),(164,84)],N,2)
 return z.rotate(-ANGLE_TILT_E2 if tilt else 0,I.Resampling.BICUBIC)
def key(b,f):
 t=tick(f,4781);dy=3 if 4781<=t<4789 or 4797<=t<4808 else 9 if 4816<=t<4826 else -9 if 4826<=t<4832 else 0
 casing(b,118,491,440,80);rail(b,141,538,390)
 for x in [250,425]:
  top=422+dy+(16 if x==250 else -16) * (f>=4809)
  if x==425 and f in (4809,4810):top=427
  put(b,silver(24,520-top),x-12,top)
  p=[(x+35*cos(i*.21),top+(520-top)*i/180+4*sin(i*.21)) for i in range(181)]
  for w,c in [(9,K),(6,F),(2,W)]:ln(b,p,c,w)
  put(b,silver(99,12),x-49,518)
 put(b,cap(f>=4809),154,321+dy)
 return dy
def switch(b,f):
 bank(b,4766)
 b.paste(I.blend(b.crop((639,91,1220,582)),I.new('RGB',(581,491),K),.45),(639,91))
 casing(b,105,112,1080,170,'MODEL_SWITCH   /   INPUT')
 box(b,133,160,644,54,K,J)
 if phrase(3,f):
  t=prog(f,4797,4804)
  a=round(288-76*t)
  box(b,a-71,164,142,46,U,H)
  tx(b,a,187,'What?',37,W)
  for i in range(3):
   x=374+i*55-round(47*t)
   poly(b,[(x,172),(x-14,187),(x,202),(x+9,202),(x-5,187),(x+9,172)],G if 4781+i*8<=f<4789+i*8 else J)
  if f>=4804:
   v=phrase(3,f)[6:]
   x=307+round(22.2*len(v))
   box(b,295,163,467,48,B)
   txt(b,307,187+3*(4816<=f<4826),v,37)
   ln(b,[(x+7,170),(x+7,205),(774,205),(795,188)],G,2)
 if 4780<=f<=4789:txt(b,149,242,'HISTORY: 4N -> 4A',28,G)
 elif f>=4774:ruler(b,148,237,585)
 box(b,802,161,351,92,B,G,2)
 m='[ NULL ]' if f>=4816 else ('[ EMPTY ]' if f<4797 or f>4813 else '[       ]') if f>=4796 else ('[ '+['4N','4A','4H','4C','4A'][(f-4781)//3]+' ]' if f>=4781 else '[ MODEL ]')
 tx(b,978,207+(3*(f%6<3) if 4797<=f<=4815 else 0),m,40,W)
 dy=key(b,f)
 if f>=4838:
  h=round(135*prog(f,4837,4848));box(b,812,254,323,h,PAPER,N,2)
  for i in range(262,250+h,16):
   for x in [821,1119]:box(b,x,i,8,8,J)
 arrow(b,338,369+dy-round(28*prog(f,4826,4831))+round(2*sin(f*.6))*(f>=4835),-19)
def worn(b,x,y,s,n,c):
 if not s:return
 z=fx.stamp(s,n,c)[0].copy()
 for i in range(9,z.width,13):box(z,i,3+(i*7)%(z.height-7),3,3,(0,0,0,0))
 put(b,z,x-z.width/2,y-z.height/2)
def tape(b,f,light=False):
 h=round(98*(1-prog(f,5114,5124))) if light else 98
 y=239-h
 if h>3:
  box(b,179,y+6,932,h,J if not light else T)
  put(b,paper(932,h),174,y);box(b,174,y,932,h,None,N,2)
  for x in range(185,1095,21):
   for v in [y+6,225]:box(b,x,v,9,6,B)
  if 4850<=f<=4879:
   for x in [239,1074]:
    for dx,c in [(-2,T),(0,W),(2,S)]:ln(b,[x+dx,155,x+dx,224],c)
   for y0 in (159,218):
    ln(b,[249,y0,1064,y0],T);ln(b,[249,y0+1,1064,y0+1],W)
   worn(b,657,190,'finishReason: RECITATION // finishReason: RECITATION',25,N)
 y=239-h//2
 poly(b,[(198,y-8),(219,y-8),(208,y+7)] if h>10 else [(198,y-9),(198,y+9),(214,y)],U)
def slots(b,f,light=False):
 for j,x in enumerate(X):
  lock=j%2 and (4910<=f<4972 or f>=5299)
  c=(U if lock else S) if light else (G if lock else F)
  for i in range(1+2*bool(lock)):
   a=x-66+i;v=Y-79+i;w=132-2*i;h=158-2*i
   if lock and not light:box(b,a,v,w,h,None,W if 4956<=f<=4959 else c)
   else:
    for p in [(a,v,a+w,v),(a,v+h,a+w,v+h),(a,v,a,v+h),(a+w,v,a+w,v+h)]:dash(b,*p,c)
  corner(b,x-66,Y-79,132,158,13,c)
  if 4881<=f<4910 and f%16<8:box(b,x-1,Y-23,2,46,F)
@lru_cache(None)
def glyph(ch):
 z=I.new('RGBA',(272,424))
 paths={'D':[[(10,94),(10,9),(38,9),(56,25),(56,78),(40,94),(5,94)]],
 'P':[[(10,100),(10,9),(42,9),(56,23),(56,43),(43,55),(10,55)]],
 'O':[[(21,9),(43,9),(56,23),(56,80),(43,94),(21,94),(9,80),(9,23),(21,9),(27,9)]],
 'E':[[ (v[0]*.59,v[1]*.57) for v in part] for part in [json.loads(Path('w4.json').read_text())['E'][:4],json.loads(Path('w4.json').read_text())['E'][5:]]]}
 for j,c in [(3,U),(0,W)]:
  for path in paths[ch]:ln(z,[(4*(x+j),4*(y+j)) for x,y in path],c,56)
 return z.resize((68,106),L)
def letters(b,f,show=True):
 box(b,315,65,650,44,K,J,2)
 for x in [332,948]:fx.rivet(b,x,87)
 tape(b,f)
 if f<4910:slots(b,f)
 if f<4910:
  # Recessed type chase, four ratchet stops share the lyric cues.
  put(b,silver(608,55),336,244);box(b,335,243,610,57,None,N,2)
  box(b,357,248,566,45,K,F,2)
  for x0 in (346,934):fx.rivet(b,x0,271,5)
  for j,x0 in enumerate(X):
   ink=H if cues[4][j]<=f<=ends[4] else J
   box(b,x0-11,295,22,4,ink);ln(b,[x0,299,x0,306],ink,2)
  if phrase(4,f):
   q=prog(f,4874,4884);x=round(389-18*q)
   for j,(word,dx) in enumerate(zip(lines[4].split(),[0,136,236,336])):
    if f>=cues[4][j]:
     w=len(word)*19+13;u=x+dx
     y=round(271+5*(1-prog(f,cues[4][j],cues[4][j]+3)))
     box(b,u,y-19,w,38,PAPER if j==3 else B,H)
     txt(b,u+6,y,word,31,N if j==3 else W)
     ln(b,[u+w//2,291,X[j],298],G,2)
   for cx in (313,967):gear(b,cx,270,26,(f-4854)*3-210*q)
   if f>=4874:
    ln(b,[(x+449,270),(937,270),(937,236)],G,3)
    for i in range(0,14):
     box(b,600+i*32-round(q*96),228,13,6,U)
  arrow(b,seq(f,4849,338,4880,338,4909,302),seq(f,4849,341,4880,341,4909,Y),-23);return
 accordion(b,f,show)

def layout(f):
 # Width is reserved ahead of each consonant release, even on held ticks.
 p=prog(tick(f,4910),4910,4920)
 k=tick(f,4926)
 q=prog(k,4925,4954)
 gap=seq(k,4925,102,4926,125,4934,157,4946,190,4954,220)
 o=round(560+31*p*(1-q))
 xs=[round(o-160+58*p*(1-q)),o,round(o+160*(1-p)+gap*p),0]
 xs[3]=xs[2]+round(160-60*p)
 widths=[round(132-44*p)]*4
 n=sum(f>=i for i in [4926,4934,4947,4960])
 return xs,widths,n

def accordion(b,f,show):
 xs,widths,n=layout(f)
 left=xs[0]-widths[0]//2;right=xs[-1]+widths[-1]//2
 pull=right+74-3*(4923<=f<=4925)
 for x,side in [(left-69-round(80*(1-prog(f,4910,4921))),-1),(pull+66+round(57*(1-prog(f,4910,4921))),1)]:
  put(b,silver(75,34),x-37,481);box(b,x-6,295,12,195,Q,N,2)
  for i in [0,163]:
   box(b,x-22,295+i,45,25,Q,N,2);fx.rivet(b,x,307+i)
  for j in range(13):ln(b,[x-5,332+j*10,x+2,332+j*10],N)
  gear(b,x,503,29,side*x*.8)
 for j,(x,w) in enumerate(zip(xs,widths)):
  l=x-w//2;r=x+w//2
  box(b,l,307,w,158,K)
  if j%2:box(b,l,307,w,158,None,W if 4956<=f<=4959 else G,3)
  else:
   for edge in [(l,307,r,307),(l,465,r,465),(l,307,l,465),(r,307,r,465)]:dash(b,*edge,F)
  corner(b,l,307,w,158,11,G if j%2 else F)
  if f>=4914:put(b,glyph('DOPE'[j]),x-34,Y-53)
 if f>=4914:
  for x in (left-26,right+24):tx(b,x,333,'"',42,H)
  tx(b,pull,Y,'?',94,G)
  if n:
   a=xs[1]+44;w=xs[2]-44-a
   box(b,a,355,w,63,B)
   for y in (354,418):ln(b,[a,y,a+w-1,y],F,2)
   for i in range(n):
    x=a+round(i*w/n);d=round((i+1)*w/n)-round(i*w/n)
    assert d>=30,(f,n,d)
    box(b,x+2,Y-2,7,4,H)
    tx(b,x+d//2+5,Y,'o',34,W)
 if f>=4956:
  w=seq(f,4956,3,4971,77);box(b,1115,68,w,540,PAPER);ln(b,[1115,68,1115,608],F,3)
 if show:
  arrow(b,seq(f,4910,302,4918,pull+20,4922,pull+20,4955,pull+20,4971,1192),seq(f,4910,Y,4914,243,4919,229,4922,362),-21)

def tug(b,x,y):
 for sign in [-1,1]:arrow(b,x+sign*31,y,90*sign,.65)
 box(b,x-9,y-4,18,8,W,N)
@lru_cache(None)
def blade():
 z=board().crop((0,0,630,720))
 for j in [68,533]:
  casing(z,39,j,541,104)
  rail(z,60,j+15,497,19)
  for x in [87,520]:gear(z,x,j+62,33,x)
  for x in range(141,475,13):box(z,x,j+48,7,27,J if x%3 else G)
 for x in [33,44,568]:ln(z,[x,188,x,518],F,2)
 for i in range(18):
  for j in range(18):box(z,120+18*i,190+18*j,15,15,None,J)
 for i in range(100,637,7):ln(z,[588,i,603 if i%5 else 613,i],F,2)
 return z
def clear(b,f):
 t=prog(f,4971,4988);x=round(1115*(1-prog(f,4971,4980)));end=round(1192+88*t)
 b.paste(old.crop((x,0,end,720)),(x,0))
 if f>=4975:
  v=round(147+429*prog(f,4989,5015))
  b.paste(blade().crop((620-v,0,620,720)),(0,0))
  box(b,v-10,50,14,600,J);box(b,v-7,50,5,600,F)
  for y in range(50,647,12):poly(b,[(v-4,y),(v+8,y+6),(v-4,y+12)],B,N)
  if f<=5050:
   box(b,v-112,155,450,48,N,F,2);tx(b,v+113,179,'THRESHOLD_GRID: 18x18 [Z=18]',25,W)
   for xx in [v-101,v+326]:fx.rivet(b,xx,179)
  if f>=4987:
   rail(b,930,89,268);rail(b,930,572,268)
   for y in [140,532]:
    for i in range(8):ln(b,[(899+j,y+sin(j*.036+i*.4)*8) for j in range(280)],T)
  s=phrase(6,f)
  if s:
   # Tension is carried through the last four movable sorts.
   z=b.copy()
   for sheet,ink in ((b,W),(z,N)):
    txt(sheet,244,354,s.split(' stay')[0],72,ink)
    if f>=5024:
     t=prog(f,5024,5040)
     for j,ch in enumerate('stay'):
      x0=round(824+j*(44+24*t));y0=round(354-9*t*sin(j*pi/3))
      tx(sheet,x0,y0,ch,72,ink)
      ln(sheet,[x0-16,y0+43,x0+16,y0+43],ink,3)
     for a in [-1,1]:
      ln(sheet,[(x0+24,y0+25*a),(1091,360+8*a),(1157,360+4*a)],ink,2)
   edge=max(v,x);b.paste(z.crop((edge,290,1160,426)),(edge,290))
 q=prog(f,5014,5057)
 X0=round(1170+q*31+2*sin(f)*q);h=round(10+q*105)
 poly(b,[(X0,79),(X0+15,94),(X0+15,593),(X0-h,617),(X0,496)],S)
 poly(b,[(X0,79),(X0,496),(X0-h,617),(X0-h+8,500)],'#d5cfc7',B,2)
 for i in range(3):ln(b,[X0-i*4,80,X0-i*4,496],F)
 if f<5014:arrow(b,seq(f,4972,1192,4992,1020,5008,1020,5014,1170),360,-20)
 else:tug(b,X0,360)
def fragment(b,k,x,y):
 if k==0:
  for j,s in enumerate(['DOPE','NULL']):
   tx(b,x,y-27+j*54,s,41,W);ln(b,[x-57,y-15+j*54,x+57,y-43+j*54],H,4)
 if k==1:
  for j in range(23):
   ln(b,[(x-55+108*t+42*sin(pi*t)+j*sin(pi*t),y+75-150*t-39*sin(2*pi*t)) for t in np.linspace(0,1,55)],U if j%5 else B,2)
 if k==2:
  for j in range(-14,15):
   ln(b,[(x-45+90*t+j*3*sin(pi*t),y+67-134*t+j*2*sin(pi*t)) for t in np.linspace(0,1,55)],U if j%4 else B,4)
  ln(b,[x-45,y+67,x+26,y-39],H,2)
 if k==3:
  poly(b,[(x-15,y),(x+15,y),(x+29,y+60),(x-30,y+60)],W,N,3)
  for j in range(-22,26,5):ln(b,[x+j//2,y,x+j,y+58],B)
  ID.Draw(b).pieslice((x-75,y-62,x+75,y+64),180,360,A,N,3)
  oval(b,x,y,74,15,W,N,3)
  for j in range(-61,62,5):ln(b,[x+j,y-6,x+j*.61,y+9],B)
  for i,j in [(-34,-28),(23,-37),(45,-19)]:oval(b,x+i,y+j,9,6,W)
 if k==4:
  for i,j,r in [(-46,-13,13),(-17,-40,16),(18,-40,16),(48,-14,13),(-17,29,24),(19,29,24),(0,15,24)]:oval(b,x+i,y+j,r,r+6,U)
 if k==5:
  oval(b,x,y+24,54,55,N,H,3)
  for j in range(6):ID.Draw(b).arc((x-13-j,y-69-j,x+39+j,y-15+j),155,381,W,3)
  poly(b,[(x,y-45),(x-45,y+13),(x-7,y-6),(x+20,y+12),(x+16,y-20)],G,N)
@lru_cache(6)
def leaf(k):
 colors=[[46,54,82],[222,203,179],[203,202,195],[192,166,154],[206,188,228],[63,78,115]]
 z=fx.stock(329,455,colors[k],k,3)
 c=[F,'#9a7957','#a6a6a5','#80635b','#aa97bf','#526a90'][k]
 if k==1:fx.riso_halftone(z,(0,0,329,455),6)
 else:
  for i in range(-460,360,9):ln(z,[i,0,i+(455 if k in (3,4) else 0),455],c)
  if k in (2,5):
   for i in range(0,455,9):ln(z,[0,i,329,i],c)
 for y in range(15,445,21):box(z,12,y,13,10,K if k==0 else PAPER)
 for x in [35,307,312]:ln(z,[x,0,x,455],N,2)
 if k==5:
  # Dedicated medallion in the exposed right margin of leaf six.
  for r in (79,84,90):dot(z,219,225,r,'#384869' if r==79 else None,H if r==84 else F,2)
  for a in range(0,360,10):ln(z,[polar(219,225,80,a),polar(219,225,89 if a%30==0 else 84,a)],H)
  m=I.new('RGBA',(192,192));fragment(m,k,96,96)
  put(z,m.resize((160,160),L),139,145)
  return z
 for r in [102,106,117]:dot(z,169,225,r,None,c if r<117 else B,2)
 if k:
  dot(z,169,225,100,'#384869' if k==5 else '#f1e6d9',B,2)
  for a in range(0,360,5):ln(z,[polar(169,225,106,a),polar(169,225,115 if a%30==0 else 110,a)],B)
  m=I.new('RGBA',(192,192));fragment(m,k,96,96)
  put(z,m.resize((232,220),L),53,115)
 else:fragment(z,k,169,225)
 return z
def folds(b,f):
 k=(f-5058)//6;u=[0,.42,.86][(f-5058)%6//2]
 x=round(576-79*(k+u))
 if k<7:
  if x>0:b.paste(blade().crop((620-x,0,620,720)),(0,0))
  for i in range(min(5,k),-1,-1):
   j=k-i;stride=19 if k==5 else 39;l=round(x+17+stride*j);y=138+9*j;h=455-18*j
   w=round((390-48*u) if not j else stride+2)
   if k==6:w=round(w*(1-u))
   box(b,l+9,y+10,w,h,S);put(b,leaf(i).resize((w,h),L),l,y)
   if j==0:
    t=l+w;d=round(42+129*u)
    poly(b,[(t,y),(t+d,y-24),(t+d,y+h+24),(t,y+h)],'#c0b9b6',N)
    for yy in range(0,h,10):
     a=tan(radians(6.5*(k+u)/7))
     ln(b,[t,y+yy,t+d,y+yy-a*d],B,4)
     ln(b,[t,y+yy,t+d,y+yy],F,2)
    rail(b,t+d,128,1199-t-d,14);rail(b,t+d,580,1199-t-d,14)
  if k==6:
   b.paste(old.crop((0,0,round(1280*u),720)),(0,0))
   if u>.8:b.paste(old.crop((0,100,1280,720)),(0,100))
  for j in range(0 if k==6 and u>.8 else 7-k):
   t=1210-j*17
   poly(b,[(t,111+j*6),(t+12,136),(t+12,586),(t-33,610-j*7),(t,541)],PAPER if j%2 else '#c9c3bf',B,2)
  s=phrase(7,f)
  if s:
   # One continuous concertina, creases inherit phase from the active leaf.
   x=round(413-11*(k+u))
   for i,(word,w) in enumerate(zip(s.split(),[109,130,130,92,92])):
    y=round(77+(-1)**i*(9+6*u));d=8*(-1)**i
    poly(b,[(x,y-24),(x+w,y-24+d),(x+w,y+24+d),(x,y+24)],N if i%2==0 else U,F,2)
    ln(b,[x+4,y-19,x+4,y+19],H,2)
    tx(b,x+w//2,y+d//2,word,34,W)
    x+=w
 tug(b,1200+round(3*sin(k*2+u)),360)


# Duplex archive press. All peripheral detail lives on the paper, underneath
# the legacy terminal, P7, cursor, and frontmost type plates.
LILAC='#b6aec6'; SLATE='#65768c'; MIST='#d7d7da'
def engrave(b,x,y,w,h):
 box(b,x-1,y-1,w,h,None,'#b8b5b1')
 box(b,x+1,y+1,w,h,None,'#fffcf3')
 box(b,x,y,w,h,None,SLATE)
def register(b,x,y):
 for r in [5,11,15]:dot(b,x,y,r,None,F if r!=11 else B)
 for a in range(0,360,90):ln(b,[polar(x,y,3,a),polar(x,y,21,a)],SLATE,2)
def ribbon(b,x,y,w,amp):
 for j in range(14):
  pts=[(x+i,y+amp*sin(.027*i+j*.38)*cos(.008*i)+.27*amp*sin(.067*i-j*.16)) for i in range(w)]
  ln(b,pts,LILAC if j%3 else '#9eaac1')
@lru_cache(2)
def plate(midnight):
 z=I.new('RGBA',(1280,720))
 # Rolled steel tracks with engraved optical scales and punched index strips.
 for side in [0,1]:
  x=76 if not side else 1204
  d=1 if not side else -1
  register(z,x,88);register(z,x,585)
  put(z,silver(18,440),x-9,117)
  engrave(z,x-10,116,20,442)
  ln(z,[x,121,x,552],B,3)
  for y in range(126,556,6):
   h=30 if (y-126)%60==0 else 19 if (y-126)%12==0 else 10
   ln(z,[x+d*14,y,x+d*(14+h),y],SLATE)
  for j in range(7):
   yy=129+j*61
   u=x+d*69
   box(z,u-9,yy,19,50,None,LILAC)
   for n in range(9):
    box(z,u-6,yy+4+5*n,6 if (j+n*3)%4 else 13,2,F if n%2 else LILAC)
  for yy in [121,552]:fx.rivet(z,x,yy,4)
 # A double guilloche border opens onto a bare typing area.
 for y in [88,585]:
  ribbon(z,181,y,918,16)
  for v in [y-22,y+22]:ln(z,[168,v,1112,v],F)
  for u in (166,1114):
   for a in range(0,360,15):ln(z,[polar(u,y,10,a),polar(u,y,17,a)],SLATE)
   dot(z,u,y,7,None,U,2)
 if midnight:
  for j,x in enumerate(X):
   engrave(z,x-66,132,132,36)
   for n in range(15):box(z,x-59+8*n,137,5,13,F if n%5==0 else MIST)
   for a in [-1,1]:dash(z,x+a*66,172,x+a*66,190,F)
  for y in (525,614):ruler(z,187,y,906,SLATE)
 else:
  for x in (188,1092):
   for y in (328,452):register(z,x,y)
  for y in (315,449):ruler(z,215,y,846,F)
  for x in (193,1086):
   for j in range(15):ln(z,[x,349+j*6,x+4+(j%3)*2,349+j*6],F)
  for i in range(24):
   x=238+i*34
   box(z,x,126,28,5,LILAC if i%4 else F)
   box(z,x,133,28,2,SLATE)
 return z
def press(b,f,midnight=False):
 v=prog(f,5262,5272) if midnight else prog(f,5112,5124)
 z=plate(midnight).copy()
 if midnight:
  # Four contacts engage after the suggestion reel clears. 150 frames
  # represent the last five seconds, never the remaining time itself.
  left=5400-f
  for j,x in enumerate(X):
   for n in range(15):
    if j*15+n<round((150-left)*.4):box(z,x-59+8*n,137,5,13,SLATE)
   ln(z,[x-60,158,x+60,158],F,2)
   if f>=5299 and j%2:box(z,x-60,155,121,6,U)
  tx(z,250,150,'30 FPS',21,B)
  tx(z,1034,150,f'T-{left:03} F',22,B)
  p=prog(tick(f,5273),5273,5298)
  yy=round(477-91*p)
  for j in range(4):
   u=X[j];ink=U if f>=5299 and j%2 else SLATE
   ln(z,[(u,543),(u,556),(u+14,570)],ink,2)
   dot(z,u,542,5,PAPER,ink,2)
 else:
  # Probe follows the hesitation, then retracts into the playback gate.
  p=prog(f,5127,5145)-prog(f,5151,5167)
  yy=round(244+145*v+134*p+83*prog(f,5179,5198))
  if f>=5179:
   q=prog(f,5178,5209)
   for r in [60,65,81,113,117,135]:
    ID.Draw(z).arc((808-r,322-r,808+r,322+r),-75,-75+int(q*295),LILAC if r%2 else F,1)
   for a in range(0,int(q*360),5):
    ln(z,[polar(808,322,118,a),polar(808,322,132 if a%30==0 else 124,a)],SLATE)
   for a in (0,90,180,270):
    ln(z,[polar(808,322,31,a),polar(808,322,53,a)],F,2)
 for x in [76,1204]:
  box(z,x-16,yy-11,33,23,B,W,1)
  box(z,x-13,yy-8,27,17,U if f>=5299 or 5145<=f<=5151 else SLATE)
  ln(z,[x-11,yy,x+11,yy],W,2)
 # Unspool from the blank tape or the expanding input frame.
 if v<1:
  span=round(574*v)
  for x in [76,1204]:
   x0=x-70
   z.paste((0,0,0,0),(x0,45,x0+140,max(45,round(343-298*v))))
   z.paste((0,0,0,0),(x0,round(343+292*v),x0+140,636))
  for x0,x1 in [(146,640-span),(640+span,1134)]:
   if x1>x0:z.paste((0,0,0,0),(x0,45,x1,635))
 put(b,z,0,0)
def bezel(b,x,y,w,h):
 for yy in (y-4,y+h+1):
  put(b,silver(w,4),x,yy)
  ln(b,[x,yy,x+w,yy],B)
  for j in range(12,w-10,8):ln(b,[x+j,yy,x+j,yy+2],SLATE)
 for u in (x,x+w-1):
  for v in (y,y+h-1):fx.rivet(b,u,v,4)
def terminal(b,f,replaying=False):
 u=prog(f,5192,5209)
 x=round(207-89*u);y=round(343+63*u);w=round(866-502*u);h=round(96+121*u)
 casing(b,x,y,w,h,'',True)
 if f<5209:bezel(b,x,y,w,h)
 box(b,x+9,y+9,w-18,h-18,N if u>.42 else W,B,2)
 if u>.42:
  ruler(b,x+24,y+20,w-48,J);box(b,x+28,y+53,54,3,G)
  for i in range(6):ln(b,[x+28,y+80+i*14,x+w-41,y+80+i*14],B)
  box(b,x+28,y+93,3,23,H)
 elif f>=5168:
  if f<5179:tx(b,272,y+48,'?',42,U)
  if f<5179 or f%7<4:box(b,303 if f<5179 else 258,y+29,2,39,N)
 else:box(b,252,y+29,2,39,U)
 if u>0:corner(b,43,33 if replaying else 48,1194,658 if replaying else 610,round(47*u),B)
def ask(b,f):
 press(b,f)
 terminal(b,f)
 if f<5168:
  tape(b,f,True);worn(b,922,466,'... / ARCHIVE',25,'#aba6a5')
  if phrase(8,f):
   t=prog(f,5127,5145)-prog(f,5151,5162)
   x=round(261+67*t)
   ruler(b,222,312,422,SLATE)
   txt(b,x,278,phrase(8,f).split(' U-')[0],38,B)
   edge=x+round(len(phrase(8,f).split(' U-')[0])*22.8)
   if f>=5139:
    a=seq(f,5139,34,5145,55,5151,55,5159,18)
    ln(b,[(edge,295),(edge+a,295),(edge+a,279)],C,3)
    txt(b,edge+a+9,278,phrase(8,f).split()[-1],37,U)
    edge+=a
   for u in (x,edge):
    poly(b,[(u-7,302),(u+7,302),(u,313)],U)
   ln(b,[x,301,edge,301],U,2)
  if 5125<=f<=5165:log(b,'PRIOR // LO-O-OVE x3')
  arrow(b,seq(f,5113,1200,5127,445,5145,646,5151,646,5161,375,5167,264),seq(f,5113,360,5127,489,5145,574,5151,574,5159,524,5167,402),-24)
 else:
  if phrase(9,f):
   # Backspace releases a paper tab which docks above the replay window.
   u=prog(f,5192,5209)
   x=round(207-89*u+24*(1-prog(f,5174,5179)));y=round(289-74*u)
   echo(b,f,x,y)
   ln(b,[(x+18,y+26),(x+18,round(338+63*u))],SLATE,2)
   dot(b,x+18,round(338+63*u),4,U)
  arrow(b,seq(f,5178,264,5196,1211),seq(f,5173,402,5175,404,5178,402,5186,524,5196,408),-21)
def echo(b,f,x,y):
 box(b,x,y-24,230,49,B,N,2)
 for j in range(6):box(b,x+7,y-18+6*j,5,3,H)
 txt(b,x+22,y,phrase(9,f)[:9],35,W)
 if f>=5219:
  for i,(word,dx,w) in enumerate(zip(phrase(9,f)[10:].split(),[0,144,206],[140,58,157])):
   a=x+dx;v=y+58+round(6*(1-prog(f,cues[9][2+i],cues[9][2+i]+3)))
   box(b,a,v-23,w,46,PAPER,U,2)
   tx(b,a+w//2,v,word,32,N)
   box(b,a+4,v+22,w-8,4,U if f<cues[9][2+i]+6 else SLATE)
def pose(f):
 return next(k for a,k in [(5247,'LISTEN'),(5243,'TURN'),(5239,'RAISE'),(5236,'LIPS_closed'),(5233,'LIPS_closing'),(5230,'LIPS_half'),(5224,'LIPS_round'),(5222,'LIPS_half'),(5219,'LIPS_round'),(5216,'LIPS_half'),(0,'LIPS_closed')] if f>=a)
@lru_cache(18)
def cast(name):
 return art(name).resize((625,625),L)
def replay(f):
 b=darkroom().copy()
 if f>=5261:return old.copy()
 x=round(514-8*prog(f,5214,5237)+6*prog(f,5238,5247));y=31+round(5*prog(f,5214,5237))
 star=cast(pose(f)+'_star')
 if f>=5259:
  a,c,d,e=star.getbbox()
  for r in [61,69]:dot(b,x+(a+d)//2,y+(c+e)//2,r,None,'#bfaed2')
  put(b,star,x,y);return b
 terminal(b,5209,True)
 dial=art('d'+str(f)).copy();dial.putalpha(dial.getchannel('A').point(lambda n:round(.52*n)))
 put(b,dial,0,0)
 # The original WORK matte includes a solid shelf in rows 590:603.
 # Seat the same uncropped figure on the terminal plinth.
 z=cast(pose(f)).crop((0,0,625,590))
 y0=y+589
 ln(b,[(118,622),(478,622),(512,y0),(1128,y0)],B,3)
 put(b,silver(1012,10),117,y0+1)
 for xx in (117,1128):fx.rivet(b,xx,y0+5,4)
 ln(b,[118,y0+11,1129,y0+11],S)
 if f<=5213 or f>=5255:
  i=f-5210 if f<=5213 else f-5251;s=[16,16,8,8,16,16,24,24][i]
  a=I.new('RGBA',b.size);a.alpha_composite(z,(x,y));w=ceil(1280/s);h=ceil(720/s)
  yy,xx=np.mgrid[:720,:1280];rnd=np.random.default_rng(5).random((h,w))[yy//s,xx//s]
  m=np.array(a.resize((w,h),I.Resampling.BOX).resize((s*w,s*h),I.Resampling.NEAREST).crop((0,0,1280,720)))
  m[:,:,3]*=(rnd<[.24,.55,.77,.94,.76,.48,.29,.09][i])&(xx%s>0)&(yy%s>0)
  put(b,I.fromarray(m),0,0)
 else:put(b,z,x,y)
 put(b,star,x,y)
 worn(b,341,59,'ARCHIVE_PLAYBACK // 0005 // LO-O-OVE',24,U)
 tx(b,1119,59,'MEMORY_05',24,U)
 for r in (7,15):dot(b,1033,59,r,None,U,2)
 for j in range(10):box(b,131+33*j,382,24,6,U if j<=(f-5210)//5 else T)
 tx(b,298,344,'MEM_REEL  /  05',23,B)
 ln(b,[84,682,1196,682],S);ln(b,[84,682,84+23*(f-5210),682],U,3)
 if phrase(9,f):
  echo(b,f,118,215)
  ln(b,[(136,241),(136,245),(104,245),(104,406),(118,406)],SLATE,2)
 return b
def final(b,f):
 press(b,f,True)
 t=prog(f,5262,5272);w=round(422+501*t)
 casing(b,640-w//2,256,w,260,'INPUT',True)
 bezel(b,640-w//2,256,w,260)
 if f>=5272:
  ruler(b,332,484,618,F)
  for j,x0 in enumerate(X):
   ink=U if j%2 and f>=5299 else F
   box(b,x0-11,478,22,5,ink)
   box(b,x0-11,297,22,5,ink)
  slots(b,f,True)
 if phrase(10,f):
  # The ejected candidate reel pays out the question, then disengages.
  t=prog(tick(f,5273),5273,5298)
  for j,(word,dx,w) in enumerate(zip(phrase(10,f).split(),[0,180,310,440],[170,120,120,178])):
   a=round(216+dx+121*t+66*prog(f,5291,5298)*(j==3))
   y=211+round(8*(1-prog(f,cues[10][j],cues[10][j]+3)))
   if j==3:
    ln(b,[(a-6-round(66*prog(f,5291,5298)),y),(a,y)],U,3)
    for i in range(round(5*prog(f,5291,5298))):ln(b,[a-10-i*10,y-5,a-15-i*10,y+5],SLATE,2)
   box(b,a,y-26,w,52,U if j==3 else PAPER,B,2)
   tx(b,a+w//2,y,word,40,W if j==3 else N)
   ln(b,[a+12,y+26,a+12,251],SLATE,2)
   dot(b,a+12,250,4,B)
   if j==3 and f<5299:
    ln(b,[(a+w,y),(1104,y),(1122,y+18),(1122,558)],SLATE,2)
 if f<5299:
  x=round(251+1068*min(1,(tick(f,5273)-5273)/25)) if f>=5273 else 251
  y=round(495+44*t)
  if f>5264:
   casing(b,x,y,760,75,'',True);gear(b,x+43,y+37,32,(x-251)*.4)
   for j,s in enumerate(['LOGIC','OBJECT','MODEL']):
    box(b,x+91+j*219,y+12,205,51,B);tx(b,x+192+j*219,y+37,s,29,W)
  arrow(b,min(x+4,1251),y+38,-30)
 else:arrow(b,306,Y,-22)
up=I.open('F4554.png').convert('RGB')
def frame(f):
 if f<=4971:
  b=board().copy()
  chrome(b,f,'HISTORY' if f<=4692 else 'PREDICT' if f<=4765 else 'MODEL' if f<=4848 else 'RECALL')
  if f<=4692:first(b,f)
  elif f<=4765:bank(b,f)
  elif f<=4848:switch(b,f)
  else:letters(b,f)
  if f<4563:
   z=up.copy()
   for yy,hh in [(0,218),(218,59),(277,185),(462,258)]:
    ww=round(640*prog(f,4555,4563))
    if yy==218:continue
    if yy==277:ww=max(ww,round(470*prog(f,4555,4559)))
    if ww:z.paste(b.crop((640-ww,yy,640+ww,yy+hh)),(640-ww,yy))
   b=z
 elif f<=5057:
  b=board().copy() if f<4989 else old.copy()
  if f<4976:letters(b,4971,False)
  clear(b,f)
  chrome(b,f,'TRIM',True)
 elif f<5100:b=old.copy();folds(b,f)
 elif f<5113:b=old.copy();tug(b,1200,360)
 elif f<5210:b=old.copy();chrome(b,f,'QUERY',True);ask(b,f)
 elif f<5263:b=replay(f)
 else:b=board(True).copy();chrome(b,f,'INPUT',True);final(b,f)
 return fx.clean(b)



