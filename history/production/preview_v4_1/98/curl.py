from stage import *
ZOOM=3.02
ox,oy=-851,107
def project_h(x,y):return (round(ox+ZOOM*x),round(oy+ZOOM*y))
@lru_cache(1)
def head():
 src=Path('../86/try4/raw.png')
 assert hashlib.sha256(src.read_bytes()).hexdigest()=='0a5605f37ca7c3206d8013da709e8f0a672c2dd4f1f9066d7b1fc7a056edd84f'
 rgb=np.asarray(I.open(src).convert('RGB').crop((270,0,720,216))).astype('f')
 raw_min=rgb.min(2)
 a=np.clip((250-raw_min)/55,0,1)
 border=cv.dilate(np.uint8(raw_min>245),np.ones((5,5),np.uint8))
 a=np.where(border==1,np.clip((250-raw_min)/178,0,1),a)
 rgb=np.clip(255+(rgb-255)/np.maximum(a[:,:,None],.01),0,255)
 rgb=np.clip(rgb+.34*(rgb-cv.GaussianBlur(rgb,(3,3),.82)),0,255)
 base=I.fromarray(np.uint8(np.dstack((rgb,a*255)))).resize((round(450*ZOOM),round(216*ZOOM)),L)
 data=np.array(base,dtype=np.float32)
 # Increase edge contrast in place. Clamp to the existing 5x5 extrema.
 m=np.ones((5,5),np.uint8)
 lo=cv.erode(data,m);hi=cv.dilate(data,m);span=hi-lo
 mid=(hi+lo)*.5
 fixed=np.clip(mid+(data-mid)*1.44,lo,hi)
 z=data+(fixed-data)*np.clip((span-25)/42,0,1)
 z[:,:,3]=data[:,:,3]
 return I.fromarray(np.uint8(z))
def silk(b,guide,width,fibres=True):
 # Variable section and opposing tangents, no rotation of a rigid tuft.
 p=np.array(curve(guide,105));u=np.linspace(0,1,len(p))
 t=np.gradient(p,axis=0);v=np.stack([-t[:,1],t[:,0]],1)/np.maximum(1e-4,np.linalg.norm(t,axis=1)[:,None])
 v*=np.interp(u,np.linspace(0,1,len(width)),width)[:,None]
 x,y=np.floor((p-abs(v)).min(0)-6).astype(int);w,h=np.ceil((p+abs(v)).max(0)-[x,y]+6).astype(int)
 def paint(d,k):
  def stroke(g):return list(map(tuple,np.rint((p+v*np.array(g).reshape(-1,1)-[x,y])*k).astype(int)))
  def band(a,b,c):d.polygon(stroke(a)+stroke(b)[::-1],c)
  band(-1,1,'#1b0c34');band(-.81,.72,'#57227e')
  band(-.63,.46,'#9538c3');band(-.35,.32,'#c469e4');band(-.72,-.65,'#f7b0fe')
  band(.1+.35*np.sin(8*u),.18+.35*np.sin(8*u),'#f1a0fe')
  if fibres:
   for i in range(3):d.line(stroke(-.57+.37*i+.05*np.sin(u*7+i))[5+i*6:70+i*5],['#9f4fc3','#d590e8'][i%2],k*2)
 fx.aa(b,int(x),int(y),int(w),int(h),paint)
def lift(f):
 return float(np.interp(f,[7727,7730,7731,7732,7733,7734,7736,7738,7740,7742],[0,0,-.04,.32,.83,1.18,.94,1.04,.98,1]))
def wave(f):
 t=lift(f);q=.78*t+.22*lift(f-1)
 return [(778,393),(813,396-88*t),(870,400-157*t),(933,403-173*t),(987+15*q,428-171*q),(1005+24*q,461-164*q),(1034,496-164*q)]
def pin(f):
 x,y=wave(f)[3];return x,round(y+15)
def protractor(f):
 t=prog(f,7726,7741);q=prog(f,7743,7750)
 return round(1450-380*t-1350*q),round(437+492*q)
