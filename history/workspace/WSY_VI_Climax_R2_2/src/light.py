from package import *
cv.setNumThreads(1)
v=np.arange(256,dtype='f')/255;v=np.where(v<=.04045,v/12.92,((v+.055)/1.055)**2.4)
luts=[v*w for w in (.2126,.7152,.0722)]
def luma(a):return sum(cv.LUT(c,l) for c,l in zip(cv.split(a),luts))
def count(x,p):return cv.countNonZero(cv.inRange(x,p,p))
def pngs(l,h):
 for f in range(l,h+1):
  yield f,cv.cvtColor(cv.imdecode(np.fromfile(P/f'{f}.png',dtype=np.uint8),1),cv.COLOR_BGR2RGB)
def metrics(seq):
 prev=None;rows={}
 for f,x in seq:
  y=luma(x)
  area=cv.countNonZero(cv.compare(cv.absdiff(y,prev),.10,cv.CMP_GE))/y.size if prev is not None else 0
  rows[f]=dict(area=round(area,7),Y=round(float(y.mean()),6),black=count(x,(0,0,0)),red=count(x,(225,68,92)))
  prev=y
 return rows
def tally(rows,l,h):
 ev=[f for f in rows if l<=f<=h and rows[f]['area']>=.25]
 return dict(events=ev,max30=max(sum(i<=k<i+30 for k in ev) for i in range(l,h+1)),black=sum(rows[f]['black'] for f in range(l,h+1)),red=sum(rows[f]['red'] for f in range(l,h+1)))
if __name__=='__main__':
 l,h=map(int,sys.argv[1:3]); rows=metrics(pngs(l-1,h))
 print(tally(rows,l,h))
 if h-l<150:
  for k,d in rows.items():print(k,round(100*d['area'],1),round(100*d['Y'],1))

def decode(path,l,h):
 cmd=['ffmpeg','-nostdin','-threads','3','-v','error','-i',path,'-pix_fmt','rgb24','-f','rawvideo','-']
 with sp.Popen(cmd,stdout=sp.PIPE) as p:
  for f in range(l,h+1):
   buf=p.stdout.read(1280*720*3)
   yield f,np.frombuffer(buf,dtype='uint8').reshape(720,1280,3)
  assert not p.stdout.read() and p.wait()==0

