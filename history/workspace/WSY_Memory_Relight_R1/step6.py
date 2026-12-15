"""R5 timing study. Edit the R4 plates in place in time, in a new output directory."""
from pull_out import ex,ver,encode,pair
import pull6 as r
from sources import D,I,np,cv,readseg,json,sp
import hashlib
r4=D/'06_Desk_R4'
ref=r4/'06_Memory_Only_R4.mp4'
source=r4/'06_RGB.mkv',5382
out=D/'06_Steps_R5';out.mkdir(exist_ok=True)
r.out=out
candidate=out/'06_Memory_Only_R5.mp4'
raw=out/'06_RGB.mkv'
report={'baseline':ref.name,'frame_zero':5382,'last':5534}
replacement={}
desk=np.asarray(I.open(r4/'Table.png'))
templates={n:np.asarray(I.open(D/'06_Desk_R3'/f'Argon_desk_{n}.png')) for n in (40,80)}
def field_shot(plate,f,cell,field):
 z=I.fromarray(plate.copy())
 field.apply(f,z,cell,640,346,671,357)
 return r.pu.clean_rgb(r.jewel(np.array(z),f))
def composite(f,plate):
 if f<5480:return r.pu.clean_rgb(r.jewel(plate.copy(),f))
 r.pu.gridcut=lambda _:plate.copy()
 return r.pu.composite(f)
def get_cell():
 c=r.actor()
 field=r.Field(6,c,640,346,671,357,84)
 return c,field
def desk_color(t,s,g,n=20):
 p=templates[40][::n,::n].astype('f')
 end=r.reduce_plate(desk,n)
 low=r.reduce_plate(cv.GaussianBlur(desk,(0,0),s),n)
 return r.expand(r.ink(p*(1-t)+t*(low+(end-low)*g)))

def digest(f):
 return hashlib.sha256(f.read_bytes()).hexdigest()
def afingerprint(file):
 b=sp.check_output(ex.opts+['-i',str(file),'-map','0:a','-c:a','copy','-f','adts','-'])
 return hashlib.sha256(b).hexdigest()
def emit():
 assert digest(ref).upper()=='1B70AEB9EABFFAC8324917FB17815EF2866CCB62BA22CE4436B3AFF30C86BDD9'
 encode(5483-5382)
 opts=ex.enc[:ex.enc.index('-c:a')]+['-c:a','copy']
 cmd=ex.opts+['-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','30','-i','pipe:0','-i',str(ref),'-map','0:v','-map','1:a']+opts+[str(candidate)]
 vid=sp.Popen(cmd,stdin=sp.PIPE)
 enc=r.encoder(raw)
 try:
  for f,z in readseg(source,5382,5534):
   if f in replacement:z=replacement[f]
   enc.stdin.write(z.tobytes())
   vid.stdin.write(z.tobytes())
 finally:
  for v in [enc,vid]:
   v.stdin.close();assert v.wait()==0
 assert afingerprint(candidate)==afingerprint(ref)
 report['aac_sha256']=afingerprint(ref)
 print('audio unchanged',flush=True)
def inspect():
 exact=[];review={}
 prev=None
 for (f,z),(j,img) in zip(readseg(source,5382,5534),readseg((raw,5382),5382,5534),strict=True):
  assert f==j
  if not np.array_equal(z,img):exact.append(f)
  if f not in replacement:assert np.array_equal(z,img)
  if f in replacement:assert np.array_equal(img,replacement[f])
  if 5460<=f<=5510:review[f]=img.copy()
 assert np.array_equal(review[5483],review[5484])
 report['changed_lossless']=exact
 print('changed',exact,flush=True)
 info=json.loads(sp.check_output(['ffprobe','-v','error','-show_entries','stream=codec_name,width,height,nb_frames,start_time,duration,r_frame_rate','-of','json',str(candidate)]))['streams']
 assert int(info[0]['nb_frames'])==153 and info[0]['r_frame_rate']=='30/1'
 assert all(float(k['start_time'])==0 and float(k['duration'])==5.1 for k in info)
 report['streams']=info
 sp.run(ex.opts+['-i',str(candidate),'-f','null','-'],check=True)
 see={f:z for f,z in readseg((candidate,5382),5382,5534) if 5460<=f<=5511}
 assert np.array_equal(see[5483],see[5484])
 report['decoded_hinge_diff']=int(cv.absdiff(see[5483],see[5484]).max())
 return review,see


