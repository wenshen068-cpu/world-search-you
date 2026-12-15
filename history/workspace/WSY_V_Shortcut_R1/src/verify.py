"""Checks on decoded deliverables. Frame index is taken from the source OSD in
addition to checking timestamps. Reference text and glyph stencils are vectors."""
from assemble import *
import plate as p
import glyphs
from math import radians,cos,sin
from motion import CONTACTS
BASE_SHA='be1f53c9dea04bcde16808af6c35f4dd44aca23a47a1ec5173bb0697b05281d1'
def probe(file,w,h):
    meta=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(file)]))['streams']
    v,a=meta
    assert (v['width'],v['height'],v['pix_fmt'],v['color_space'])==(w,h,'yuv420p','bt709')
    assert int(v['nb_frames'])==N and v['avg_frame_rate']=='30/1'
    assert all(s['time_base']=='1/44100' and s['duration_ts']==SAMPLES and s['start_pts']==0 for s in [v,a])
    assert a['sample_rate']=='44100' and a['channels']==2 and a['codec_name']=='aac'
    pts=json.loads(sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries',
                   'frame=pts,duration','-of','json',str(file)]))['frames']
    assert [r['pts'] for r in pts]==list(range(0,SAMPLES,1470)) and all(r['duration']==1470 for r in pts)
    return dict(file=file.name,sha256=sha(file),width=w,height=h,frames=N,fps=30,video_one_frame_ticks=1470,exact_pts=True,
                codec=v['codec_name'],audio_codec='aac',rate=44100,channels=2,samples_per_channel=SAMPLES)
def pcm(file):
    args=['ffmpeg','-v','error','-i',str(file),'-map','0:a:0','-vn']
    if file==SRC:args+=['-af',f'atrim=start_sample={IN*1470}:end_sample={(OUT+1)*1470},asetpts=PTS-STARTPTS']
    data=sp.check_output(args+['-f','f32le','-'])
    assert len(data)==SAMPLES*8
    return hashlib.sha256(data).hexdigest()

def lyric(f):
    s=p.ly(f,[4699,4706,4712],'You must be...') if f<4766 else ('' if f<4770 else 'What?' if f<4804 else p.ly(f,[4804,4810,4816],"What's it called?"))
    if 4726<=f<4766:s+=(' U-' if f<4735 else ' U-Um?')
    return s
@lru_cache(None)
def lyricmask(txt):
    sf=p.sk.Surface(675,69)
    p.b=sf.getCanvas();p.b.clear(0);p.b.translate(-100,-200)
    w=min(590,len(txt)*30)
    p.word(txt,141+w*.5,235,w,46,p.W,'m')
    return sf.makeImageSnapshot().toarray()[:,:,3]>238
@lru_cache(None)
def stencil():
    s=8
    sf=p.sk.Surface(44*s,16*s)
    p.b=sf.getCanvas();p.b.clear(0)
    glyphs.draw_face(22*s,8*s,s,'#ffffff')
    ref=sf.makeImageSnapshot().toarray()[:,:,3]
    grid=np.mgrid[0:16*s,0:44*s].astype('float32')
    return ref,(grid[1]+.5)/s-22,(grid[0]+.5)/s-8
def sign(t,luma):
    ref,u,v=stencil()
    x,y=t.face();theta=radians(t.ang)
    xx=x-.5+t.unit()*(u*cos(theta)-v*sin(theta))
    yy=y-.5+t.unit()*(u*sin(theta)+v*cos(theta))
    patch=cv.remap(luma,xx,yy,cv.INTER_LINEAR)
    inside=patch[ref>220]
    # Two-dimensional comparison to the complete five-glyph template, including
    # negative space. At the end, report the physical paper cover separately.
    corr=cv.matchTemplate(patch,ref,cv.TM_CCOEFF_NORMED)[0,0]
    holemask=(u>-3.25)&(u<-1.72)&(v>-.3)&(v<4.75)
    under=(yy+0.5-p.seq(t.f,4834,752,4848,365))*cos(radians(4))+(xx+.5-626)*sin(radians(4))
    hidden=(under>-60)&(under<62)&(t.f>=4834)
    return round(float(corr),5),round(float(patch[holemask].mean()),3),round(float(hidden[ref>127].mean()),5)

def id_check(osds):
    ref=np.float32(osds[0]).reshape(N,-1)
    maxima=[]
    for ar in osds[1:]:
        v=np.float32(ar).reshape(N,-1)
        d=(v**2).sum(1)[:,None]+(ref**2).sum(1)[None,:]-2*(v@ref.T)
        maxima.append(int((d.argmin(axis=1)!=np.arange(N)).sum()))
    return maxima
def summarize(vals):
    arr=np.array(vals)
    return dict(mean=round(float(np.mean(arr)),5),peak=round(float(np.max(arr)),5))
