"""Frame-level checks against the isolated lossless sources, no scoring of art."""
from pack import *
from disperse import TIME,PURPLE
def draw_label(im,txt):
 d=ImageDraw.Draw(im);d.rectangle((0,0,50,16),'#221930');d.text((4,1),txt,fill='#f7dfb4')
def poslog(n):
 if n==6:
  return {f:dict(star=[640,346],bun=[684,357],height=84,k=1.) for f in range(5382,5535)}
 return {item['f']:item for item in map(json.loads,((PARTS if n!=7 else OLD/'parts')/f'{n:02}.jsonl').read_text().splitlines())}
def color_coverage(im,x,y,length):
 a=np.asarray(im)[y-length//2:y+length//2,x-2:x+3,:]
 return int(np.all(a==np.array(PURPLE),axis=2).sum())
def check():
 out=Image.new('RGB',(4*270,7*140),'#eee9e2')
 gallery=Image.new('RGB',(1440,810),'#eee9e2')
 trail=[];data={}
 for idx,n in enumerate(RUN):
  log=poslog(n)
  first,stop=RUN[n]
  enter,full,start,end,last,retire,shrink,k=TIME.get(n,(5382,5391,5471,5476,5479,5534,5534,1))
  show=[593,1895,3084,3664,5236,5428,6528,7794,8334][n-1]
  y,x=divmod(idx,3)
  proof=[start-1,end-2,last if n!=9 else 8379,last+1 if n!=9 else 8414]
  row=[];history=[]
  for f,im in enumerate(frames(source(n),0,stop-first),first):
   if f==show:
    small=im.resize((480,270),Image.Resampling.LANCZOS)
    draw_label(small,f'#{n:04}');gallery.paste(small,(x*480,y*270))
   if f not in log:continue
   record=log[f];sx,sy=map(round,record['star']);bx,by=record['bun']
   length={1:70,2:64,3:56,4:50,5:64,6:48,7:48,8:56,9:88}[n]
   if f in proof:
    xx=round((sx+bx)/2);yy=round((sy+by)/2)
    box=im.crop((xx-135,yy-70,xx+135,yy+70));draw_label(box,f'F{f:04}')
    out.paste(box,(270*proof.index(f),140*idx))
   exposed=color_coverage(im,bx,by,length)
   if start-2<=f<=last+1:row.append([f,exposed])
   if f<=start-1:assert exposed<20,(n,f,exposed)
   if f==last:assert exposed==length*5,(n,f,exposed,length)
   if f==last+1:assert exposed<20,(n,f,exposed)
   if n==9 and 8414<=f<=8426:assert exposed==440 and record['k']==0
   history.append((f,sx,sy,bx,by))
   for item in record.get('trail',[]):
    trail.append([n,f,*item,bx,by])
  assert len(row)>0 and last in log
  steps=[[f,round(float(np.hypot(sx-i,sy-j)),1)] for (f,sx,sy,_,_),(prev,i,j,_,_) in zip(history[1:],history)]
  data[n]={'screen_xy_at_reveal':log[end]['star'],'line_xy':log[end]['bun'],'line_pixels':row,'largest_pin_motion':max(steps,key=lambda p:p[1]),'line_last':last}
  print(n,data[n]['largest_pin_motion'],flush=True)
 out.save(QC/'R3_positions.png');gallery.save(QC/'R3.jpg',quality=96)
 (QC/'timing.json').write_text(json.dumps(data,indent=2))
 with (QC/'flight.csv').open('w',newline='') as file:
  w=csv.writer(file);w.writerow(['memory','frame','cell_i','cell_j','x','y','absorbed_at','line_x','line_y']);w.writerows(trail)
if __name__=='__main__':check()
