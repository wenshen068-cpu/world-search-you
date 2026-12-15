"""Run with Python 3.9+. Default is read-only."""
from pathlib import Path
import json, re, hashlib, math, sys

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[1]
PLAN = ROOT/'world_search_you_v4_1_plan'
PREP = OUT.parent/'prep_v4_1'
OLD = ROOT/'review_director_brief03/refs/shots_manifest.json'
SHA = 'c5c0bebaf36682f64062e207629f8d01961b4be90e2b4f0eddee5cbf86bbcf49'

def check(test, detail):
    if not test:
        raise ValueError(detail)

def read(path):
    return path.read_text(encoding='utf-8-sig')

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def span(row):
    return [row['start'], row['end']]

def chain(rows, count, length):
    check(len(rows)==count, count)
    pos=0
    for r in rows:
        check(r['start']==pos and r['end']>=pos and r['frames']==r['end']-pos+1,r)
        pos=r['end']+1
    check(pos==length,pos)

check(digest(OLD)==SHA,'snapshot SHA256')
files=[next(PLAN.glob(i+'_*.md')) for i in ('03','06','08')]
files += [PREP/n for n in ('已定动作.md','制作清单.md','未定.md','素材.md','POST-01_Kr_R1.json')]
doc,six,eight,fixed,decisions,pending,assets,kr=map(read,files)
files += [next(PLAN.glob(i+'_*.md')) for i in ('04','07')]
rulings=read(files[-1])
dial_dir=OUT.parent/'acceptance/SIGN-DIAL/v002'
files += [dial_dir/'source/dial.cjs',dial_dir/'checks.json',OUT.parent/'reports/Argon_dial_SIGN_DIAL_director_acceptance_v002.md']
m=json.loads(read(OLD))
post=json.loads(kr)
for key,v in dict(canvas=[1280,720],fps=30,total_frames=8857).items():
    check(m[key]==post[key]==v,key)
pc=post['post_credits']
chain(pc['subsegments'],8,180)
check(pc['range']=='P0000–P0179' and pc['default_enabled'] is False and
      pc['in_main_frame_table'] is False and pc['frames']==180 and pc['fps']==30
      and pc['switch']=='include_post_credits_kr','Kr')
m.update(generated_by='validate.py',version='v4.1-R1.3',post_credits=pc,
         include_post_credits_kr=False,domain='F',post_domain='P',
         sources_sha256={f.relative_to(ROOT).as_posix():digest(f) for f in [OLD]+files},
         pending={'D-08':'Kr B 全静音主版，A 微声另轨备选，待终混','D-09':'无损母带核实 can / can’t 后再排完整小字'})
chain(m['segments'],12,8857)
chain(m['shots'],86,8857)
S={r['id']:r for r in m['shots']}
check(len(S)==86,'duplicate shots')
for seg in m['segments']:
    rows=[r for r in S.values() if r['segment']==seg['id']]
    check([rows[0]['start'],rows[-1]['end']]==span(seg) and
          sum(r['frames'] for r in rows)==seg['frames'],seg)
bases=[(i,x) for i,x in enumerate(doc.splitlines(),1) if x.startswith('1. **基础坐标')]
check(len(bases)==87,'03')
for r,(line,x) in zip(S.values(),bases):
    check(x.split(chr(96))[1]==r['id'] and f"F{r['start']:04d}–F{r['end']:04d}" in x,r)
    heading=next(h for h in reversed(doc.splitlines()[:line-1]) if h.startswith('### '))
    r.update(title=heading[4:],plan03_line=line,brief=x.split('：',1)[-1])
for seg in m['segments']:
    if seg['id']=='I-2': seg['polarity']='纸白（I-P1 深靛）'
    if seg['id']=='VII': seg['polarity']='纸白（F6675–F6868 深靛）'
for i,v in enumerate(['纸白→深靛','深靛','纸白','纸白','纸白','纸白','纸白退景露深靛底盘','纸白⇄深靛叠印','纸白'],1):
    S[f'VI-S{i}']['polarity']=v
