from titles import *
def scaled(z,s):return z.resize((round(z.width*s),round(z.height*s)),L)
@lru_cache(48)
def puppy(name,s=1):
 z=art(name)
 # keep orange fur in the copper ink family; metallic accents stay separate.
 a=np.array(z);h=cv.cvtColor(a[:,:,:3],cv.COLOR_RGB2HSV)
 u=np.clip((h[:,:,1].astype(float)-45)/65,0,1)*np.clip((h[:,:,0].astype(float)-9)/7,0,1)
 a[:,:,1]=np.uint8(np.maximum(0,a[:,:,1]-25*u))
 z=I.fromarray(a)
 return scaled(z,s) if s!=1 else z
def inkshadow(b,z,x,y,d=5):
 m=z.getchannel('A').point(lambda a:a*.18)
 b.paste('#554554',(round(x)+d,round(y)+d,round(x)+d+z.width,round(y)+d+z.height),m);put(b,z,x,y)
def pivot(z,ang,x,y):
 return z.rotate(ang,resample=I.Resampling.BICUBIC,center=(x,y))
def skull(f):
 z=I.new('RGBA',(900,800))
 if f>=8309 and f<8320 or f>=8397:
  n='peek_up' if f<8320 else 'glance' if f<=8404 else 'turn'
  a=puppy(n);w=810 if n!='turn' else 770
  h=round(a.height*w/a.width)
  a=a.resize((w,h),L)
  z.alpha_composite(a,(450-w//2+(30 if n=='turn' else 0),-22 if n=='turn' else 0))
  return z
 # New floppy head in its master coordinates relative to 685,150.
 for n,x,y,i,j in [('head',962,180,0,0),('ear_L',729,252,976,323),('ear_R',1270,222,1373,313)]:
  a=puppy(n);rot=0
  if i:
   if f<8320:rot=(1 if n=='ear_L' else -1)*seq(f-(n=='ear_L')*2,8276,0,8280,5,8285,-3,8288,3,8292,0,8298,1,8304,0)
   if rot:
    e=I.new('RGBA',z.size);e.alpha_composite(a,(x-685,y-150))
    z.alpha_composite(pivot(e,rot,i-685,j-150));continue
  z.alpha_composite(a,(x-685,y-150))
 return z
def dog_a(b,f):
 q=prog(f,8273,8292);y=seq(f,8273,0,8275,-2,8278,2,8281,-1,8284,0)
 z=skull(f)
 if f>=8309:z=pivot(z,-4*prog(f,8309,8314),450,450)
 z=scaled(z,.438)
 a=I.new('RGBA',b.size);a.alpha_composite(z,(411,round(531-205*q-9*prog(f,8308,8313))))
 wall=old.copy();edge(wall,f)
 put(b,a,0,0);b.paste(wall.crop((0,520,1280,680)),(0,520+y))
 if y>0:b.paste(old.crop((0,520,1280,520+y)),(0,520))
 x=seq(f,8273,0,8280,100)
 if x:arrow(b,786-15*prog(f,8293,8303),355+20*prog(f,8293,8303),-115,.83*x/100)
 if q and f<8298:
  for i in [-1,1]:
   for j in range(2):
    a=round((28+12*j)*q);u=613+i*(214+j*9);ln(b,[u,501,u+i*a,495-j*9],B,2)
def tag(f,scale=1):
 # 76 / III-e HISS punched tag. Same cutter coordinates, smaller collar print.
 z=I.new('RGBA',(392,90));p=[(0,19),(27,1),(376,1)]+[(390-i%2*11,3+6*i) for i in range(15)]+[(377,89),(27,89),(0,71)]
 poly(z,p,'#eab799',N,3);dot(z,30,44,12,N,W,3)
 tx(z,210,46,'FOREST_PUPPY',41)
 return scaled(z,scale)
def dog_b(b,f):
 p=prog(f,8360,8366);h=round((1-p)*-12)
 for j in range(4):
  y=591+j*5;ln(b,[125+j*17,y,1107-j*17,y],T if j else N)
 oval(b,612,586,369,14,'#bab1ac');ruler(b,158,617,961,B)
 # master registration
 s=.452;X=228;Y=102+h
 def pos(x,y):return round(X+x*s),round(Y+y*s)
 for x in [139,1138]:
  box(b,x-6,123,12,460,None,B,2);rail(b,x-18,537,36);fx.rivet(b,x,548)
  for i in range(139,525,8):ln(b,[x-3,i,x+3,i-2],T)
 ln(b,[122,121,1155,121],N,3);ruler(b,158,127,963,F)
 t=prog(f,8403,8416);ang=sin((f-8404)*.61)*19*t
 tail=I.new('RGBA',(720,790));tail.alpha_composite(puppy('tail'),(135,95))
 tail=pivot(tail,ang,348,619);put(b,scaled(tail,s),*pos(-113,104))
 # fill shoulder concealed in the master's original ear pose
 poly(b,[pos(x,y) for x,y in [(691,601),(798,570),(1018,602),(1133,823),(903,921),(632,761)]],'#df814a')
 ln(b,[pos(710,589),pos(800,570),pos(926,590)],N,2)
 put(b,puppy('body',s),*pos(114,572))
 z=skull(f)
 if f>8396:
  z=scaled(z,.84)
  z=pivot(z,seq(f,8397,4,8399,8,8404,8,8405,7,8411,-2,8416,0),400,400)
  put(b,scaled(z,s),*pos(776,177 if f<=8404 else 147))
 else:put(b,scaled(z,s),*pos(685,150))
 put(b,puppy('collar',s),*pos(1033,612))
 x,y=pos(1175,703)
 z=tag(f,.63);r=seq(f,8360,-15,8365,7,8371,-4,8376,0,8404,0,8410,-5,8416,0)
 z=z.rotate(r,expand=True,resample=I.Resampling.BICUBIC)
 ln(b,[(x,y-3),(x-102,y+31)],N,4)
 inkshadow(b,z,x-z.width//2,y+9-z.height*.13)
 if 8361<=f<=8416:
  # Attribute tab extends off the cord, away from the forepaw.
  w=round(271*prog(f,8360,8365)) if f<8416 else 0
  if w:
   tx0=x-122;ty=y+27;ln(b,[tx0,ty,tx0-30,ty-12],B,2)
   v=I.new('RGB',(271,32),N);tx(v,135,16,'NICKNAME: FOREST_PUPPY',18,W)
   put(b,v.crop((271-w,0,271,32)),tx0-30-w,ty-28)
 q=prog(f,8377,8392)
 ax,ay=pos(1529,1039)
 arrow(b,round(1076*(1-q)+ax*q)+2-2*prog(f,8393,8396),round(381*(1-q)+ay*q),-27,.91)
 put(b,puppy('paw_R',s),*pos(1358,838))
def muzzle(z,amount,dx=0,dy=0):
 # Hinge on the cheek, lift the lower jaw and compact only the open mouth.
 if amount<=0:return z
 y,x=np.mgrid[0:z.height,0:z.width].astype('float32')
 k=np.clip((x-dx-326)/43,0,1)
 v=y-dy-40
 a=amount*k*46
 b=np.where(v<54-a,np.maximum(v,0)*a/(54-a),a*np.clip((135-v)/(81+a),0,1))
 return I.fromarray(cv.remap(np.array(z),x,y+b,cv.INTER_LINEAR))
def dog_c(b,f):
 hit=f>=8460
 # Register separate sitting, squat, flight and landing keys to one floor.
 floor=604
 jump=8456<=f<8460
 if f<8443:
  z=puppy('ruff1').copy()
  if f<8430:
   # replace whole open muzzle with quiet right-facing head
   poly(z,[(230,0),(394,0),(394,137),(340,218),(212,191)],(0,0,0,0))

  if f<8430:
   ID.Draw(z).polygon([(351,154),(385,140),(394,111),(394,200),(360,254),(336,230)],(0,0,0,0))
   z.alpha_composite(puppy('turn').resize((250,264),L),(142,round(4+16*(1-prog(f,8417,8428)))))
  s=.67;x=424;cx,cy=307,199
  if f<8430:cy=234
  m=seq(f,8417,91,8429,97,8431,103,8437,100,8442,92)/100
 elif jump:
  z=puppy('jump');x=[402,376,354,336][f-8456];s=.64;m=1;cx,cy=369,153
 else:
  z=puppy('land' if hit else 'ruff2').copy();x=432;s=.63;cx,cy=330,202
  m=seq(f,8443,103,8449,100,8455,81,8460,83,8463,103,8467,100)/100
  if hit:poly(z,[(0,0),(179,0),(179,150),(113,132),(74,137),(37,159),(14,204),(0,204)],(0,0,0,0))
 if 8430<=f<8443:z=muzzle(z,prog(f,8435,8441))
 if not jump and f>=8443:z=muzzle(z,prog(f,8460,8466) if hit else prog(f,8449,8455),59,33)
 h=round(z.height*s*m);y=floor-h-([25,58,73,42][f-8456] if jump else 0)
 oval(b,568,604,122 if jump else 157,7,'#bbb6b1')
 if hit:
  a=I.new('RGBA',(370,285));a.alpha_composite(puppy('sweep_tail'),(50,77))
  a=pivot(a,seq(f,8460,1,8461,1,8465,24,8471,5,8477,20,8481,9),248,142)
  put(b,scaled(a,.727),x-146,y+round(184*s*m)-103)
 inkshadow(b,z.resize((round(z.width*s),h),L),x,y,3)
 z=tag(f,.405).rotate(seq(f,8417,0,8430,6,8436,0,8443,-6,8456,8,8460,-12,8466,3,8472,0),expand=True,resample=I.Resampling.BICUBIC)
 inkshadow(b,z,x+cx*s-z.width/2,y+cy*s*m,2)
 if 8460<=f<=8465:
  for a in [145,173,204,231]:
   ln(b,[polar(326,513,18+4*(f-8460),a),polar(326,513,55,a)],A,3)
 if f<=8466:arrow(b,740-7*prog(f,8460,8464),551-21*prog(f,8460,8465),-23,.8)
 else:arrow(b,733-170*prog(f,8466,8481),530-58*prog(f,8466,8481),-23,.8)
 bubbles(b,f)

