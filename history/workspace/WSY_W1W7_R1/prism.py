from wbase import *
RANGES=[(7852,7975)]
sea='#234458';chrome='#374866';brass='#ba7332';wheat='#ffc866';paper='#fff7df';leaf='#34736b';wood='#80452f';iris='#653c80'
def mark(rgb,x,y,k,top=False):
 if k<=0:return
 p=Pen(88,54,4,44,26)
 a=16+10*(1-k)
 for s in (-1,1):
  u=s*a
  p.l([(u-6*s,-12),(u,-12),(u,-7)],brass,1.8)
  p.l([(u-6*s,12),(u,12),(u,7)],brass,1.8)
 p.l([(-a,13),(a,13)],brass,1.4)
 p.poly([(-5,13),(0,8),(5,13),(0,18)],wheat,wood,1)
 composite(rgb,p.done(),x-44,y-26,k)
def ray(x,y,r,t):return x+cos(t)*r,y+sin(t)*r
def stamp(f,k):
 p=Pen(168,168,4,84,84)
 theta=q(f,7875,7900)*pi
 # The brass hinges open into the same two jaws seen in the second act.
 r=25+31*k
 p.dot(1,2,r,(84,50,26,68));p.dot(0,0,r,paper,sea,1.7)
 p.dot(0,0,r-2,wheat,wood,1.2);p.dot(0,0,r-5,paper,brass,1)
 p.dot(0,0,r-7,None,sea,1.1)
 for j in range(36):
  t=theta+j*pi/18
  p.l([ray(0,0,r-3,t),ray(0,0,r-6 if j%3 else r-8.5,t)],wood,.8 if j%3 else 1.2)
 for s in [-1,1]:
  x=s*r
  p.r(x-5,-8,10,16,wheat,sea,1.4,2)
  p.dot(x,0,3.5,paper,wood,1)
  p.l([ray(x,0,-2.3,theta),ray(x,0,2.3,theta)],wood,1)
  p.arc(0,0,r+4,theta*90/pi+(0 if s<0 else 180),theta*90/pi+(100 if s<0 else 280),brass,.9)
 base=7+14*k
 w=11+15*k
 for j,letter in enumerate(['A' if f>=7888 else 'a','r']):
  xx=(j-.5)*w
  u=abs(cos(pi*q(f,7881+2*j,7894+2*j)))
  ph=max(1,u*base)
  if k>.4:
   p.r(xx-w*.5,-ph,w,2*ph,paper if j else '#f4e0b6',wood,1,1.8)
   p.l([(xx-w*.48,0),(xx-w*.36,0)],brass,2)
  glyph=Pen(44,60,4,22,30)
  glyph.text(0,-1,letter,iris if not j and f<7888 else sea,20+19*k)
  img=glyph.im.resize((176,round(240*max(.026,u))),I.Resampling.LANCZOS)
  p.im.alpha_composite(img,(round(4*(84+xx-22)),round(4*84-img.height/2)))
 if k>.63 and f>=7890:
  p.text(0,-31,'18',wood,14)
  p.l([(-18,-29),(-12,-29)],brass,1.2);p.l([(12,-29),(18,-29)],brass,1.2)
 if k>.42:
  z=base+7
  p.l([(-w,z),(w,z)],wood,1)
  p.poly([(-5,z),(0,z-5),(5,z),(0,z+5)],wheat,wood)
 return p.done()
def apply(f,rgb):
 if f<7852 or f>7975:return rgb
 if f<7883:
  m=q(f,7852,7861)*(1-q(f,7875,7879))
  n=q(f,7860,7869)*(1-q(f,7878,7883))
  for xx,yy,k in [(443,281,m),(530,362,n)]:
   sub=rgb[yy-10:yy+9,xx-16:xx+16]
   mask=(sub[:,:,0]<140)&(sub[:,:,2]<167)
   sub[mask]=(1-k)*sub[mask]+k*np.array([113,51,135])
   mark(rgb,xx,yy,k)
  if 7860<f<7879:
   g=q(f,7860,7870);p=Pen(128,76,3,16,7)
   pts=[(0,0),(0,12),(87*g,12),(87*g,12+35*q(f,7868,7874))]
   p.l(pts,brass,1);p.dot(*pts[-1],2.9,wheat,wood,1)
   composite(rgb,p.done(),427,299,(1-q(f,7874,7879))*m)
 if f<7878:return rgb
 target=430+351*q(f,7900,8040)
 if f<7924:
  k=seq(f,7878,0,7892,1,7906,1,7924,0)
  x=seq(f,7878,530,7893,410,7905,430,7924,target)
  y=seq(f,7878,362,7893,254,7905,254,7922,307,7924,305)
  # draw follower spindle and bearing as the baseline turns into a ruler
  active=q(f,7884,7895)*(1-q(f,7910,7922))
  if active>0:
   p=Pen(80,156,3,40,0)
   p.l([(0,0),(0,124)],wood,5.5);p.l([(0,0),(0,124)],wheat,3)
   for j in range(9):p.l([(-5,72+5*j),(5,72+5*j)],brass,.9)
   p.dot(0,124,7,wheat,sea,1.5);p.dot(0,124,3,sea)
   composite(rgb,p.done(),x-40,236,active)
  im=stamp(f,k)
  sk=seq(f,7878,.56,7884,1,7913,1,7924,.82)
  size=round(168*sk)
  im=im.resize((size,size),I.Resampling.LANCZOS)
  composite(rgb,im,x-size/2,y-size/2,q(f,7877,7881)*(1-q(f,7917,7924)))
 if f>=7918:
  eye=seq(f,7896,149,7938,284,7982,555,8010,606,8040,781)
  k=q(f,7918,7924)*q(target-eye,107,132)
  p=Pen(78,48,4,39,22)
  p.text(0,-2,'Ar',leaf,21)
  p.l([(-16,13),(16,13)],chrome,1.3)
  p.poly([(-3.7,13),(0,9.3),(3.7,13),(0,16.7)],wheat,wood)
  composite(rgb,p.done(),target-39,283,k)
 return rgb

