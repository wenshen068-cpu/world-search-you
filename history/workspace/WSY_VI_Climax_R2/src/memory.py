from press import *
from key import *
def panes(f):
 pic('board')
 t=1-q(f,5593,5624);u=q(f,5681,5697)
 big=q(f,5660,5664)
 for i in range(4):
  sx=2*(i%2)-1;sy=2*(i//2)-1
  x=640+sx*(277+470*t+u*690);y=362+sy*(119+245*t+u*336)
  with tr(x,y,(-5 if sx==sy else 5)*t):
   col=[U,N,N,U][i]
   box(-262,-107,536,224,a(N,.22))
   box(-267,-112,534,224,W,N,3)
   box(-266,-112,532,32,col)
   tag(['01 / BRACE','02 / CAP','03 / SILL','04 / RETURN'][i],-180,-96,15,W)
   for j in range(3):box(190+j*22,-103,14,14,[P,V,G][j],N,.6)
   with tr():
    clip(-264,-80,528,189)
    if i<3:pic('obj'+str(i),-235,-78)
    else:
     # Same return key as the close-up.
     dial(15,8,116,7,G)
     lever(-8,79,-7+3*sin(f*.066),1.09)
     cross(-8,86,9)
    for j in [-1,1]:
     for k in range(21):line(254*j,-65+k*8,(246 if k%5 else 236)*j,-65+k*8,T,.9)
    for j in [-1,1]:cross(j*219,86,8,T)
 if f<=5681:
  cross(640,380,22,U)
  if f>=5624:
   line(640,335,640,358,U,1)
   ln([(640,380),(623,416),(634,411),(634,434),(646,434),(646,411),(657,416),(640,380)],a(U,.66),1.7)
  cursor(640-68*q(f,5637,5657),380,-18*t-10*sin(pi*q(f,5637,5657)))
  if 5597<=f<5661:
   title=next(t for l,t in [(5655,'SEARCHING FOR YOU'),(5648,S),(5635,'SEARCHING'),(5622,"I'M SEARCHING FOR"),(5607,"I'M SEARCHING"),(5597,"I'M")] if f>=l)
   cap(title,640,83,31)
  if big:
   h=61*big
   word('EVERYWHERE',646,83,1064*big,h,G,'b')
   word('EVERYWHERE',636,80,1064*big,h,V,'b')
   word('EVERYWHERE',640,79,1064*big,h,N,'b')
   for j in [-1,1]:
    box(640+j*590-36,75,72,8,U);box(640+j*590-36,89,72,4,G)
  if f>=5661:cap('Searching for you',640,636,22)
  bezel(f,'ALIGN')
def first(f):
 if f<5700:panes(f)
 if f>=5682:instrument(f)
if __name__=='__main__':
 sample(first,[5639,5666,5693,5710,5723,5749,5755,5786,5809],'keys')
