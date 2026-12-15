from build import *
from PIL import ImageDraw
def review(label):
 src=targets[0][0]+'.mp4'
 groups=[('cut',list(range(6218,6229))+[6231,6234,6238,6241,6242]),('open7',list(range(6497,6517))),('pair',list(range(6630,6646))),('lock',list(range(6855,6871))),('sill',list(range(7006,7022))),('move',list(range(6335,6431,4))),('all',list(range(6221,7013,17))),('turn',[*range(6465,6497,2)]),('hand',[*range(6520,6633,5),6634])]
 sheets={n:I.new('RGB',(1152,ceil(len(frames)/4)*162)) for n,frames in groups}
 for f,z in enumerate(decode(src,0,979),6094):
  for n,frames in groups:
   if f in frames:
    i=frames.index(f);sm=I.fromarray(cv.resize(z,(288,162),interpolation=cv.INTER_AREA));d=ImageDraw.Draw(sm);d.rectangle((0,0,30,12),N);d.text((1,0),str(f),W)
    sheets[n].paste(sm,(i%4*288,i//4*162))
 for n,im in sheets.items():im.save(label+n+'.jpg',quality=94)
if __name__=='__main__':review(sys.argv[1])
