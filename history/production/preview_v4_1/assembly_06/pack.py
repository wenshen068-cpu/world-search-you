from assemble import D,V,root,parts,sha
import shutil,zipfile,csv,sys
from PIL import Image
from assemble import new,full,shots,old
dest=D/'QA_UI_108'
dest.mkdir(exist_ok=True)
html="""<!doctype html><html lang="zh-CN"><meta charset="utf-8"><title>第一、二幕 · 108 帧</title>
<style>body{background:#141928;color:#efece6;max-width:1240px;margin:auto;padding:24px;font:16px/1.5 system-ui}h1{font-size:24px}video{width:100%;max-height:66vh}article{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(310px,100%),1fr));gap:14px}img{width:100%;display:block}a{color:#ffcc6b;text-decoration:none}button{background:#313951;border:1px solid #737b99;color:inherit;padding:8px 14px;cursor:pointer;margin:4px}a:hover,button:hover{color:white}h2{font-size:18px;margin-top:2em}</style>
<h1>world. search (you);　/　R04 片头 + Part02 R2 · 逐镜原帧</h1>
<video id="v" controls playsinline preload="metadata" src="../I-II_R2_F0000-2486.mp4"></video>
<p>点击片段名从对应位置播放，点击画面打开原尺寸 PNG。帧号从 F0000 起算。</p>"""
rows=[]
for idx,(name,lo,hi) in enumerate(shots,1):
 folder=old/'QA_36' if idx<=4 else (parts[idx-1][3].parent if idx<=6 else next(p.parent/'keys' for _,a,b,p in parts if a<=lo<=b))
 paths=sorted(p for p in folder.rglob('F????.png') if lo<=int(p.stem[1:])<=hi)
 if len(paths)!=6 and 'partial' in sys.argv:continue
 assert len(paths)==6,(folder,paths)
 section=f'{idx:02}_{name}'
 (dest/section).mkdir(exist_ok=True)
 html+=f'<h2><button onclick="v.currentTime={lo}/30;v.play();window.scrollTo(0,0)">{name} ▶</button>　F{lo:04} – F{hi:04}</h2><article>'
 for src in paths:
  f=int(src.stem[1:]);assert lo<=f<=hi
  with Image.open(src) as img:
   assert img.size==(1280,720) and img.format=='PNG'
   img.verify()
  dst=dest/section/src.name
  shutil.copyfile(src,dst);assert sha(dst)==sha(src)
  rel=dst.relative_to(dest).as_posix()
  html+=f'<a target="_blank" href="{rel}"><img loading="lazy" src="{rel}">{src.stem}</a>'
  rows.append([name,src.stem,f-lo,str(src.relative_to(root)),rel,sha(dst)])
 html+='</article>'
print(len(rows),'PNG')
if 'partial' in sys.argv:sys.exit()
assert len(rows)==len(set(r[1] for r in rows))==108
with (dest/'frames.csv').open('w',newline='',encoding='utf-8-sig') as file:
 w=csv.writer(file);w.writerow(['shot','F','local0','project_source','file','sha256']);w.writerows(rows)
(dest/'index.html').write_text(html+'</html>',encoding='utf8')
with zipfile.ZipFile(D/'I-II_R2_18x6_PNG.zip','w') as z:
 for row in rows:z.write(dest/row[4],row[4])
 z.write(dest/'frames.csv','frames.csv')
 z.writestr('index.html',html.replace('../I-II_R2_F0000-2486.mp4','I-II_R2_F0000-2486.mp4')+'</html>')
 z.write(D/'I-II_R2_F0000-2486.mp4','I-II_R2_F0000-2486.mp4')
 z.write(D/(full+'_timeline.csv'),'timeline.csv')
with zipfile.ZipFile(D/'I-II_R2_18x6_PNG.zip') as z:assert not z.testzip() and len([q for q in z.namelist() if q.endswith('.png')])==108
with zipfile.ZipFile(D/'Part02_R2_12x6_PNG.zip','w') as z:
 for row in rows[36:]:z.write(dest/row[4],row[4])
 import io
 t=io.StringIO()
 w=csv.writer(t);w.writerow(['shot','F','local0','project_source','file','sha256']);w.writerows(rows[36:])
 z.writestr('frames.csv',t.getvalue().encode('utf-8-sig'))
 z.write(D/(new+'_timeline.csv'),'timeline.csv')
with zipfile.ZipFile(D/'Part02_R2_12x6_PNG.zip') as z:assert not z.testzip() and len(z.namelist())==74



