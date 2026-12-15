import cv2 as cv,numpy as np,json,ast
from pathlib import Path
cv.setNumThreads(1)
a=cv.imread('cache/skin.png',-1)
y,x=np.indices(a.shape[:2])
# Separate the continuous cast shadow from the belly, including the table ink at y=845.
bottom=np.interp(x,[180,235,265,305,340,380,420,490,550,620,660,690,716,728,750],[729,747,805,823,835,846,854,862,865,860,851,843,817,795,790])
mask=((a[:,:,3]>80)&(a[:,:,2]<183)&(y<bottom)&(x<=728)).astype('uint8')
cs=cv.findContours(cv.morphologyEx(mask,cv.MORPH_CLOSE,np.ones((4,4),np.uint8),anchor=(1,1)),cv.RETR_EXTERNAL,cv.CHAIN_APPROX_SIMPLE)[0]
mask[:]=0
cv.drawContours(mask,[max(cs,key=cv.contourArea)],-1,255,-1)
a[:,:,3]=cv.GaussianBlur(mask,(3,3),.52)
cv.imwrite('cache/egg.png',a)
# Two source pixels per original PSD pixel, with new engraving at native double resolution.
z=cv.resize(a[620:880,180:740],(1120,520),interpolation=cv.INTER_LANCZOS4)
Y,X=np.indices(z.shape[:2])/2
X+=180; Y+=620
def printink(condition,col,weight):
 z[condition,:3]=z[condition,:3]*(1-weight)+np.array(col[::-1])*weight
body=(X>351+14*np.sin(Y*.06))&(z[:,:,3]>0)
q=(X-527)/208
r=(Y-764-14*q*q)/103
printink(body&(r>.04)&((Y+.34*X+29*q*q+7*r*r)%3.7<.85),(162,99,244),.55)
printink(body&(r>.41)&((Y-.52*X-31*q*q)%4.8<.9),(197,155,254),.52)
printink(body&(r<-.53)&((Y+45*q*q)%4<.7),(190,115,250),.45)
edge=cv.erode(z[:,:,3],np.ones((5,5),np.uint8))
printink((z[:,:,3]>120)&(edge<100),(191,144,255),.85)
for x1,y1,x2,y2 in [(192,659,285,737),(269,690,349,643),(269,702,368,686),(270,719,392,754),(280,740,331,808)]:
 for j in range(3):
  t=np.linspace(.06,.97,80)
  pts=np.stack([x1+(x2-x1)*t-180,y1+(y2-y1)*t+(j*4-10)*np.sin(t*np.pi)-620],1)
  m=np.zeros(z.shape[:2],np.uint8)
  cv.polylines(m,[np.int32(pts*2)],False,255,2,cv.LINE_AA)
  printink(m>100,(255,243,218) if j==0 else (174,126,229),.86)
cv.imwrite('cache/plate2x.png',z)
# Extract real rear-lock engraving as a transparent single-ink print.
hair=cv.imread('cache/flow.png',-1)[372:753,1122:1584]
lum=cv.cvtColor(hair,cv.COLOR_BGRA2GRAY)
ink=cv.max(cv.Canny(lum,42,100),cv.Canny(hair[:,:,3],70,180))
hair[:,:,3]=cv.min(ink,hair[:,:,3])
hair[:,:,:3]=(255,185,218)
cv.imwrite('cache/filaments.png',hair)
for n in ast.parse(Path('../59/render.py').read_text('utf8')).body:
 if isinstance(n,ast.Assign) and getattr(n.targets[0],'id','')=='paths':
  Path('cache/w4.json').write_text(json.dumps(ast.literal_eval(n.value)))