S['VI-S2']['anchor']='画面 F5382；LRC 02:59.47 / 03:00.97'
S['VII-c']['polarity']='纸白→深靛 F6675'
S['VII-d']['polarity']='深靛→纸白 F6869'
for b in m['playbacks']:
    r=S[b['shot']]
    n=int(b['id'])
    check(r['playback'] and r['frames']==int(b['frames']) and
          span(r)==list(map(int,re.findall('F([0-9]+)',b['range']))),b)
    r['polarity']='深靛' if n in (1,6) else '纸白（仅终端窗深靛）' if n==5 else '纸白'
    t=561 if n==1 else r['start']
    e=632 if n==1 else r['end']
    b.update(background=r['polarity'],entry=[t,t+3],entry_px=[16,8],hd=[t+4,e-8],
             break_up=[e-7,e-4],star_only=[e-3,e-2],clear=[e-1,e])
    if n==9: b.update(break_up=[8352,8353],crystals=[8354,8355],purple_dot=8358,clear=[8359,8359])
    line=next(l for l in six.splitlines() if '#'+b['id'] in l and 'Lv.' in l and l.startswith('| **#'))
    check(f"F{e-3:04d}–F{e-2:04d}" in line,line)
m['decisions']={x.split('**')[1]:x.split('|')[4].strip() for x in decisions.splitlines() if x.startswith('| **D-')}
for key in ('D-10B','D-11','D-12'):
    row,=[x for x in rulings.splitlines() if x.startswith('| **'+key+'**')]
    check('R1.2 已裁定' in row and '| **'+key+'**' in eight,key)
    m['decisions'][key]=row.split('|')[4].strip()
for idx,key,last,layer,level in [(0,'D-12',630,'L-Paper',1),(5,'D-10B',5477,'L-Glass',4),(8,'D-11',8355,'L-Glass',5)]:
    b=m['playbacks'][idx]
    label=re.search(r'ARCHIVE_PLAYBACK // [0-9]{4} // [^`]+',m['decisions'][key]).group()
    check(label in doc and layer in m['decisions'][key],key)
    b['archive_label']=dict(decision=key,text=label,start=S[b['shot']]['start'],end=last,
        layer=layer,level=level,entry='hard_cut')
row,=[x for x in rulings.splitlines() if x.startswith('| **D-13**')]
check('R1.3 已裁定' in row and 'SIGN-DIAL v002 PASS' in eight and 'F2312–F2323' in row,'D-13')
m['decisions']['D-13']=row.split('|')[4].strip()
m['dial']={'decision':'D-13','master':dial_dir.relative_to(ROOT).as_posix(),
           'locked_arcs':['0001','0002'],'flash':[2312,2323],'paper_static':'VI-S7',
           'excluded':['IV-h','VII-c'],'reassemble':[6857,6868],'full_stop':6869}
for shot,a,b in [('II-2b',2312,2323),('VII-d',6857,6869)]:
    check(S[shot]['start']<=a<=b<=S[shot]['end'],shot)
m['action_sources']={str(i):part.strip() for i,part in enumerate(fixed.split('## §')[1:],1)}
check(len(m['action_sources'])==7 and '短修 7' in eight,'R1.1')
def cues(name,*events):
    r=S[name]
    r['cues']=[]
    for a,b,event in events:
        check(r['start']<=a<=b<=r['end'],(name,a,b))
        r['cues'].append(dict(start=a,end=b,event=event))

cues('I-1b',(209,251,'空检索起，键入 you'),(244,251,'遮蔽目标字段'),(252,264,'顺查两路，F0255 仅首路 MISS'),
     (265,331,'307 卡与第三路'),(278,278,'展开 Tooltip'),(280,303,'完整 E1'),
     (300,308,'印模后撤 7px'),(314,314,'铰点迟跟 5px'),(316,321,'停稳未盖章'),
     (322,331,'拒绝 REJECT_REDIRECT，反撤 6px'),(332,382,'断连 BLOCKED，露 0 RESULTS 与停表'),
     (383,383,'大零开始 18px 分格退印'),(425,430,'复原交接'))