def sourceA():
 # Use the identical unstamped R4 chart. Grain and type are frozen on the original exposure.
 empty=r.clean_portrait(5470).astype('f')
 portrait=r.pu.render(r.scene.portrait,5470).astype('f')
 low=cv.GaussianBlur(portrait-empty,(0,0),25)
 return empty+np.minimum(low,27.)*.74,empty*.36+portrait*.64
def boundaries(d,n):
 # Align the cell centres or edges symmetrically about the optical axis.
 # A nondivisible size shares the integer remainder between the two full outer cells.
 count=int(round(d/n))
 extra=d-count*n
 assert extra%2==0
 a=np.arange(count+1)*n+extra//2
 a[0]=0;a[-1]=d
 assert np.array_equal(a,d-a[::-1])
 assert np.diff(a).min()>=.74*n
 return a
def measure(z,n):
 x=boundaries(1280,n);y=boundaries(720,n)
 v=np.add.reduceat(np.add.reduceat(z.astype('f'),y[:-1],axis=0),x[:-1],axis=1)
 v/=np.diff(x)[None,:,None];v/=np.diff(y)[:,None,None]
 return v,(x[:-1]+x[1:])[None,:]/2.,(y[:-1]+y[1:])[:,None]/2.
def pixels(v,n):
 x=boundaries(1280,n);y=boundaries(720,n)
 return np.repeat(np.repeat(r.ink(v),np.diff(y),axis=0),np.diff(x),axis=1)
def argon(n,smooth,impression):
 q=max(0.,min(1.,(n-40)/40.))*.5
 pal,X,Y=measure(smooth*(1-q)+impression*q,n)
 m=pal.mean(axis=2,keepdims=True)
 pal=m+1.26*(pal-m)+.22*(m-83)
 center=(np.abs(X-640)<max(40,n*.66))&(np.abs(Y-346)<max(40,n*.69))
 pal[center]=[55,33,83]
 return pixels(pal,n)
def reveal(n,t,smooth):
 src,X,Y=measure(smooth,n)
 m=src.mean(axis=2,keepdims=True)
 a=m+1.26*(src-m)+.22*(m-83)
 a[(abs(X-640)<40)&(abs(Y-346)<40)]=[55,33,83]
 b,_,_=measure(desk,n)
 return pixels(a*(1.-t)+b*t,n)
def light(z,power):
 # The halo is derived from the opaque facets. It never shifts, enlarges or smears the star.
 t,rad=r.pu.jewel(84)
 yy,xx=np.ogrid[-rad:rad,-rad:rad]
 m=t[:,:,3:4].astype('f')/255
 halo=cv.GaussianBlur(m[:,:,0],(0,0),9,borderType=cv.BORDER_CONSTANT)[:,:,None]
 fall=np.exp(-((xx/21.)**2+(yy/23.)**2)/2.)[:,:,None]
 roi=z[346-rad:346+rad,640-rad:640+rad,:]
 src=roi.astype('f')
 if power<0:
  c=src*(1.+power*m*(.85+.15*fall))
 else:
  c=src+power*(m*(85+89*fall)+halo*74+fall*21)*np.float32([1.,.84,.965])
 roi[:]=np.rint(np.clip(c,0,255)).astype('uint8')
 return r.pu.clean_rgb(z)
