from crown import *
import render as r
rgb=np.asarray(I.open(raw).convert('RGB')).astype('f')
a=np.clip((250-rgb.min(2))/49,0,1)
rgb=np.clip(255+(rgb-255)/np.maximum(a[:,:,None],.01),0,255)
ref=I.fromarray(np.uint8(np.dstack((rgb,a*255)))).resize((390,390),L)
assert ref.tobytes()==rest().tobytes()
with open('registration.csv','w',newline='') as fp:
 w=csv.writer(fp)
 w.writerow(['F','x','y','width','height','rgba_diff_px_before_tools','bend_x','bend_y','final_rgb_sha256'])
 for f in [3980,3999,4009,4088,4112]:
  seen=[]
  def capture(b,z,x,y):
   if (x,y,z.size)==(348,218,(390,390)):
    seen.append(int(np.any(np.asarray(z)!=np.asarray(ref),axis=2).sum()))
   put(b,z,x,y)
  r.put=capture
  try:b=r.frame(f)
  finally:r.put=put
  assert seen==[0],(f,seen)
  w.writerow([f,348,218,390,390,seen[0],*crown(f,510,245,r.angle(f),r.angle(f-2)-r.angle(f))[1],hashlib.sha256(b.tobytes()).hexdigest()])
