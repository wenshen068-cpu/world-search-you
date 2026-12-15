from render import *
c=cv.VideoCapture('84.mp4');c.set(1,3993-3292)
d={}
for f in range(3993,4022):
 a=c.read()[1];m,j,h=comb(f)
 z=I.new('RGB',(1280,720),'white');songline(z,f)
 mask=cv.dilate(np.uint8(np.any(np.asarray(z)!=255,axis=2)),np.ones((5,5),np.uint8))
 roi=np.s_[90:j-1,m-6:m+344]
 p=cv.inRange(cv.cvtColor(a[roi],cv.COLOR_BGR2HSV),(125,85,75),(165,255,255))
 d[f]=[int(np.count_nonzero(p)),int(np.count_nonzero(p*(1-mask[roi])))]
print(d)
Path('comb_check.json').write_text(json.dumps(d,indent=2))
assert not any(v[1] for v in d.values())
