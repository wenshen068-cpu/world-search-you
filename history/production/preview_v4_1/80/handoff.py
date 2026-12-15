from pathlib import Path
import json,hashlib
def load(k):return json.loads(Path(k+'.json').read_text())
a,c,d,t,probe=map(load,['audit','checks','regression','technical','probe'])
pre,post=map(load,['pre','post'])
assert a['video']==d['stream_sha']==probe['sha256']==hashlib.sha256(Path('80.mp4').read_bytes()).hexdigest()
assert c['freeze_source_unique']==c['freeze_decoded_unique']==1
assert all(v==6 for v in c['keys'].values()) and len(a['keys'])==66
def peak(k):
 v,f=d[k]
 return f'{v:.4f}% @ F{f}'
def seam(k):return f"{float(t[k+'_seam']['deltaY_ge_0.10_fraction'])*100:.4f}%"
text=f"""# 80 · 第四幕首审返修送独立复验

80.mp4 覆盖 F3292–4554，1263 帧，1280×720，30 fps，42.100 秒。按实际镜表 IV-a 至 IV-j 加 IV-P1 共 11 镜。frames.csv 列全局帧、本地帧、采样范围、歌词与关键帧路径，lyrics.csv 列 9 句 58 词。只做制作和技术自检，视觉、听感、评分、签收留给 55 号及制作人。未核验下一幕 F4555。

基线 78.mp4 SHA-256 `{d['baseline']['78.mp4']}`。80.mp4 SHA-256 `{a['video']}`。用 78 的源码、最新 NAI raw.png、缓存、字体和原声在本目录重新合成。未调用生成服务，未复制或执行 draw.py。依据 QA_IV_V_R1_director.md、QA_standard_v4_1_R1_3_producer_prefs.md 和 v4.1 分镜 03。指纹见 regression.json、checks.json。

## 返修对应

- FIX-P1-01 · F3292 复用 76 末帧双叶顶点、茎折点和色值。实测芽顶 y473、根 y540，取实际原帧而非报告约 160 px 的估值。掩膜内 {d['green_matched_px']} 个 RGB 像素逐点相同。随后按 12 fps 步进抬升、长茎结苞，F3310 回到原花盆及窗台坐标。
- FIX-P1-02 · F3907 起热锁向右移，F3911 改显湿度，F3917–3936 随箭头擦雾，F3954 起收至右侧。含投影最下行 y{d['pane_bottom_max']}，56 帧窗体包围盒与侧像分离，y674 以下逐帧与独立任务栏底版一致。
- FIX-P1-03 · side_layer.py 从原图右边界逐行延续原色与透明度，按五组弧线渐收为发尖，撤去原来的大块洋红填片。移除发根横跨屏幕的对齐线，将指示线限制在梳架内。F3966–4009 的 y252 行，RGB 三通道均 ≤95 的最长连续段为 {d['max_dark_run_252']} px。双侧刻度臂与底部蓝尺构成检验窗，半身在 y608 内沿收口。眼、星饰、衣领、发根源区未变，量角盘遮挡差分取样见 technical.json。发尾曲线与框缘观感待独审。
- FIX-P1-04 · F3718 起以弦长样条重画掌侧、大小鱼际外轮廓、虎口和四指，错开指节、屈曲方向及褶线。W7 管线按新指位裁入手内。F3836 保留食指 (620,220) 与箭尖 (616,220) 触碰节拍及 5 px 回弹。按首审净距要求将热锁改挂上方，含影最下行 y{d['lock_bottom_inclusive']}，到手部首个非透明像素有 {d['free_rows']} 行净空，距右档案窗主体至少 {d['profile_free_cols']} 列。扫描尺同步缩短。A-04 与 P5 仍分时，P5 解码亮字高度 {min(v[2] for v in c['P5_decoded'].values())}–{max(v[2] for v in c['P5_decoded'].values())} px。
- OPT-P2-01 · F3698 仍保留整句与 FOR ME，F3699–3700 同步撤字，仅保留原星饰与暗房框底，两帧 RGB 一致。F3701–3702 回折弧线无歌词。#0004 表演和 SIGN-DIAL 缓存未改。
- OPT-P2-02 · F3907 直接撤掌，玻璃独立运动，无手掌滑移叠化。hands 至 F3909 保持，F3910–3911 两帧弱退，F3916 入 Bit。全部 {d['unchanged_onsets']} 词起点对照 78 不变，v27.lrc 逐句断言，tails.csv 为本次混音频带取样，无分轨人声，未做听感判断。

## 技术自检

| 指标 | 编码前 RGB | 本版全解码 RGB |
|---|---|---|
| #000000 / #E1445C 总像素 | {pre['black']} / {pre['red']} | {post['black']} / {post['red']} |
| 金色峰值 | {peak('pre_gold_pct')} | {peak('post_gold_pct')} |
| 宽口径峰值 | {peak('pre_wide_pct')} | {peak('post_wide_pct')} |
| F3291→3292 亮变面积 | {seam('pre')} | {seam('post')} |
| 30 帧内最多亮变事件 | {pre['max30']} | {post['max30']} |
| 事件帧 | {pre['events']} | {post['events']} |
| F4449–4520 唯一像素哈希数 | {c['freeze_source_unique']} | {c['freeze_decoded_unique']} |

金色使用 OpenCV HSV H16–32、S≥112、V≥147，宽口径 H10–35、S≥65、V≥115，均含人物全屏统计。逐镜见 gold.csv 与 technical.json。频闪依项目规则按线性亮度差绝对值 ≥0.10 覆盖 ≥25% 画幅计一次，含上游末 29 次帧差。逐帧见 pre.csv 和 post.csv。

H.264 yuv420p，AAC 44.1 kHz 双声道，音视频起始 PTS 为零。原曲截取 [4839240,6695850)，轨道 {a['track_samples']} 样点，实解 {a['decoder_samples']} 样点。首中尾各 2 秒互相关偏移 {[v[1] for v in a['correlation']]} 样点，最低相关 {min(v[2] for v in a['correlation']):.7f}。详见 probe.json、audit.json。

keys/镜号/Fxxxx.png 为 11×6 张无损 RGB 原帧，各镜内哈希互异，全数与当前源码复算一致。与 78 同帧比较的保护区 {len(d['same_keys_78'])} 张 PNG 文件完全一致，含 IV-i、IV-j 的 40 舱、封屏及交接抽帧。F4554 PNG SHA-256 `{d['F4554_png_sha']}`，供第五幕直接接用。停摆时钟沿用 78，第五幕恢复墙钟由第五幕处理。

## 复现

在 80 目录用 python -B -X utf8 依次运行 side_layer.py、render.py、audit.py、checks.py、technical.py、tails.py、regression.py、handoff.py。限制 OpenBLAS、OMP、MKL 各 1 线程，编码 2 线程。复现会重建本目录输出。F3291.png 来自 76 原帧，decoded76.png 由 76.mp4 末秒反序取首帧，regression.py 再次实解校验。对照脚本只读 76、78 与锁图源文件。
"""
Path('HANDOFF.md').write_text(text,encoding='utf8')
