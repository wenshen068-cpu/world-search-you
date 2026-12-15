from explore import *
from cut import s,q,cut
full='{{full body, wide shot, head to toe, feet visible}}, small figure centered with clear empty space around her entire silhouette, long fluffy purple cat tail, layered asymmetrical purple skirt with white ruffles and delicate golden waist chains, white leg warmers, purple platform shoes, '
side='in profile facing left, taking a step forward, leaning forward curiously, hands clasped behind her back, chin lifted, looking up, hair trailing behind, '
back='{{from behind, back view, facing away, no face}}, standing quietly, arms at sides, looking straight ahead away from camera, long hair cascading down her back, '
for k in sys.argv[1:]:
 rev=k in 'OP'
 draw(k,s if k in 'MO' else q,full+(back if rev else side),885701 if rev else 541000,1.7,cut,['--transparent'],face.split('gold edged')[0]+'dark purple high collar, detached sleeves, ' if rev else face)
