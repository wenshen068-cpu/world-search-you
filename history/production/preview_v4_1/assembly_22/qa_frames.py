"""Produce indexed review evidence from the muxed A22 alone, never from source proxies."""
from verify import *
from PIL import Image,ImageDraw,ImageFont
keys=[576,1883,3062,3640,5238,5427,6569,7790,8335]
cross=[93,1367,2754,3384,4694,5773,6465,7514,8509,821,1477,3204,3986,5076,5892,6954,7722,8820]
cuts=[555,1856,3021,3292,3599,3703,5198,5276,5382,5535,6094,6221,6507,6869,7013,7754,7875,8273,8482,8560,8766]
def grid(name,groups,data,w=392):
 count=max(len(x) for x in groups);h=w*9//16
 im=Image.new('RGB',(count*(w+4),len(groups)*(h+27)),'#211d30')
 d=ImageDraw.Draw(im);ft=ImageFont.truetype('./inputs/Windows/Fonts/consola.ttf',17)
 for i,row in enumerate(groups):
  for j,f in enumerate(row):
   z,shot=data[f]
   x=j*(w+4);y=i*(h+27)
   im.paste(z.resize((w,h),Image.Resampling.LANCZOS),(x,y+23))
   d.text((x+6,y+2),f'A22   {shot}   F{f:04}   {f//1800:02}:{f//30%60:02}.{f%30:02}f',font=ft,fill='#f2dfb7')
 im.save(q/(name+'.jpg'),quality=95,subsampling=0)
def rows(a,n):return [a[i:i+n] for i in range(0,len(a),n)]
def run():
 frames=q/'frames';frames.mkdir(exist_ok=True)
 tab=list(csv.DictReader((d/'A22_timeline.csv').open(encoding='utf-8-sig')))
 shots=[(s,[int(v['F']) for v in it]) for s,it in groupby(tab,lambda x:x['shot'])]
 assert len(shots)==86
 samples={};order=[]
 with (q/'A22_shots.csv').open('w',encoding='utf-8-sig',newline='') as out:
  wr=csv.writer(out);wr.writerow(['shot','global_first','global_last','start_sec','end_sec_exclusive','F1','F2','F3','F4','F5','F6'])
  for shot,L in shots:
   sel=[L[round((len(L)-1)*x)] for x in [0,.18,.38,.57,.81,1]]
   for f in sel:samples[f]=shot
   order.append(sel[3])
   wr.writerow([shot,L[0],L[-1],round(L[0]/30,3),round((L[-1]+1)/30,3),*sel])
 allcuts=[[f-1,f,f+5] for f in cuts]
 moments=[[6988,7002,7008,7013,7021],[7753,7754,7802,7804,7807],[8273,8335,8368,8388,8414],[8482,8520,8559,8560,8631],[8709,8746,8766,8856,0]]
 groups=allcuts+moments
 wanted=set(sum(groups,[])+keys+order+cross)
 store={}
 proc=sp.Popen(opts+['-i',str(target),'-an','-vf','scale=in_color_matrix=bt709:in_range=tv,format=rgb24','-threads','2','-f','rawvideo','pipe:1'],stdout=sp.PIPE)
 for f in range(8857):
  buf=proc.stdout.read(2764800);assert len(buf)==2764800
  if f not in samples and f not in wanted:continue
  z=Image.frombytes('RGB',(1280,720),buf)
  if f in samples:
   z.save(frames/f'{samples[f]}_F{f:04}.png',compress_level=1)
  if f in wanted:store[f]=z.resize((512,288),Image.Resampling.LANCZOS),tab[f]['shot']
 assert not proc.stdout.read(1) and proc.wait()==0
 for i,section in enumerate([order[:29],order[29:61],order[61:]],1):grid('Acts_'+str(i),rows(section,5),store,348)
 for i,section in enumerate(rows(allcuts,7),1):grid('Joins_'+str(i),section,store,424)
 grid('Memories',rows(keys,3),store,488)
 grid('Continuity',rows(cross,3),store,420)
 grid('Ending',moments,store,356)
 print(len(shots),len(samples),'A22 original RGB frames and review sheets',flush=True)
if __name__=='__main__':run()

