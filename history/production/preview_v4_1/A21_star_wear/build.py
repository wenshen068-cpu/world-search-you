from wear import *
import csv
def build(n):
 a,b=RUN[n];fs=span(n);ab=area(n)
 before=I.open(D/'plates'/f'full{n}.png')
 rows=[]
 enc=m.encoder(outf(n))
 try:
    for f,old in enumerate(m.frames(src(n),0,b-a),a):
        if f==fs.start-1:assert old.crop(ab).tobytes()==before.tobytes()
        if f in fs:
            assert I.open(D/'plates'/f'was{f}.png').tobytes()==old.crop(ab).tobytes()
            p=repaired(n,f)
            if n<6:assert p.tobytes()==before.tobytes()
            diff=cv.absdiff(np.asarray(old.crop(ab)),np.asarray(p))
            y,x=np.nonzero(diff.max(2)>0)
            if len(y):
                assert max(np.abs(x-86).max(),np.abs(y-86).max())<=63,(n,f,x.min(),x.max(),y.min(),y.max())
            old.paste(p,ab[:2])
            r=meta(n)[f]
            rows.append([n,f,r['height'],round(r['height']*r['k']),round(r['height']),PITCH.get(n,0),round(np.asarray(stamp(n,f))[:,:,3].sum()/255.,3),len(y)])
        enc.stdin.write(old.tobytes())
 finally:enc.stdin.close();assert enc.wait()==0
 assert all(v[-2]>=w[-2] for v,w in zip(rows,rows[1:]))
 print(n,len(rows),rows[-1],flush=True)
 return rows
def verify():
 summary={}
 for n in N:
    a,b=RUN[n];box=area(n);fs=span(n)
    count=outside=0
    for f,(im,x) in enumerate(zip(m.frames(src(n),0,b-a),m.frames(outf(n),0,b-a),strict=True),a):
        if f in fs:
            if n==9:assert np.array_equal(np.asarray(x)[298:386,993:998],np.full((88,5,3),[156,106,247]))
            im.paste(repaired(n,f),box[:2])
            count+=1
        else:outside+=1
        assert x.tobytes()==im.tobytes(),(n,f)
    summary[n]=dict(start=a,end=b,changed_range=[fs.start,fs.stop-1],checked=count,identical=outside,source_sha=m.sha(src(n)),out_sha=m.sha(outf(n)))
 (C/'lossless.json').write_text(json.dumps(summary,indent=2))
if __name__=='__main__':
 if len(sys.argv)==1:
    rows=[]
    for n in N:rows+=build(n)
    with (C/'changes.csv').open('w',newline='') as h:
        w=csv.writer(h);w.writerow(['memory','frame','source_h','old_h','new_h','pitch','surviving_alpha_area','changed_pixels']);w.writerows(rows)
 verify()