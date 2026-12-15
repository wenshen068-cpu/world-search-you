from assemble import *
import shutil,math
newshot=[
 [6094,6095,6098,6104,6108,6110],
 [6111,6114,6119,6124,6129,6136],
 [6137,6139,6142,6149,6153,6156],
 [6157,6160,6163,6176,6182,6188],
 [6189,6194,6200,6205,6211,6220]]
labels=['MY OLD','SELF','GONE','TWINS','LEFT']
def part(f):
 return 'R3' if f<=5809 else 'R2.2' if f<=6093 else labels[next(i for i,fr in enumerate(newshot) if f<=fr[-1])]
def page(path,ids,n,w,title):
 gap=12;h=w*9//16
 b=Image.new('RGB',(gap+n*(w+gap),72+math.ceil(len(ids)/n)*(h+47)),'#17192f')
 d=ImageDraw.Draw(b)
 def font(sz):return ImageFont.truetype(str(A/'mono.ttf'),sz)
 d.text((gap,13),'VI   /   R3.1     '+title,font=font(27),fill='#f8f0dd')
 d.text((b.width-gap,17),'F%d - F%d   /   30 FPS'%(ids[0],ids[-1]),font=font(20),fill='#bba8f8',anchor='rt')
 for i,f in enumerate(ids):
  x=gap+(i%n)*(w+gap);y=64+(i//n)*(h+47)
  d.text((x,y),'F'+str(f),font=font(19),fill='#f4cf8c')
  d.text((x+w,y),part(f),font=font(18),fill='#e0caf7',anchor='rt')
  im=Image.open(P/f'{f}.png').convert('RGB')
  b.paste(im.resize((w,h),Image.Resampling.LANCZOS),(x,y+29))
 b.save(REVIEW/path,compress_level=3)
def build():
 shots=[[5321,5326,5338,5355,5360,5381]]
 for part0 in ledger(INSERT.with_suffix('.json'))['sources']:
  shots.append([int(k) for k in np.linspace(part0['first'],part0['last'],6).round()])
 with (MID/'原帧索引.csv').open(encoding='utf-8-sig') as fp:
  prev=[r for r in list(csv.reader(fp))[1:] if 5810<=int(r[4])<=6093]
 for j in range(0,len(prev),6):shots.append([int(r[4]) for r in prev[j:j+6]])
 shots.extend(newshot)
 assert shots[0][0]==FIRST and shots[-1][-1]==LAST and all(b[0]==a[-1]+1 for a,b in zip(shots,shots[1:]))
 with (ROOT/'原帧索引.csv').open('w',encoding='utf-8-sig',newline='') as fp:
  wr=csv.writer(fp);wr.writerow(['组','首帧','尾帧','全局帧','第六幕本地帧','文件','PNG SHA256'])
  for i,ids in enumerate(shots):
   assert len(set(ids))==6
   dst=ROOT/'frames'/f'{i+1:02}_F{ids[0]}-{ids[-1]}'
   dst.mkdir(parents=True,exist_ok=True)
   for f in ids:
    file=dst/f'F{f}.png'
    shutil.copyfile(P/f'{f}.png',file)
    assert sha(file)==sha(P/f'{f}.png')
    wr.writerow([i+1,ids[0],ids[-1],f,f-5321,file.relative_to(ROOT).as_posix(),sha(file)])
 print(len(shots),'groups x6',flush=True)
 page('VI_join.png',[5321,5382,5423,5464,5518,5561,5621,5753,5809,5810,5836,5863,5890,5916,5942,5980,6024,6050,6076,6093,6107,6111,6142,6167,6189,6220],5,432,'ASSEMBLY')
 page('seams.png',[5807,5808,5809,5810,5811,5812,6091,6092,6093,6094,6095,6096],3,640,'SEAMS')
 page('old_self_key.png',[k for s in newshot for k in s],5,480,'OLD SELF')
 page('old_self_F6094-6220_all.png',list(range(6094,6221)),7,416,'OLD SELF  /  127 FRAMES')
if __name__=='__main__':build()

