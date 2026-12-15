from build import *
frames=[621,1924,3096,3685,5257,5470,6604,7794,8359]
origins=[(860,275),(890,250),(940,155),(910,125),(830,120),(550,340),(345,374),(911,300),(830,185)]
ons=[624,1929,3102,3692,5265,5476,6618,7809,8379]
def read(f):
 runs=sum([json.loads((D/(t+'.json')).read_text()) for t in ['early','late','vi']],[])
 l,p=next((l,D/name) for l,h,name in runs if l<=f<=h)
 v=cv.VideoCapture(str(p));v.set(1,f-l)
 return v.read()[1]
def grid():
 a=[]
 for f,(x,y) in zip(frames,origins):
  im=read(f)[y-120:y+120,x-160:x+160].copy()
  for i in range(0,320,20):
   for j in range(0,240,20):
    cv.circle(im,(i,j),1,(0,255,0),-1)
   if i%40==0:cv.putText(im,str(x-160+i),(i,15),0,.4,(0,0,255),1)
  for j in range(40,240,40):cv.putText(im,str(y-120+j),(0,j),0,.4,(0,0,255),1)
  a.append(im)
 cv.imwrite('locator.png',np.vstack([np.hstack(a[i:i+3]) for i in (0,3,6)]))
if __name__=='__main__':grid()


