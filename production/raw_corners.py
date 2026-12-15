from pen import *
# Native render for the four frames where the torn paper crosses the production counter.
g=module('cat76',PRE/'76/render.py')
original=g.tx
def title(b,x,y,t,*a,**k):
 if x==1112 and y==18:return
 return original(b,x,y,t,*a,**k)
g.tx=title
arr=[]
for f in [2792,2793,2794,2795,2796,2797]:
 a=np.asarray(g.frame(f).convert('RGB'))[:38,960:].copy()
 arr.append(a)
I.fromarray(np.vstack(arr)).save(ROOT/'qa/ticket.png')
out=sp.check_output(ff(['-f','rawvideo','-pix_fmt','rgb24','-s','320x38','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv:flags=bicubic+accurate_rnd','-pix_fmt','yuv420p','-f','rawvideo','-']),input=np.stack(arr).tobytes())
(ROOT/'work/ticket.y420').write_bytes(out)