S['I-1b']['focus']=dict(right_windows=[[218,252],[266,334],[335,367]],dark_weight=.44,
    right_hold=[277,321],right_peak=.55,left_start=383,left_hold=[408,418],left_peak=.30,left_zero=425)
S['III-b']['layout']=dict(cat_after_crop=[120,90,780,450],cache_x=[800,1180],arrow=[830,340],
    hiss='上半区',purr='中右',paw='ANCHOR_PAW_FIRST')
cues('III-c',(2626,2629,'耳鼻前爪尖 #4A7BD0'),(2630,2630,'转紫'),(2666,2666,'取 #9B51E0'))
cues('III-e',(2805,2813,'扑空'),(2814,2817,'停顿'),(2818,2825,'主动倒回肉垫下'),(2826,2826,'左挪2px'),
     (2828,2828,'补1px'),(2829,2831,'升压'))
cues('III-f',(2832,2834,'满压'),(2835,2835,'声纹拉平'),(2836,2845,'清空'),(2850,2895,'仅箭尾断开轻震两下'))
cues('I-P1',(555,630,'D-12 纸层框标首帧硬切'),(613,634,'玻璃层停表 03:12:44'))
cues('VI-S2',(5382,5477,'D-10B 玻璃层短标无副时间'),(5400,5400,'翻钟'),
     (5410,5454,'纸层首次揭名与时间实字，早于 03:00.97 约19帧'),(5455,5471,'姓名与时间收轻，EVERYWHERE'))
cues('IX-P1',(8320,8355,'D-11 玻璃框标固定屏幕坐标，首帧硬切'),(8356,8359,'玻璃净空'))
cues('VI-S3',(5480,5512,'短腿'),(5513,5550,'蘑菇帽'),(5551,5593,'窗边空位'))
cues('VI-S6',(5799,5822,'首拍爪迟3帧'),(5823,5848,'第二拍迟2帧'),(5849,5878,'擦爪侧不穿肉垫'),
     (5879,5890,'间隙4–6px，压玻璃字脚'),(5890,5890,'登记 P_STAIN_SCREEN_XY'))
points=[[5822,[-68,0],[0,0],68],[5824,[-62,8],[0,0],62.5],[5836,[-26,56],[6,32],40],[5848,[16,112],[16,88],24]]
for f,a,b,g in points:
    check(abs(math.dist(a,b)-g)<.05,f)
S['VI-S6']['trajectory']=dict(origin='F5822 爪尖，同景别右下为正，非屏幕绝对坐标',delta_px=[84,112],length_px=140,
    samples=[dict(frame=f,arrow=a,paw=b,gap_px=g) for f,a,b,g in points])
cues('VI-S7',(5891,5928,'墨斑跟纸'),(5929,5967,'桌腿横滑'),(5968,5972,'露规脚'),(5973,5973,'松手'),(5981,5996,'空一爪宽'))
cues('VI-S8',(6095,6101,'return world.search(old_self);'))
cues('VI-S9',(6102,6136,'底行跨切延续'),(6137,6156,'撤字挡规，试两次'),(6160,6185,'双星命名一次'),(6214,6214,'下句先入'))
cues('VII-P1',(6574,6591,'静听'),(6596,6596,'轻敲无纹'),(6602,6605,'蓄力'),(6606,6606,'第二击开十字'),(6634,6634,'十字交接'))
cues('VIII-h',(7732,7732,'挑右侧较短第二撮'),(7743,7750,'抽尺，唯一一次 NO_CORRECTION'),(7751,7762,'停字'),(7763,7765,'撤框'),(7766,7779,'净留'))
cues('IX-1c',(8430,8430,'RUFF 1'),(8443,8443,'RUFF 2'),(8456,8456,'RUFF 3 起跳'),(8460,8460,'落地扫腿'),(8462,8462,'E3 轻跳'))
S['IX-1c']['accent_verified']=False
S['IX-2b']['freeze']=dict(source=8766,copies_total=91,preencode_hash='SHA-256')

