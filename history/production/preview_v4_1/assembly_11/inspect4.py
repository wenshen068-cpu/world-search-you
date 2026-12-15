from check_local import show
from localqa import *
p=parts[-1][-1]
assert sha(p)==json.loads((D/'78_verified.json').read_text())['sha']
src=json.loads((D/(full+'_sources.json')).read_text())
assert src['segments'][:-1]==json.loads(next((V/'assembly_09').glob('I-III_R3*sources.json')).read_text())['segments']
assert src['output']==sha(D/(full+'.mp4')) and sha(p)==src['segments'][-1]['sha256']
data=np.genfromtxt('78_metrics.csv',delimiter=',',skip_header=1)
assert len(data)==1263
print('hits',data[data[:,4]>=.25,0], 'forbidden',data[:,1:3].sum(0))
show(D/(full+'.mp4'),0,[3291,3292,3299],'join',None,360,3)
for name,frames in {
'flower':[3320,3372,3409,3468,3530,3584,3611,3636,3649],
'memory':[3650,3662,3675,3689,3696,3699,3700,3702,3703],
'hand':[3712,3731,3777,3818,3835,3868,3898,3920,3996],
'hair':[4010,4026,4034,4049,4056,4071,4088,4100,4112],
'retry':[4113,4122,4141,4164,4189,4214,4238,4247,4306],
'lock':[4334,4366,4429,4430,4448,4449,4520,4536,4554]}.items():show(p,3292,frames,name,None,330,3)
still=list(readcap(p,72,4449-3292))
print('freeze max rgb MAE',max(cv.mean(cv.absdiff(f,still[0]))[1] for f in still))
print('max changed fraction >15',max(np.mean(cv.absdiff(f,still[0])>15) for f in still))
