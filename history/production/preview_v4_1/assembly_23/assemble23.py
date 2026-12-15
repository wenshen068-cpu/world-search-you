"""Full film conform. The 17 incoming cuts reference the uncompressed project elements from A22."""
from core23 import *
import csv
import importlib.util as iu
fix=[(0,76,'I_strand'),(555,634,'Ink_01'),(1856,1939,'Ink_02'),(3703,3708,'IV_sill'),(5198,5275,'V_window'),
 (6500,6634,'VII_rims'),(6635,6645,'VII_relay'),(6675,6868,'VII_cells'),
 (7896,8199,'VIII_instrument'),(8349,8413,'IX_converge'),(8482,8709,'IX_calls')]
def module(name,fn):
 a=iu.spec_from_file_location(name,fn)
 o=iu.module_from_spec(a);sys.modules[name]=o;a.loader.exec_module(o);return o
old=module('assemble',a22/'assemble.py')
review=module('verify',a22/'verify.py')
target=d/'WSY_A23_I-IX_F0000-8856.mp4'
A=old.target
def index():
 db=old.source_index()
 for l,h,k in fix:db[k]=(d/(k+'.mkv'),l,'bt709' if k=='I_strand' else 'rgb')
 return db
def items():
 segs=old.load_edits()
 edits=[]
 for l,h,name in segs:
  for lo,hi,k in fix:
   if hi<l or lo>h:continue
   assert l<=lo<=hi<=h
   if l<lo:edits.append((l,lo-1,name))
   edits.append((lo,hi,k))
   l=hi+1
  if l<=h:edits.append((l,h,name))
 assert [f for l,h,n in edits for f in range(l,h+1)]==list(range(8857))
 return edits
def yuv(item,db):
 if item[2]=='I_strand':
  assert item[:2]==(0,76)
  yield from old.blocks(ff+['-i',str(db['I_strand'][0]),'-map','0:v','-pix_fmt','yuv420p','-f','rawvideo','-'])
 else:yield from old.blocks(old.decode(item,db))
def verify_input(db):
 assert old.hash_file(A)=='19f8583c621e43d19f50531cf5db3005d78262d935b56ecf267390493eb3c265'
 assert old.hash_file(old.src)=='644a9d7614c4e81623b32e78402eaeff522cabb213abea9e87c207b0b7388573'
 for file,h in json.loads((assets/'import.json').read_bytes())['video_files'].items():assert old.hash_file(assets/file)==h
def write(db,edits):
 rows=list(csv.DictReader((a22/'A22_timeline.csv').open(encoding='utf-8-sig')))
 with (d/'edit.csv').open('w',encoding='utf-8-sig',newline='') as fp:
  w=csv.writer(fp);w.writerow(['in_F','out_F','source']);w.writerows(edits)
 with (d/'A23_timeline.csv').open('w',encoding='utf-8-sig',newline='') as fp:
  w=csv.DictWriter(fp,list(rows[0]));w.writeheader()
  for l,h,k in edits:
   for f in range(l,h+1):
    r=rows[f];r['source']=k;r['source_frame']=f-db[k][1];w.writerow(r)
def build():
 assert not target.exists()
 db=index();edits=items()
 verify_input(db);write(db,edits)
 manifest={'frame_count':8857,'parent':str(A),'patches':fix,'locations':{k:str(obj[0]) for k,obj in db.items()},'edits':[]}
 tmp=d/'building_23.mp4'
 # Isolate changed shots at closed GOP boundaries. Keep all original anchors.
 anchors=sorted({l for l,h,k in old.load_edits()}|{5483,5484,6094,7754,8482,8560}|{i for l,h,k in fix for i in (l,h+1)})
 force='expr:'+'+'.join('eq(n,%d)'%f for f in anchors)+'+gte(n,8766)'
 tag=['-color_range','tv','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709']
 args=old.opts+['-y','-f','rawvideo','-pix_fmt','yuv420p','-s','1280x720','-r','30']+tag+['-i','pipe:0','-i',str(A),'-map','0:v:0','-map','1:a:0','-c:a','copy','-c:v','libx264','-preset','veryfast','-qp','10','-threads','6','-force_key_frames',force,'-x264-params','keyint=90:min-keyint=1:scenecut=0:aq-mode=0:mbtree=0','-pix_fmt','yuv420p']+tag+['-video_track_timescale','44100','-movie_timescale','44100','-movflags','+faststart',str(tmp)]
 p=sp.Popen(args,stdin=sp.PIPE)
 try:
  f=0
  for l,h,k in edits:
   assert l==f
   sh=hashlib.sha256()
   for block in yuv((l,h,k),db):
    sh.update(block);p.stdin.write(block);f+=1
   assert f==h+1
   manifest['edits'].append(dict(name=k,first=l,last=h,offset=l-db[k][1],yuv_sha256=sh.hexdigest()))
   print(k,l,h,flush=True)
 finally:
  p.stdin.close();assert p.wait()==0
 assert f==8857
 review.probe(tmp,1280)
 manifest.update(sha256=old.hash_file(tmp),audio=old.ahash(tmp))
 (d/'A23_sources.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False),'utf8')
 tmp.rename(target)
if __name__=='__main__':build()

