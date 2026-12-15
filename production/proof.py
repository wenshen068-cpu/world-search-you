from layers import *
def make():
 fs=[5483,5484,5471,5492,5505,5508]
 layers={**original(),**table(WORK)}
 v={k:frame for k,frame in feed(min(fs),max(fs),layers) if k in fs}
 assert bytes(v[5483])==bytes(v[5484])
 im=I.new('RGB',(1312,1240),'#16162a')
 h=ID.Draw(im)
 tags=['星盘收拢','停格交接','收拢前的 40 像素格','展开后的同一张底图','紫木桌开始显影','窗影和星托对位']
 for i,(f,s) in enumerate(zip(fs,tags)):
  x=12+648*(i%2);y=8+(i//2)*410
  im.paste(I.fromarray(colour(v[f])).resize((640,360),I.Resampling.LANCZOS),(x,y+41))
  h.text((x+8,y+17),s,font=font('fonts/msyhbd.ttc',21),fill='#f4eee3',anchor='lm')
  h.text((x+632,y+19),'F'+str(f),font=font('NotoSansMono-Bold.ttf',19),fill='#ffd183',anchor='rm')
 im.save(ROOT/'qa/Shared_Plate.png')
if __name__=='__main__':make()

