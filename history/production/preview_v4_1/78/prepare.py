from pathlib import Path
import shutil,hashlib,json,os
os.chdir(Path(__file__).resolve().parent)
base=Path('../77')
assert (base/'HANDOFF.md').stat().st_size and (base/'77.mp4').stat().st_size
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(base/'77.mp4')==json.loads((base/'probe.json').read_text())['sha256']
files='base.py finish_v4_1.py ink_i1.py bar.png flight.png F3291.png decoded76.png song.mp3 v27.lrc shots_manifest_prod.json w4.json NotoSansMono-Bold.ttf'.split()
files+=['cache/'+p.name for p in (base/'cache').glob('*.png') if p.name!='side.png']
Path('cache').mkdir(exist_ok=True)
for n in files:shutil.copyfile(base/n,n)
Path('baseline.json').write_text(json.dumps({n:sha(base/n) for n in files+['77.mp4','HANDOFF.md','render.py','audit.py']},indent=2))
Path('checks.py').write_text((base/'checks.py').read_text('utf8').replace('77.mp4','78.mp4'),encoding='utf8')
Path('audit.py').write_text((base/'audit.py').read_text('utf8').replace('77.mp4','78.mp4'),encoding='utf8')
r=(base/'render.py').read_text('utf8')
def change(a,b):
 global r
 assert a in r,a
 r=r.replace(a,b)
change('4078,4094],[4136','4088,4094],[4136')
change('77.mp4','78.mp4')
change('[228,192,150]','[235,216,192]')
change('#d6b99c','#cfb9a8')
change('#d4ae88','#cdbba7')
change('3364],3389','3364],3390')
change('3473],3491','3473],3492')
change('3776],3801','3776],3802')
change('3892],3906','3892],3909')
change('3804,3906,4009','3804,3911,4009')
change("z=art('side').crop((1140,144,1780,869));return z.resize((416,471),L)","return I.open('side.png').convert('RGBA').resize((559,450),L)")
change('y=round(672-491*t);x=281;X=x+196;Y=y+47','y=round(672-488*t);x=273;X=x+152;Y=y+67')
change(' put(b,portrait(),x,y)',""" # Lower gauge grows out of the clearing condensation before exposure.
 w=round(278*prog(f,3907,3914))
 if w:
  rail(b,577-w,610,2*w,24,True)
  for edge in [577-w,577+w]:fx.rivet(b,edge,622)
 if y<610:put(b,portrait().crop((0,0,559,610-y)),x,y)""")
change(' fx.aa(b,X-11,Y-152,233,196,tuft)', ''' if Y-152<610:
  strand=I.new('RGBA',(233,196))
  fx.aa(strand,0,0,233,196,tuft)
  put(b,strand.crop((0,0,233,min(196,610-Y+152))),X-11,Y-152)''')
change('ln(b,[X,Y,m+282,Y],K,2);ln(b,[X,Y-2,m+282,Y-2],W)','ln(b,[X,Y,m+282,Y],K,3);ln(b,[X,Y-1,m+282,Y-1],YELLOW,2)'.replace('YELLOW',"'#d99a39'"))
change(' for k in range(3):\n  r=[50',' dial_back=b.copy()\n for k in range(3):\n  r=[50')
change('(3,G)]:ln(b,[(cx,cy)',"(3,'#d99a39')]:ln(b,[(cx,cy)")
change(r[r.index(' if q>.4:'):r.index(' box(b,910,465')],""" if q>0:
  # Preserve the portrait below the pivot. Only the upper graduated arc crosses the tuft.
  mask=portrait().getchannel('A').copy()
  ID.Draw(mask).rectangle((0,0,558,Y+12-y),0)
  b.paste(dial_back.crop((x,y,x+559,y+450)),(x,y),mask)
""")
change('if f>=a[3]:title','if (f>=a[3] if i==3 else 4021<=f<=4026 or f>=a[3]):title')
change('if f>=a[6]:title','if f>=(a[6] if i==3 else 4089):title')
change("f'{a:05.2f}°'","f'{a:.2f}°'")
change('self.rows.append([f,shot(f)[1],gold(a),area])',"""self.rows.append([f,shot(f)[1],gold(a),area,cv.countNonZero(cv.inRange(cv.cvtColor(a,cv.COLOR_RGB2HSV),(10,65,115),(35,255,255)))*100/y.size])
  if 4449<=f<=4520:
   if f==4449:self.hold=a.copy();self.peak=0;self.diff=0
   da=cv.absdiff(self.hold,a);self.peak=max(self.peak,int(da.max()));self.diff=max(self.diff,float(da.mean()))""")
change("'deltaY_ge_0.10_fraction'","'deltaY_ge_0.10_fraction','wide_pct'")
change('lambda x:-x[-1]','lambda x:-x[3]')
change('for f,n,k,a in self.rows','for f,n,k,a,wide in self.rows')
change('r=dict(black=', 'r=dict(hold_peak=self.peak,hold_mean_max=self.diff,black=')
Path('render.py').write_text(r,encoding='utf8')




