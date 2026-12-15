from base import *
import importlib.util as iu
import disperse_wear
def test(i):
    folder={1:R2/'card',2:R2/'dish',3:R3/'dish',4:R3/'sill',5:R2/'sill',7:A/'late',8:R3/'late',9:Q}[i]
    file=folder/('sequence.py' if i==9 else 'scene.py')
    spec=iu.spec_from_file_location('shot'+str(i),file)
    scene=iu.module_from_spec(spec);spec.loader.exec_module(scene)
    scene.memory=disperse_wear.memory
    def render(f):return (scene.render(f) if i==9 else scene.render(f,None)).convert('RGB')
    a,b=RUN[i];fs=span(i);start=fs.start-1
    for f,out in enumerate(m.frames(outf(i),start-a,b-a),start):
        sample=render(f)
        assert out.tobytes()==sample.tobytes(),(i,f,float(cv.absdiff(np.array(out),np.array(sample)).mean()))
    print(i,'OK',start,b,flush=True)
if __name__=='__main__':
    if len(sys.argv)>1:test(int(sys.argv[1]))
    else:
        for n in N:sp.check_call([sys.executable,'-B',__file__,str(n)])
        (C/'integration.json').write_text(json.dumps({n:[span(n).start-1,RUN[n][1]] for n in N},indent=2))