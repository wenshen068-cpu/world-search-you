from memory import *
from words import *
keys=[[7013,7030,7045,7072,7080,7112],[7113,7135,7151,7160,7189,7213],[7220,7238,7246,7285,7302,7317],[7338,7341,7359,7384,7386,7420],[7421,7440,7455,7476,7505,7522],[7530,7534,7563,7592,7605,7626],[7627,7652,7660,7669,7680,7726],[7731,7733,7744,7751,7766,7779],[7781,7789,7798,7805,7825,7829],[7832,7844,7855,7858,7865,7914],[7948,7960,8021,8053,8209,8272]]
events={7013:'window',7014:'stem',7046:'meter',7072:'wait',7113:'approach',7136:'back',7151:'rest',7161:'fold',7191:'log',7214:'bounce',7238:'arc',7246:'vacancy',7295:'shadow',7302:'foot',7318:'close',7339:'block',7341:'grip',7347:'push',7371:'return',7374:'bloom',7386:'petal',7415:'crease',7421:'palm',7456:'lock',7486:'seek',7523:'rest',7530:'unlock',7541:'flow',7576:'reach',7592:'touch',7606:'curl',7627:'profile',7653:'grating',7660:'grip',7664:'pull',7683:'return',7709:'test',7727:'protractor',7732:'lift',7743:'remove',7751:'NO_CORRECTION',7763:'fold',7766:'clean',7780:'grid',7784:'look',7788:'blink',7791:'look',7794:'tilt',7798:'smile',7802:'pose',7805:'dial_stop',7806:'breeze',7824:'break',7828:'star',7830:'brackets',7832:'collapse',7835:'task',7845:'seek',7852:'wait',7858:'press',7865:'quiet',7876:'axis',7915:'turn',7948:'rest',7960:'P11',8021:'pause',8040:'A10',8151:'sink',8201:'legs',8270:'edge'}
def event(f):return next(events[k] for k in reversed(events) if f>=k)
def loglyrics():
 lrc=Path('v27.lrc').read_text('utf-8-sig')
 with open('lyrics.csv','w',encoding='utf-8-sig',newline='') as fp:
  w=csv.writer(fp);w.writerow(['镜号','LRC','整句','词','估唱入F','下词前或估收F','画内首F','画内末F含','净留断口','载体'])
  for i,(ts,e) in enumerate(cues):
   l=lyrics[i];ws=l['text'].split()
   assert l['text'] in lrc and len(ws)==len(ts)
   for j,(name,a,z) in enumerate(zip(ws,ts,ts[1:]+[e+1])):
    w.writerow([l['shot'],l['time'],l['text'],name,a,z-1,a,e,'7765–7779' if i==7 and j<4 else '',('窗框','窗框','窗框','松字距','星图顶','热流顶','直纹顶','顶栏→回放右上','输入行上')[i]])
def typein(b,f):
 i=lineat(f)
 if i is None:return
 ts,e=cues[i];words=shown(f).split()
 if i==8:
  txt(b,323,284,shown(f),28,U);return
 if 7780<=f<7832:
  # Continue across the clean hold in the margin, isolated from the face.
  txt(b,1026,106,"You're the only",23,J)
  txt(b,1026,139,' '.join(words[3:5]),23,U)
  if len(words)>5:txt(b,1026,172,' '.join(words[5:]),23,N)
  return
 x=35;sz=29
 for j,s in enumerate(words):
  a=ts[j];gap=17
  if i==3:gap=14+round(13*prog(f,7346,7370))
  c=U if j==len(words)-1 else N
  txt(b,x,19,s,sz,c)
  w=round(fx.font(sz).getlength(s))
  if j==len(words)-1:
   v=prog(f,a-1,ts[j+1] if j+1<len(ts) else e)
   ln(b,[x,37,x+round(w*v),37],C if i<4 else U,2)
  x+=w+gap
def frame(f):
 b=old.copy()
 if 7780<=f<=7831:memory(b,f)
 else:
  if f<=7765:
   box(b,0,0,1280,41,PAPER);ln(b,[910,38,1280,38],F,2)
   s=f//30;tx(b,1100,19,f'00:{s//60:02}:{s%60:02}.{f%30:02}   //   F{f}',20,B)
  if f<=7420:bloom(b,f)
  elif f<=7626:warm(b,f)
  elif f<=7779:profile(b,f)
  elif f<=7914:quiet(b,f)
  else:air(b,f)
  if f<=7765 or f>=7832:
   name='BLOOM_LAB' if f<=7420 else 'WARMTH' if f<=7626 else 'MEMORY' if f<=7779 else 'SEARCH' if f<=7914 else 'ORBIT'
   bottom(b,f,name)
 if 7014<=f<=7626:
  box(b,0,0,910,41,PAPER);box(b,910,0,370,38,PAPER);s=f//30;tx(b,1100,19,f'00:{s//60:02}:{s%60:02}.{f%30:02}   //   F{f}',20,B)
 if 7763<=f<=7764:
  blank=b.crop((0,0,910,41));typein(b,f)
  b.paste(I.blend(blank,b.crop((0,0,910,41)),hem.fade(f)),(0,0))
 else:typein(b,f)
 if 7763<=f<=7765:
  w=round(1280*prog(f,7762,7765))
  for y,h in [(0,41),(674,46)]:
   # Slide both strips off, preserving complete words while moving.
   if y==0 and f<7765:
    b.paste(old.crop((910,0,1280,41)),(910,0))
   else:b.paste(old.crop((1280-w,y,1280,y+h)),(1280-w,y))
 return fx.clean(b)





