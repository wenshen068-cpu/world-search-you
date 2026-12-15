from light import *
prev=None
for f,ar in pngs(6086,6094):
 y=luma(ar)
 if prev is not None:
  d=abs(y-prev)>=.10;bright=y>.61;was=prev>.61
  mid=np.zeros_like(d);mid[380:601,175:1120]=True
  print(f,*[f'{x.mean()*100:.1f}' for x in (d,bright,bright&~was&d,was&~bright&d,d&~bright&~was,d&mid,d&~mid)])
 prev=y

