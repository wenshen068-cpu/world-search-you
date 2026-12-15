from pathlib import Path
import csv,json,hashlib
def load(s):return json.loads(Path(s+'.json').read_text())
a=load('audit')
assert a['video']==hashlib.sha256(Path('83.mp4').read_bytes()).hexdigest()
notes=[f"""# 83 第五幕技术自检

83.mp4 SHA-256 `{a['video']}`

上游 80.mp4 SHA-256 `{a['upstream']}`

H.264 yuv420p，1280×720，30 fps，766 帧，25.533333 秒。视频 PTS 从 0 起逐帧增加 512/15360 秒。AAC 双声道 44100 Hz，轨道起点 0。源区间 [6695850,7821870)，每帧 1470 样点。轨道 {a['track_samples']} 样点，解码 {a['decoder_samples']} 样点。首、中、尾各 2 秒单声道互相关偏移 {[v[1] for v in a['correlation']]} 样点，最低相关 {min(v[2] for v in a['correlation']):.7f}。

12 镜各 6 张独立无损 RGB PNG，同镜哈希互异，逐张与源码复算一致。逐帧表检查连续编号、样点、取帧标记。逐词表与 LRC 11 句 42 词对齐，词点为混音估计。F5100–5112 源帧恒定，F5259–5260 同图，F5261–5262 同图。

## 逐帧扫描

按 sRGB 线性化后 Y 权重 0.2126、0.7152、0.0722。相邻帧绝对差 ≥0.10 的面积达到 25% 记一次事件，滑窗包含 80 尾 29 帧。禁色按 RGB 精确匹配。金色采用 OpenCV HSV，主口径 H16–32 S≥112 V≥147，宽口径 H10–35 S≥65 V≥115。下表为整帧面积百分比，宽口径也包含暖肤色与纸纹。以上为工程阈值检查，未做平台二压或观看评定。"""]
with open('gold.csv','w',newline='') as fo:
 w=csv.writer(fo);w.writerow(['mode','shot','avg','max','frame','wide_avg','wide_max','wide_frame'])
 for mode in ['pre','post']:
  j=load(mode);r=a[mode]
  rows=list(csv.DictReader(open(mode+'.csv')))
  notes.append(f"""
## {'源帧' if mode=='pre' else '解码帧'}

纯黑 {j['black']} 像素，警报红 {j['red']} 像素，跨幕亮变面积 {100*r['cross_seam_fraction']:.5f}%。事件 {r['events']}，连续 30 帧最多 {r['max30']} 次。

|镜号|金色均值 %|峰值 %|峰帧|宽均值 %|宽峰值 %|峰帧|
|---|---:|---:|---:|---:|---:|---:|""")
  for n,(m,p,f) in j['gold'].items():
   vals=[(float(v['wide_pct']),int(v['frame'])) for v in rows if v['shot']==n]
   q,h=max(vals);avg=sum(t for t,_ in vals)/len(vals)
   assert max(p,q)<2
   line=[n,m,p,f,round(avg,4),round(q,4),h]
   notes.append('| '+' | '.join(map(str,line))+' |');w.writerow([mode]+line)
Path('TECHNICAL.md').write_text('\n'.join(notes)+'\n','utf8')
