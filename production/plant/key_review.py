from garden_review import *
def pick(frames):
    sel=set(frames)
    for f,rgb in enumerate(decode(min(frames),max(frames)),min(frames)):
        if f in sel:yield f,rgb
def contact(frames,key,new=False,crop=None,s=440,columns=3):
    data=[]
    for f,a in pick(frames):
        if new:
            import keycaps as kc
            a=kc.apply(f,a)
        if crop:
            l,t,r,b=crop
            a=a[t:b,l:r]
        ar=cv.resize(a,(s,int(s*a.shape[0]/a.shape[1])),interpolation=cv.INTER_AREA)
        cv.rectangle(ar,(0,0),(56,22),(20,16,35),-1)
        cv.putText(ar,str(f),(2,17),0,.6,(253,212,117),2)
        data.append(ar)
    while len(data)%columns:
        data.append(np.zeros_like(data[0]))
    I.fromarray(np.vstack([np.hstack(data[i:i+columns]) for i in range(0,len(data),columns)])).save(P/f'{key}.jpg',quality=96,subsampling=0)
if __name__=='__main__':
    active=sys.argv[1]=='new'
    contact([7752,7754,7758,7759,7760,7764,7766,7769,7772,7778,7783,7808,7830,7832,7841],sys.argv[1]+'keys',active)
    contact([7957,7959,7960,7961,7975,7993,8019,8020,8021,8022,8039,8040],sys.argv[1]+'labels',active,(350,545,930,674),560,2)
