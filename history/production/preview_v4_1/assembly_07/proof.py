from localqa import *
from PIL import Image,ImageDraw
P=parts[2][3]
def grid(name,ids,w,cols,crop=None):
 h=round(w*((crop[3]-crop[1])/(crop[2]-crop[0]) if crop else 9/16))
 sheet=Image.new('RGB',(cols*w,((len(ids)+cols-1)//cols)*(h+16)),(28,32,54))
 for j,f in enumerate(ids):
  pic=Image.fromarray(cv.cvtColor(imgs[f],cv.COLOR_BGR2RGB))
  if crop:pic=pic.crop(crop)
  x=j%cols*w;y=j//cols*(h+16)
  sheet.paste(pic.resize((w,h)),(x,y))
  ImageDraw.Draw(sheet).text((x+4,y+h+1),'F%04d'%f)
 sheet.save(name+'.png')
imgs={430:next(readcap(parts[1][3],1,221)),555:next(readcap(parts[3][3],1))}
imgs.update(dict(enumerate(readcap(P,124),431)))
grid('entry',[430,431,432,434,436,438,443,448,452],384,3)
grid('timing',[436,448,462,475,480,490,502,508,516,530,537,540],425,3,(827,280,1242,424))
grid('exit',[501,508,516,526,534,539,540,554,555],384,3)
grid('credit',[452,516],400,1,(562,675,962,720))
for k in range(4):grid('pass%d'%k,list(range(431+k*31,462+k*31)),230,5)
for i in [460,516,540]:cv.imwrite(str(i)+'.png',imgs[i])
for x in [(45,137,775,508),(829,286,1232,421)]:
 a,b,c,d=x
 patches=[imgs[i][b:d,a:c].astype(float) for i in range(540,555)]
 print(x,'hold MAE max',max(np.abs(j-patches[0]).mean() for j in patches))
