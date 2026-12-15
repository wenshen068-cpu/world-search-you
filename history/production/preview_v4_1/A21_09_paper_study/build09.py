from sequence import *
import csv,os,subprocess as sp
dst=D/'09_F8273-8426_lossless.mkv'
tmp=D/'09_temp.mkv'
s,e=8273,8426
def build():
    track=D/'tiles.jsonl';track.write_text('')
    os.environ['A21_LOG']=str(track)
    enc=m.encoder(tmp)
    prev=None;rows=[]
    try:
        for f in range(s,e+1):
            im=render(f)
            rgb=np.asarray(im)
            assert im.mode=='RGB' and im.size==(1280,720)
            assert rgb.min()>=10
            assert not np.any(np.all(rgb==[225,68,92],2))
            line=int(np.all(rgb[298:386,993:998]==[156,106,247],2).sum())
            if f<8377:assert line<5,(f,line)
            if 8379<=f<=8426:assert line==440,(f,line)
            g=cv.cvtColor(rgb,cv.COLOR_RGB2GRAY)
            ch=cv.absdiff(g,prev) if prev is not None else np.zeros_like(g)
            rows.append((f,line,round(float(g.mean()),2),round(float(ch.mean()),2),round(float(ch[302:505,755:1025].mean()),2),round(float(ch[278:623,:509].mean()),2)))
            if f in (8285,8307,8330,8331,8338,8339,8359,8364,8374,8378,8379,8394,8409,8413,8414,8426):im.save(C/f'F{f}.png')
            enc.stdin.write(rgb.tobytes());prev=g
            if f%30==0:print(f,flush=True)
    finally:enc.stdin.close();assert enc.wait()==0
    assert sum(1 for _ in m.frames(tmp,0,153))==154
    tbl=[json.loads(x) for x in track.read_text().splitlines()]
    assert len(tbl)==154 and all(a['k']==0 for a in tbl[-13:]) and tbl[-14]['k']>0
    with (D/'frames.csv').open('w',newline='') as fp:
        w=csv.writer(fp);w.writerow(['global_frame','line_pixel_count','luma','mean_change','brow_roi','pup_roi']);w.writerows(rows)
    tmp.replace(dst)
def photos(ranges):
    for a,b in ranges:
        if a<s:yield from m.frames(m.FULL,a,min(s-1,b))
        if a<=e and b>=s:yield from m.frames(dst,max(a,s)-s,min(b,e)-s)
        if b>e:yield from m.frames(m.FULL,max(e+1,a),b)
def sound(p):
    return np.frombuffer(m.ff('-i',p,'-map','0:a:0','-f','s16le','-ac','2','-ar','44100','-'),np.int16).reshape(-1,2)
def export(name,ranges,source):
    import wave
    wav=C/'mix.wav';movie=D/(name+'.mp4')
    pcm=np.concatenate([source[l*1470:(r+1)*1470] for l,r in ranges])
    with wave.open(str(wav),'wb') as w:
        w.setnchannels(2);w.setsampwidth(2);w.setframerate(44100);w.writeframes(pcm.tobytes())
    proc=m.encoder(movie,wav)
    try:
        for a in photos(ranges):proc.stdin.write(a.tobytes())
    finally:proc.stdin.close();assert proc.wait()==0
    v,a=m.probe(movie)
    count=sum(r-l+1 for l,r in ranges)
    assert int(v['nb_frames'])==count and abs(float(a['duration'])-count/30)<.002
    cc=np.corrcoef(pcm.ravel(),sound(movie)[:len(pcm)].ravel())[0,1]
    assert cc>.985
    diff=[]
    for i,(x,y) in enumerate(zip(photos(ranges),m.frames(movie,0,count-1),strict=True)):
        diff.append(float(cv.absdiff(np.asarray(x),np.asarray(y)).mean()))
    assert len(diff)==count and max(diff)<3
    return dict(ranges=ranges,count=count,audio_cc=float(cc),max_rgb_mae=max(diff),sha256=m.sha(movie))
def outputs():
    source=sound(m.FULL)
    report={'master':m.sha(dst),'dog_source':(C/'pup_sha.txt').read_text()}
    for name,ranges in [('09_context',[(8245,8460)]),('09_opening_compare',[(0,111),(8245,8460)]),('09_clean',[(8273,8426)])]:
        print(name,flush=True)
        report[name]=export(name,ranges,source)
    (D/'verification.json').write_text(json.dumps(report,indent=2))
if __name__=='__main__':
    if len(sys.argv)==1: build()
    outputs()