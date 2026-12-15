from base import *
import importlib.util as iu
def extract(i):
 folder={1:R2/'card',2:R2/'dish',3:R3/'dish',4:R3/'sill',5:R2/'sill',7:A/'late',8:R3/'late',9:Q}[i]
 file=folder/('sequence.py' if i==9 else 'scene.py')
 spec=iu.spec_from_file_location('shot'+str(i),file)
 scene=iu.module_from_spec(spec);spec.loader.exec_module(scene)
 def render(f):return (scene.render(f) if i==9 else scene.render(f,None)).convert('RGB')
 ab=area(i);start=RUN[i][0];fs=span(i)
 meta0=meta(i);os.environ.pop('A21_LOG',None)
 original=disperse.draw_pin
 samples=[]
 next(m.frames(src(i),fs.start-start-1,fs.start-start-1)).crop(ab).save(D/'plates'/f'full{i}.png')
 for f,orig in zip(fs,m.frames(src(i),fs.start-start,fs.stop-1-start),strict=True):
    calls=[]
    def recorder(b,x,y,h,angle=0,k=1,flip=False):calls.append([x,y,h,angle,k,bool(flip)])
    disperse.draw_pin=recorder
    clean=render(f)
    disperse.draw_pin=original
    assert len(calls)==1,(i,f,calls)
    x,y,h,angle,k,flip=calls[0]
    if f in (fs.start,fs.stop-1):
        old=render(f)
        assert np.array_equal(np.asarray(orig),np.asarray(old)),(i,f,'render mismatch',cv.absdiff(np.asarray(orig),np.asarray(old)).mean())
    assert abs(k-meta0[f]['k'])<.00001
    clean.crop(ab).save(D/'plates'/f'{f}.png')
    orig.crop(ab).save(D/'plates'/f'was{f}.png')
    proof=clean.copy();proof.paste(orig.crop(ab),ab[:2]);assert proof.tobytes()==orig.tobytes(),f
    samples.append([f,float(x),float(y),float(h),float(angle),float(k),flip])
 (C/f'poses{i}.json').write_text(json.dumps(samples,indent=1))
 print(i,'ok',samples[-1],flush=True)
if __name__=='__main__':
 if len(sys.argv)>1:extract(int(sys.argv[1]))
 else:
    for n in N:
        if sp.call([sys.executable,'-B',__file__,str(n)]):print(n,'ERROR',flush=True)
