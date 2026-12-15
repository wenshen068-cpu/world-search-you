# world-search-you 【For Argon】

**Python 制作笔记与合成工具 · I–IX · 8,857 帧 · 30 fps · 1920 × 1080**

[下载 R5 完整成片（含原声，1080p，4 分 55 秒，735 MB）](https://github.com/wenshen068-cpu/world-search-you/releases/download/v1.0.0/WSY_1080P.mp4)

![同一组网格从星盘过渡到四格桌面](preview.png)

从第六幕的 40 帧转场开始，可以看到如何让像素格在画面中心对齐、停住，再用四次采样切换场景。上图示例使用程序生成的图形。全片的制作代码集中在 [production](production)，入口为 [wsy.py](wsy.py)。

[修改过程与四张对照图](PROCESS.md) · [提示词工程与原画拆分](PROMPTING.md) · 从移盆四格与小狗抠图看参考图分工、动作设计和局部返修。

## 两分钟跑通示例

在仓库根目录用 Python 3.13 运行。建议使用独立虚拟环境。

```sh
python -m pip install -r requirements.txt
python demo.py
python -m unittest
python wsy.py inspect
```

打开 frames/preview.png 查看四个时刻，或用 30 fps 播放 frames/5469.png 至 5508.png。换图时在没有 frames 目录的新目录中调用脚本，避免覆盖。两张图按中心裁切到 1280 × 720。

```sh
python demo.py sky.png table.png
ffmpeg -framerate 30 -start_number 5469 -i frames/%d.png -frames:v 40 -pix_fmt yuv420p grid.mp4
```

[demo.py](demo.py) 抽取自 step6、pull6 和 R5 的 shared_grid。每格用真实宽高计算像素均值，余量对称分到两边。网格从 40 变为 80 再回到 40，最后四帧按 35%、65%、90%、100% 混入第二张图。示例简化了原片前景和光效。

## 从镜头定位代码

[timeline.csv](timeline.csv) 把 A23 的 86 个镜号和 R5 的实际图层区间相交。全局帧从 0 开始，起止帧均包含。layer 记录画面主来源，公共标题条清理另见 [clean.py](production/clean.py)。[shots.csv](shots.csv) 是原制作版 14 处对比片段的时间表。

|想了解什么|从这里读|
|---|---|
|底片和逐帧替换|[layers.py](production/layers.py) 读取 YUV，R5 覆盖 R4，未命中时读取 R1|
|物件与手绘材质|[food/kitchen.py](production/food/kitchen.py)、[plant/gardenpass.py](production/plant/gardenpass.py)|
|第六幕原生分辨率插入|[vi.py](production/vi.py)、[build.py](production/build.py) F5509–5809|
|成片输出与检查|[build.py](production/build.py)、[check.py](production/check.py)|

## 使用私有中间文件合成

源码包包含 43 个 R5 参考脚本，已调整部分路径。旧脚本依赖早期绘制模块、字体、图片和工作目录，有些会覆盖输出，建议只从统一入口运行。美术和字体单独打包。带声成片在发布页单独提供。源码和素材包不含原曲、成片、视频底片和合成所需的 YUV 缓存。仅凭仓库可运行示例和查询索引，无法从零生成原 MV。

有原制作素材时，安装 requirements-render.txt，并将支持 zscale、libx264 的 FFmpeg 和 ffprobe 放入 PATH。ASSETS 指向包含以下文件的目录，使用前替换为实际路径。

- WSY_W1W7_R1/media/WSY_W1W7_R1_I-IX.mp4
- WSY_W1W7_R4/work/ 下的分段 YUV
- WSY_W1W7_R5/work/ 下的分段 YUV 和 ticket.y420
- WSY_W1W7_R5/native/vi_5509_5809.yuv 和 qa/vi_repair.log

```sh
python wsy.py check --assets ASSETS
python wsy.py sample --assets ASSETS --output sample.mp4
python wsy.py render --assets ASSETS --output film.mp4
```

check 检查必要文件和分段，sample 输出 F5440–5840 无声测试，render 按原合成流程复制底片音轨。请使用新的输出文件名。参考 R5 发布片 SHA-256 为 7a3efa6634cb5af40f15e186d67c18431126a72c4b46db4de833dc78040564ab。不同编码环境可能产生不同哈希。

## 素材与历史源码

从 [Releases](https://github.com/wenshen068-cpu/world-search-you/releases/tag/v1.0.0) 下载所有 art-*.zip 到同一目录，或使用下方第一条命令自动下载。下载中断后重复运行会跳过已校验的包。文件按 SHA-256 去重，assets.csv 记录原始相对路径。可单独解压浏览，也可按下列命令校验并恢复目录。恢复时需要一个尚不存在的目标目录。脚本只用 Python 标准库。

```sh
python restore.py downloads --download
python restore.py downloads --destination restored
```

history/production 保存分幕与历次合成代码，history/workspace 保存各轮专项代码。保留这些历史脚本供阅读，未统一其所有导入和路径，部分会写入或替换工作文件，请勿批量执行。素材目录与历史路径对应，不包含个人工作记录或原曲音轨。

## 使用说明

代码及美术的再利用许可待确认。字体请参阅 production/fonts 内各自的授权文本。音乐只随成片提供，未单独发布。成片和音乐的再利用未在此授权。