S['III-f']['tail_pulses']=[[2858,2863],[2870,2875]]
m['annotation_policy']='仅 cues、已定动作、decisions、03 和登记修订可作演出依据。reference_only 仅供索引，不推导出字、时窗或动作。歌词原文不自动上屏。'
for l in m['lyrics']:
    name=l['shot'].split(' ')[0]
    l['carrier_detail_line']=next(i for i,line in enumerate(doc.splitlines(),1) if i>S[name]['plan03_line'] and line.startswith('5. '))
    i=l['carrier_detail_line']
    lines=doc.splitlines()
    end=next(j for j in range(i,len(lines)) if lines[j].startswith('6. '))
    check(end<S[name]['plan03_line']+100,name)
    l['carrier']=next((x.strip().removeprefix('- ') for x in lines[i:end] if l['time'] in x),lines[i].strip().removeprefix('- '))
    check(l['carrier'],name)
    if name=='VI-S5':
        l['carrier']='仅 TRANSFORMING，暂不排完整小字'
        l.update(text='TRANSFORMING',full_subtitle=None,master_verified=False,source_lrc_unverified=l['text'])
    if name=='IX-1f': l['carrier']='F8627 另一侧爆裂，误选漏番茄，籽贴玻璃；不重播 #0009'
    if name=='VII-c': l['carrier']='PIECES 咬缺，64 格生活配对，无脸'
    if name=='VII-d': l['carrier']='F6869 EVOLVED 拼合还原人脸'
E={x['id']:x for x in m['eggs']}
def revise(k,nodes,content,limit):
    E[k].update(nodes=nodes,content=content,constraint=limit,status='03/R1.1')
revise('S1','F0209／F0265／F0316–F0321／F0322／F0332／F0383','空检索→307→停六帧→拒绝→断连→大零退印','按 I-1b cues；F0375 起避 P2')
revise('E1','F0278 展开，F0280–F0303 完整','SWITCH_MODEL (^⇧M)','不套五帧对齐')
revise('E2','F4780–F4795 豁免，F4797–F4815 第二按','历史行 F4780–F4789，三按，第二按歪 -11.5°','F4790 撤历史行，F4796 起仅空槽和 [ NULL ]')
revise('E3','F8462','(^⇧M) 轻跳','F8456 起跳，F8460 扫腿后才跳')
revise('S2','F2127–F2486','周期表雷达→III-a 属性卡','F5410 前不泄名，详 03 II-2b')
revise('S3','F2835／F2836–F2845','满压后声纹拉平，风箱清空','P4 期间只动箭尾')
revise('S5','F6751–F6840／F6869','64 格生活配对→合并还原完整脸','按 D-05，PIECES→EVOLVED，DOPE 实字')
E['S5']['shard_windows']=[[6751,6772],[6773,6794],[6795,6817],[6818,6840]]
revise('A-12','IX-2a → F8766 定格',m['decisions']['D-10'],'F8766–F8856 同源静帧')
for e in m['eggs']:
    e.setdefault('status','reference_only')
for group in ('priors','playbacks'):
    for r in m[group]: r['legacy_text_status']='reference_only' if group=='priors' else 'tag_reference_only'
D=m['d8_events']
for x in D: x['status']='reference_only'
for i,v in {2:'I-1b F0265–F0370（卡 F0332 起撤版，实际末可见帧待核）；VI-S1 F5359–F5364 随回车退净',
            4:'IV-h F4010–F4112；VIII-h F7743–F7750 随尺撤出，转 NO_CORRECTION',
            7:'VI-S9 F6160–F6185 唯一命名，VII-a 只继承位置',
            8:'VI-S9 F6160–F6186、VIII-e F7421–F7522 无字斜轨',
            9:'VI-S3 F5498–F5510 一次，VII-c 省去'}.items():
    D[i-1].update(visible_range=v,status='仅 visible_range 按03；candidate_range 为索引')
