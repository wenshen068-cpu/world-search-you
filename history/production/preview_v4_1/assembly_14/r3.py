from localqa import *
from check_local import show
p=D/(full+'.mp4')
show(p,3292,[3346,3360,3786,3836,3840,3945,4024,4034,4088],'pose',None,352,3)
show(p,3292,[4152,4187,4206,4222,4223,4246,4369,4395,4427,4430,4440,4536],'alert',None,330,3)
show(p,3292,[4914,4926,4934,4947,4960,4968,5088,5091,5093,5144,5152,5207],'type',None,330,3)
show(p,3292,[5144,5152,5196,5207,5209,5320],'bottom',(0,619,1280,720),560,2)
a=next(readcap(V/'76/76.mp4',1,804));b=next(readcap(p,1))
img=np.hstack([a[295:592,307:601],b[295:592,307:601]])
cv.imwrite('garden.png',img)
z=list(readcap(p,72,4449-3292))
print('hold max',max(cv.norm(im,z[0],cv.NORM_INF) for im in z))
print('seam',np.max(cv.absdiff(next(readcap(p,1,1262)),next(readcap(p,1,1263)))))
