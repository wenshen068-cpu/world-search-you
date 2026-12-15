from wbase import *
def scan():
 path=ROOT/'work/top.y8'
 if not path.exists():
  sp.run(ff(['-threads',4,'-i',BASE,'-an','-filter_threads',2,'-vf','crop=420:44:860:0,extractplanes=y','-pix_fmt','gray','-f','rawvideo',path]),check=True)
def raw():return np.memmap(ROOT/'work/top.y8',mode='r',dtype='uint8').reshape((-1,44,420))
def header(samples,name='types',size=(210,1280)):
 cap=cv.VideoCapture(str(BASE))
 rows=[]
 for f in samples:
  cap.set(cv.CAP_PROP_POS_FRAMES,f)
  ok,a=cap.read()
  v=np.zeros((48,60+size[1]-size[0],3),'uint8')
  v[:44,60:]=a[:44,size[0]:size[1]]
  cv.putText(v,str(f),(3,24),0,.53,(255,255,255),1,cv.LINE_AA)
  rows.append(v)
 I.fromarray(np.vstack(rows)[:,:,::-1]).save(ROOT/'qa'/f'{name}.png')
def analyze():
 a=raw()
 print('count',len(a))
 for f,l,r in [(10,0,1227),(1425,1227,2487),(2705,2487,3292),(3418,3292,4555),(4670,4555,5321),(7146,7013,8273)]:
  t=a[f]
  v=t[7:31,:]
  sig=np.percentile(v,98,axis=0)-np.percentile(v,2,axis=0)
  idx=np.where(sig>60)[0]+860
  print(f,[(int(c[0]),int(c[-1])) for c in np.split(idx,np.where(np.diff(idx)>4)[0]+1) if len(c)])
if __name__=='__main__':
 if 'scan'in sys.argv:scan();analyze()
 else:header([4,67,150,246,502,672,1156,1255,1698,2126,2591,3142,3300,3425,4069,4274,4360,4540,4721,5126,5280,7041,7712,7900,8059,8184])

