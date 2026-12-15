from sequence import *
import csv
report=json.loads((D/'verification.json').read_text())
master=D/'09_F8273-8426_lossless.mkv'
assert report['master']==m.sha(master)
assert report['dog_source']==(C/'pup_sha.txt').read_text()
snap={}
want={0,60,73,85,90,8272,8273,8281,8294,8307,8324,8329,8330,8331,8338,8339,8347,8348,8355,8359,8364,8371,8374,8378,8379,8384,8392,8401,8408,8412,8413,8414,8417,8418,8426,8427,8429,8442}
for i,im in enumerate(m.frames(D/'09_opening_compare.mp4',0,327)):
    f=i if i<112 else i+8245-112
    if f in want or 8414<=f<=8426:snap[f]=im
def chart(ids,p,cols,w,roi=None):
    board=None
    for i,f in enumerate(ids):
        t=snap[f]
        if roi:t=t.crop(roi)
        h=round(w*t.height/t.width)
        if board is None:board=I.new('RGB',(cols*w,(h+22)*math.ceil(len(ids)/cols)),INK)
        x=i%cols*w;y=i//cols*(h+22)
        board.paste(t.resize((w,h),L),(x,y))
        ImageDraw.Draw(board).text((x+6,y+h+2),'F%04d'%f,font=sc.font(13),fill='#eee9df')
    board.save(D/p,quality=96)
chart([8294,8331,8359,8374,8379,8408,8414,73,85],'09_board.jpg',3,480)
chart([8272,8273,8281,8330,8331,8338,8339,8347,8348,8355,8359,8364,8371,8374,8378,8379,8384,8392,8408,8413,8414,8417,8418,8426,8427,8429,8442],'seams.jpg',3,360)
chart([8413,8414,8417,8426,0,73,85,90],'alignment.png',4,342,(824,247,1166,427))
def purple(a):
 r=np.asarray(a).astype('int16');r0=r[296:390,982:1009,:];h=(r0[:,:,2]-r0[:,:,1]>50)&(r0[:,:,0]-r0[:,:,1]>6)
 x=np.nonzero(h.sum(0)>65)[0]+982;y=np.nonzero(h.sum(1)>2)[0]+296
 return [int(x.min()),int(x.max()),int(y.min()),int(y.max())]
data={}
for f in [0,73,*range(8414,8427)]:
 v=purple(snap[f])
 assert abs((v[0]+v[1])/2-995)<1.5 and abs(v[2]-298)<=1 and abs(v[3]-385)<=1
 data[f]=v
pal=np.array([156,106,247])
for f,a in enumerate(m.frames(master,0,153),8273):
 p=np.asarray(a)[298:386,993:998]
 if f>=8414:assert (p==pal).all()
 if f<8377:assert (p==pal).all(2).sum()<5
def roi(f,l,r):
 return np.asarray(snap[f]).astype('int16')[36:112,l:r]
for f in [8331,8359,8414,8426]:
 assert abs(roi(f,906,1085)-roi(8294,906,1085)).mean()<2.5
for f,g in [(8294,8331),(8331,8359),(8359,8384),(8413,8414)]:
 assert abs(roi(f,516,700)-roi(g,516,700)).mean()>1
(D/'decoded_caret.json').write_text(json.dumps(data,indent=2))
print(data)
