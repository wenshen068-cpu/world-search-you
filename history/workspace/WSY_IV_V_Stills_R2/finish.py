from boards import *
from gallery import deliver
from act4 import portraits
import csv
def typ(size,zh=False):
 return ImageFont.truetype('./inputs/Windows/Fonts/'+('msyhbd.ttc' if zh else 'consolab.ttf'),size)
def composite():
 surface=Image.new('RGB',(2000,1500),N);d=ImageDraw.Draw(surface)
 d.text((34,17),'检索卡原图    /    12 张旧版与候选稿',ivory,font=typ(36,True))
 d.text((1294,25),'PROOF  01 — 12     /     IV-i  +  IV-j',G,font=typ(26))
 with (out/'sources.csv').open('w',encoding='utf-8-sig',newline='') as fp:
  writer=csv.writer(fp);writer.writerow(['检索卡','关联回忆','画面','素材路径'])
  for i,(scene,p,label) in enumerate(portraits):
   writer.writerow([i+1,scene,label,str(p)])
   x=34+488*(i%4);y=103+i//4*453
   im=Image.open(p).convert('RGBA')
   im.thumbnail((469,377),Image.Resampling.LANCZOS)
   d.rectangle((x,y,x+468,y+376),fill='#ede7db')
   surface.paste(im,(x+(469-im.width)//2,y+(377-im.height)//2),im)
   d.text((x,y+388),'%02d  #00%s'%(i+1,scene),G,font=typ(25))
   d.text((x+169,y+385),label,ivory,font=typ(24,True))
 d.text((34,1455),'编号仅对应这一版检索卡。包含旧版原画及重做期间的试稿，不代表全部废稿或十二套独立造型。',sky,font=typ(22,True))
 surface.save(out/'proofs.jpg',quality=94,subsampling=0)
 def ribbonview(keys,w,fn,headline):
  ht=round(w*9/16);width=3*w+68
  sheet=Image.new('RGB',(width,86+((len(keys)+2)//3)*(ht+51)+15),N)
  d=ImageDraw.Draw(sheet)
  d.text((22,17),headline,ivory,font=typ(32,True))
  for n,(idx,j) in enumerate(keys):
   x=22+(w+12)*(n%3);y=85+(ht+51)*(n//3)
   name,cn,_,_,fs,_=shots[idx];f=fs[j]
   im=Image.open(out/'frames'/name/f'F{f}.png').resize((w,ht),Image.Resampling.LANCZOS)
   sheet.paste(im,(x,y))
   d.text((x,y+ht+6),name+'   '+cn,ivory,font=typ(21,True))
   d.text((x+w-84,y+ht+9),'F%d'%f,G,font=typ(24))
  sheet.save(out/fn,quality=94,subsampling=0)
 ribbonview([(8,5),(9,0),(9,1),(9,2),(9,3),(9,4),(10,0),(10,1),(10,2),(10,3),(10,4),(10,5)],475,'bridge.jpg','从量角盘到纸带炸开    /    IV-h → IV-j')
 ribbonview([(i,j) for i,j in enumerate([5,2,3,3,2,4,3,3,5,3,1])]+[(10,2)],545,'act4.jpg','第四幕    /    暖纸、量角盘与检索机')
if __name__=='__main__':
 composite()
 deliver()