@lru_cache(1)
def instrument():
 z=I.new('RGBA',(488,497));x=y=244
 for r,c in [(237,IND),(233,'#885733'),(228,'#e1b878'),(223,LIT),(220,IND),(217,'#ead8b9'),(191,OCH),(188,IND),(185,(249,238,209,195))]:disc(z,x,y,r,c)
 for r in [214,206,191,186]:arc(z,x,y,r,188,277,W,2)
 axis(z,x,y,217,0,360,2,IND,7,16)
 for a in range(0,360,30):
  tx(z,*polar(x,y,172,a),str(a),16,IND)
 for r,count,phase in [(54,2,0),(96,8,16),(138,8,0)]:
  disc(z,x,y,r,None,PLUM,2)
  for i in range(count):
   xx,yy=polar(x,y,r,phase+i*360/count)
   disc(z,xx,yy,8,IND);disc(z,xx,yy,5,G if count==2 else W);disc(z,xx,yy,2,PLUM)
 ln(z,[x-161,y,x+161,y],S);ln(z,[x,y-161,x,y+161],S)
 for a in [45,135,225,315]:bolt(z,*polar(x,y,225,a),8)
 put(z,brass(464,54),12,332);scale_marks(z,35,377,414,-1)
 box(z,148,337,193,25,N);tx(z,244,349,'2  /  8  /  8',19,LIT)
 for xx in (30,458):bolt(z,xx,350,9)
 return z
def tool(b,f):
 x,y=protractor(f)
 if f>=7750:return
 z=instrument().copy()
 a=237+46*prog(f,7727,7742)
 poly(z,[polar(244,244,196,a),polar(244,244,8,a-90),polar(244,244,22,a+180),polar(244,244,8,a+90)],OCH,IND,2)
 bolt(z,244,244,17)
 # Broad glint confined to the return bevel.
 arc(z,244,244,230,182+(f-7727)*5,223+(f-7727)*5,LIT,3)
 z=z.resize((390,398),L);shadow(b,z,x-187,y-184,77);ink(b,z,1,x-195,y-195)
def peel(f):
 a=prog(f,7737,7743);v=prog(f,7746,7753)
 x,y=protractor(f);xx,yy=pin(f)
 if f<=7746:return round(xx+(x-171-xx)*a),round(yy+(y+85-yy)*a),round(-55+96*a)
 x0,y0=protractor(7746)
 return round(x0-171+(130-x0+171)*v),round(y0+85+(533-y0-85)*v-170*sin(v*pi)),round(41-80*v)
def seal(b,f):
 if f>=7765:return
 t=prog(f,7742,7750)
 z=I.new('RGBA',(512,88))
 box(z,0,0,512,88,W,IND,3);box(z,6,6,500,76,PLUM if f>=7747 else '#f9efd9',IND,2)
 if f<7747:
  tx(z,256,44,'DOUBLE-CHECK MEMORY',27,N)
  for j in [56,456]:
   disc(z,j,44,27,T,IND,2);disc(z,j,44,21,G,IND,2)
   arc(z,j,44,15,195,267,W,3);diamond(z,j,44,8,PLUM)
 else:
  logotype(z,30,23,'NO_CORRECTION',42,5,LIT)
  for j in (17,495):diamond(z,j,44,5,G)
  for x in range(15,502,9):
   for y in [12,75]:box(z,x,y,4,1,'#dbb1fa')
 h=round(88*abs(cos(t*pi))) if t!=.5 else 2
 h=max(3,h)
 z=z.resize((512,h),L);x=384+round(915*prog(f,7762,7765));y=592-h//2
 shadow(b,z,x+6,y+7,99);ink(b,z,1,x,y)
def h(f):
 b=field(f) if f<7763 else field(7762)
 # The remaining unmarked W2 sheet is withdrawn together with the readout.
 if f<7765:
  d=ID.Draw(b,'RGBA')
  for x in range(95,1295,10):d.line([x,130,x-44,627],(70,53,82,round(18*(1-prog(f,7741,7750)))),3)

 x,y=project_h(270,0);ink(b,head(),1,x,y)
 tool(b,f)
 silk(b,wave(f),[1,17,21,15,9,4,0])
 arrow(b,*peel(f),1.25,seq(f,7729,0,7731,-4,7733,4,7735,0))
 seal(b,f)
 if f<7765:
  restore=b.copy()
  furniture(b,f,'h','MEMORY')
  caption(b,f)
  if f>=7763:
   v=prog(f,7762,7765)
   for a,c in [(0,46),(674,720)]:
    r=(0,a,1280,c);b.paste(I.blend(b.crop(r),restore.crop(r),v),(0,a))
   for a,c in [(0,55),(1225,1280)]:
    r=(a,46,c,674);b.paste(I.blend(b.crop(r),restore.crop(r),v),(a,46))
 return b

