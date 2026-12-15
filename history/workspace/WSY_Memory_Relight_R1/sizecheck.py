from engine import *
s=Session(5);current=0
def local(b,z,f,n,star,bun,h,angle=0,flip=False):
 x,y=star
 off=[(0,0),(7,-5),(10,-6)][current]
 star=(x+off[0],y+off[1])
 s.remember(b,z,f,n,star,bun,[88,108,118][current],angle,flip)
s.scene.memory=local
board=I.new('RGB',(3*397,2*353))
for j,f in enumerate((5214,5248)):
 for i in range(3):
  current=i
  a=s.draw(f)
  board.paste(I.fromarray(a[79:432,751:1148]),(397*i,353*j))
board.save('wear_test.png')

