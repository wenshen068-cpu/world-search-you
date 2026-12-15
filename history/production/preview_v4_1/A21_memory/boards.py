from make import *
def board(dest,ids,w=400,cols=3,reg=None,base=False,full=False):
 ims=[]
 for f in ids:
  pair=next(((n,l) for n,(l,h) in RUN.items() if l<=f<=h),None)
  if base or not pair or full:im=next(frames(FULL if full else BASE,f,f))
  else:im=next(frames(part(pair[0]),f-pair[1],f-pair[1]))
  if reg:
   l,t,r,b=reg(f)
   im=im.crop((l,t,r,b))
  if w:im=im.resize((w,round(w*im.height/im.width)),Image.Resampling.LANCZOS)
  d=ImageDraw.Draw(im);d.rectangle((0,0,44,14),'#211932');d.text((4,0),f'F{f:04}',fill='#ffefc3')
  ims.append(im)
 w,h=ims[0].size
 out=Image.new('RGB',(cols*w,h*((len(ims)+cols-1)//cols)),'#211932')
 for i,m in enumerate(ims):out.paste(m,(w*(i%cols),h*(i//cols)))
 out.save(QC/dest,quality=94)
if __name__=='__main__':
 board('B_position.png',[8379,8414,8426,0,73,77,80,85],None,4,lambda f:(808,212,1192,470))
 board('B.jpg',[7732,7756,7763,7777,7795,7802,7805,7809,7811,7827,8289,8334,8365,8374,8378,8379,8402,8414,8426,8427],384,4)
 board('A.jpg',[5382,5386,5390,5400,5429,5470,5471,5473,5475,5476,5477,5479,5480,5489,5493,5502,5508,5509,5517,5534],384,4)
