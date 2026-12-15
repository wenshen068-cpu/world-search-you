from pursuit import *
from splice import clip as frames
ref=HERE/'R3_VI_F5321-6220.mkv'
p=[];diffs=[];bad=[];lines=[]
for f,im in enumerate(frames(ref,61,488),5382):
 rgb0=im[:,:,::-1]
 if f>=5392 and f<=5521:
  x,y,h=stagepin(f);x=round(x);y=round(y);h=round(h)
  u,r=jewel(h);mask=u[:,:,3]==255
  if not np.array_equal(rgb0[y-r:y+r,x-r:x+r,:][mask],u[:,:,:3][mask]):diffs.append(f)
 if 5471<=f<=5508 and (rgb0[315:380,694:698]==np.array([166,106,247])).all():lines.append(f)
 if cv.countNonZero(cv.inRange(im,(92,68,225),(92,68,225))):bad.append(f)
 if 5410<=f<=5454:
  p.append((f,int(np.count_nonzero((rgb0[552:576,940:1000,0]>240)&(rgb0[552:576,940:1000,1]>140)))))
print('pin mismatches',diffs,'caret',lines,'forbidden',bad,'name residual gold',p[-5:])
assert not diffs and not bad and lines==[5476,5477,5478,5479]
