from check_local import show
from localqa import *
p=parts[8][-1]
show(p,2487,[2487,2542,2598,2667,2748,2817,2832,2855,2879,2960,3023,3050,3078,3104,3121,3176,3266,3291],'act3',None,360,3)
show(p,2487,[3108,3109,3110,3111,3112,3113,3114,3115,3116,3117], 'tail',(0,530,1280,720),540,2)
show(p,2487,[2565,2585,2605,2805,2829,2896],'gestures',None,512,2)
show(p,2487,[2950,2984,2990,3008,3035,3054,3092,3094,3096,3113,3128,3148],'pan',None,300,3)
a,b=[next(readcap(parts[i][-1],1,j))[286:606,280:1000].astype(float) for i,j in [(7,441),(8,0)]]
print('ROI MAE',np.mean(abs(a-b)))
show(D/(full+'.mp4'),0,[2486,2487],'seam',None,480,2)
data=np.genfromtxt('76_metrics.csv',delimiter=',',skip_header=1)
assert len(data)==805 and not data[:,1:3].any()
assert np.all(np.diff(data[data[:,4]>=.25,0])>=30)
