"""Inspection crops. R4 labels correspond to the input frames passed into gardenpass."""
from garden_review import *
import gardenpass as gp
def panel(tiles,dst):
    I.fromarray(np.vstack(tiles)).save(P/dst,quality=97,subsampling=0)
def row(f,left,right):
    images=[]
    for im,txt in [(left,'R4'),(right,'R5')]:
        if 5559<=f<=5593:txt='Pursuit R3' if txt=='R4' else 'R5'
        extra='     window_pic(2)' if f==5593 else ''
        h,w=im.shape[:2]
        bar=np.full((27,w,3),(31,28,52),'uint8')
        cv.putText(bar,f'{txt}     F{f}{extra}',(12,20),0,.55,(255,239,181),1,cv.LINE_AA)
        images.append(np.vstack([bar,im]))
    return np.hstack(images)
images=[]
for f,x,y in [(3358,232,172),(3624,290,179),(7090,222,172),(7433,235,172)]:
    a=image(f)
    b=gp.apply(f,a.copy())
    images.append(row(f,a[y:y+400,x:x+490],b[y:y+400,x:x+490]))
panel(images,'garden-ab.jpg')
images=[]
for f,x,y in [(5559,70,0),(5588,0,99),(5593,0,0)]:
    a=np.array(I.open(P/f'orig{f}.jpg'))
    b=np.array(I.open(P/f'new{f}.jpg'))
    images.append(row(f,a[y:y+488,x:x+560],b[y:y+488,x:x+560]))
panel(images,'sill-ab.jpg')

