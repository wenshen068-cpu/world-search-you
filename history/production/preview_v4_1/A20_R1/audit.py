from build import *
def sheet(frames,tracks,w=320,n=3):
 runs=sum([json.loads((D/(t+'.json')).read_text()) for t in tracks],[])
 a=[]
 for f in frames:
  l,p=next(((l,D/name) for l,h,name in runs if l<=f<=h),(0,A))
  v=cv.VideoCapture(str(p));v.set(1,f-l)
  im=cv.resize(v.read()[1],(w,w*9//16),interpolation=cv.INTER_AREA);v.release()
  cv.putText(im,str(f),(10,25),0,.5,(0,0,255),1)
  a.append(im)
 cv.imwrite('panel.jpg',np.vstack([np.hstack(a[i:i+n]) for i in range(0,len(a),n)]))
if __name__=='__main__':sheet(list(map(int,sys.argv[2:])),sys.argv[1].split(','))
