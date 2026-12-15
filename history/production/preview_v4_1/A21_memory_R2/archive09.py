from make import *
from late.scene import puppy,q,sin,pi
import shutil,zipfile
root=D/'ARCHIVE_09_F8273-8426'
assert not root.exists()
(root/'RGBA').mkdir(parents=True)
for p in [part(9),PARTS/'09.jsonl',D/'late/scene.py',D/'late/change_9.csv',D/'late/checks.json',D/'late/Pup_rise.png',D/'disperse.py',D/'pin.py']:
 shutil.copy2(p,root/p.name)
for f in range(8327,8360):
 puppy(f).save(root/f'RGBA/F{f}.png')
with (root/'placement.csv').open('w',newline='') as fp:
 w=csv.writer(fp); w.writerow(['global_frame','local_frame','rgba_file','left','top'])
 for f in range(8273,8427):
  t=q(f,8273,8311);step=q(f,8327,8344)
  w.writerow([f,f-8273,'RGBA/F%d.png'%min(8359,max(8327,f)),round(-485*(1-t)-8*(1-step)),280+round(-6*sin(4*pi*t))])
(root/'README.md').write_text("""# 回忆 09 前景新狗起坐｜隔壁接用
制作人指定留档。此包是已做版本的素材，未签收，未合入正式版，不在本轮复审范围。
- 可直接使用 RGBA 目录中的 33 帧透明小狗，508×345，含吊牌，不含地面影、光标、背景、旧狗或人物。按 placement.csv 的全局帧、相对路径、左上角坐标贴入 1280×720，30fps。F8327 之前用首姿，F8359 之后用末姿。不要叠在未去除旧前景狗的合片上。
- F8327–8344 举爪避让，F8333–8359 撑起、收腿、扭头坐稳。Pup_rise.png 为连续动作对照。
- 09.mkv 是已有无损合成参考（154 帧，首帧 F8273，末帧 F8426，无声）。09.jsonl 为星线记录。F8427 起下一镜不在包内。
- scene.py 是原入口快照，puppy(f) 产出带透明通道的单层，foreground(b,f) 含阴影和光标。脚本需要真实工程相对路径与原画，工程中的运行位置为 production/preview_v4_1/A21_memory_R2/late/scene.py，独立接用只需 RGBA 与 placement.csv。
""",encoding='utf-8')
assert sha(part(9))==sha(root/'09.mkv')
(root/'SHA256.txt').write_text(''.join(sha(p)+'  '+p.relative_to(root).as_posix()+'\n' for p in sorted(root.rglob('*')) if p.is_file()))
dst=root.with_suffix('.zip')
with zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED) as z:
 for p in root.rglob('*'):
  if p.is_file():z.write(p,p.relative_to(D))
with zipfile.ZipFile(dst) as z:assert z.testzip() is None
print(sha(dst),dst.stat().st_size)
