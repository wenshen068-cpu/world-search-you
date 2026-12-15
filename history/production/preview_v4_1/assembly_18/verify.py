from assemble import *
p=D/(full+'.mp4')
source=json.loads((D/(full+'_sources.json')).read_text())
one=json.loads(next((V/'assembly_09').glob('I-III_R3*sources.json')).read_text())
two=json.loads(next((V/'assembly_17').glob('IV-V_R5*sources.json')).read_text())
assert source['segments']==one['segments']+two['segments']
assert sha(p)==source['output'] and source['audio']==one['audio']==two['audio']
def md5(file):
 lines=ff('-i',file,'-map','0:v','-f','framemd5','-').decode().splitlines()
 return [l.split(',')[-1].strip() for l in lines if not l.startswith('#')]
a=md5(p)
b=md5(V/'assembly_09/I-III_R3_F0000-3291.mp4')+md5(V/'assembly_17/IV-V_R5_F3292-5320.mp4')
assert len(a)==len(b)==5321
print('different frames',sum(x!=y for x,y in zip(a,b)))
assert a==b
print(p.name,p.stat().st_size,sha(p),hashlib.md5(p.read_bytes()).hexdigest())
