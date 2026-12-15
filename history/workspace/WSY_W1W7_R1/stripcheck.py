from wbase import *
def strip(frames,box,scale=1,src=BASE):
 cap=cv.VideoCapture(str(src));arr=[]
 x,y,u,v=box
 for i in frames:
  cap.set(1,i)
  fr=cap.read()[1][y:v,x:u,::-1]
  z=cv.resize(fr,None,fx=scale,fy=scale,interpolation=cv.INTER_AREA)
  z=cv.copyMakeBorder(z,0,0,46,0,cv.BORDER_CONSTANT)
  cv.putText(z,str(i),(3,16),cv.FONT_HERSHEY_SIMPLEX,.5,(255,181,87),1,cv.LINE_AA)
  arr.append(z)
 return np.vstack(arr)
if __name__=='__main__':
 groups=[([1560,1565,1584,1590,1608,1618,1634],(300,58,875,248),.75),([1974,1983,1987,1990,2028],(0,50,580,268),.75),([3632,3639,3646,3654,3664,3689,3698],(40,618,704,692),.84),([4034,4045,4055,4072,4090,4103],(590,46,1195,122),.93),([7350,7354,7367,7378,7390,7417],(19,39,1258,138),.6),([7765,7776,7782,7796,7823],(25,62,814,150),.84)]
 for j,(fs,box,sc) in enumerate(groups):
  I.fromarray(strip(fs,box,sc)).save(f'qa/ts{j}.jpg',quality=94)

