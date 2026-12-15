from boards import *
import zipfile
def deliver():
 data=[]
 for i,(code,title,a0,a1,fs,dsc) in enumerate(shots):
  full='sheets/%02d_%s.jpg'%(i+1,code)
  board=Image.open(out/full)
  assert board.size==(3976,1836)
  board.verify()
  for f in fs:
   assert a0<=f<=a1
   for ext in ['png','jpg']:
    im=Image.open(out/'frames'/code/('F%d.'%f+ext))
    assert im.size==(1280,720)
    im.verify()
  data.append(dict(code=code,title=title,start=a0,end=a1,frames=fs,desc=dsc,full=full))
 assert sum(len(s['frames']) for s in data)==144
 html="""<!DOCTYPE html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>world. search (you); ｜ IV–VI 演出分镜</title>
<style>
*{box-sizing:border-box}body{color:#fff1d1;background:#101421;font:16px/1.6 'Microsoft YaHei',sans-serif;margin:0 auto;padding:0 3vw 6vh;max-width:2200px}
header,section>div,nav,footer{display:flex;gap:1.3em;align-items:center;flex-wrap:wrap}header{justify-content:space-between;padding:26px 0 18px;border-bottom:1px solid #374259}h1{font:700 clamp(23px,3vw,42px) Georgia;margin:0}header span,b,a,button:hover,figcaption{color:#ffd588}small,nav,footer,p{color:#b3c5d8}nav{position:sticky;top:0;background:#101421ee;gap:.4em;padding:10px 0;z-index:2}a{text-decoration:none}nav a,button{color:#b9cada;padding:5px 10px;border:1px solid #435066;border-radius:4px;font:16px Consolas,monospace;cursor:pointer;background:#182032}nav a:hover{color:#101421;background:#ffda87}section{padding:24px 0 32px;scroll-margin-top:86px;border-bottom:1px solid #394054}
h2{font-size:23px;margin:0 0 4px}p{margin:6px 0 16px}section a{margin-left:auto}main{display:grid;gap:18px 12px;grid-template-columns:repeat(3,minmax(0,1fr))}figure{margin:0;cursor:zoom-in}img{display:block;width:100%;aspect-ratio:16/9;object-fit:contain}figcaption{font:15px Consolas;display:flex;justify-content:space-between;padding-top:4px}dialog{max-width:none;max-height:none;width:100vw;height:100dvh;padding:15px;background:#0c101b;color:white;border:none}dialog img{height:calc(100dvh - 92px);cursor:e-resize}footer{justify-content:center;margin-top:10px}#label{font:17px Consolas}button{font-family:inherit}body:has(dialog[open]){overflow:hidden}
@media(max-width:850px){main{grid-template-columns:1fr 1fr}nav{position:relative}section{scroll-margin-top:0}footer{gap:4px}dialog img{height:calc(100dvh - 150px)}}
</style>
<header><h1>world. search (you);</h1><span>IV–V 至 VI 入口　/　六帧分镜　02</span></header>
<p>24 镜 · 144 帧　｜　演出提案，未定案。第四幕重排，#0004、#0005 沿用 A21 合片。第五幕至 LOVE 沿用第一轮设计。SHIT 采用先露字再遮盖的试案。<br>点击看大图，左右键跨镜翻帧，Esc 返回。帧号沿用 30 fps 全片定位。时间码最后两位为帧。</p>
<div><a href="bridge.jpg" target="_blank">量角至停机 ↗</a>　<a href="proofs.jpg" target="_blank">十二张旧稿 ↗</a>　<a href="act4.jpg" target="_blank">第四幕速览 ↗</a></div><nav></nav><article></article><dialog><img id="big" alt="分镜大图"><footer><button id="prev">← 上一帧</button><span id="label"></span><button id="next">下一帧 →</button><a id="raw" target="_blank">PNG 原图</a><button id="closeBtn">关闭</button></footer></dialog>
<script>
const shots=DATA, items=[], el=q=>document.querySelector(q), dlg=el('dialog');
let pos=0;
const pad=n=>String(n).padStart(2,'0');
shots.forEach((s,i)=>{
 el('nav').insertAdjacentHTML('beforeend','<a href="#'+s.code+'">'+s.code+'</a>');
 let sec=document.createElement('section');sec.id=s.code;
 sec.innerHTML='<div><h2><b>'+s.code+'</b>　'+s.title+'</h2><small>F'+s.start+' – '+s.end+'</small><a href="'+s.full+'" target="_blank">整张六格图 ↗</a></div><p>'+s.desc+'</p><main></main>';
 s.frames.forEach((f,j)=>{
 let src='frames/'+s.code+'/F'+f, n=items.length, name=s.code+'  ·  '+s.title+'  /  F'+f;
 items.push({src,name});
 let fig=document.createElement('figure');fig.tabIndex=0;
 fig.innerHTML='<img loading="lazy" alt="'+name+'" src="'+src+'.jpg"><figcaption>F'+f+'<small>'+pad(Math.floor(f/1800))+':'+pad(Math.floor(f/30)%60)+':'+pad(f%30)+'</small></figcaption>';
 fig.onclick=()=>show(n);fig.onkeydown=e=>{if(e.key==='Enter')show(n)};sec.querySelector('main').append(fig)
 });el('article').append(sec)
});
function show(n){pos=(n+items.length)%items.length;let t=items[pos];el('#big').src=t.src+'.jpg';el('#label').textContent=t.name+'  ('+(pos+1)+'/144)';el('#raw').href=t.src+'.png';if(!dlg.open)dlg.showModal()}
el('#prev').onclick=()=>show(pos-1);el('#big').onclick=el('#next').onclick=()=>show(pos+1);el('#closeBtn').onclick=()=>dlg.close();
document.addEventListener('keydown',e=>{if(!dlg.open)return;if(e.key==='ArrowLeft')show(pos-1);if(e.key==='ArrowRight')show(pos+1)})
</script></html>""".replace('DATA',json.dumps(data,ensure_ascii=False))
 (out/'index.html').write_text(html,encoding='utf8')
 overview=Image.new('RGB',(3*518+20,8*337+96),N);d=ImageDraw.Draw(overview)
 d.text((23,19),'world. search (you);      IV – VI     /     24 SHOTS     •     144 FRAMES',font=ImageFont.truetype('./inputs/Windows/Fonts/consolab.ttf',34),fill=ivory)
 for i,s in enumerate(data):
  j=[5,2,3,3,2,4,3,3,5,3,2,4,4,3,3,3,4,3,4,3,1,2,0,3][i]
  im=Image.open(out/'frames'/s['code']/('F%d.jpg'%s['frames'][j]))
  x=20+i%3*518;y=85+i//3*337
  overview.paste(im.resize((500,281),Image.Resampling.LANCZOS),(x,y))
  d.text((x,y+287),s['code']+'    '+s['title'],font=ImageFont.truetype('./inputs/Windows/Fonts/msyhbd.ttc',22),fill=ivory)
 overview.save(out/'overview.jpg',quality=93,subsampling=0)
 with zipfile.ZipFile(out/'WSY_24x6.zip','w',compression=zipfile.ZIP_STORED) as z:
  for p in [out/'index.html',out/'overview.jpg',out/'proofs.jpg',out/'bridge.jpg',out/'sources.csv',out/'act4.jpg',*sorted((out/'sheets').glob('*.jpg')),*sorted((out/'frames').glob('*/*.*'))]:
   z.write(p,p.relative_to(out))
 with zipfile.ZipFile(out/'WSY_24x6.zip','r') as z:
  print(len(z.namelist()),z.testzip())
  assert len(z.namelist())==318
if __name__=='__main__':deliver()

