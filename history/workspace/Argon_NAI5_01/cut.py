from explore import *
cut='transparent background, isolated character, no border, violet ink, pitch black, saffron yellow, warm ivory, flat matte spot colors'
s='{{copperplate engraving, fine hatching (texture), woodcut}}, black ink, parallel etched lines following long violet hair, deep ink black shadows, white carved highlights, delicate face, antique printed illustration'
q='{{risograph, halftone, screen print}}, graphic black shadow shapes, large violet dots, thin engraved lines on hair, flat colors, retro manga'
act='{{cowboy shot, from side, looking back over shoulder}}, body facing away, head turning back toward viewer, mischievous closed mouth smile, wind lifting loose hair, ears and ahoge fully in frame, '
for k in (sys.argv[1:] if __name__=='__main__' else []):
 draw(k,{'I':s,'J':q,'K':styles['A'],'L':styles['D']}[k],act,3950541,1.6,cut,['--transparent'])

