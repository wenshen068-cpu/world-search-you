from assemble import *
from multiprocessing import Pool
def check(f):
 from old_self import draw_frame,render
 x=render(draw_frame,f)
 return (f,hashbuf(x),hashbuf(read(f)))
if __name__=='__main__':
 with Pool(3) as pool:matches=list(pool.imap(check,range(6094,6221)))
 assert all(a==b for f,a,b in matches)
 with (ROOT/'new_tail_RGB.csv').open('w',encoding='utf-8-sig',newline='') as fp:
  w=csv.writer(fp);w.writerow(['frame','in_memory','PNG'])
  w.writerows(matches)
 for fn,l,h in [('old_self_F6094-6220_all.png',6094,6220)]:
  im=Image.open(REVIEW/fn).convert('RGB')
  for i,f in enumerate(range(l,h+1)):
   x=12+(i%7)*428;y=64+(i//7)*281+29
   expected=Image.open(P/f'{f}.png').convert('RGB').resize((416,234),Image.Resampling.LANCZOS)
   assert im.crop((x,y,x+416,y+234)).tobytes()==expected.tobytes(),f
 print('127 source renders and 127 unmarked contact cells match')