groups=[(5471,5477,40),(5480,5489,80),(5492,5504,40)]
gridlaw={5469:10,5470:20,5478:56,5479:68,5490:68,5491:56,5505:30,5506:20,5507:12,5508:6}
for l,h,n in groups:
 for j in range(l,h+1):gridlaw[j]=n
def prepare():
 src,ghost=sourceA()
 tex,field=get_cell()
 grids={k:argon(k,src,ghost) for k in (10,20,56,68)}
 grids.update(templates)
 late={f:reveal(gridlaw[f],w,src) for f,w in zip(range(5505,5509),[.35,.65,.9,1.])}
 oldcur=r.pu.mcursor
 fore={};pos={}
 energies=[0,.012,.033,.063,.090,.073,.087,.062,.038,.023,.011,.003,0.]
 orig=dict(readseg(source,5469,5508))
 for f in range(5469,5509):
  n=gridlaw[f]
  plate=grids[n].copy() if f<5505 else late[f]
  fore[f]=hashlib.sha256(plate.tobytes()).hexdigest()
  if 5476<=f<=5479:plate[307:386,694:698]=[166,106,247]
  if f<=5477:
   z=field_shot(plate,f,tex,field)
   if f<=5470:
    # Protect the title band in the first two exposures. The live particles are confined to its upper edge.
    y,x=np.ogrid[:720,:1280]
    below=y>=585-92-(x-640)*.0699268
    z[below]=plate[below]
   if f in (5476,5477):
    assert np.array_equal(z,orig[f])
    z=light(z,-.032 if f==5476 else -.085)
  elif 5480<=f<=5489:
   z=orig[f].copy()
   if f in (5485,5486,5487,5488):z=light(z,{5485:.056,5486:.043,5487:.022,5488:.008}[f])
  else:
   if 5492<=f<=5504:
    j=f-5492
    dy=float(1.12*np.sin(np.pi*j/12.)**2)
    r.pu.mcursor=lambda _: (640.,436.+dy,-14,1.39)
    pos[f]=round(dy,4)
   else:r.pu.mcursor=oldcur
   z=composite(f,plate)
   if 5492<=f<=5504:z=light(z,energies[f-5492])
  replacement[f]=z
 r.pu.mcursor=oldcur
 assert fore[5471]==fore[5492] and fore[5478]==fore[5491] and fore[5479]==fore[5490]
 for a,b,n in groups:assert len({fore[f] for f in range(a,b+1)})==1
 report['grid_px']={f:gridlaw[f] for f in range(5469,5509)}
 report['backgroundHashes']=fore
 report['cursorVerticalOffsetPx']=pos
 print('prepared',flush=True)
def check_frames(review,see):
 mask=np.ones((720,1280),bool)
 mask[133:720,242:922]=False
 mask[585:,190:1080]=False
 report['holds']=[]
 for l,h,n in groups:
  def diff(a):
   return max(float(cv.absdiff(a[f],a[f-1])[mask].mean()) for f in range(l+1,h+1))
  before,after=diff(review),diff(see)
  report['holds'].append([l,h,n,h-l+1,before,after]);print('holds',l,h,before,after)
  assert before==0 and after<=.5
 d=float(cv.absdiff(see[5471][:240],see[5492][:240]).mean())
 print('top',d)
 report['top240mean']=d
 assert d<=4
 report['luma']={i:round(float(review[i][342:351,636:645,:].mean()),1) for i in range(5475,5509)}
 print(report['luma'],flush=True)
 r.board({f:see[f] for f in [5468,5469,5470,5471,5475,5477,5478,5479,5480,5483,5484,5486,5489,5490,5491,5492,5496,5500,5504,5505,5506,5507,5508,5509]},4,336,'Decoded.jpg')
 (out/'checks.json').write_text(json.dumps(report,indent=1),encoding='utf-8')
if __name__=='__main__':
 prepare()
 emit()
 check_frames(*inspect())

