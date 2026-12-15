from key_review import *
import keycaps as kc
import time
started=time.time()
overview=[];graphs=[];count=[];total=0
def row(im,f,af,wp,sz):
    x,y,w,h=wp
    im=cv.resize(im[y:y+h,x:x+w],sz,interpolation=cv.INTER_AREA)
    top=np.full((26,sz[0],3),(35,34,60),'uint8')
    cv.putText(top,f'{"R5" if af else "R4"}    F{f}',(11,18),0,.51,(248,233,180),1,cv.LINE_AA)
    return np.vstack([top,im])
for a,b in kc.RANGES:
    counts=[]
    for f,base in enumerate(decode(a,b),a):
        result=kc.apply(f,base.copy());total+=1
        assert result.dtype==np.uint8 and result.shape==(720,1280,3)
        delta=cv.absdiff(result,base)
        assert not delta[:370].any()
        if f<7832:assert not delta[699:707,80:779].any()
        if f>=7960:
            assert not delta[:566].any() and not delta[668:].any() and not delta[:,:448].any() and not delta[:,832:].any()
            assert delta[626:665,456:808].max()>160
            assert delta[577:616,460:820].max()>24
            expected=kc.paper(f)[19:45,20:-20].astype('i')
            observed=result[585:611,468:812].astype('i')
            bias=np.median(observed-expected,axis=(0,1))
            assert np.max(np.abs(observed-expected-bias))<=1
        dif=np.count_nonzero(delta.max(axis=2))
        if dif==0:print('No-op',f)
        counts.append(dif)
        if f in (7763,7800,7832,7960,7993,8020):
            if f==7763:crop=(240,302,690,404)
            elif f==7800:crop=(8,369,710,351)
            elif f==7832:crop=(236,400,580,299)
            else:crop=(350,542,580,132)
            sz=(600,round(crop[3]*600/crop[2]))
            overview.append(np.hstack([row(base,f,False,crop,sz),row(result,f,True,crop,sz)]))
        if f in (7763,7800,7832,7975):
            I.fromarray(result).save(P/f'final-key{f}.jpg',quality=97,subsampling=0)
    print('range',a,b,len(counts),min(counts),max(counts),round(time.time()-started,2),flush=True)
I.fromarray(np.vstack(overview)).save(P/'keyboard-ab.jpg',quality=97,subsampling=0)
print('total',total)
