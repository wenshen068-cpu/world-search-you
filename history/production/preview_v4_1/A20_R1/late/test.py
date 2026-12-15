import sys
sys.path.insert(0,'..')
import scene as m
import cv2 as cv
from PIL import Image as I,ImageDraw
cap=cv.VideoCapture(str(next((m.V/'assembly_19').glob('*A19.mp4'))))
fs=[6501,6528,6557,6577,6618,6634,7228,7336,7351,7400,7732,7758,7764,7774,7783,7796,7805,7827,7836,8280,8326,8335,8356,8372,8381,8411,8426]
z=I.new('RGB',(1200,9*225))
for i,f in enumerate(fs):
 cap.set(1,f);a=I.fromarray(cap.read()[1][:,:,::-1]);r=m.render(f,a);assert r.mode=='RGB'
 if f in (8356,7796,6557):r.save('%s.png'%f)
 r.thumbnail((400,225));x=i%3*400;y=i//3*225;z.paste(r,(x,y));ImageDraw.Draw(z).text((x,y),str(f),'red')
z.save('test.jpg',quality=93)
