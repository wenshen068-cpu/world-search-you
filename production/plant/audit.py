from garden_review import *
def batch(frames,key):
    # No source edits. Inspect the composites, including binding_8712_8765.
    result=[]
    for f,a in enumerate(decode(min(frames),max(frames)),min(frames)):
        if f not in frames:continue
        if 8712<=f<=8765 or 7421<=f<=7482:a=image(f)
        z=cv.resize(a,(456,256),interpolation=cv.INTER_AREA)
        cv.rectangle(z,(0,0),(70,23),(7,14,35),-1)
        cv.putText(z,str(f),(4,19),0,.61,(248,238,163),2)
        result.append(z)
    rows=[np.hstack(result[i:i+3]) for i in range(0,len(result),3)]
    I.fromarray(np.vstack(rows)).save(P/f'audit{key}.jpg',quality=94,subsampling=0)
for i,frames in enumerate([
[7470,7495,7526,7554,7582,7604,7630,7655,7688,7719,7744,7771,7800,7827,7848],
[7860,7886,7906,7930,7963,7987,8011,8049,8078,8112,8155,8196,8227,8254,8270],
[8280,8302,8327,8358,8393,8421,8449,8480,8509,8546,8572,8608,8637,8673,8702],
[8711,8721,8731,8742,8753,8765,8778,8792,8805,8820,8840,8854]]):
 batch(frames,i)
