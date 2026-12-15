from headers import *
rules=[(75,0,1227,1048,1234,1144,1187),(1500,1227,2487,998,1238,1130,1197),(2581,2487,3292,992,1232,1127,1191),(3450,3292,4555,968,1266,1136,1217),(4810,4555,5321,968,1266,1136,1217),(7130,7013,8273,960,1244,1124,1194)]
def scores():
 a=raw();scores={}
 for k,(f,l,r,x0,x1,ta,tb) in enumerate(rules):
  cut=a[l:r,6:29,ta-860:tb-860].astype('f').reshape(r-l,-1)
  cut-=cut.mean(axis=1)[:,None]
  z=cut[f-l];den=np.maximum(np.linalg.norm(cut,axis=1),20)
  cor=(cut@z)/(den*np.linalg.norm(z))
  scores[k]=(l,cor)
  show=((np.abs(cor)>.46)).astype('uint8');starts=np.where(show!=np.roll(show,1))[0]
  print(f,'strong',[(l+v,round(float(cor[v]),2)) for v in starts[:60]],'weak',[(l+v,round(float(cor[v]),2)) for v in np.where((abs(cor)>.1)&(abs(cor)<.46))[0][:20]])
  labels=(cor>.4).astype(int)-(cor<-.4).astype(int)
  print('ranges',[(int(i)+l,int(labels[i])) for i in [0,*np.where(np.diff(labels)!=0)[0][:35]+1]])
 return scores
if __name__=='__main__':scores()

