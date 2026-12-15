from pathlib import Path
import json,hashlib
def get(n):return json.loads(Path(n+'.json').read_text('utf8'))
a,c,t,p,q=get('audit'),get('checks'),get('technical'),get('pre'),get('post')
assert a['video']==t['hashes']['78.mp4']==hashlib.sha256(Path('78.mp4').read_bytes()).hexdigest()
assert c['freeze_source_unique']==c['freeze_decoded_unique']==1
assert len(a['keys'])==66 and c['word_count']==58 and not max(t['dial_changed_pixels'].values())
for j in (p,q):assert j['hold_peak']==j['black']==j['red']==0 and j['max30']==1
s=f"""# 78 第四幕技术自检

78.mp4 SHA-256 `{a['video']}`

1280×720，30 fps，H.264 yuv420p，1263 帧，42.100 秒。AAC 双声道 44.1 kHz，音视频起始 PTS 均为零。源 MP3 取样区间 [4839240,6695850)，轨道 {a['track_samples']} 样点，解码 {a['decoder_samples']} 样点。首中尾各两秒互相关偏移 {[x[1] for x in a['correlation']]} 样点，最低相关 {min(x[2] for x in a['correlation']):.7f}。

11 镜各 6 张 PNG，各镜内像素哈希互异。66 张与当前源码逐帧复算完全一致。frames.csv 含全片帧号、本地帧号、采样区间、歌词词点、姿态与发角。lyrics.csv 与 v27.lrc 比对 9 句 58 词。混音频带抽样见 tails.csv，仅支持估点。

## 逐帧结果

| 项目 | 源 RGB | 解码 RGB |
|---|---:|---:|
"""
for name,field in [('F3291 → F3292','seam'),('F4433 → F4434','4434')]:
 s+='| '+name+' 亮变面积 | '+' | '.join(f"{100*float(t[n+'_'+field]['deltaY_ge_0.10_fraction']):.4f}%" for n in ['pre','post'])+' |\n'
s+=f"""| 30 帧内达到门槛的最多次数 | {p['max30']} | {q['max30']} |
| #E1445C 像素总计 | {p['red']} | {q['red']} |
| #000000 像素总计 | {p['black']} | {q['black']} |
| F4449–4520 共 72 帧唯一像素哈希数 | {c['freeze_source_unique']} | {c['freeze_decoded_unique']} |

按线性相对亮度绝对差 ≥0.10 的面积 ≥25% 计一次，纳入 76 末 29 帧。源事件 {c['pre_events']}，解码事件 {c['post_events']}。未包含下一幕。P5 解码亮字高度 {min(v[2] for v in c['P5_decoded'].values())}–{max(v[2] for v in c['P5_decoded'].values())} px。未逐字 OCR。

## 全屏宽口径金色百分比

OpenCV HSV H 10–35，S ≥65，V ≥115，含人物肤色和道具，不做区域减除。77 原口径 H 16–32，S ≥112，V ≥147 另见 gold.csv。

| 镜 | 源均值 | 源峰值 | 峰帧 | 解码均值 | 解码峰值 | 峰帧 |
|---|---:|---:|---:|---:|---:|---:|
"""
for k,v in t['wide']['pre'].items():s+='| '+k+' | '+' | '.join(map(str,v+t['wide']['post'][k]))+' |\n'
s+="""
## 侧像数值检查

side.png 原图原点在 (0,48)，顶部与右侧有透明余量。金眼、星饰、衣领、发根四个矩形与 raw.png 的 RGBA 数组一致。F4055–4112 各帧用移除量角盘的对照缓冲比较，眼、星、核心歌词取样区均无尺层差分。取样范围见 technical.py。以上数据不评价轮廓造型、接合观感或听感。
"""
Path('TECHNICAL.md').write_text(s,encoding='utf8')