D[8].update(optional='否',note='VII-c 不重现',candidate_range='VI-S3 F5480–F5593')
m['review_notes']=['D8-02 F0370 是03标注窗末，撤版中末次可见帧未实测。','II-1g 依03深靛，06回放邻镜描述暖纸不用于改色。','VI-S2 画面与两个行头分开；其余 anchor 只作索引，不据此重切。']

A={}
def register(key,sources,uses,tol,values,when,unit='px'):
    row=next(x for x in six.splitlines() if x.startswith('|') and key in x.split('|')[1])
    cells=[c.replace(chr(96),'').replace('**','').strip() for c in row.split('|')[1:-1]]
    check(cells[0]==key and str(tol) in cells[5],cells)
    def ref(name,a,b):
        r=S[name]
        check(r['start']<=a<=b<=r['end'],(name,a,b))
        return dict(shot=name,start=a,end=b)
    A[key]=dict(definition=cells[1],plane=cells[2],sources=[ref(*v) for v in sources],
        reuse=[ref(n,*span(S[n])) for n in uses.split()],rule=cells[4],
        tolerance=dict(max=tol,unit=unit),parameters=values,sampling=when,measured=None)

register('P_STAIN_SCREEN_XY',[('VI-S6',5890,5890)],'VI-S7 IX-1f',2,
    dict(screen_xy=None,resample_s7=False,seed_contact_window=[8627,8636],contact_frame=None,
         hold_until=8694,table_shake=[8654,8660],table_shift_px=4),
    '仅 F5890 终幅取墨心；S7 随纸；IX-1f 实际贴玻璃首帧起检。桌晃按03在保持期内，06“随后”不推到 F8694 后。')
register('LOCK_WINDOW_FLOWER',[('IV-a',3292,3394)],'IV-b IV-c IV-d IV-P1 VIII-a VIII-b VIII-c VIII-d',1,
    dict(latch=[210,280],pot_base=[460,540],sill_y=540,vacancy=[790,420],latch_frame=3328),
    'IV-a 窗闩落锁后核窗台与盆底；IV-P1 核让位，逐镜同位复查。')
register('LOCK_MUSHROOM_S3',[('III-h',3014,3014),('IV-P1',3650,3702),('II-1c',*span(S['II-1c']))],
    'III-P1 III-i VI-S3',1,dict(target=[640,380],formula='target + scale * (xy - origin)',
    mushroom=dict(landing_frame=3116,origin=[420,260],scale=1.05,window=[5513,5550],crop=None),
    vacancy=dict(origin=[790,420],scale=1,offset=[-150,-40],window=[5551,5593],crop=None),
    leg=dict(origin=None,scale=None,window=[5480,5512],crop=None)),
    '原机位锁定时取 II-1c 右前腿底；S3 三景定版逐项登记裁切框与未给倍率。')
register('ANCHOR_PAW_FIRST',[('III-e',2805,2813),('III-e',2831,2831)],'VI-S4 VI-S5 VI-S7 VI-S8',2,
    dict(xy=[340,480],reverse=[2818,2825],left_px=2,left_frame=2826,adjust_px=1,adjust_frame=2828,paw_width_px=None,provisional_width_px=68,retreat=[5633,5660],hesitation=[5753,5776],hesitation_px=2,hold=[5981,5996],register_cross=[5997,6007]),
    'III-e 扑空震停核落点，F2831 核尾，正式爪形定版量同景别爪宽。')
