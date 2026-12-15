from base import *
import wave,csv
WATCH=dict(zip([1,2,3,4,5,6,7,8,9],m.WATCH))
TAIL={n:(TIME[n][2]-9,RUN[n][1]+7) for n in N}
def footage(ranges):
 for n,(l,h) in ranges.items():
    a,b=RUN[n]
    if l<a:yield from m.frames(m.FULL,l,a-1)
    for im in m.frames(outf(n),max(0,l-a),min(b,h)-a):
        if n!=9:
            # Same near-black floor as in the R3 review encode.
            rgb=np.array(im)
            mask=cv.cvtColor(rgb,cv.COLOR_RGB2GRAY)<16
            rgb[mask]=np.maximum(rgb[mask],np.uint8([16,16,24]))
            red=cv.inRange(rgb,(225,68,92),(225,68,92))
            rgb[red>0]=(221,72,96)
            im=I.fromarray(rgb)
        yield im
    if h>b:yield from m.frames(m.FULL,b+1,h)
def audio(p):return np.frombuffer(m.ff('-i',p,'-map','0:a:0','-ar','44100','-ac','2','-f','s16le','-'),np.int16).reshape(-1,2)
def export(name,ranges,song):
 dst=D/(name+'.mp4');wav=C/(name+'.wav')
 a=np.concatenate([song[l*1470:(h+1)*1470] for l,h in ranges.values()])
 with wave.open(str(wav),'wb') as fp:
    fp.setparams((2,2,44100,0,'NONE','not compressed'));fp.writeframes(a.tobytes())
 p=m.encoder(dst,wav)
 try:
    for im in footage(ranges):p.stdin.write(im.tobytes())
 finally:p.stdin.close();assert p.wait()==0
 pos=0
 with dst.with_suffix('.csv').open('w',newline='') as fp:
    w=csv.writer(fp);w.writerow(['memory','local_in','local_out','global_in','global_out'])
    for n,(l,h) in ranges.items():
        w.writerow([n,pos,pos+h-l,l,h]);pos+=h-l+1
 v,s=m.probe(dst);assert int(v['nb_frames'])==pos and abs(float(s['duration'])-pos/30)<.002
 cc=np.corrcoef(audio(dst)[:len(a)].ravel(),a.ravel())[0,1];assert cc>.99
 print(name,pos,cc,flush=True)
 return dict(file=dst.name,count=pos,cc=cc,sha=m.sha(dst))
if __name__=='__main__':
 song=audio(m.FULL);r=[]
 for name,ranges in [('Star_exits',TAIL),('09_quiet_wear',{9:WATCH[9]}),('Star_memories',{i:WATCH[i] for i in N})]:
    r.append(export(name,ranges,song))
 (C/'exports.json').write_text(json.dumps(r,indent=2))
