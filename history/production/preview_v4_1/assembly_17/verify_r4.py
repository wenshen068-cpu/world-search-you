from localqa import *
from check_local import show
r3=V/'assembly_14/IV-V_R3_F3292-5320.mp4'
r4=D/(full+'.mp4')
assert sha(r3)=='f15450360b569e7986c7fe9c497aa109826ffafc1decd4b2ad73133c0e1195ca'
assert sha(parts[1][-1])=='858ff62fa66c6b723c93b01c1cb68e0df39c6f96f607e2fd41c837175e644fa2'
def dec(p):
 data=ff('-i',p,'-map','0:v','-f','framemd5','-').decode()
 return [l.split(',')[-1].strip() for l in data.splitlines() if not l.startswith('#')]
a=dec(r3);b=dec(r4)
assert len(a)==len(b)==2029 and b==dec(parts[0][-1])+dec(parts[1][-1])
assert len(set(b[4449-3292:4521-3292]))==1
assert ff('-i',r3,'-map','0:a','-c','copy','-f','adts','-')==ff('-i',r4,'-map','0:a','-c','copy','-f','adts','-')
out=[]
for name,start,end in shots:
 changed=[f for f in range(start,end+1) if a[f-3292]!=b[f-3292]]
 if changed:print(name,len(changed),changed[0],changed[-1])
 out.append([name,start,end,len(changed),','.join(map(str,changed))])
with open('comparison.csv','w',newline='') as h:
 w=csv.writer(h);w.writerow(['shot','start','end','diff','frames']);w.writerows(out)
print('hash',sha(r4))
for name,nums,crop,w,n in [
('curl',[3945,3980,4005,4009,4010,4021,4034,4045,4088],(315,68,780,364),330,3),
('type',[4055,4088,4090,4101,4108,4112],(500,0,1280,233),470,2),
('jam',[4304,4328,4329,4335,4345,4354,4366,4367,4368,4369,4370,4372,4382,4395,4401,4414,4427,4429],(732,158,1045,508),172,6),
('transition',[3906,3907,4009,4010,4112,4113,4246,4247,4429,4430,4554,4555],None,265,4)]:
 show(r4,3292,nums,name,crop,w,n)
