from wbase import *
import csv
def look(frames,filename='headers',src=BASE):
 cap=cv.VideoCapture(str(src))
 out=[]
 for f in frames:
  cap.set(cv.CAP_PROP_POS_FRAMES,f);ok,img=cap.read()
  if img.shape[0]!=720:img=cv.resize(img,(1280,720),interpolation=cv.INTER_AREA)
  h=img[:44]; bot=img[673:720]
  a=np.vstack((np.hstack([h[:,:331],h[:,890:]]),np.hstack([bot[:,:331],bot[:,890:]])))
  arr=np.full((96,789,3),26,np.uint8)
  cv.putText(arr,str(f),(4,45),0,.53,(255,229,201),1,cv.LINE_AA)
  arr[:91,61:782]=a
  out.append(arr)
 if len(out)%2:out.append(arr*0)
 I.fromarray(np.vstack([np.hstack(out[k:k+2])for k in range(0,len(out),2)])[:,:,::-1]).save(ROOT/'qa'/f'{filename}.jpg',quality=93,subsampling=0)
 cap.release()
if __name__=='__main__':
 look([0,80,210,452,602,650,922,1170,1272,1830,1900,2102,2577,3072,3150,3493,3675,4038,4362,4712,5006,5230,5291,5374,5550,5845,6166,6276,6677,6950,7102,7487,7790,7911,8182,8325])

