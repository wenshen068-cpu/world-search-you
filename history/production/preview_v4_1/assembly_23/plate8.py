from core23 import *
sys.path.insert(0,str(wind))
import air as a
a.cursor=a.desk=lambda *a,**kw:None
label,track=a.label,a.track
def corrected(f):
 a.label=lambda x,y,*args,**kw:label(x,518 if x==640 and y==536 else 648 if x==640 and y==599 else y,*args,**kw)
 a.track=lambda text,x,y,*args,**kw:track(text,x,518 if text.startswith('ATMOS_RATIO') else y,*args,**kw)
 return a.printFrame(f,a.air,1.5)
def revision():
 sl=np.s_[487:552,291:989]
 for f,z in native(8,8040,8150):
  r=corrected(f)
  assert np.mean(cv.absdiff(z[493:500,340:944],r[493:500,340:944]))<10
  z[sl]=r[sl]
  yield f,z
if __name__=='__main__':renderpatch('VIII_label',8040,8150,revision(),[8040,8118,8150])

