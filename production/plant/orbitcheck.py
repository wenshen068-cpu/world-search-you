from key_review import *
import keycaps as kc
for f in [7960,7975,7993,8020]:
  a=image(f);b=kc.apply(f,a.copy())
  old=a[566:622,448:832].astype('i')
  clean=kc.paper(f).astype('i')
  diff=old-clean
  print(f,np.mean(diff[:16],axis=(0,1)),np.std(diff[:16],axis=(0,1)),np.mean(np.abs(diff[22:42]),axis=(0,1)))
  I.fromarray(b).save(P/f'fixed{f}.jpg',quality=97,subsampling=0)
contact([7960,7975,7993,8020],'fixednames',True,(350,545,930,674),560,2)
