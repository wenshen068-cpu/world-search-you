from key_review import *
import keycaps as g
for f,ar in pick([7754,7763,7771,7778,7800,7830,7832,7841]):
 new=g.apply(f,ar.copy());y=350 if f<7832 else 350
 I.fromarray(new[y:]).save(P/f'key{f}.jpg',quality=98,subsampling=0)
