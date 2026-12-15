"""The pin is the eye target. The last ink blocks actually travel *behind* it.
Coordinates arrive in screen space after the camera and reflection transforms."""
import math, os, json
from pathlib import Path
import numpy as np
import cv2 as cv
from PIL import Image, ImageDraw
from star_exit import draw_memory_pin
# entry, resolve, departure, clear, last line, last pin, last intact frame, reserved
TIME={
 1:(555,564,613,625,626,634,630,.73),
 2:(1856,1865,1917,1930,1931,1939,1935,.70),
 3:(3021,3032,3090,3103,3105,3112,3108,.68),
 4:(3599,3610,3680,3693,3695,3702,3698,.68),
 5:(5198,5209,5254,5266,5268,5275,5271,.67),
 7:(6502,6514,6604,6619,6622,6634,6623,.39),
 8:(7754,7759,7795,7810,7814,7831,7815,.054),
 9:(8273,8285,8360,8379,8426,8413,8387,.045)}
PURPLE=(156,106,247)
def clamp(t):return min(1.,max(0.,t))
def ease(t):
    u=clamp(t);return u*u*(3-2*u)
def over(b,z):
    if b.mode=='RGBA':b.alpha_composite(z)
    else:b.paste(z,(0,0),z)
def pixel_entry(b,z,f,n,start,full):
    t=(f-start)/(full-start)
    if t<=0:return
    # Preserve original cell registrations throughout; add whole cells, never opacity ramps.
    scale=(40,20,10,5)[min(3,int(t*4))]
    w,h=z.size
    coarse=z.resize((w//scale,h//scale),Image.Resampling.BOX)
    a=np.array(coarse)
    y,x=np.indices(a.shape[:2])
    r=((x*57+y*83+x*y*7+n*37)%101)/101
    a[:,:,3]=np.where((a[:,:,3]>54)&(r<t*2.7),178 if n==7 else 255,0)
    over(b,Image.fromarray(a).resize((w,h),Image.Resampling.NEAREST))
def position(n,bun):
    return (995,342) if n==9 else tuple(map(round,bun))
def flight(b,z,f,n,star,bun,height,begin,end,trace):
    sx,sy=star;bx,by=bun
    # Stable, deterministic lattice. Each cell becomes a rigid tile on its launch frame.
    side={1:14,2:14,3:12,4:10,5:12,7:8,8:12,9:10}[n]
    W,H=z.size
    w,h=round(W/side),round(H/side)
    small=np.array(z.resize((w,h),Image.Resampling.BOX))
    y,x=np.nonzero(small[:,:,3]>26)
    if not len(x):return
    xx=(x+.5)*(W/w);yy=(y+.5)*(H/h)
    col=small[y,x].copy()
    u=(x*104729+y*2269+7919*x*y+317*n)%1049/1049.
    v=(x*13+y*71+x*y*19+n*53)%97/97.
    dx,dy=xx-bx,yy-by
    span=np.hypot(dx,dy)
    d=end-begin
    # Eye side and the bun are protected; mirror the face mask for the tank.
    direction=1 if bx>=sx else -1
    face=(((xx-sx+direction*1.16*height)/(2.10*height))**2+
          ((yy-sy-(-1 if n==7 else 1)*.95*height)/(1.84*height))**2)<1
    cover=(abs(dx)<max(20,height*.48)) & (abs(dy)<max(37,height*.87))
    outer=(span>height*3.7)&(~face)
    start=np.where(outer,begin+np.floor(u*2.8),begin+2+np.floor(u*2.6))
    start=np.where(face,begin+int(.43*d)+np.floor(u*2),start)
    if n==8:
        protect=face|((xx>635)&(xx<963)&(yy>115)&(yy<446))
        start=np.where(protect,7803+np.floor(u*2),start)
    start=np.where(cover,end-3+np.floor(u*1.8),start)
    # Several arrivals overlap the next group. Long journeys overtake short ones.
    arrival=np.maximum(start+2,end-1-np.floor(v*np.where(face,3.,5.)))
    arrival=np.minimum(arrival,end)
    started=f>=start
    gone=started&(f>=arrival)
    # Selected actual pixels run under the pin, out beyond its tip and into the caret.
    if trace is not None:trace['tiles']=int(len(x))
    pick=np.flatnonzero((direction*(sx-xx)>height*.44)&(abs(yy-sy)<height*1.7)&(~cover)&(col[:,3]>105))
    if len(pick):
        pick=pick[np.argsort(u[pick])[:6]]
        start[pick]=np.maximum(begin+1,np.minimum(start[pick],end-6))
        if n==8:start[pick]=np.maximum(7803,start[pick])
        arrival[pick]=end-(np.arange(len(pick))%2)
    started=f>=start
    # Keep untouched regions drawn at original resolution up to their own launch.
    cells=(small[:,:,3]>(26 if f>begin+1 else 0)).astype(np.uint8)
    cells[y[started],x[started]]=0
    mask=cv.resize(cells,(W,H),interpolation=cv.INTER_NEAREST)
    body=np.array(z)
    body[:,:,3]*=mask
    over(b,Image.fromarray(body))
    live=started&(f<arrival)
    p=np.clip((f-start)/np.maximum(1,arrival-start),0,1)
    k=p*(.36+.64*p)
    bow=(u-.5)*np.minimum(100,span*.47)*np.sin(p*np.pi)
    xa=xx-dx*k+bow*(dy/np.maximum(span,1))
    ya=yy-dy*k-bow*(dx/np.maximum(span,1))+(v-.5)*25*k
    if len(pick):
        a=np.arange(len(pick))
        # Last three samples: behind the centre, beyond the tip, then near the line.
        u0=np.clip((f-start[pick])/np.maximum(1,arrival[pick]-start[pick]-3),0,1)**1.38
        u1=np.clip((f-arrival[pick]+3)/3,0,1)
        xa[pick]=xx[pick]*(1-u0)+sx*u0+(bx-sx)*u1**.68
        ya[pick]=yy[pick]*(1-u0)+(sy+(a-2.5)*3)*u0+(by-sy+(a-2.5)*3)*u1
        if trace is not None:
            trace['trail']=[[int(x[i]),int(y[i]),round(float(xa[i]),2),round(float(ya[i]),2),int(arrival[i])] for i in pick if live[i]]
    # Dense grains are drawn first, with distinct, late slivers on top.
    canvas=Image.new('RGBA',(W,H));pen=ImageDraw.Draw(canvas)
    radii=(side*.54)*(1-.58*p**2)
    radii[pick]=np.maximum(1.5,radii[pick]*.83)
    for i in np.flatnonzero(live)[np.argsort(p[live])]:
        r=radii[i];a=xa[i];c=ya[i]
        color=tuple(map(int,col[i,:3]))+(178 if n==7 else 255,)
        pen.rectangle((round(a-r),round(c-r),round(a+r)-1,round(c+r)-1),color)
    over(b,canvas)
def memory(b,z,f,n,star,bun,height,angle=0,flip=False):
    entry,full,begin,end,stop,last,last_intact,_unused=TIME[n]
    if f<entry or f>max(stop,last):return b
    bx,by=position(n,bun)
    sx,sy=map(float,star)
    log=os.getenv('A21_LOG')
    rec={} if log else None
    # No exposed edge during sparse entry. Until the last hair plate moves, the line
    # is clipped completely by that plate, irrespective of the source's alpha fringe.
    line=end-2<=f<=stop
    length={1:70,2:64,3:56,4:50,5:64,7:48,8:56,9:88}[n]
    if line:
        ImageDraw.Draw(b).rectangle((bx-2,by-length//2,bx+2,by+length//2-1),PURPLE)
    if f<full:pixel_entry(b,z,f,n,entry,full)
    elif f<begin:over(b,z)
    elif f<end:flight(b,z,f,n,(sx,sy),(bx,by),height,begin,end,rec)
    k=float(entry<f<=last)
    if k: draw_memory_pin(b,n,f,sx,sy,height,angle,flip)
    if log:
        rec.update(n=n,f=f,star=[sx,sy],height=float(height),angle=float(angle),k=k,line=[bx,by,length] if line else None,bun=[bx,by])
        with open(log,'a',encoding='utf8') as fp:fp.write(json.dumps(rec)+'\n')
    return b