def verify():
    QA.mkdir(exist_ok=True,parents=True)
    manifests=json.loads((ROOT/'src/inputs.json').read_text('utf8'))
    check_files={}
    for rel,h in manifests.items():
        path=ROOT/'src'/rel if rel=='Gemini.png' else ROOT.parent/rel
        if path.exists():check_files[rel]=sha(path)==h
    assert sha(SRC)==BASE_SHA
    stats={'source':dict(path=str(SRC),sha256=BASE_SHA,first=IN,last=OUT,edit_first=FIRST,edit_last=LAST,
                         start_sample=IN*1470,end_sample_exclusive=(OUT+1)*1470,r3_input_hashes=check_files)}
    if (SRC.parent/'A23_timeline.csv').exists():
        with (SRC.parent/'A23_timeline.csv').open(encoding='utf-8-sig') as fp:
            tl=list(csv.DictReader(fp))
        assert all(tl[f]['source']=='OS_R3' and int(tl[f]['source_frame'])==f-3292 and tl[f]['shot']==part(f)
                   and int(tl[f]['song_first_sample'])==1470*f for f in range(IN,OUT+1))
        stats['timeline_rows_checked']=N
    stats['preview']=probe(CLIP,1280,720)
    stats['comparison']=probe(DUAL,2560,800)
    stats['audio_f32le_sha256']={m.name:pcm(m) for m in [SRC,CLIP,DUAL]}
    assert len(set(stats['audio_f32le_sha256'].values()))==1
    stats['glyph_reference']=glyphs.audit()
    print('Source, time bases, PCM and reference checked',flush=True)
    osds=[[],[],[],[]]
    m1=[];m2=[];m3=[];m4=[];rows=[];all_frames=[]
    first=frame_source(SRC,IN,N)
    edited=frame_source(CLIP,0,N)
    comp=frame_source(DUAL,0,N,2560,800)
    for f,orig,out,both in zip(range(IN,OUT+1),first,edited,comp,strict=True):
        left=both[0][80:,:1280];right=both[0][80:,1280:]
        old=orig[0];cur=out[0]
        expect=conform(f,orig)[0]
        for pool,z in zip(osds,[old,cur,left,right]):pool.append(z[4:30,1204:1273].copy())
        l=cv.absdiff(left,old).mean()
        r=cv.absdiff(right,cur).mean()
        e=cv.absdiff(expect,cur).mean()
        d=cv.absdiff(cur,old)
        m1.append(l);m2.append(r);m3.append(e)
        if not FIRST<=f<=LAST:m4.append(d.mean())
        all_frames.append([f,f-IN,part(f),f*1470,(f+1)*1470,round(e,5),round(l,5),round(r,5),round(d.mean(),5)])
        if FIRST<=f<=LAST:
            t=state(f);x,y,a,scale,pressed=pointer(f,t)
            s=lyric(f)
            share=float((cur[200:269,100:775][lyricmask(s)]>163).mean()) if s else None
            c,h,covered=sign(t,cur)
            rows.append(dict(F=f,index=f-IN,lyric=s,key_x=round(t.x,2),key_y=round(t.y,2),angle_cw=round(t.ang,3),
                pointer_x=round(x,2),pointer_y=round(y,2),contact=int(pressed),load=round(t.load,3),
                spring_L=round(max(0,627-26*t.k-t.mount(-1)[1]),2),spring_R=round(max(0,627-26*t.k-t.mount(1)[1]),2),
                sign_corr=c,shift_hole_mean_Y=h,ribbon_cover=covered,
                lyric_visible=round(share,6) if share is not None else ''))
    stats['nearest_A23_frame_id_mismatches']=dict(zip(['preview','left','right'],id_check(osds)))
    stats['luma_mae']={'A23_to_left':summarize(m1),'R1_to_right':summarize(m2),'preencode_to_R1':summarize(m3),
                       'untouched_handles_A23_to_R1':summarize(m4)}
    stats['seams']=dict((f,all_frames[f-IN][5:]) for f in [4692,4693,4765,4766,4848,4849])
    visible=[r for r in rows if r['ribbon_cover']==0]
    def extreme(key,items,fn):
        t=fn(items,key=lambda r:r[key])
        return dict(F=t['F'],value=t[key])
    stats['glyph_video']={'unoccluded_frames':len(visible),'first_occlusion':min(r['F'] for r in rows if r['ribbon_cover']>0),
        'first_fully_covered':min(r['F'] for r in rows if r['ribbon_cover']==1),
        'min_correlation':extreme('sign_corr',visible,min),'max_hole_Y':extreme('shift_hole_mean_Y',visible,max),
        'min_lyric_core_visibility':extreme('lyric_visible',[r for r in rows if r['lyric']],min)}
    stats['presses']=[rows[f-FIRST] for f in CONTACTS]
    with (QA/'motion.csv').open('w',encoding='utf-8-sig',newline='') as fp:
        w=csv.DictWriter(fp,rows[0]);w.writeheader();w.writerows(rows)
    with (QA/'conform.csv').open('w',encoding='utf-8-sig',newline='') as fp:
        w=csv.writer(fp);w.writerow(['A23_F','local_0','shot','song_start','song_end_exclusive','encode_Y_MAE','old_vs_left_Y_MAE','new_vs_right_Y_MAE','old_vs_new_Y_MAE']);w.writerows(all_frames)
    print(json.dumps({k:stats[k] for k in ['nearest_A23_frame_id_mismatches','luma_mae','glyph_video']},indent=2))
    assert max(m1+m2+m3+m4)<2.2
    assert not any(stats['nearest_A23_frame_id_mismatches'].values())
    assert stats['glyph_reference']['parts']==5 and stats['glyph_reference']['hole_opaque_pixels']==0
    assert stats['glyph_video']['min_correlation']['value']>.91
    assert stats['glyph_video']['max_hole_Y']['value']<85
    assert stats['glyph_video']['min_lyric_core_visibility']['value']>.995
    assert all(rows[f-FIRST]['ribbon_cover']==1 for f in (4847,4848))
    (QA/'checks.json').write_text(json.dumps(stats,indent=2,ensure_ascii=False),encoding='utf8')
if __name__=='__main__':verify()

