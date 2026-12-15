from reel import *
def parts():
 records=[]
 for n,(a,b) in RUN.items():
    if n==9:
        assert m.sha(src(n))==m.sha(dest(n))
        records.append(dict(n=n,same=True,sha=m.sha(dest(n))))
        continue
    l,r=DUR[n]
    count=0
    x,y=POS[n]
    for f,(source,target) in enumerate(zip(m.frames(src(n),0,b-a),m.frames(dest(n),0,b-a),strict=True),a):
        roi=(x,y,x+WIDTH,y+HEIGHT)
        if l<=f<=r:
            assert source.crop(roi).tobytes()!=target.crop(roi).tobytes(),(n,f)
            count+=1
        assert overlay(n,f,source).tobytes()==target.tobytes(),(n,f)
    assert count==r-l+1
    records.append(dict(n=n,frames=b-a+1,marked=count,sha=m.sha(dest(n))))
    print(n,count,flush=True)
 (C/'part_check.json').write_text(json.dumps(records,indent=2))
def boards():
 name='Memories_01-09'
 p=D/(name+'.mp4')
 nine=I.new('RGB',(3*512,3*288))
 times=I.new('RGB',(732,10*84),'#eae4d9')
 late=I.new('RGB',(710,6*108),'#eae4d9')
 samples=[590,1890,3058,3655,5237,5442,6581,7791,8348]
 ix=[8273,8294,8324,8354,8384,8414]
 pos=0
 for n,(s,e) in WATCH.items():
    sample=samples[n-1]
    ids={sample}
    if n==8:ids.add(7778)
    if n==9:ids.update(ix)
    for f,im in enumerate(m.frames(p,pos,pos+max(ids)-s),s):
        if f not in ids:continue
        if f==sample:nine.paste(im.resize((512,288),I.Resampling.LANCZOS),((n-1)%3*512,(n-1)//3*288))
        if n==9:
            if f in ix:late.paste(im.crop((440,22,1150,130)),(0,ix.index(f)*108))
            if f!=sample:continue
            roi=im.crop((450,39,1140,123))
            row=9
        else:
            x,y=POS[n];roi=im.crop((x-8,y-8,x+300,y+76))
            row=n-1 if n!=8 or f<7784 else 8
        times.paste(roi,((732-roi.width)//2,row*84))
    pos+=e-s+1
 nine.save(D/'Memories_01-09.jpg',quality=97,subsampling=0)
 times.save(C/'readouts.png');late.save(C/'seconds.png')
def movie():
 report=[]
 for name,ranges in REELS.items():
    count=sum(e-s+1 for s,e in ranges.values())
    p=D/(name+'.mp4')
    mae=[]
    for j,(ref,im) in enumerate(zip(footage(ranges),m.frames(p,0,count-1),strict=True)):
        err=float(cv.absdiff(np.asarray(ref),np.asarray(im)).mean())
        mae.append(err)
    print(name,len(mae),max(mae),np.argmax(mae),flush=True)
    assert len(mae)==count and max(mae)<3.5
    report.append(dict(name=name,frames=count,max_mae=max(mae),mean_mae=float(np.mean(mae))))
 (C/'movie_check.json').write_text(json.dumps(report,indent=2))
if __name__=='__main__':
 for s in sys.argv[1:]:globals()[s]()