from pack import *
R2=D.parent/'A21_memory_R2'
summary={}
for n in (1,2,5,7):
 p=source(n)
 q=R2/'parts'/p.name if n!=7 else OLD/'parts'/p.name
 assert sha(p)==sha(q)
 summary[n]=sha(p)
diff=[]
for f,(a,b) in enumerate(zip(frames(source(8),0,104),frames(R2/'parts/08.mkv',0,104),strict=True),7727):
 if a.tobytes()!=b.tobytes():diff.append(f)
assert diff==list(range(7754,7759)),diff
summary[8]=dict(changed=diff,protected=105-len(diff))
print(summary)
(QC/'freeze.json').write_text(json.dumps(summary,indent=2))
