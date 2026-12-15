from explore import *
from cut import cut
for k in sys.argv[1:]:
 act='medium shot, waist up, both ears fully visible, three-quarter view, '+('laughing, eyes closed, open mouth, joyful, head tilted, shoulders raised, hair bouncing, ' if k=='Q' else 'startled, wide eyes, parted lips, eyebrows raised, looking up to the left at something offscreen, ')
 draw(k,styles['D'],act,1770322,1.6,cut,['--transparent','--style-ref',str(next(p('raw').glob('L_*.png'))),'--style-strength','2'])
