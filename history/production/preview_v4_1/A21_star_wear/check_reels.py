from reel import *
audit={}
ids={1:[625,630,632,634],2:[1930,1935,1937,1939],3:[3103,3108,3110,3112],4:[3693,3698,3700,3702],5:[5266,5271,5273,5275],7:[6623,6628,6632,6634],8:[7815,7821,7827,7831],9:[8387,8399,8413,8414]}
Z=I.new('RGB',(4*270,8*146),'#241d38')
for record in json.loads((C/'exports.json').read_text()):
    p=D/record['file']
    assert m.sha(p)==record['sha']
    tab=list(csv.reader(p.with_suffix('.csv').read_text().splitlines()))[1:]
    ranges={int(n):(int(l),int(r)) for n,_,_,l,r in tab}
    seq=[(n,f) for n,(l,r) in ranges.items() for f in range(l,r+1)]
    peaks=[];wear=[]
    for (n,f),source,copy in zip(seq,footage(ranges),m.frames(p,0,record['count']-1),strict=True):
        l,t,_,_=area(n)
        a,b=np.asarray(source),np.asarray(copy)
        diff=cv.absdiff(a,b)
        avg=float(diff.mean())
        assert avg<3,(n,f,avg)
        peaks.append(avg)
        if f in span(n):
            wear.append(float(diff[t:t+172,l:l+172].mean()))
        if n==9 and 8414<=f<=8426:
            assert np.median(b[298:386,994:997,2].astype('int16')-b[298:386,994:997,1])>90
        if p.stem=='Star_exits' and f in ids[n]:
            x=ids[n].index(f)*270;y=N.index(n)*146
            z=copy.crop((l-49,t+13,l+221,t+159))
            d=ImageDraw.Draw(z);d.rectangle((0,0,73,14),'#241d38');d.text((3,1),f'#{n}  F{f:04}',fill='#fff7ed')
            Z.paste(z,(x,y))
    print(p.name,len(peaks),max(peaks),max(wear),flush=True)
    audit[p.name]={'count':len(peaks),'peak_frame_MAE':max(peaks),'peak_roi_MAE':max(wear)}
    if p.stem=='Star_exits':Z.save(C/'decoded.png')
(C/'reel_audit.json').write_text(json.dumps(audit,indent=2))
