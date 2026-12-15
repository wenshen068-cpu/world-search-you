from pathlib import Path
import json,hashlib,subprocess as sp
load=lambda n:json.loads(Path(n+'.json').read_text())
a,c,m,pre,post=map(load,['audit','checks','probe','pre','post'])
v,s=m['streams']
assert m['sha256']==a['video']==c['sources']['77.mp4']==hashlib.sha256(Path('77.mp4').read_bytes()).hexdigest()
assert c['freeze_decoded_unique']==c['freeze_source_unique']==1
assert c['word_count']==58
assert len(a['keys'])==len(set(a['keys'].values()))==66
assert pre['max30']==post['max30']==1
assert not any(z[n] for z in [pre,post] for n in ['black','red'])
def peak(z):return max(v[1] for v in z['gold'].values())
def seam(n):return round(float(Path(n+'.csv').read_text().splitlines()[1].split(',')[3])*100,4)
def events(d):return '、'.join('F'+str(n) for n in d['events'])
def delta(d,f):return max(float(r.split(',')[3]) for r in Path(d+'.csv').read_text().splitlines()[1:] if f<=int(r.split(',')[0])<=f+17)
p5=[t[2] for t in c['P5_decoded'].values()]
text=f"""# 77 技术记录

77.mp4 SHA-256 `{m['sha256']}`。文件 {Path('77.mp4').stat().st_size:,} 字节。检查针对本次编码，未做视觉评审。

## 媒体和样点

- 1280×720，H.264 {v['profile']}，yuv420p，30/1，视频时基 1/15360，电影时间尺度 44100。全局 F3292–4554，本地 0–1262，1263 帧。编码使用 libx264 QP 10，在本地 1157–1229 强制关键帧，避免静止段预测编码像素漂移。
- AAC 双声道 {s['sample_rate']} Hz，{s['bit_rate']} bps。音视频起始 PTS 均为 0。按 1470 样点/帧裁原曲 [4839240,6695850)，流时长 {s['duration_ts']} 样点，解码 {a['decoder_samples']} 样点。首、中、尾各取两秒与原曲互相关，峰值偏移 {[x[1] for x in a['correlation']]} 样点，最低相关 {min(x[2] for x in a['correlation']):.7f}。
- frames.csv 逐帧核对全局编号、本地编号、样点边界和关键帧路径。11×6 个 PNG 各镜内像素哈希互异，66 张按 render.frame 复算与编码前 RGB 逐像素相等。歌词表按 v27.lrc 和清单比对 9 句，frames.csv 的触发词序与词表 58 项一致。此检查不判断人声听感。

## 全帧扫描

| 项目 | 源 RGB | 解码 RGB |
|---|---:|---:|
| F3291 → F3292 亮变面积 | {seam('pre')}% | {seam('post')}% |
| 30 帧内大面积亮变最多次数 | 1 | 1 |
| F4431–4448 余震最大亮变面积 | {delta('pre',4431)*100:.3f}% | {delta('post',4431)*100:.3f}% |
| #000000 像素总数 | 0 | 0 |
| #E1445C 像素总数 | 0 | 0 |
| 金色最高单帧 | {peak(pre):.4f}% | {peak(post):.4f}% |
| F4449–4520 不同 RGB 图像数 | {c['freeze_source_unique']} | {c['freeze_decoded_unique']} |

沿用 76 的线性 sRGB 亮度相邻帧绝对差 ≥0.10、面积 ≥25% 记一次，滑窗含 76 末 29 帧。源事件为 {events(pre)}。解码事件为 {events(post)}。金色沿用 OpenCV HSV H16–32、S≥112、V≥147 口径。结果只覆盖本地文件，未测平台二压。

## 程序抽检

- P5 在 y636–662 内以亮字 G>160 查墨，F3855–3905 解码共 {len(p5)} 帧，实高 {min(p5)}–{max(p5)} px。源抽查 F3855、3878、3905 均为 21 px。Noto Sans Mono Bold 23 的大写 E 掩模实高 {c['core_uppercase_heights']['23']} px。副纹、微刻度和舱内缩写有小字号，未逐字 OCR。
- 人物层 (790,420) 的 Alpha 在 F3664、3686、3694 分别为 255、0、0。F3686–3698 同点星盘 Alpha 最大 {c['arc_gap_max_alpha']}。F3699 与 F3700 源帧无差。发束参数的停顿仅针对指针和发角，F4049–4054 的系统纹理仍运行。
- ERR_429 覆盖层按外框扣除锁槽估算覆盖 {c['error_cover_rect_minus_slot']*100:.2f}%，为遮罩区域几何值。余震只移动中心压板并在两侧撕边，保留锁槽。

probe.json 保存流信息，pre/post.csv 与 JSON 保存全帧数据与峰值，gold.csv 按镜汇总，audit.json 保存源帧哈希与音频测量，checks.json 保存输入指纹、词数、空位、P5 与冻结段检查。技术报告可由 python -B -X utf8 record.py 重新生成。
"""
Path('TECHNICAL.md').write_text(text,'utf8')
print(text)