register('LOCK_KEYCAP_TILT',[('V-d',4797,4815)],'VIII-P1',.5,
    dict(viewer_deg=-11.5,head_move=[7794,7802],head_hold=[7803,7823]),'第二按回弹卡滞时登记，歪头完成后核角。','deg')
register('LOCK_TABLE_SLOPE',[('II-1a',1238,1246),('II-1d',1573,1633)],'II-1e VI-S7 VI-S8 IX-1c IX-1d',.2,
    dict(deg=4.5,short_leg='右前',reverse_x='1279 - x',exclude=['字','白箭头','玻璃籽']),
    '右低落稳与抽块复倾后核角；反打仅纸上桌景回算。','deg')
register('LOCK_EGGPLANT_HOOK',[('II-1g',1879,1879),('II-P1',1884,1900)],'II-P1 II-1h',1,
    dict(bend_xy=None,tip_xy=None,tangent=None,version='V3'),
    'F1879 取断点；V3 拆层按终幅配准后取完成钩尖与切线，F1901–1931 对照，倒拖时复核。')
register('LOCK_RADAR_CARD',[('II-2b',2486,2486)],'III-a',1,
    dict(rect_xyxy=None,match_frame=2487),'F2486 终幅采外边界，F2487 首卡逐边复核。')
registry=dict(version=m['version'],canvas=m['canvas'],fps=30,domain='F',origin=[0,0],
    axes='输出像素，左上原点，向右向下为正；角度按观众视角，右低为正。',source='06 §5.1 + 03 + R1.3',
    reuse_scope='reuse 为镜范围，具体生效时机按 rule、parameters 和 sampling。',anchors=A)
check(len(A)==8 and len(m['decisions'])==14,'counts')
check([len(m[k]) for k in ('lyrics','priors','eggs','playbacks','d8_events')]==[75,12,21,9,9],'tables')
for row in m['priors']:
    a,b=map(int,re.findall('F([0-9]+)',row['range']))
    shot=S[row['shot']]
    check(shot['start']<=a<=b<=shot['end'] and b-a+1==int(row['frames']),row)
check(not re.search('F0310|F0355',json.dumps(m,ensure_ascii=False)),'obsolete I-1')
check([b-a+1 for a,b in E['S5']['shard_windows']]==[22,22,23,23],'S5')
check(math.dist(points[0][1],points[-1][1])==140 and S['IX-2b']['frames']==91,'geometry/freeze')
# D-13 OBS-3. Derive the two semantic palettes from the pinned master.
palette={}
for theme in ('indigo','warm'):
    line,=[x for x in read(dial_dir/'source/dial.cjs').splitlines() if x.strip().startswith(theme+':{')]
    palette[theme]=dict(re.findall(r"(paper|dial_gold_main|dial_gold_sub|dial_saturn_purple|dial_glint):'(#[0-9a-fA-F]{6})'",line))
    check(len(palette[theme])==5,theme)
check(sys.argv[1:] in ([],['--build']),'usage: validate.py [--build]')
for name,obj in [('shots_manifest_prod.json',m),('anchors_registry.json',registry),('palette.json',palette)]:
    path=OUT/name
    if sys.argv[1:]:
        path.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    actual=json.loads(read(path))
    def compare(value):
        check(json.dumps(value,sort_keys=True)==json.dumps(obj,sort_keys=True),name+' differs')
    compare(actual)
    # In-memory negative control only.
    if name.startswith('shots'):
        actual['include_post_credits_kr']=True
    elif name=='palette.json':
        del actual['warm']['dial_glint']
    else:
        actual['anchors']['P_STAIN_SCREEN_XY']['parameters']['screen_xy']=[0,0]
    try:
        compare(actual)
    except ValueError:
        pass
    else:
        raise ValueError('negative control failed')
check(digest(OLD)==SHA,'snapshot changed')
print('PASS static | 12 segments, 86 shots, F0..8856 | Kr OFF 8 parts P0..179 | 7 actions | 8 anchors (measurements pending)')
print('Snapshot SHA256',SHA)

