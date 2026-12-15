# 从一张立绘到连续动作｜world. search (you); 提示词工程

一次生成适合解决一个可见的问题。拿移盆镜头来说，先让四张画交代「握住、推远、松开、回望」，再补腕部和眼睑。整段交给一张四格图容易丢掉松手的瞬间。以下是制作记录的复盘，模板经过改写，文末附一段实际使用的英文提示词。

## 先给参考图分工

|输入|从中取什么|哪些内容不能跟着走|
|---|---|---|
|角色设定图|发型轮廓、左右眼颜色、衣领、星饰、排线|参考图的笑容和视线不自动沿用|
|镜头草图|机位、人物与道具的比例、手指接触点|占位文字、临时背景和错误遮挡|
|前后两镜|动作从哪里开始，下一镜需要接到哪里|不要把未来的情绪提前画出来|

先写动作动词，再选表情。低头看盆时视线落在盆沿，放稳后才回望。保留呆毛、两侧与底部发尖的完整轮廓和余量，确实有前景遮挡时写清谁在前。某一镜的简化眼睛或线条密度只对该镜有效。

## 实例一 · 回忆 04，挪花盆

[场景代码](history/production/preview_v4_1/A21_memory_R3/sill/scene.py) · [技术检查](history/production/preview_v4_1/A21_memory_R3/sill/check.py)

恢复素材后，在 production/preview_v4_1/A21_memory_R3/sill/ 找 layout.png 和 release.png。先比较四格的头部尺寸，再观察手指什么时候离开盆沿。制作中将头发、伸手、放手、眼睑、落手、中间握姿和躯干分成七张表，以耳根和胸前星饰配准。

|全局帧，30 fps|原画要解决的事|交给合成的事|
|---|---|---|
|3611–3642|让指腹沿盆口弯曲，肩膀留在原位|盆心从 x=640 移到 385，腕随盆走，肩只前探约 6.5 像素|
|3644–3652|近手在盆前，远手在盆后。补半闭眼和合眼|先释放抓握，再按半闭、合眼、半睁曝光|
|3650–3671|画清悬腕、落台和回望的区别|检查 3649→3650 撤臂与 3657→3660 落台是否跳位|

原请求写了 3072 × 2048，实收是 1536 × 1024，每格 768 × 512。切图时读取文件实际尺寸，检查透明通道、分格和边缘，再确定坐标。写入提示词的像素值不能作为验收结果。

### 可复制的镜头模板

```text
镜号 [ ]，前一镜在 [ ] 结束，下一镜从 [ ] 开始。
图 A 只约束人物与笔触。图 B 只约束机位和道具尺度。
固定 [镜头、耳根、衣领、光向]，允许 [手肘、手腕、眼睑] 改变。
四格依次为 [起势]、[接触]、[脱离]、[落定]。
接触时 [哪根手指压在哪条边上]，松开后 [物件停在哪里]。
表情随 [具体事件] 改变，视线从 [目标 A] 移到 [目标 B]。
输出 2×2 等格透明原画，无文字、分隔线和背景。四格留出完整发尖和手指。
```

## 实例二 · 把小狗从拥抱姿势中拆出来

恢复到 production/art_fill_v4_1/18_DOG/DOG_master_v001.psd 后，可对照原姿势核查轮廓。这里最重要的是保持倾斜方向。只写「可爱的小狗」很容易把它画成正面坐姿。

```text
Extract only the ivory puppy held near the lower centre of the reference.
Keep its silhouette and tilted head: screen-left ear higher, screen-right ear lower.
Preserve the pink inner ears, amber eyes, dark upper halves and tiny catchlights.
Remove the surrounding arms and background. Keep the visible pose unchanged.
Return one isolated cel on transparent alpha with margin around both ears.
```

把输出叠回原位，分别在深浅底上找白边、残留手指和耳尖缺口。隐藏部位需要补画时，单列需要补的区域，避免连已确认的五官也被重画。

## 局部返修与交接

- 坏在一个关节时先冻结机位和其他部件。若三根手指粘成一块，补画抓握、离开和放松三个姿势；若原画本身正确而播起来跳动，先查配准点、遮罩和换帧时机。
- 记录模型版本、参考图次序、种子（如可用）、实际尺寸、选中格和淘汰原因。不同模型的参考强度不可直接照搬。不要把账号、密钥、私人链接写进提示词或元数据。
- 每镜挑六张无损帧覆盖入镜、起势、接触、脱离、落定和出镜。另看前后接缝与原速播放。静帧检查无法证明节奏和声画同步，原曲未随包提供。
- 修改记录示例：F3657–3660，手腕离桌太高。锁定盆沿、脸和袖口花纹，只补落腕姿势。比较新旧接触点，确认手腕落台后不会再次弹起。

## 原始提示词节选 · 移盆四格

下面保留原英文和请求尺寸。参考图按角色在前、姿态在后传入。该段仅描述其中一张表，复现整个镜头还需要上面的拆层与合成步骤。

```text
Use case: illustration-story. Create ONE studio-finished Japanese anime animation model sheet for the original music video character provided. Transparent PNG, landscape aspect 3:2, 3072 x 2048, 2 by 2 equal cells, NO DIVIDER LINES, no text. The sheet contains exactly FOUR separate sequential animation cels of the same character in the same fixed shot. Image 1 is the EXACT character and flat expressive ink hatching style, image 2 is ONLY the pose and scale of the flowerpot. Discard ALL text, scene, walls and window from image 2. Isolate each cel on genuine alpha transparency. Only the young woman and a small terracotta pot in each cell, no plant, no flowers, no leaves, no background, no furniture, no shadow. Render the body only down to the table with full intact hands, hair curls, elbows and billowing sleeves. Nothing cropped: protect her single looping ahoge, two cat ears, two spiral hair buns, both elbows, all hair tips and the whole pot, margin on all four sides. 
She leans over an invisible counter sliding a small plain terracotta clay pot toward screen LEFT, then eases her hands back to rest on the counter. Upper torso faces us with a small turn toward the left. Keep head centered at 62% of each cell, exactly same position and size in all 4. Camera completely static straight-on; same ink artwork, character and hairstyle, SAME SIZE POT IN ALL 4. Redraw each cel cleanly with graceful correct hand anatomy, long elegant fingers naturally curved around the rim, delicate tapered contours. Purple engraved hair, pink eye on screen left, vivid amber eye on right, high collar, exactly matching dark violet outfit with two star jewels down the front, bare shoulders with lavender ruffles, loose flowing black violet detached bell sleeves over both forearms, natural cloth folds with tapered lavender seam lines, thin gold cuff. NO ornaments in her hair (the production artist will add it later), no hair star, no hair clip. Rich textured purple hair shadows and smooth cel color, not painted. No glow. Thin precise dark calligraphic linework. 
Top left: she looks down gently at the clay pot immediately in front of her, both hands holding it on opposite sides of its flanged rim, both elbows bent.
Top right: pot slid farther LEFT by one pot width. Head anchored at same position, both arms extend toward screen left to push the pot far away by the rim, still holding the pot with both hands. 
Bottom left: pot still far left, she releases it. Hands just above table midway back from pot, relaxed curved fingers in the air, eyes gently closed with delicate lashes in a natural blink.
Bottom right: pot still parked far left. She raises her gaze toward us with a soft quiet expression, two forearms resting on the invisible sill in front of her, one hand gracefully overlapped on the other. 
Essential: these are four adjacent animation drawings. Keep her features perfectly on-model; same face, hair, proportions, scale, clothing, same perspective across all four. No borders. No overlays. No highlights around silhouette. No lettering or numbers.
```
