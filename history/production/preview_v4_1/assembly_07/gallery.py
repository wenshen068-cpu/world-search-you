from assemble import *
from PIL import Image
from html import escape
p=parts[2][3].parent
assert all(sha(p/'source'/f'F{i:04d}.png')==sha(V/'69/source'/f'F{i:04d}.png') for i in range(438,555))
for crop in [(54,382,769,440),(830,319,1234,418)]:
 assert len({hashlib.sha256(Image.open(p/'source'/f'F{i:04d}.png').crop(crop).tobytes()).digest() for i in range(540,555)})==1
html="""<!doctype html><html lang="zh-CN"><meta charset="utf-8"><title>I-2a · 六槽排序</title>
<style>body{max-width:1200px;margin:auto;padding:20px;background:#12182e;color:#ece8df;font:16px/1.6 system-ui}video,img{width:100%;display:block}video{max-height:62vh}a{color:#c8bbff;text-decoration:none}button{background:#292f49;color:#fff;border:1px solid #666d8c;padding:8px 13px;cursor:pointer;margin:0 6px 8px 0}button:hover{background:#504583}article{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(310px,100%),1fr));gap:16px}h1{font-size:22px}</style>
<h1>world. search (you);　/　I-2a · 六槽排序　 F0431–0554</h1>
<video id="v" controls playsinline preload="metadata" src="../70/70.mp4"></video>
<p id="pos"></p><section>"""
for f,t in [(431,'入场'),(436,'SIDE'),(448,'BY SIDE'),(490,'the lovelier'),(508,'GOES UP'),(540,'档案命中')]:
 html+=f'<button onclick="v.currentTime={(f-431+.2)/30};v.play()">F{f:04d}　{escape(t)}</button>'
html+='''</section><p><a href="context_F0401-0584.mp4">前后各带一秒</a>　·　<a href="I2a_70_6PNG.zip">六张源帧及逐帧表</a>　·　<a href="I-II_I2a70_F0000-2486.mp4">前两幕连看</a></p><article>'''
for key in sorted((p/'keys').rglob('F????.png')):
 rel='../70/'+key.relative_to(p).as_posix()
 html+=f'<a href="{rel}"><img src="{rel}">{key.stem}</a>'
(D/'index.html').write_text(html+'''</article><script>const v=document.getElementById('v');function display(){document.getElementById('pos').textContent='F0'+Math.min(554,431+Math.floor(v.currentTime*30));requestAnimationFrame(display)}display()</script></html>''',encoding='utf8')
